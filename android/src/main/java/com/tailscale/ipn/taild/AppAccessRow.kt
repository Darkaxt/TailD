// Copyright (c) TailD contributors. SPDX-License-Identifier: BSD-3-Clause
package com.tailscale.ipn.taild

import androidx.compose.foundation.ExperimentalFoundationApi
import androidx.compose.foundation.combinedClickable
import androidx.compose.foundation.layout.*
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Check
import androidx.compose.material.icons.filled.Info
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import com.tailscale.ipn.R

/** One scope of an app row. [control] removes TailD's block when true and blocks when false. */
internal data class AppAccessScopeRow(
    val text: String? = null,
    val control: Boolean? = null,
    val reconcile: AppAccessOwned? = null,
)

/** Both scopes, each with its own state, so trouble with one never hides the other. */
internal data class AppAccessRowState(
    val full: AppAccessScopeRow = AppAccessScopeRow(),
    val mobile: AppAccessScopeRow = AppAccessScopeRow(),
)

/** Null while the current rules are unknown. */
internal fun appAccessRow(
    state: AppAccessState,
    app: AppAccessIdentity,
    ownUid: Int,
    ownPackage: String,
): AppAccessRowState? {
  val snapshot = state.snapshot.takeIf { state.connected } ?: return null
  val controllable = app.uid != ownUid && app.packages.none { it.name == ownPackage }
  fun row(scope: AppAccessScope) =
      scopeRow(snapshot, state, app, scope).let {
        if (controllable) it else it.copy(control = null)
      }
  return AppAccessRowState(row(AppAccessScope.ALL), row(AppAccessScope.METERED))
}

private fun scopeRow(
    snapshot: AppAccessSnapshot,
    state: AppAccessState,
    app: AppAccessIdentity,
    scope: AppAccessScope,
): AppAccessScopeRow {
  val mobile = scope == AppAccessScope.METERED
  val name = if (mobile) "Mobile data: " else ""
  val entry = state.owned.singleOrNull { it.isFor(app.uid, scope) }
  if (mobile && !snapshot.meteredSupported)
      return AppAccessScopeRow(entry?.let { "Mobile data: recorded block cannot be inspected now" })
  val present = app.uid in snapshot.denied(scope)
  val foreign = "${name}Existing rule · not owned by TailD"
  if (entry == null)
      return if (present) AppAccessScopeRow(foreign) else AppAccessScopeRow(control = false)
  val same = sameInstallation(entry.identity, app)
  val unsettled = "${name}Recorded change needs reconciliation"
  return when {
    entry.phase != "ACTIVE" -> AppAccessScopeRow(unsettled, reconcile = entry)
    present && !entry.canOwn(state.boot) -> AppAccessScopeRow(foreign, reconcile = entry)
    present && !same -> AppAccessScopeRow(unsettled, reconcile = entry)
    present ->
        AppAccessScopeRow(
            when {
              mobile -> "Mobile data blocked"
              snapshot.chainEnabled -> "TailD block active"
              else -> "TailD rule present · Android filter inactive"
            },
            control = true,
        )
    same -> AppAccessScopeRow("${name}Block no longer in force", control = false, reconcile = entry)
    else -> AppAccessScopeRow(unsettled, control = false, reconcile = entry)
  }
}

/** A recorded identity that is no longer installed: traffic facts only. */
@Composable
internal fun RecordedAppRow(row: FirewallTrafficApp, onDiagnosis: () -> Unit) {
  Row(
      Modifier.fillMaxWidth().testTag("taild-firewall-app"),
      verticalAlignment = Alignment.CenterVertically,
  ) {
    Column(Modifier.weight(1f)) {
      Text(row.label, maxLines = 2, overflow = TextOverflow.Ellipsis)
      TrafficLine(row, true)
      Text("Recorded identity", style = MaterialTheme.typography.labelSmall)
    }
    IconButton(onClick = onDiagnosis) { Icon(Icons.Default.Info, "Diagnose ${row.label}") }
  }
}

@Composable
private fun TrafficLine(row: FirewallTrafficApp, available: Boolean) {
  Text(
      if (available) "IN ${trafficBytes(row.received)} · OUT ${trafficBytes(row.sent)}"
      else "Traffic unavailable",
      style = MaterialTheme.typography.bodySmall,
  )
  HourlyTrafficGraph(row.hourly, Modifier.fillMaxWidth().height(24.dp))
}

@OptIn(ExperimentalFoundationApi::class)
@Composable
internal fun InstalledAppRow(
    row: FirewallTrafficApp,
    app: AppAccessIdentity,
    access: AppAccessRowState?,
    pinned: Boolean,
    enabled: Boolean,
    canReconcile: Boolean,
    trafficAvailable: Boolean,
    onDetails: () -> Unit,
    onPin: () -> Unit,
    onReview: (Boolean, AppAccessScope) -> Unit,
    onReconcile: (AppAccessOwned) -> Unit,
) {
  val name = app.packages.first().label
  Row(
      Modifier.fillMaxWidth().testTag("taild-firewall-app"),
      verticalAlignment = Alignment.CenterVertically,
  ) {
    Column(
        Modifier.weight(1f)
            .combinedClickable(
                onClickLabel = "Show details",
                onLongClickLabel = if (pinned) "Unpin" else "Pin to top",
                onLongClick = onPin,
                onClick = onDetails,
            )
    ) {
      Row(verticalAlignment = Alignment.CenterVertically) {
        if (pinned)
            Icon(
                painterResource(R.drawable.pin_24),
                "Pinned",
                Modifier.padding(end = 4.dp).size(16.dp),
                tint = MaterialTheme.colorScheme.primary,
            )
        Text(
            app.packages.joinToString(" / ") { it.label },
            maxLines = 2,
            overflow = TextOverflow.Ellipsis,
        )
      }
      if (app.packages.size > 1)
          Text(
              "Shared UID · ${app.packages.size} apps affected",
              style = MaterialTheme.typography.labelMedium,
          )
      TrafficLine(row, trafficAvailable)
      if (access == null) Text("Rule unknown", style = MaterialTheme.typography.bodySmall)
      else {
        val scopes = listOf(access.full, access.mobile).filter { it.text != null }
        if (scopes.isEmpty()) Text("No TailD block", style = MaterialTheme.typography.bodySmall)
        scopes.forEach { scope ->
          Text(scope.text!!, style = MaterialTheme.typography.bodySmall)
          scope.reconcile?.let { entry ->
            TextButton(onClick = { onReconcile(entry) }, enabled = canReconcile) {
              Text("Reconcile")
            }
          }
        }
      }
    }
    IconButton(onClick = onDetails) { Icon(Icons.Default.Info, "Diagnose ${row.label}") }
    access?.mobile?.control?.let { blocked ->
      IconButton(onClick = { onReview(!blocked, AppAccessScope.METERED) }, enabled = enabled) {
        if (blocked)
            Icon(
                painterResource(R.drawable.taild_mobile_data_off),
                "Allow mobile data for $name",
                tint = MaterialTheme.colorScheme.error,
            )
        else Icon(painterResource(R.drawable.taild_mobile_data), "Block mobile data for $name")
      }
    }
    access?.full?.control?.let { blocked ->
      IconButton(onClick = { onReview(!blocked, AppAccessScope.ALL) }, enabled = enabled) {
        if (blocked) Icon(Icons.Default.Check, "Remove TailD block for $name")
        else Icon(painterResource(R.drawable.taild_block), "Block app $name")
      }
    }
  }
}
