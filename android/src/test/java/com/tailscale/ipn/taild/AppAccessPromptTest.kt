package com.tailscale.ipn.taild

import org.junit.Assert.*
import org.junit.Test

class AppAccessPromptTest {
  private val fresh =
      NewAppFacts(
          replacing = false,
          self = false,
          internet = true,
          installedAt = 1_000_000,
          blocked = false,
      )

  private fun asks(facts: NewAppFacts?, ready: Boolean = true, after: Long = 5_000) =
      shouldPromptForApp(facts, ready, 1_000_000 + after)

  @Test
  fun onlyAFreshNetworkAppPrompts() {
    assertTrue(asks(fresh))
    assertFalse("not set up or switched off", asks(fresh, ready = false))
    assertFalse("already removed", asks(null))
    assertFalse("update", asks(fresh.copy(replacing = true)))
    assertFalse("TailD itself", asks(fresh.copy(self = true)))
    assertFalse("no INTERNET permission", asks(fresh.copy(internet = false)))
    assertFalse("already blocked", asks(fresh.copy(blocked = true)))
    assertTrue("ten minutes", asks(fresh, after = 600_000))
    assertFalse("late delivery", asks(fresh, after = 600_001))
    assertFalse("clock moved back", asks(fresh, after = -1))
  }

  private val app =
      AppAccessIdentity(10123, listOf(AppAccessPackage("test.one", "One", listOf("cert"), 1, 2, 3)))
  private val clear =
      AppAccessSnapshot(0, listOf(0), listOf(app), true, emptySet(), meteredSupported = true)

  private fun row(
      snapshot: AppAccessSnapshot?,
      vararg owned: AppAccessOwned,
      connected: Boolean = true,
      own: Int = 10500,
  ) =
      appAccessRow(
          AppAccessState(snapshot = snapshot, owned = owned.toList(), connected = connected),
          app,
          own,
          "taild",
      )

  @Test
  fun eachScopeHasItsOwnControl() {
    val full = AppAccessOwned(app, "ACTIVE")
    val mobile = AppAccessOwned(app, "ACTIVE", AppAccessScope.METERED)
    assertEquals(AppAccessRowState("No TailD block", full = false, mobile = false), row(clear))
    val both = clear.copy(blockedUids = setOf(app.uid), meteredUids = setOf(app.uid))
    assertEquals(
        AppAccessRowState("TailD block active\nMobile data blocked", full = true, mobile = true),
        row(both, full, mobile),
    )
    // Removing one leaves the other shown and removable.
    assertEquals(
        AppAccessRowState("Mobile data blocked", full = false, mobile = true),
        row(both.copy(blockedUids = emptySet()), mobile),
    )
    // A rule TailD did not write offers no removal, and the other control still works.
    assertEquals(
        AppAccessRowState("Mobile data rule · not owned by TailD", full = false),
        row(clear.copy(meteredUids = setOf(app.uid))),
    )
    assertNull("unsupported", row(clear.copy(meteredSupported = false)).mobile)
  }

  @Test
  fun nothingIsOfferedWithoutACurrentReadOrForTailDItself() {
    assertEquals(AppAccessRowState("Rule unknown"), row(null))
    assertEquals(AppAccessRowState("Rule unknown"), row(clear, connected = false))
    assertEquals(AppAccessRowState("No TailD block"), row(clear, own = app.uid))
  }

  @Test
  fun aBlockEndedByARestartIsNotShownAsActive() {
    val ended = AppAccessOwned(app, "ACTIVE", AppAccessScope.METERED)
    assertEquals(AppAccessRowState("Block no longer in force", ended), row(clear, ended))
    val pending = AppAccessOwned(app, "PENDING_BLOCK")
    assertEquals(
        AppAccessRowState("Recorded change needs reconciliation", pending),
        row(clear, pending),
    )
  }
}
