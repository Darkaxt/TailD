package com.tailscale.ipn.taild

import kotlinx.serialization.encodeToString
import kotlinx.serialization.json.Json
import org.junit.Assert.*
import org.junit.Test

class AppAccessPolicyTest {
  private val app =
      AppAccessIdentity(10123, listOf(AppAccessPackage("test.one", "One", listOf("cert"), 1, 2, 3)))

  private fun snapshot(enabled: Boolean = false, blocked: Set<Int> = emptySet()) =
      AppAccessSnapshot(0, listOf(0, 10), listOf(app), enabled, blocked)

  private fun rejected(action: () -> Unit) {
    assertThrows(IllegalArgumentException::class.java, action)
  }

  @Test
  fun ownedSharedUidRuleHasExactIdentityAndDoesNotAdoptAnotherBlock() {
    val shared = app.copy(packages = app.packages + app.packages.first().copy(name = "test.two"))
    val base = snapshot().copy(apps = listOf(shared))
    val request = planAppAccess(base, shared, true, null, 10500)
    assertEquals(2, request.identity.packages.size)
    val applied = base.copy(chainEnabled = true, blockedUids = setOf(app.uid, 10888))
    rejected { planAppAccess(applied, shared, true, null, 10500) }
    rejected { planAppAccess(applied, shared, false, null, 10500) }
    val owned = AppAccessOwned(shared, "ACTIVE")
    assertFalse(planAppAccess(applied, shared, false, owned, 10500).blocked)
    rejected { planAppAccess(applied, shared, false, AppAccessOwned(app, "ACTIVE"), 10500) }
  }

  @Test
  fun rejectsUidReuseProfileSwitchSelfAndDisabledForeignRules() {
    rejected { planAppAccess(snapshot(), app, true, null, app.uid) }
    rejected { planAppAccess(snapshot().copy(profile = 10), app, true, null, 10500) }
    rejected {
      planAppAccess(
          snapshot(),
          app.copy(packages = listOf(app.packages.first().copy(installed = 9))),
          true,
          null,
          10500,
      )
    }
    rejected { planAppAccess(snapshot(blocked = setOf(10999)), app, true, null, 10500) }
    assertTrue(planAppAccess(snapshot(true, setOf(10999)), app, true, null, 10500).blocked)
  }

  @Test
  fun completeMapKeepsOtherChainsAndRejectsPartialReadback() {
    assertEquals(
        setOf(10123),
        appAccessBlockedUids(
            listOf(
                "sUidOwnerMap:",
                "10123 OEM_DENY_2_MATCH",
                "10001 OEM_DENY_3_MATCH BACKGROUND_MATCH",
                "sUidPermissionMap:",
            )
        ),
    )
    rejected { appAccessBlockedUids(listOf("sUidOwnerMap:", "10123 OEM_DENY_2_MATCH")) }
    rejected {
      appAccessBlockedUids(
          listOf("sUidOwnerMap:", "Failed to read: permission denied", "sUidPermissionMap:")
      )
    }
  }

  private val metered = AppAccessScope.METERED

  private fun meteredSnapshot(denied: Set<Int> = emptySet(), blocked: Set<Int> = emptySet()) =
      snapshot(blocked = blocked).copy(meteredSupported = true, meteredUids = denied)

  @Test
  fun journalWrittenBeforeScopesDecodesAsFullBlock() {
    val saved =
        """[{"identity":{"uid":10123,"packages":[{"name":"test.one","label":"One",""" +
            """"signers":["cert"],"installed":1,"updated":2,"version":3}]},"phase":"ACTIVE"}]"""
    val entry = Json.decodeFromString<List<AppAccessOwned>>(saved).single()
    assertEquals(AppAccessOwned(app, "ACTIVE"), entry)
    assertEquals(saved, Json.encodeToString(listOf(entry)))
  }

  @Test
  fun scopesAreIndependentAndMeteredIgnoresTheOtherChainsState() {
    // A disabled chain 8 with foreign rules refuses a full block, not a mobile-data block.
    val base = meteredSnapshot(blocked = setOf(10999))
    rejected { planAppAccess(base, app, true, null, 10500) }
    assertEquals(metered, planAppAccess(base, app, true, null, 10500, metered).scope)
    val both = meteredSnapshot(setOf(app.uid), setOf(app.uid)).copy(chainEnabled = true)
    val full = AppAccessOwned(app, "ACTIVE")
    rejected { planAppAccess(both, app, false, full, 10500, metered) }
    assertFalse(planAppAccess(both, app, false, full.copy(scope = metered), 10500, metered).blocked)
    // A deny TailD did not set is neither adopted nor removed.
    rejected { planAppAccess(both, app, true, null, 10500, metered) }
    rejected { planAppAccess(both, app, false, null, 10500, metered) }
    rejected { planAppAccess(snapshot(), app, true, null, 10500, metered) }
  }

  @Test
  fun updateKeepsABlockRemovableButAnotherInstallationDoesNot() {
    val one = app.packages.first()
    val updated = app.copy(packages = listOf(one.copy(updated = 9, version = 9, label = "New")))
    val now = snapshot(true, setOf(app.uid)).copy(apps = listOf(updated))
    val owned = AppAccessOwned(app, "ACTIVE")
    assertFalse(planAppAccess(now, updated, false, owned, 10500).blocked)
    listOf(
            updated.copy(packages = listOf(one.copy(installed = 9))),
            updated.copy(packages = listOf(one.copy(signers = listOf("other")))),
            updated.copy(packages = listOf(one, one.copy(name = "test.two"))),
        )
        .forEach { other ->
          assertFalse(sameInstallation(app, other))
          rejected { planAppAccess(now.copy(apps = listOf(other)), other, false, owned, 10500) }
        }
  }

