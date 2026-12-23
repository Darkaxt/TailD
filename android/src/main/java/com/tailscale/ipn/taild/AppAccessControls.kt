// Copyright (c) TailD contributors. SPDX-License-Identifier: BSD-3-Clause
package com.tailscale.ipn.taild

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.selection.toggleable
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Info
import androidx.compose.material.icons.outlined.Search
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalFocusManager
import androidx.compose.ui.platform.LocalUriHandler
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.LifecycleResumeEffect
import com.tailscale.ipn.R
import com.tailscale.ipn.ui.theme.searchBarColors

@OptIn(ExperimentalLayoutApi::class)
@Composable
internal fun ProfileChips(
    snapshot: AppAccessSnapshot,
    enabled: Boolean,
    onSelect: (Int) -> Unit,
) {
  FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
    snapshot.profiles.forEach { profile ->
      FilterChip(
          selected = profile == snapshot.profile,
          onClick = { onSelect(profile) },
          enabled = enabled,
          label = { Text("Profile $profile") },
      )
    }
  }
}

@Composable
internal fun FirewallSearchRow(
    search: String,
    onSearch: (String) -> Unit,
    options: AppListOptions,
    onOptions: ((AppListOptions) -> AppListOptions) -> Unit,
    setupDetails: Boolean,
    onSetupDetails: () -> Unit,
) {
  val focus = LocalFocusManager.current
  Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
    OutlinedTextField(
        search,
        onSearch,
        Modifier.weight(1f).testTag("taild-app-access-search"),
        singleLine = true,
        keyboardOptions = KeyboardOptions(imeAction = ImeAction.Done),
        keyboardActions = KeyboardActions(onDone = { focus.clearFocus() }),
        placeholder = { Text("App / package") },
        shape = MaterialTheme.shapes.extraLarge,
        colors = MaterialTheme.colorScheme.searchBarColors,
        leadingIcon = { Icon(Icons.Outlined.Search, "Search apps") },
    )
    FilterMenu(options, onOptions)
    IconButton(onClick = onSetupDetails) {
      Icon(
          Icons.Default.Info,
          if (setupDetails) "Hide firewall setup" else "Firewall setup & coverage",
      )
    }
  }
}

@Composable
private fun FilterMenu(
    options: AppListOptions,
    onOptions: ((AppListOptions) -> AppListOptions) -> Unit,
) {
  var open by remember { mutableStateOf(false) }
  Box {
    FilledIconToggleButton(
        checked = options.filtered,
        onCheckedChange = { open = true },
        colors =
            IconButtonDefaults.filledIconToggleButtonColors(
                containerColor = Color.Transparent,
                contentColor = LocalContentColor.current,
                checkedContainerColor = MaterialTheme.colorScheme.primary,
                checkedContentColor = MaterialTheme.colorScheme.onPrimary,
            ),
    ) {
      Icon(
          painterResource(R.drawable.taild_filter),
          if (options.filtered) "Filter apps, active" else "Filter apps",
      )
    }
    DropdownMenu(expanded = open, onDismissRequest = { open = false }) {
      FilterItem("Blocked only", options.blockedOnly) {
        onOptions { it.copy(blockedOnly = !it.blockedOnly) }
      }
      FilterItem("Hide system apps", options.hideSystem) {
        onOptions { it.copy(hideSystem = !it.hideSystem) }
      }
      FilterItem("Hide apps without network access", options.hideOffline) {
        onOptions { it.copy(hideOffline = !it.hideOffline) }
      }
    }
  }
}

@Composable
private fun FilterItem(label: String, checked: Boolean, onToggle: () -> Unit) {
  Row(
      Modifier.fillMaxWidth()
          .toggleable(checked, role = Role.Checkbox) { onToggle() }
          .heightIn(min = 48.dp)
          .padding(horizontal = 12.dp),
      verticalAlignment = Alignment.CenterVertically,
      horizontalArrangement = Arrangement.spacedBy(12.dp),
  ) {
    Checkbox(checked, onCheckedChange = null)
    Text(label)
  }
}

