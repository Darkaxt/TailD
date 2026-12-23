// Copyright (c) TailD contributors. SPDX-License-Identifier: BSD-3-Clause
package com.tailscale.ipn.taild

import java.security.MessageDigest
import kotlinx.serialization.Serializable

internal fun appAccessDigest(value: String): String =
    MessageDigest.getInstance("SHA-256").digest(value.toByteArray(Charsets.UTF_8)).joinToString(
        ""
    ) {
      "%02x".format(it)
    }

/** What a TailD rule covers, and the platform firewall chain and readback token behind it. */
@Serializable
internal enum class AppAccessScope(val chain: Int, val token: String) {
  /** OEM_DENY_2: every network. Has a chain-wide on/off state. */
  ALL(8, "OEM_DENY_2_MATCH"),
  /** METERED_DENY_ADMIN: networks Android treats as metered, VPN included. Always on. */
  METERED(12, "PENALTY_BOX_ADMIN_MATCH"),
}

@Serializable
internal data class AppAccessPackage(
    val name: String,
    val label: String,
    val signers: List<String>,
    val installed: Long,
    val updated: Long,
    val version: Long,
    // List filters only; not part of the identity fingerprint.
    val system: Boolean = false,
    val internet: Boolean = true,
)

@Serializable
internal data class AppAccessIdentity(val uid: Int, val packages: List<AppAccessPackage>) {
  val profile: Int
    get() = uid / 100_000

  val fingerprint: String
    get() =
        appAccessDigest(
            "$uid\n" +
                packages
                    .sortedBy { it.name }
                    .joinToString("\n") {
                      "${it.name}:${it.signers.sorted().joinToString(",")}:${it.installed}:${it.updated}:${it.version}"
                    }
        )
}

/**
 * The same installation, possibly updated since. A recorded rule stays removable across app
 * updates; a reinstall, another signer or another package set in the UID is a different app.
 */
internal fun sameInstallation(recorded: AppAccessIdentity, current: AppAccessIdentity): Boolean {
  fun key(identity: AppAccessIdentity) =
      identity.packages.map { Triple(it.name, it.signers.sorted(), it.installed) }.toSet()
  return recorded.uid == current.uid &&
      recorded.packages.isNotEmpty() &&
      recorded.packages.all { it.signers.isNotEmpty() } &&
      key(recorded) == key(current)
}

@Serializable
internal data class AppAccessSnapshot(
    val profile: Int,
    val profiles: List<Int>,
    val apps: List<AppAccessIdentity>,
    val chainEnabled: Boolean,
    val blockedUids: Set<Int>,
    val meteredSupported: Boolean = false,
    val meteredUids: Set<Int> = emptySet(),
) {
  val revision: String
    get() =
        appAccessDigest(
            "$chainEnabled:${blockedUids.sorted().joinToString(",")}:" +
                "$meteredSupported:${meteredUids.sorted().joinToString(",")}"
        )

  fun denied(scope: AppAccessScope): Set<Int> =
      if (scope == AppAccessScope.METERED) meteredUids else blockedUids
}

/** A journal entry; entries written before scopes existed decode as full blocks. */
@Serializable
internal data class AppAccessOwned(
    val identity: AppAccessIdentity,
    val phase: String,
    val scope: AppAccessScope = AppAccessScope.ALL,
    // Settings.Global.BOOT_COUNT at the write; rules do not survive a restart.
    val boot: Int? = null,
    // An inspection saw the rule gone. What remains is a wish to restore, never ownership.
    val ended: Boolean = false,
) {
  fun isFor(uid: Int, wanted: AppAccessScope) = identity.uid == uid && scope == wanted

  /**
   * Whether this entry can own a rule that is in force. A restart clears TailD's rules, and a rule
   * once seen gone does not come back by itself, so a deny found later was set by something else.
   */
  fun canOwn(currentBoot: Int) = !ended && (boot == null || boot == currentBoot)

  /**
   * Whether an app it was recorded for is still in the UID, given names and first install times.
   */
  fun survivesIn(installed: Map<String, Long>) =
      identity.packages.any { installed[it.name] == it.installed }
}

@Serializable
internal data class AppAccessRequest(
    val identity: AppAccessIdentity,
    val blocked: Boolean,
    val revision: String,
    val owned: AppAccessOwned? = null,
    val scope: AppAccessScope = AppAccessScope.ALL,
)

