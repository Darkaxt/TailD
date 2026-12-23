// Copyright (c) TailD contributors. SPDX-License-Identifier: BSD-3-Clause
// The new-app prompt is inspired by Athena, https://github.com/Kin69/Athena (6840af2).
package com.tailscale.ipn.taild

import android.Manifest
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.IntentFilter
import android.content.pm.PackageManager
import android.net.Uri
import android.os.Build
import android.os.Process
import android.provider.Settings
import androidx.core.app.NotificationCompat
import androidx.core.app.NotificationManagerCompat
import androidx.core.content.ContextCompat
import com.tailscale.ipn.App
import com.tailscale.ipn.MainActivity
import com.tailscale.ipn.R
import java.util.UUID
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch

/** What is known about an installed package when its broadcast is delivered. */
internal data class NewAppFacts(
    val replacing: Boolean,
    val self: Boolean,
    val internet: Boolean,
    val installedAt: Long,
    val blocked: Boolean,
)

private const val PROMPT_WINDOW_MS = 10 * 60_000L

/** Android may deliver the event long after the install, so its age is checked at delivery. */
internal fun shouldPromptForApp(facts: NewAppFacts?, ready: Boolean, now: Long): Boolean =
    ready &&
        facts != null &&
        !facts.replacing &&
        !facts.self &&
        !facts.blocked &&
        facts.internet &&
        now - facts.installedAt in 0..PROMPT_WINDOW_MS

/** Notifications that lead to the Firewall. They never change a rule themselves. */
internal object AppAccessPrompt {
  const val CHANNEL_ID = "taild-app-access"
  private const val ACTION = "com.tailscale.ipn.taild.APP_ACCESS"
  private const val GROUP = "taild-new-apps"
  private const val NEW_APP = 41
  private const val NEW_APPS_SUMMARY = 42
  private const val RESTART = 43

  private fun preferences(context: Context) =
      context.getSharedPreferences("taild.app-access", Context.MODE_PRIVATE)

  fun enabled(context: Context) = preferences(context).getBoolean("newAppPrompt", true)

  fun setEnabled(context: Context, value: Boolean) =
      preferences(context).edit().putBoolean("newAppPrompt", value).apply()

  /** False when Android would drop the notifications, whatever TailD's own switch says. */
  fun deliverable(context: Context): Boolean {
    val manager = NotificationManagerCompat.from(context)
    return manager.areNotificationsEnabled() &&
        manager.getNotificationChannel(CHANNEL_ID)?.importance !=
            NotificationManagerCompat.IMPORTANCE_NONE
  }

  /** Where the user can turn the notifications back on: the whole app first, then the channel. */
  fun settings(context: Context): Intent =
      Intent(
              if (NotificationManagerCompat.from(context).areNotificationsEnabled())
                  Settings.ACTION_CHANNEL_NOTIFICATION_SETTINGS
              else Settings.ACTION_APP_NOTIFICATION_SETTINGS
          )
          .putExtra(Settings.EXTRA_APP_PACKAGE, context.packageName)
          .putExtra(Settings.EXTRA_CHANNEL_ID, CHANNEL_ID)

  fun install(app: App) {
    app.createNotificationChannel(
        CHANNEL_ID,
        "App blocking",
        "New apps you can block, and blocks that ended when the phone restarted",
        NotificationManagerCompat.IMPORTANCE_DEFAULT,
    )
    ContextCompat.registerReceiver(
        app,
        object : BroadcastReceiver() {
          override fun onReceive(context: Context, intent: Intent) {
            val name = intent.data?.schemeSpecificPart ?: return
            val replacing = intent.getBooleanExtra(Intent.EXTRA_REPLACING, false)
            if (replacing || intent.action != Intent.ACTION_PACKAGE_ADDED) return
            val pending = goAsync()
            app.applicationScope.launch(Dispatchers.IO) {
              try {
                promptForApp(app, name)
              } finally {
                pending.finish()
              }
            }
          }
        },
        IntentFilter(Intent.ACTION_PACKAGE_ADDED).apply { addDataScheme("package") },
        ContextCompat.RECEIVER_NOT_EXPORTED,
    )
    app.applicationScope.launch(Dispatchers.IO) { reportRestart(app) }
  }

