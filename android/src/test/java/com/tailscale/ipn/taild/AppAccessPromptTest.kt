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

  private val metered = AppAccessScope.METERED
  private val full = AppAccessOwned(app, "ACTIVE", boot = 5)
  private val mobile = full.copy(scope = metered)

  private fun row(
      snapshot: AppAccessSnapshot?,
      vararg owned: AppAccessOwned,
      connected: Boolean = true,
      own: Int = 10500,
  ) =
      appAccessRow(
          AppAccessState(
              snapshot = snapshot,
              owned = owned.toList(),
              connected = connected,
              boot = 5,
          ),
          app,
          own,
          "taild",
      )

  private val offer = AppAccessScopeRow(control = false)
  private val fullActive = AppAccessScopeRow("TailD block active", control = true)
  private val mobileActive = AppAccessScopeRow("Mobile data blocked", control = true)

  @Test
  fun eachScopeHasItsOwnControl() {
    assertEquals(AppAccessRowState(offer, offer), row(clear))
    val both = clear.copy(blockedUids = setOf(app.uid), meteredUids = setOf(app.uid))
    assertEquals(AppAccessRowState(fullActive, mobileActive), row(both, full, mobile))
    // Removing one leaves the other shown and removable.
    assertEquals(
        AppAccessRowState(offer, mobileActive),
        row(both.copy(blockedUids = emptySet()), mobile),
    )
    // A rule TailD did not write offers no removal, and the other control still works.
    assertEquals(
        AppAccessRowState(
            offer,
            AppAccessScopeRow("Mobile data: Existing rule · not owned by TailD"),
        ),
        row(clear.copy(meteredUids = setOf(app.uid))),
    )
  }

  @Test
  fun nothingIsOfferedWithoutACurrentReadOrForTailDItself() {
    assertNull(row(null))
    assertNull(row(clear, connected = false))
    assertEquals(AppAccessRowState(), row(clear, own = app.uid))
  }

  @Test
  fun troubleWithOneScopeLeavesTheOtherVisible() {
    val pending = mobile.copy(phase = "PENDING_BLOCK")
    val live = clear.copy(blockedUids = setOf(app.uid))
    assertEquals(
        AppAccessRowState(
            fullActive,
            AppAccessScopeRow(
                "Mobile data: Recorded change needs reconciliation",
                reconcile = pending,
            ),
        ),
        row(live, full, pending),
    )
    assertEquals(
        AppAccessRowState(
            AppAccessScopeRow("Block no longer in force", control = false, reconcile = full),
            mobileActive,
        ),
        row(clear.copy(meteredUids = setOf(app.uid)), full, mobile),
    )
    // Chain 12 cannot be read: the record is shown, not treated as gone.
    assertEquals(
        AppAccessRowState(
            fullActive,
            AppAccessScopeRow("Mobile data: recorded block cannot be inspected now"),
        ),
        row(live.copy(meteredSupported = false), full, mobile),
    )
  }

  @Test
  fun aRuleFoundAfterARestartOrAnAbsenceIsNotTailDs() {
    val old = full.copy(boot = 4)
    val ended = full.copy(ended = true)
    for (entry in listOf(old, ended)) {
      assertEquals(
          AppAccessScopeRow("Existing rule · not owned by TailD", reconcile = entry),
          row(clear.copy(blockedUids = setOf(app.uid)), entry)!!.full,
      )
    }
  }
}
