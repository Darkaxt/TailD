package com.tailscale.ipn.taild

import android.media.AudioManager
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class IdlePausePolicyTest {
  private fun decide(
      enabled: Boolean = true,
      interactive: Boolean = false,
      vpnRunning: Boolean = true,
      alreadyPaused: Boolean = false,
      audioBusy: Boolean = false,
  ) = decideIdlePause(enabled, interactive, vpnRunning, alreadyPaused, audioBusy)

  @Test
  fun pausesARunningVpnOnceTheScreenStaysOffWithoutAudio() {
    assertEquals(IdlePauseDecision.PAUSE, decide())
  }

  @Test
  fun neverPausesWhenDisabledInteractiveStoppedOrAlreadyPaused() {
    assertEquals(IdlePauseDecision.NONE, decide(enabled = false))
    assertEquals(IdlePauseDecision.NONE, decide(interactive = true))
    // A VPN the user disconnected is not ours to restore later.
    assertEquals(IdlePauseDecision.NONE, decide(vpnRunning = false))
    assertEquals(IdlePauseDecision.NONE, decide(alreadyPaused = true))
  }

  @Test
  fun playingAudioDefersThePauseInsteadOfCuttingTheStream() {
    assertEquals(IdlePauseDecision.RECHECK_LATER, decide(audioBusy = true))
  }

  @Test
  fun mediaAndEveryCallModeCountAsBusy() {
    assertTrue(isAudioBusy(musicActive = true, audioMode = AudioManager.MODE_NORMAL))
    assertTrue(isAudioBusy(false, AudioManager.MODE_IN_CALL))
    assertTrue(isAudioBusy(false, AudioManager.MODE_IN_COMMUNICATION))
    assertTrue(isAudioBusy(false, AudioManager.MODE_RINGTONE))
    assertFalse(isAudioBusy(false, AudioManager.MODE_NORMAL))
  }
}

class IdlePauseCountdownTest {
  @Test
  fun defaultDelayIsFiveMinutes() {
    assertEquals(5 * 60 * 1000L, IDLE_PAUSE_DELAY_MILLIS)
  }

  @Test
  fun firstAlarmAimsEarlySoItsInexactWindowStillEndsByTheDeadline() {
    val first = idleCheckDelay(0L, IDLE_PAUSE_DELAY_MILLIS)
    assertTrue(first < IDLE_PAUSE_DELAY_MILLIS)
    // Android may deliver an inexact alarm up to 75% of its delay late.
    assertTrue(first + first * 3 / 4 <= IDLE_PAUSE_DELAY_MILLIS)
  }

  @Test
  fun countdownConvergesOnTheDeadlineWithinThreeWakeupsEvenWhenAlarmsFireLate() {
    var elapsed = 0L
    var wakeups = 0
    while (true) {
      val next = idleCheckDelay(elapsed, IDLE_PAUSE_DELAY_MILLIS)
      if (next == 0L) break
      elapsed += next + next * 3 / 4 // worst-case late delivery
      wakeups++
    }
    assertTrue("wakeups=$wakeups", wakeups <= 3)
    assertTrue("elapsed=$elapsed", elapsed >= IDLE_PAUSE_DELAY_MILLIS - IDLE_PAUSE_GRACE_MILLIS)
    assertTrue("elapsed=$elapsed", elapsed <= IDLE_PAUSE_DELAY_MILLIS + 70_000L)
  }

  @Test
  fun decidesImmediatelyOnceTheDelayHasPassed() {
    assertEquals(0L, idleCheckDelay(IDLE_PAUSE_DELAY_MILLIS, IDLE_PAUSE_DELAY_MILLIS))
    assertEquals(0L, idleCheckDelay(IDLE_PAUSE_DELAY_MILLIS - 10_000L, IDLE_PAUSE_DELAY_MILLIS))
    assertEquals(
        60_000L,
        idleCheckDelay(IDLE_PAUSE_DELAY_MILLIS - 60_000L, IDLE_PAUSE_DELAY_MILLIS),
    )
  }
}
