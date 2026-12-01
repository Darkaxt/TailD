// Copyright (c) Tailscale Inc & AUTHORS
// SPDX-License-Identifier: BSD-3-Clause
package com.tailscale.ipn

import android.net.ConnectivityManager
import android.net.LinkProperties
import android.net.Network
import android.net.NetworkCapabilities
import android.net.NetworkRequest
import android.os.Handler
import android.os.Looper
import android.os.SystemClock
import android.util.Log
import com.tailscale.ipn.util.TSLog
import java.util.concurrent.locks.ReentrantLock
import kotlin.concurrent.withLock
import libtailscale.Libtailscale

internal data class NetworkCandidate<T>(
    val value: T,
    val internet: Boolean,
    val notVpn: Boolean,
    val validated: Boolean,
    val hasDns: Boolean,
    val nonMetered: Boolean,
)

internal fun <T> pickPreferredNetwork(candidates: List<NetworkCandidate<T>>): T? {
  fun pick(requireValidated: Boolean, requireDNS: Boolean): T? {
    val matching = candidates.filter {
      it.internet && it.notVpn && (!requireValidated || it.validated) && (!requireDNS || it.hasDns)
    }

    return matching.firstOrNull { it.nonMetered }?.value ?: matching.firstOrNull()?.value
  }

  return pick(requireValidated = true, requireDNS = true)
      ?: pick(requireValidated = true, requireDNS = false)
      ?: pick(requireValidated = false, requireDNS = true)
      ?: pick(requireValidated = false, requireDNS = false)
}

/**
 * How long a non-metered (Wi-Fi) default network is kept after it stops being the best candidate
 * before TailD falls back to a metered (cellular) one.
 *
 * Wi-Fi briefly loses VALIDATED (Android re-evaluates it) or disappears while a Wi-Fi switcher
 * moves to another access point; the always-validated cellular network then wins
 * [pickPreferredNetwork] for a few seconds. Switching immediately binds every new socket and the
 * VPN's underlying network to cellular and makes Go re-STUN, redial DERP and control over it, then
 * repeats all of that when Wi-Fi returns: each flap wakes the cellular radio for traffic that Wi-Fi
 * would have carried a moment later. A genuine Wi-Fi loss only delays the fallback by this long.
 */
internal const val METERED_FALLBACK_HOLD_MILLIS = 10_000L

/**
 * Returns how long to keep the current default network before committing a switch, or 0 to switch
 * now. Only a move away from a non-metered network to a metered one (or none) is held, measured
 * from [holdStartedAt] (the first time this switch was deferred, or null if it was not).
 */
internal fun meteredFallbackDelay(
    currentUnmetered: Boolean,
    nextUnmetered: Boolean,
    holdStartedAt: Long?,
    now: Long,
    holdMillis: Long = METERED_FALLBACK_HOLD_MILLIS,
): Long {
  if (!currentUnmetered || nextUnmetered) return 0L
  val start = holdStartedAt ?: now
  return (start + holdMillis - now).coerceAtLeast(0L)
}

object NetworkChangeCallback {

  private const val TAG = "NetworkChangeCallback"

  private data class NetworkInfo(var caps: NetworkCapabilities, var linkProps: LinkProperties?)

  private data class PublishedNetwork(
      val network: Network?,
      val interfaceName: String,
      val gateway: String,
      val dnsConfig: String,
  )

  private val lock = ReentrantLock()

  // All currently active non-VPN networks we know about.
  private val activeNetworks = mutableMapOf<Network, NetworkInfo>()
  private var lastPublishedNetwork: PublishedNetwork? = null

  // Cached chosen default network for outbound sockets.
  @Volatile
  var cachedDefaultNetwork: Network? = null
    private set

  // Cached info for the chosen default network.
  @Volatile private var cachedDefaultNetworkInfo: NetworkInfo? = null

  // Convenience: cached interface name for logging.
  @Volatile
  var cachedDefaultInterfaceName: String? = null
    private set

  @Volatile private var underlyingNetworkListener: ((Network?) -> Unit)? = null

  // When a switch from a non-metered to a metered network was first deferred (elapsedRealtime).
  private var meteredHoldStartedAt: Long? = null
  private var dnsConfig: DnsConfig? = null
  private val handler by lazy { Handler(Looper.getMainLooper()) }
  private val meteredHoldExpired = Runnable {
    lock.withLock {
      if (recomputeDefaultNetworkLocked("meteredHoldExpired")) {
        dnsConfig?.let { maybeUpdateDNSConfig("meteredHoldExpired", it) }
      }
    }
  }