/** Shared preflight in the normal app and privileged boundary. No platform writes here. */
internal fun planAppAccess(
    snapshot: AppAccessSnapshot,
    identity: AppAccessIdentity,
    blocked: Boolean,
    owned: AppAccessOwned?,
    callerUid: Int,
    scope: AppAccessScope = AppAccessScope.ALL,
): AppAccessRequest {
  require(identity.uid % 100_000 >= 10_000 && identity.uid != callerUid) {
    "This UID cannot be controlled"
  }
  require(identity.packages.none { it.name == "io.github.darkaxt.taildns" }) {
    "TailD's VPN identity cannot be blocked in any profile"
  }
  require(snapshot.profile == identity.profile) { "Android profile changed" }
  val current = snapshot.apps.singleOrNull { it.uid == identity.uid }
  require(current?.fingerprint == identity.fingerprint) {
    "App identity changed; refresh before changing access"
  }
  require(identity.packages.isNotEmpty() && identity.packages.all { it.signers.isNotEmpty() }) {
    "Signing identity is unavailable"
  }
  require(scope == AppAccessScope.ALL || snapshot.meteredSupported) {
    "This Android version cannot block mobile data per app"
  }
  val present = identity.uid in snapshot.denied(scope)
  if (blocked) {
    require(!present) { "An existing block is not owned by this change" }
    require(
        scope != AppAccessScope.ALL || snapshot.chainEnabled || snapshot.blockedUids.isEmpty()
    ) {
      "The disabled firewall chain has existing rules; activation would change other policy"
    }
  } else {
    require(owned != null && owned.scope == scope && sameInstallation(owned.identity, identity)) {
      "No matching TailD-owned block"
    }
    require(present) { "The recorded block is already inactive; reconcile first" }
  }
  return AppAccessRequest(identity, blocked, snapshot.revision, owned, scope)
}

/** Strict complete platform map parsing; unsupported/partial dumps never mean an empty chain. */
internal fun appAccessBlockedUids(
    lines: List<String>,
    scope: AppAccessScope = AppAccessScope.ALL,
): Set<Int> {
  val start = lines.indexOfFirst { it.trim() == "sUidOwnerMap:" }
  val end = lines.indexOfFirst { it.trim() == "sUidPermissionMap:" }
  require(start >= 0 && end > start) { "Complete firewall readback is unavailable" }
  return buildSet {
    for (line in lines.subList(start + 1, end).filter { it.isNotBlank() }) {
      val parts = line.trim().split(Regex("\\s+"))
      val uid = parts.first().toIntOrNull()
      require(
          uid != null &&
              uid >= 0 &&
              parts.size > 1 &&
              parts.drop(1).all { it.matches(Regex("[A-Z][A-Z0-9_]*|[0-9]+")) } &&
              parts.none { it.contains("ERROR", true) }
      ) {
        "Unrecognized firewall readback"
      }
      if (scope.token in parts) add(uid)
    }
  }
}

/** Gives up ownership of every active rule that a complete read of its profile shows as absent. */
internal fun retireAbsentRules(
    owned: List<AppAccessOwned>,
    snapshot: AppAccessSnapshot,
): List<AppAccessOwned> = owned.map { entry ->
  val absent =
      entry.phase == "ACTIVE" &&
          entry.identity.profile == snapshot.profile &&
          entry.identity.uid !in snapshot.denied(entry.scope) &&
          (entry.scope == AppAccessScope.ALL || snapshot.meteredSupported)
  if (absent) entry.copy(ended = true) else entry
}

/**
 * Recorded blocks of this profile that a restart cleared, each with the identity installed now, so
 * a review shows and freezes what will be blocked. Nothing is offered while an outcome is pending.
 */
internal fun restorableAppAccess(
    snapshot: AppAccessSnapshot,
    owned: List<AppAccessOwned>,
): List<AppAccessOwned> =
    if (owned.any { it.phase != "ACTIVE" }) emptyList()
    else
        owned
            .filter {
              it.identity.profile == snapshot.profile &&
                  it.identity.uid !in snapshot.denied(it.scope) &&
                  (it.scope == AppAccessScope.ALL || snapshot.meteredSupported)
            }
            .mapNotNull { entry ->
              snapshot.apps
                  .singleOrNull { sameInstallation(entry.identity, it) }
                  ?.let { entry.copy(identity = it) }
            }

/** Chain 12 exists from Android 15's Connectivity module; older ones must not even be asked. */
internal fun meteredChainExpected(sdk: Int): Boolean = sdk >= 35

/** Whether the platform's refusal says the chain does not exist, as opposed to a failed read. */
internal fun missingFirewallChain(exceptionClass: String, errorCode: Int?): Boolean =
    exceptionClass == "java.lang.IllegalArgumentException" ||
        exceptionClass == "java.lang.UnsupportedOperationException" ||
        (exceptionClass == "android.os.ServiceSpecificException" && errorCode == 22)

/** Blocks in force until the last restart, unless this boot was already reported. */
internal fun blocksEndedByRestart(
    owned: List<AppAccessOwned>,
    boot: Int,
    reportedBoot: Int,
): List<AppAccessOwned> =
    if (boot <= 0 || boot == reportedBoot) emptyList()
    else owned.filter { it.phase == "ACTIVE" && !it.ended && it.boot != null && it.boot != boot }