  @Test
  fun readbackSeparatesScopes() {
    val dump =
        listOf(
            "sUidOwnerMap:",
            "10123 OEM_DENY_2_MATCH PENALTY_BOX_ADMIN_MATCH",
            "10124 PENALTY_BOX_USER_MATCH",
            "10125 PENALTY_BOX_ADMIN_MATCH",
            "sUidPermissionMap:",
        )
    assertEquals(setOf(10123), appAccessBlockedUids(dump))
    assertEquals(setOf(10123, 10125), appAccessBlockedUids(dump, metered))
    assertNotEquals(meteredSnapshot().revision, meteredSnapshot(setOf(1)).revision)
  }

  @Test
  fun onlyClearedRulesOfTheSameAppsAreRestorable() {
    val full = AppAccessOwned(app, "ACTIVE")
    val data = full.copy(scope = metered)
    assertEquals(listOf(full, data), restorableAppAccess(meteredSnapshot(), listOf(full, data)))
    assertEquals(
        listOf(full),
        restorableAppAccess(meteredSnapshot(setOf(app.uid)), listOf(full, data)),
    )
    assertEquals(listOf(full), restorableAppAccess(snapshot(), listOf(full, data)))
    assertTrue(
        restorableAppAccess(
                meteredSnapshot(),
                listOf(
                    full.copy(phase = "PENDING_BLOCK"),
                    full.copy(identity = app.copy(uid = 1010123)),
                    full.copy(
                        identity =
                            app.copy(packages = listOf(app.packages.first().copy(installed = 9)))
                    ),
                ),
            )
            .isEmpty()
    )
  }

  @Test
  fun restoreShowsTheInstalledVersionAndWaitsForPendingOutcomes() {
    val full = AppAccessOwned(app, "ACTIVE", boot = 7)
    val updated =
        app.copy(packages = listOf(app.packages.first().copy(label = "New", updated = 8)))
    val now = meteredSnapshot().copy(apps = listOf(updated))
    assertEquals(listOf(full.copy(identity = updated)), restorableAppAccess(now, listOf(full)))
    val lost = full.copy(scope = metered, phase = "PENDING_BLOCK")
    assertTrue(restorableAppAccess(now, listOf(full, lost)).isEmpty())
    assertTrue(full.canOwn(7))
    assertFalse(full.canOwn(8))
  }

  @Test
  fun aRuleSeenGoneIsNeverOwnedAgainWithoutANewWrite() {
    val full = AppAccessOwned(app, "ACTIVE", boot = 7)
    val data = full.copy(scope = metered)
    val elsewhere = full.copy(identity = app.copy(uid = 1010123))
    val pending = data.copy(phase = "PENDING_BLOCK")
    // Present in one chain, unreadable or in another profile: ownership is untouched.
    assertEquals(
        listOf(full, data, elsewhere),
        retireAbsentRules(listOf(full, data, elsewhere), snapshot(blocked = setOf(app.uid))),
    )
    assertEquals(listOf(pending), retireAbsentRules(listOf(pending), meteredSnapshot()))
    val gone = retireAbsentRules(listOf(full), snapshot())
    assertEquals(listOf(full.copy(ended = true)), gone)
    // It stays gone when a deny reappears, and Restore still offers it while absent.
    assertEquals(gone, retireAbsentRules(gone, snapshot(blocked = setOf(app.uid))))
    assertFalse(gone.single().canOwn(7))
    assertEquals(gone, restorableAppAccess(snapshot(), gone))
    assertTrue(blocksEndedByRestart(gone, 8, 0).isEmpty())
  }

  @Test
  fun aRecordOnlyCoversItsUidWhileOneOfItsAppsIsThere() {
    val entry = AppAccessOwned(app, "ACTIVE", boot = 7)
    assertTrue(entry.survivesIn(mapOf("test.one" to 1L, "test.added" to 9L)))
    assertFalse("another app", entry.survivesIn(mapOf("test.other" to 1L)))
    assertFalse("reinstalled", entry.survivesIn(mapOf("test.one" to 9L)))
  }

  @Test
  fun onlyARefusedChainMeansUnsupported() {
    assertFalse(meteredChainExpected(34))
    assertTrue(meteredChainExpected(35))
    assertTrue(missingFirewallChain("android.os.ServiceSpecificException", 22))
    assertTrue(missingFirewallChain("java.lang.UnsupportedOperationException", null))
    assertFalse(missingFirewallChain("android.os.ServiceSpecificException", 5))
    assertFalse(missingFirewallChain("java.lang.SecurityException", null))
  }

  @Test
  fun restartIsReportedOncePerBootAndNeverForAnUpgrade() {
    val old = AppAccessOwned(app, "ACTIVE", boot = 7)
    assertEquals(listOf(old), blocksEndedByRestart(listOf(old), 8, 7))
    assertTrue(blocksEndedByRestart(listOf(old), 8, 8).isEmpty())
    assertTrue(blocksEndedByRestart(listOf(old), 7, 0).isEmpty())
    val upgraded = stampBoot(listOf(AppAccessOwned(app, "ACTIVE")), 8)
    assertEquals(8, upgraded.single().boot)
    assertTrue(blocksEndedByRestart(upgraded, 8, 0).isEmpty())
    assertEquals(listOf(old), stampBoot(listOf(old), 8))
  }
}
