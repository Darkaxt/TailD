// Copyright (c) TailD contributors. SPDX-License-Identifier: BSD-3-Clause
package com.tailscale.ipn.taild

import kotlinx.serialization.Serializable

// TailD keeps one flat typed NavHost so its embedded Preferences page can open these
// destinations directly. Upstream tailscale-android #994 moved them into private routes
// inside nested settings/exit-node graphs, so the fork owns its own route objects.

@Serializable data object AboutRoute

@Serializable data object BugReportRoute

@Serializable data object DNSSettingsRoute

@Serializable data object LoginWithAuthKeyRoute

@Serializable data object LoginWithCustomControlRoute

@Serializable data object MDMSettingsRoute

@Serializable data object ManagedByRoute

@Serializable data class MullvadCountryRoute(val countryCode: String)

@Serializable data object MullvadInfoRoute

@Serializable data object MullvadRoute

@Serializable data object NotificationsRoute

@Serializable data object PermissionsRoute

@Serializable data object RunExitNodeRoute

@Serializable data object SplitTunnelingRoute

@Serializable data object SubnetRoutingRoute

@Serializable data object TaildropDirRoute

@Serializable data object TailnetLockRoute

@Serializable data object UserSwitcherRoute
