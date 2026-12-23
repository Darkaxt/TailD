// Copyright (c) TailD contributors. SPDX-License-Identifier: BSD-3-Clause
package com.tailscale.ipn.taild

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp

@Composable
internal fun AppAccessDialogs(state: AppAccessState, model: AppAccessModel) {
  state.preview?.let { request ->
    val mobile = request.scope == AppAccessScope.METERED
    ReviewDialog(
        title =
            when {
              mobile && request.blocked -> "Block mobile data?"
              mobile -> "Allow mobile data?"
              request.blocked -> "Block app traffic?"
              else -> "Remove TailD block?"
            },
        confirm = "Apply",
        onConfirm = model::applyReviewed,
        onDismiss = model::dismiss,
    ) {
      AffectedApps(request.identity)
      if (mobile && request.blocked) MobileDataNote()
      if (!mobile && request.blocked) ActivationNote(state)
      if (request.blocked)
          Text(
              "Restarting the phone ends the block. TailD then offers to restore it.",
              style = MaterialTheme.typography.bodySmall,
          )
      Text(
          "Other firewall and DNS policies remain independent.",
          style = MaterialTheme.typography.bodySmall,
      )
    }
  }
  state.restore?.let { entries ->
    ReviewDialog(
        title = "Restore blocks?",
        confirm = "Restore",
        onConfirm = model::applyRestore,
        onDismiss = model::dismiss,
    ) {
      entries.forEach { entry ->
        Text(
            if (entry.scope == AppAccessScope.METERED) "Mobile data" else "All traffic",
            style = MaterialTheme.typography.titleSmall,
        )
        AffectedApps(entry.identity)
      }
      if (entries.any { it.scope == AppAccessScope.ALL }) ActivationNote(state)
      if (entries.any { it.scope == AppAccessScope.METERED }) MobileDataNote()
      Text(
          "Rules are set one at a time. If one fails, the rest are left as they are.",
          style = MaterialTheme.typography.bodySmall,
      )
    }
  }
}

@Composable
private fun AffectedApps(identity: AppAccessIdentity) {
  identity.packages.forEach { Text("${it.label}\n${it.name}") }
  Text("Profile ${identity.profile} · UID ${identity.uid}")
  if (identity.packages.size > 1) Text("Every app sharing this UID is affected.")
}

@Composable
private fun ActivationNote(state: AppAccessState) {
  if (state.snapshot?.chainEnabled == false)
      Text(
          "This first block activates an empty Android app filter. TailD never resets other app rules."
      )
}

/** Android's metered flag decides, not the radio: say what that means before anything changes. */
@Composable
private fun MobileDataNote() {
  Text(
      "Blocks the app wherever Android counts data as metered: mobile data, and metered Wi-Fi such as a phone hotspot. Traffic through the TailD VPN is included. Mobile data marked as unmetered stays allowed."
  )
  Text(
      "If you change the metered setting of the Wi-Fi you are using, reconnect to it.",
      style = MaterialTheme.typography.bodySmall,
  )
}

@Composable
private fun ReviewDialog(
    title: String,
    confirm: String,
    onConfirm: () -> Unit,
    onDismiss: () -> Unit,
    content: @Composable () -> Unit,
) {
  AlertDialog(
      onDismissRequest = onDismiss,
      title = { Text(title) },
      text = {
        Column(
            Modifier.verticalScroll(rememberScrollState()),
            verticalArrangement = Arrangement.spacedBy(8.dp),
        ) {
          content()
        }
      },
      confirmButton = { TextButton(onClick = onConfirm) { Text(confirm) } },
      dismissButton = { TextButton(onClick = onDismiss) { Text("Cancel") } },
  )
}
