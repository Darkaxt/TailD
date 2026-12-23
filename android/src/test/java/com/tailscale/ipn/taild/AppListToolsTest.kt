package com.tailscale.ipn.taild

import org.junit.Assert.*
import org.junit.Test

class AppListToolsTest {
  private fun row(uid: Int, name: String, system: Boolean = false, internet: Boolean = true) =
      FirewallTrafficApp(
          "current:$name",
          name,
          AppAccessIdentity(
              uid,
              listOf(AppAccessPackage("pkg.$name", name, listOf("c"), 1, 1, 1, system, internet)),
          ),
          emptySet(),
          0,
          0,
          emptyList(),
      )

  private val rows =
      listOf(
          row(10001, "Busy"),
          row(10002, "System", system = true),
          row(10003, "Offline", internet = false),
          row(10004, "Quiet"),
          FirewallTrafficApp("recorded:x", "Gone", null, emptySet(), 0, 0, emptyList()),
      )

  private fun names(
      search: String = "",
      options: AppListOptions = AppListOptions(),
      blocked: Set<Int> = emptySet(),
  ) = arrangeFirewallApps(rows, search, options, blocked).map { it.label }

  @Test
  fun defaultsKeepTheExistingListAndEachFilterHidesOnlyItsOwnKind() {
    assertEquals(rows.map { it.label }, names())
    assertFalse("System" in names(options = AppListOptions(hideSystem = true)))
    assertFalse("Offline" in names(options = AppListOptions(hideOffline = true)))
    assertEquals(4, names(options = AppListOptions(hideSystem = true)).size)
    assertEquals(
        listOf("Quiet"),
        names(options = AppListOptions(blockedOnly = true), blocked = setOf(10004)),
    )
    assertEquals(listOf("Quiet"), names(search = "PKG.QUI"))
    assertTrue(names(options = AppListOptions(blockedOnly = true)).isEmpty())
  }

  @Test
  fun pinsLeadInExistingOrderAndStayInTheirProfile() {
    val options = AppListOptions().togglePin(rows[3].current!!).togglePin(rows[1].current!!)
    assertEquals(listOf("System", "Quiet", "Busy", "Offline", "Gone"), names(options = options))
    assertFalse(options.pinned(rows[3].current!!.copy(uid = 1010004)))
    assertEquals(
        AppListOptions(),
        options.togglePin(rows[3].current!!).togglePin(rows[1].current!!),
    )
  }

  @Test
  fun aRequestedAppShowsWhateverTheFiltersSay() {
    val strict = AppListOptions(blockedOnly = true, hideSystem = true)
    assertEquals(
        listOf("System"),
        arrangeFirewallApps(rows, "pkg.System", strict, emptySet(), "pkg.System").map { it.label },
    )
  }

  @Test
  fun clearingFiltersKeepsPins() {
    val options = AppListOptions(setOf("0:a"), true, true, true)
    assertTrue(options.filtered)
    assertEquals(AppListOptions(setOf("0:a")), options.withoutFilters())
  }
}