  fun setUnderlyingNetworkListener(listener: ((Network?) -> Unit)?) {
    underlyingNetworkListener = listener
  }

  // monitorDnsChanges sets up a network callback to monitor changes to the
  // system's network state and update the DNS configuration when interfaces
  // become available or properties of those interfaces change.
  fun monitorDnsChanges(connectivityManager: ConnectivityManager, dns: DnsConfig) {
    dnsConfig = dns
    val networkConnectivityRequest =
        NetworkRequest.Builder()
            .addCapability(NetworkCapabilities.NET_CAPABILITY_INTERNET)
            .addCapability(NetworkCapabilities.NET_CAPABILITY_NOT_VPN)
            .build()

    // Observe all non-VPN networks. Capabilities can make a new network
    // preferred before its LinkProperties have arrived.
    //
    // Note that we can't use registerDefaultNetworkCallback because the
    // default network used by Tailscale will always show up with capability
    // NOT_VPN=false, and we must filter out NOT_VPN networks to avoid routing
    // loops.
    connectivityManager.registerNetworkCallback(
        networkConnectivityRequest,
        object : ConnectivityManager.NetworkCallback() {

          override fun onAvailable(network: Network) {
            super.onAvailable(network)

            TSLog.d(TAG, "onAvailable: network $network")

            lock.withLock {
              activeNetworks[network] = NetworkInfo(NetworkCapabilities(), null)
              recomputeDefaultNetworkLocked("onAvailable")
            }
          }

          override fun onCapabilitiesChanged(
              network: Network,
              capabilities: NetworkCapabilities,
          ) {
            super.onCapabilitiesChanged(network, capabilities)

            lock.withLock {
              activeNetworks[network]?.caps = capabilities

              if (recomputeDefaultNetworkLocked("onCapabilitiesChanged")) {
                maybeUpdateDNSConfig("onCapabilitiesChanged", dns)
              }
            }
          }

          override fun onLinkPropertiesChanged(network: Network, linkProperties: LinkProperties) {
            super.onLinkPropertiesChanged(network, linkProperties)

            lock.withLock {
              activeNetworks[network]?.linkProps = linkProperties
              recomputeDefaultNetworkLocked("onLinkPropertiesChanged")
              maybeUpdateDNSConfig("onLinkPropertiesChanged", dns)
            }
          }

          override fun onLost(network: Network) {
            super.onLost(network)

            TSLog.d(TAG, "onLost: network $network")

            lock.withLock {
              activeNetworks.remove(network)
              recomputeDefaultNetworkLocked("onLost")
              maybeUpdateDNSConfig("onLost", dns)
            }
          }
        },
    )
  }

  // pickDefaultNetwork returns a non-VPN network to use as the 'default'
  // network; one that is used as a gateway to the internet and from which we
  // obtain our DNS servers.
  //
  // Networks are preferred in this order:
  //   1. VALIDATED + INTERNET + NOT_VPN + DNS
  //   2. VALIDATED + INTERNET + NOT_VPN
  //   3. INTERNET + NOT_VPN + DNS
  //   4. INTERNET + NOT_VPN
  //   5. null
  //
  // Within each group, prefer a non-metered network. VALIDATED is preferred,
  // but not required, because per
  // https://developer.android.com/develop/connectivity/network-ops/reading-network-state,
  // newly available networks may be usable before Android has finished validating them.
  private fun pickDefaultNetwork(): Network? {
    return pickPreferredNetwork(
        activeNetworks.map { (network, info) ->
          NetworkCandidate(
              value = network,
              internet = info.caps.hasCapability(NetworkCapabilities.NET_CAPABILITY_INTERNET),
              notVpn = info.caps.hasCapability(NetworkCapabilities.NET_CAPABILITY_NOT_VPN),
              validated = info.caps.hasCapability(NetworkCapabilities.NET_CAPABILITY_VALIDATED),
              hasDns = info.linkProps?.dnsServers?.isNotEmpty() == true,
              nonMetered = info.caps.hasCapability(NetworkCapabilities.NET_CAPABILITY_NOT_METERED),
          )
        }
    )
  }

