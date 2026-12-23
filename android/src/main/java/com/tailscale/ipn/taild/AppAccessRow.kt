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

/**
 * What one app row shows. A control is null when it is not offered, true when it removes TailD's
 * block and false when it blocks.
 */
internal data class AppAccessRowState(
    val text: String,
    val pending: AppAccessOwned? = null,
    val full: Boolean? = null,
    val mobile: Boolean? = null,
)

internal fun appAccessRow(
    state: AppAccessState,
    app: AppAccessIdentity,
    ownUid: Int,
    ownPackage: String,
): AppAccessRowState {
  val snapshot = state.snapshot
  if (!state.connected || snapshot == null) return AppAccessRowState("Rule unknown")
  val entries =
      AppAccessScope.entries.associateWith { scope ->
        state.owned.singleOrNull { it.isFor(app.uid, scope) }
      }
  fun present(scope: AppAccessScope) = app.uid in snapshot.denied(scope)
  fun mine(scope: AppAccessScope) =
      entries[scope]?.let { sameInstallation(it.identity, app) } == true
  val pending =
      entries.values.filterNotNull().firstOrNull {
        it.phase != "ACTIVE" || !present(it.scope) || !mine(it.scope)
      }
  if (pending != null)
      return AppAccessRowState(
          if (pending.phase == "ACTIVE" && mine(pending.scope)) "Block no longer in force"
          else "Recorded change needs reconciliation",
          pending,
      )
  val full =
      when {
        !present(AppAccessScope.ALL) -> null
        !mine(AppAccessScope.ALL) -> "Existing rule · not owned by TailD"
        snapshot.chainEnabled -> "TailD block active"
        else -> "TailD rule present · Android filter inactive"
      }
  val mobile =
      when {
        !present(AppAccessScope.METERED) -> null
        mine(AppAccessScope.METERED) -> "Mobile data blocked"
        else -> "Mobile data rule · not owned by TailD"
      }
  val controllable = app.uid != ownUid && app.packages.none { it.name == ownPackage }
  fun control(scope: AppAccessScope): Boolean? =
      present(scope).takeIf { controllable && (!it || mine(scope)) }
  return AppAccessRowState(
      listOfNotNull(full, mobile).joinToString("\n").ifEmpty { "No TailD block" },
      full = control(AppAccessScope.ALL),
      mobile = if (snapshot.meteredSupported) control(AppAccessScope.METERED) else null,
  )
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
    access: AppAccessRowState,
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
      Text(access.text, style = MaterialTheme.typography.bodySmall)
    }
    IconButton(onClick = onDetails) { Icon(Icons.Default.Info, "Diagnose ${row.label}") }
    access.pending?.let { entry ->
      TextButton(onClick = { onReconcile(entry) }, enabled = canReconcile) { Text("Reconcile") }
    }
    access.mobile?.let { blocked ->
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
    access.full?.let { blocked ->
      IconButton(onClick = { onReview(!blocked, AppAccessScope.ALL) }, enabled = enabled) {
        if (blocked) Icon(Icons.Default.Check, "Remove TailD block for $name")
        else Icon(painterResource(R.drawable.taild_block), "Block app $name")
      }
    }
  }
}
