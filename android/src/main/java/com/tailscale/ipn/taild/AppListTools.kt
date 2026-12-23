// Copyright (c) TailD contributors. SPDX-License-Identifier: BSD-3-Clause
// Pinned apps and list filters are inspired by Athena, https://github.com/Kin69/Athena (6840af2).
package com.tailscale.ipn.taild

import android.content.Context
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.asStateFlow

internal data class AppListOptions(
    val pins: Set<String> = emptySet(),
    val blockedOnly: Boolean = false,
    val hideSystem: Boolean = false,
    val hideOffline: Boolean = false,
) {
  val filtered: Boolean
    get() = blockedOnly || hideSystem || hideOffline

  fun pinned(app: AppAccessIdentity): Boolean = app.pinKeys().any { it in pins }

  /** A shared UID is one row: pinning covers all of its packages, unpinning clears them all. */
  fun togglePin(app: AppAccessIdentity): AppListOptions {
    val keys = app.pinKeys()
    return copy(pins = if (pinned(app)) pins - keys else pins + keys)
  }

  fun withoutFilters() = copy(blockedOnly = false, hideSystem = false, hideOffline = false)
}

private fun AppAccessIdentity.pinKeys() = packages.map { "$profile:${it.name}" }.toSet()

/**
 * Applies search and filters, then moves pinned rows first. The incoming order is kept within both
 * groups. Rows of recorded, no longer installed identities have no app facts, so only search and
 * [AppListOptions.blockedOnly] apply to them. The package in [reveal] shows whatever the filters
 * say, because the user just asked for it.
 */
internal fun arrangeFirewallApps(
    rows: List<FirewallTrafficApp>,
    search: String,
    options: AppListOptions,
    blockedUids: Set<Int>,
    reveal: String? = null,
): List<FirewallTrafficApp> =
    rows
        .filter { row ->
          val packages = row.current?.packages.orEmpty()
          (row.label.contains(search, true) ||
              packages.any { it.label.contains(search, true) || it.name.contains(search, true) }) &&
              (packages.any { it.name == reveal } ||
                  (!options.blockedOnly || row.current?.uid in blockedUids) &&
                      (!options.hideSystem || packages.isEmpty() || packages.any { !it.system }) &&
                      (!options.hideOffline || packages.isEmpty() || packages.any { it.internet }))
        }
        .sortedByDescending { row -> row.current?.let(options::pinned) == true }

/** Stored list choices. They change what is shown, never a rule. */
internal class AppListStore(context: Context) {
  private val preferences =
      context.applicationContext.getSharedPreferences("taild.app-list", Context.MODE_PRIVATE)
  private val mutable =
      MutableStateFlow(
          AppListOptions(
              preferences.getStringSet("pins", emptySet())!!.toSet(),
              preferences.getBoolean("blockedOnly", false),
              preferences.getBoolean("hideSystem", false),
              preferences.getBoolean("hideOffline", false),
          )
      )
  val options = mutable.asStateFlow()

  fun update(change: (AppListOptions) -> AppListOptions) {
    val next = change(mutable.value)
    mutable.value = next
    preferences
        .edit()
        .putStringSet("pins", next.pins)
        .putBoolean("blockedOnly", next.blockedOnly)
        .putBoolean("hideSystem", next.hideSystem)
        .putBoolean("hideOffline", next.hideOffline)
        .apply()
  }
}