  // Update cached default network + log interface name. Return whether or not default network
  // changed.
  private fun recomputeDefaultNetworkLocked(why: String): Boolean {
    val oldNetwork = cachedDefaultNetwork
    val newNetwork = pickDefaultNetwork()

    if (newNetwork != oldNetwork) {
      val now = SystemClock.elapsedRealtime()
      val delay =
          meteredFallbackDelay(
              currentUnmetered = oldNetwork != null && isUnmetered(cachedDefaultNetworkInfo),
              nextUnmetered = newNetwork != null && isUnmetered(activeNetworks[newNetwork]),
              holdStartedAt = meteredHoldStartedAt,
              now = now,
          )
      if (delay > 0L) {
        if (meteredHoldStartedAt == null) {
          meteredHoldStartedAt = now
          TSLog.d(TAG, "$why: holding $oldNetwork for ${delay}ms before metered $newNetwork")
        }
        handler.removeCallbacks(meteredHoldExpired)
        handler.postDelayed(meteredHoldExpired, delay)
        return false
      }
    }
    if (meteredHoldStartedAt != null) {
      meteredHoldStartedAt = null
      handler.removeCallbacks(meteredHoldExpired)
    }

    cachedDefaultNetwork = newNetwork

    val info = if (newNetwork != null) activeNetworks[newNetwork] else null
    cachedDefaultNetworkInfo = info
    cachedDefaultInterfaceName = info?.linkProps?.interfaceName

    // Capability updates for an unchanged default network (signal, validation) are frequent;
    // only log a real default-network change outside debug builds.
    if (BuildConfig.DEBUG || newNetwork != oldNetwork) {
      TSLog.d(
          TAG,
          "$why: cachedDefaultNetwork=$newNetwork iface=${cachedDefaultInterfaceName ?: "none"}",
      )
    }

    if (newNetwork != oldNetwork) {
      underlyingNetworkListener?.invoke(newNetwork)
      return true
    }

    return false
  }

  private fun isUnmetered(info: NetworkInfo?): Boolean =
      info?.caps?.hasCapability(NetworkCapabilities.NET_CAPABILITY_NOT_METERED) == true

  // maybeUpdateDNSConfig will maybe update our DNS configuration based on the
  // current set of active Networks.
  private fun maybeUpdateDNSConfig(why: String, dns: DnsConfig) {
    val defaultNetwork = cachedDefaultNetwork
    val next =
        if (defaultNetwork == null) {
          // The physical network is gone. Clear Go's route hint, but retain the
          // last DNS configuration until a replacement network has link properties.
          PublishedNetwork(null, "", "", "")
        } else {
          val info = cachedDefaultNetworkInfo
          if (info == null) {
            Log.w(TAG, "$why: no info for default network; not updating DNS")
            return
          }
          // Don't publish incomplete properties for a newly selected network.
          // Retain the previously applied configuration while that network still
          // exists; otherwise publish an offline snapshot to clear stale routing.
          val props = info.linkProps
          if (props == null) {
            val publishedNetwork = lastPublishedNetwork?.network
            if (publishedNetwork == null || publishedNetwork in activeNetworks) {
              TSLog.d(TAG, "$why: link properties pending for $defaultNetwork")
              return
            }
            PublishedNetwork(null, "", "", "")
          } else {
            val sb = StringBuilder()
            for (ip in props.dnsServers) {
              sb.append(ip.hostAddress).append(" ")
            }
            props.domains?.let { sb.append("\n").append(it) }

            val gatewayIP =
                props.routes
                    .filter { it.isDefaultRoute && it.gateway != null }
                    .sortedBy { if (it.gateway is java.net.Inet4Address) 0 else 1 }
                    .firstNotNullOfOrNull { it.gateway?.hostAddress } ?: ""
            PublishedNetwork(defaultNetwork, props.interfaceName ?: "", gatewayIP, sb.toString())
          }
        }

    if (next == lastPublishedNetwork) return
    lastPublishedNetwork = next
    if (next.network != null) {
      dns.updateDNSFromNetwork(next.dnsConfig)
    }
    TSLog.d(TAG, "$why: updated network config for iface=${next.interfaceName}")
    Libtailscale.onAndroidNetworkChanged(
        next.interfaceName,
        next.network?.networkHandle ?: 0L,
        next.gateway,
        next.dnsConfig,
    )
  }
}
