// Copyright (c) TailD contributors. SPDX-License-Identifier: BSD-3-Clause
package com.tailscale.ipn.taild

import android.content.Context
import android.provider.Settings
import kotlinx.serialization.encodeToString
import kotlinx.serialization.json.Json

/**
 * Entries written before the boot count existed get the current one: their real age is unknown, and
 * an app upgrade must not look like a phone restart.
 */
internal fun stampBoot(entries: List<AppAccessOwned>, boot: Int): List<AppAccessOwned> =
    entries.map {
      if (it.boot == null) it.copy(boot = boot) else it
    }

/** The private record of rules TailD wrote. An unreadable record disables every policy write. */
internal class AppAccessJournal(context: Context) {
  private val preferences = context.getSharedPreferences("taild.app-access", Context.MODE_PRIVATE)
  private val json = Json
  val boot = Settings.Global.getInt(context.contentResolver, Settings.Global.BOOT_COUNT, 0)
  var readable = true
    private set

  @Volatile
  var entries: List<AppAccessOwned> = emptyList()
    private set

  init {
    try {
      val saved =
          json.decodeFromString<List<AppAccessOwned>>(preferences.getString("owned", "[]")!!)
      require(saved.map { it.identity.uid to it.scope }.distinct().size == saved.size)
      entries = saved
      val stamped = stampBoot(saved, boot)
      if (stamped != saved) save(stamped)
    } catch (_: Exception) {
      readable = false
    }
  }

  fun save(next: List<AppAccessOwned>) {
    check(readable) { "Ownership journal is unavailable" }
    check(preferences.edit().putString("owned", json.encodeToString(next)).commit()) {
      "Ownership journal could not be saved; no further change will be sent"
    }
    entries = next
  }

  /** Replaces the entry of the same UID and scope, or removes it. New entries get this boot. */
  fun record(uid: Int, scope: AppAccessScope, entry: AppAccessOwned?) =
      save(
          entries.filterNot { it.isFor(uid, scope) } +
              listOfNotNull(entry?.copy(boot = entry.boot ?: boot))
      )
}
