// Copyright (c) TailD contributors. SPDX-License-Identifier: BSD-3-Clause
package com.tailscale.ipn.taild

import android.os.Process
import androidx.activity.compose.LocalActivity
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyListScope
import androidx.compose.foundation.lazy.items
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalFocusManager
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.unit.dp
import com.tailscale.ipn.App

@Composable
internal fun AppAccessView(
    installed: List<AppAccessIdentity>,
    traffic: TrafficSnapshot?,
    onDiagnosis: (FirewallTrafficApp) -> Unit,
) {
  val context = LocalContext.current
  val activity = LocalActivity.current
  val model = remember { App.get().tailDAppAccess }
  val lists = remember { AppListStore(context) }
  val state by model.state.collectAsState()
  val options by lists.options.collectAsState()
  val focus = LocalFocusManager.current
  var search by rememberSaveable { mutableStateOf("") }
  var setupDetails by rememberSaveable { mutableStateOf(false) }
  val snapshot = state.snapshot
  // After a lost connection the local inventory is the fresher one, and the old denies may
  // belong to an app that is gone.
  val live = snapshot?.takeIf { state.connected }
  val inventory = live?.apps ?: installed
  val rows = remember(inventory, traffic) { firewallTrafficApps(inventory, traffic) }
  // Blocks a restart ended still count: "Blocked only" is where the user looks for them.
  val blocked =
      remember(live, inventory, state.owned) {
        AppAccessScope.entries.flatMap { live?.denied(it).orEmpty() }.toSet() +
            inventory
                .filter { app -> state.owned.any { sameInstallation(it.identity, app) } }
                .map { it.uid }
      }
  val reveal = state.target?.packageName?.takeIf { it == search }
  val apps =
      remember(rows, search, options, blocked, reveal) {
        arrangeFirewallApps(rows, search, options, blocked, reveal)
      }
  val restorable =
      remember(snapshot, state.owned) {
        snapshot?.let { restorableAppAccess(it, state.owned) }.orEmpty()
      }
  DisposableEffect(model) {
    model.open()
    onDispose { model.close(recreating = activity?.isChangingConfigurations == true) }
  }
  LaunchedEffect(state.target?.id) { state.target?.packageName?.let { search = it } }
  LazyColumn(
      Modifier.fillMaxSize().imePadding().testTag("taild-app-access"),
      contentPadding = PaddingValues(horizontal = 16.dp, vertical = 8.dp),
      verticalArrangement = Arrangement.spacedBy(8.dp),
  ) {
    item(key = "firewall-search") {
      if (snapshot != null && snapshot.profiles.size > 1)
          ProfileChips(snapshot, !state.busy, model::selectProfile)
      FirewallSearchRow(
          search,
          { search = it },
          options,
          lists::update,
          setupDetails,
          { setupDetails = !setupDetails },
      )
    }
    if (
        setupDetails ||
            waitingForShizuku(state) ||
            !state.journalAvailable ||
            state.error != null ||
            state.busy
    )
        item(key = "firewall-status") { FirewallStatus(state, model, setupDetails) }
    if (restorable.isNotEmpty())
        item(key = "firewall-restore") {
          RestoreBanner(restorable.size, !state.busy, model::reviewRestore)
        }
    items(apps, key = { it.key }) { row ->
      val app = row.current
      if (app == null) RecordedAppRow(row) { onDiagnosis(row) }
      else
          InstalledAppRow(
              row,
              app,
              appAccessRow(state, app, Process.myUid(), context.packageName),
              pinned = options.pinned(app),
              enabled =
                  state.journalAvailable && !state.busy && state.owned.all { it.phase == "ACTIVE" },
              canReconcile = state.connected && !state.busy,
              trafficAvailable = traffic != null,
              onDetails = { onDiagnosis(row) },
              onPin = { lists.update { it.togglePin(app) } },
              onReview = { block, scope ->
                focus.clearFocus()
                model.review(app, block, scope)
              },
              onReconcile = model::reconcile,
          )
      HorizontalDivider()
    }
    if (apps.isEmpty() && rows.isNotEmpty())
        item(key = "firewall-empty") {
          EmptyAppList {
            search = ""
            lists.update { it.withoutFilters() }
          }
        }
    recordedRules(state, model::reconcile)
  }
  AppAccessDialogs(state, model)
}

/** A notification led here, and what it asked for needs Shizuku. */
internal fun waitingForShizuku(state: AppAccessState) = state.target != null && !state.connected

private fun LazyListScope.recordedRules(
    state: AppAccessState,
    onReconcile: (AppAccessOwned) -> Unit,
) {
  val missing =
      state.owned.filter { entry ->
        state.snapshot?.apps?.none { it.uid == entry.identity.uid } != false
      }
  if (missing.isEmpty()) return
  item(key = "firewall-recorded-rules") {
    Text("Recorded rules", style = MaterialTheme.typography.titleSmall)
    Text(
        "Blocks may remain when backend access is lost. Reconnect and reconcile to inspect them. An Android restart clears transient platform rules on supported devices; TailD never silently reapplies them.",
        style = MaterialTheme.typography.bodySmall,
    )
  }
  items(missing, key = { "owned-${it.identity.uid}-${it.scope}" }) { owned ->
    Text(owned.identity.packages.joinToString(" / ") { it.label })
    Text(
        "Profile ${owned.identity.profile} · UID ${owned.identity.uid} · " +
            (if (owned.scope == AppAccessScope.METERED) "mobile data" else "all traffic") +
            " · effective state not established",
        style = MaterialTheme.typography.bodySmall,
    )
    TextButton(onClick = { onReconcile(owned) }, enabled = state.connected && !state.busy) {
      Text("Reconcile recorded rule")
    }
  }
}