@OptIn(ExperimentalLayoutApi::class)
@Composable
internal fun FirewallStatus(state: AppAccessState, model: AppAccessModel, setupDetails: Boolean) {
  val uri = LocalUriHandler.current
  val waiting = waitingForShizuku(state)
  Column {
    if (waiting && state.target?.scope != null)
        Text("Nothing was changed yet. The review opens once Shizuku is connected.")
    else if (waiting && state.target?.packageName == null)
        Text("The restart ended your blocks. Connect Shizuku to restore them.")
    if (setupDetails || waiting)
        Text(
            state.status,
            Modifier.testTag("taild-app-access-status"),
            style = MaterialTheme.typography.bodySmall,
        )
    if (!state.journalAvailable)
        Text(
            "The ownership journal is unavailable. Policy changes are disabled.",
            color = MaterialTheme.colorScheme.error,
        )
    if (!state.connected && (setupDetails || waiting))
        FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
          TextButton(onClick = model::connect, enabled = !state.busy) { Text("Connect Shizuku") }
          TextButton(onClick = { uri.openUri("https://shizuku.rikka.app/guide/setup/") }) {
            Text("Shizuku setup")
          }
        }
    if (setupDetails) {
      if (state.snapshot?.meteredSupported == false)
          Text(
              "This Android version cannot block mobile data per app. Blocking all traffic works.",
              style = MaterialTheme.typography.bodySmall,
          )
      NewAppPromptSetting()
    }
    state.error?.let {
      Text(
          it,
          Modifier.testTag("taild-app-access-error"),
          color = MaterialTheme.colorScheme.error,
      )
    }
    if (state.busy)
        LinearProgressIndicator(Modifier.fillMaxWidth().testTag("taild-app-access-busy"))
  }
}

@Composable
private fun NewAppPromptSetting() {
  val context = LocalContext.current
  var enabled by remember { mutableStateOf(AppAccessPrompt.enabled(context)) }
  var deliverable by remember { mutableStateOf(AppAccessPrompt.deliverable(context)) }
  // The user may come back from Android's notification settings.
  LifecycleResumeEffect(Unit) {
    deliverable = AppAccessPrompt.deliverable(context)
    onPauseOrDispose {}
  }
  Row(
      Modifier.fillMaxWidth().heightIn(min = 48.dp).toggleable(enabled, role = Role.Switch) {
        enabled = it
        AppAccessPrompt.setEnabled(context, it)
      },
      verticalAlignment = Alignment.CenterVertically,
  ) {
    Column(Modifier.weight(1f).padding(end = 12.dp)) {
      Text("Ask about new apps")
      Text(
          "Notifies you when an app that can use the network is installed. Needs Shizuku set up, and works only while TailD is running.",
          style = MaterialTheme.typography.bodySmall,
      )
    }
    Switch(enabled, onCheckedChange = null)
  }
  if (enabled && !deliverable) {
    Text(
        "Android is not showing these notifications.",
        color = MaterialTheme.colorScheme.error,
        style = MaterialTheme.typography.bodySmall,
    )
    TextButton(onClick = { context.startActivity(AppAccessPrompt.settings(context)) }) {
      Text("Open notification settings")
    }
  }
}

@Composable
internal fun RestoreBanner(count: Int, enabled: Boolean, onRestore: () -> Unit) {
  Row(
      Modifier.fillMaxWidth().testTag("taild-app-access-restore"),
      verticalAlignment = Alignment.CenterVertically,
  ) {
    Text(
        if (count == 1) "1 block is no longer in force."
        else "$count blocks are no longer in force.",
        Modifier.weight(1f),
    )
    TextButton(onClick = onRestore, enabled = enabled) { Text("Restore blocks") }
  }
}

@Composable
internal fun EmptyAppList(onClear: () -> Unit) {
  Column(
      Modifier.fillMaxWidth().padding(vertical = 24.dp).testTag("taild-app-access-empty"),
      horizontalAlignment = Alignment.CenterHorizontally,
  ) {
    Text("No app matches the search and filters.")
    TextButton(onClick = onClear) { Text("Clear search and filters") }
  }
}