  @Suppress("DEPRECATION")
  private fun promptForApp(app: App, name: String) {
    val pm = app.packageManager
    // The app may already be gone again when a late event arrives.
    val info =
        runCatching { pm.getPackageInfo(name, PackageManager.GET_PERMISSIONS) }.getOrNull()
            ?: return
    val uid = info.applicationInfo?.uid ?: return
    val installed =
        pm.getPackagesForUid(uid).orEmpty().associateWith { other ->
          runCatching { pm.getPackageInfo(other, 0).firstInstallTime }.getOrDefault(0L)
        }
    val facts =
        NewAppFacts(
            replacing = false,
            self = name == app.packageName,
            internet = info.requestedPermissions.orEmpty().contains(Manifest.permission.INTERNET),
            installedAt = info.firstInstallTime,
            // A UID can go to another app, so the recorded one must still be in it.
            blocked =
                app.tailDAppAccess.journal.let { journal ->
                  journal.entries.any {
                    it.identity.uid == uid && it.canOwn(journal.boot) && it.survivesIn(installed)
                  }
                },
        )
    val preferences = preferences(app)
    // Written by the first successful inspection, so a declined setup never prompts.
    val ready = enabled(app) && preferences.contains("meteredSupported")
    if (!shouldPromptForApp(facts, ready, System.currentTimeMillis())) return
    val label = info.applicationInfo!!.loadLabel(pm).toString()
    val builder =
        base(app, "New app: $label", "It can use the network. Tap to see it in the Firewall.")
            .setContentIntent(open(app, AppAccessTarget(name)))
            .setGroup(GROUP)
            .setGroupAlertBehavior(NotificationCompat.GROUP_ALERT_SUMMARY)
    if (
        meteredChainExpected(Build.VERSION.SDK_INT) &&
            preferences.getBoolean("meteredSupported", false)
    )
        builder.addAction(
            0,
            "Block mobile data",
            open(app, AppAccessTarget(name, AppAccessScope.METERED)),
        )
    builder.addAction(0, "Block all", open(app, AppAccessTarget(name, AppAccessScope.ALL)))
    post(app, name, NEW_APP, builder)
    post(
        app,
        null,
        NEW_APPS_SUMMARY,
        base(app, "New apps", "Choose what they may use")
            .setGroup(GROUP)
            .setGroupSummary(true)
            .setGroupAlertBehavior(NotificationCompat.GROUP_ALERT_SUMMARY)
            .setOnlyAlertOnce(true),
    )
  }

  private fun reportRestart(app: App) {
    val journal = app.tailDAppAccess.journal
    val preferences = preferences(app)
    val own = Process.myUid() / 100_000
    val ended =
        blocksEndedByRestart(journal.entries, journal.boot, preferences.getInt("restartBoot", 0))
            .filter { entry ->
              entry.identity.profile != own ||
                  entry.identity.packages.any { recorded ->
                    runCatching { app.packageManager.getPackageInfo(recorded.name, 0) }.isSuccess
                  }
            }
    if (ended.isEmpty()) return
    val count = ended.size
    val posted =
        post(
            app,
            null,
            RESTART,
            base(
                    app,
                    if (count == 1) "1 app block ended" else "$count app blocks ended",
                    "Restarting the phone cleared them. Open the Firewall to restore them.",
                )
                .setContentIntent(open(app, AppAccessTarget(null))),
        )
    if (posted) preferences.edit().putInt("restartBoot", journal.boot).apply()
  }

  private fun base(context: Context, title: String, text: String) =
      NotificationCompat.Builder(context, CHANNEL_ID)
          .setSmallIcon(R.drawable.ic_notification)
          .setContentTitle(title)
          .setContentText(text)
          .setStyle(NotificationCompat.BigTextStyle().bigText(text))
          .setAutoCancel(true)

  private fun post(
      context: Context,
      tag: String?,
      id: Int,
      builder: NotificationCompat.Builder,
  ): Boolean {
    if (!deliverable(context)) return false
    if (
        Build.VERSION.SDK_INT >= 33 &&
            ContextCompat.checkSelfPermission(context, Manifest.permission.POST_NOTIFICATIONS) !=
                PackageManager.PERMISSION_GRANTED
    )
        return false
    NotificationManagerCompat.from(context).notify(tag, id, builder.build())
    return true
  }

  /** MainActivity is exported: only intents carrying this private value may open a review. */
  @Synchronized
  private fun token(context: Context): String {
    val preferences = preferences(context)
    preferences.getString("promptToken", null)?.let {
      return it
    }
    val created = UUID.randomUUID().toString()
    check(preferences.edit().putString("promptToken", created).commit())
    return created
  }

  private fun open(context: Context, target: AppAccessTarget): PendingIntent =
      PendingIntent.getActivity(
          context,
          0,
          Intent(context, MainActivity::class.java)
              .setAction(ACTION)
              // Extras do not distinguish pending intents; the data does.
              .setData(Uri.fromParts("taild-app", "${target.packageName}/${target.scope}", null))
              .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
              .putExtra("token", token(context))
              .putExtra("package", target.packageName)
              .putExtra("scope", target.scope?.name),
          PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT,
      )

  /** The app a TailD notification asked for, or null for any other intent. */
  fun target(context: Context, intent: Intent?): AppAccessTarget? {
    if (intent?.action != ACTION || intent.getStringExtra("token") != token(context)) return null
    // Reopening TailD from the recent apps must not repeat an old request.
    if (intent.flags and Intent.FLAG_ACTIVITY_LAUNCHED_FROM_HISTORY != 0) return null
    val name = intent.getStringExtra("package")
    if (name != null) dismiss(context, name)
    return AppAccessTarget(
        name,
        AppAccessScope.entries.firstOrNull { it.name == intent.getStringExtra("scope") },
    )
  }

  /** Action buttons do not close their notification, and the last one leaves its summary behind. */
  private fun dismiss(context: Context, name: String) {
    val manager = NotificationManagerCompat.from(context)
    manager.cancel(name, NEW_APP)
    if (manager.activeNotifications.none { it.id == NEW_APP && it.tag != name })
        manager.cancel(NEW_APPS_SUMMARY)
  }
}
