// Copyright (c) Tailscale Inc & AUTHORS
// SPDX-License-Identifier: BSD-3-Clause

package com.tailscale.ipn.ui.viewModel

import androidx.lifecycle.ViewModelProvider
import androidx.lifecycle.ViewModelStore
import com.tailscale.ipn.ui.dataSource.LoginActionsDataSource
import com.tailscale.ipn.ui.dataSource.UserSwitcherDataSource
import com.tailscale.ipn.ui.model.Ipn
import com.tailscale.ipn.ui.model.IpnLocal
import com.tailscale.ipn.ui.model.Netmap
import com.tailscale.ipn.ui.model.Tailcfg
import com.tailscale.ipn.util.TSLog
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.test.StandardTestDispatcher
import kotlinx.coroutines.test.resetMain
import kotlinx.coroutines.test.runCurrent
import kotlinx.coroutines.test.runTest
import kotlinx.coroutines.test.setMain
import org.junit.After
import org.junit.Assert.*
import org.junit.Before
import org.junit.Test
import org.mockito.Mockito.mock

@OptIn(ExperimentalCoroutinesApi::class)
class UserSwitcherViewModelTest {
  private val store = ViewModelStore()
  private val source = FakeUserSwitcherDataSource()
  private val login = mock(LoginActionsDataSource::class.java)
  private val originalLogger = TSLog.libtailscaleWrapper
  private val accountA = account("a")
  private val accountB = account("b")

  @Before
  fun setUp() {
    Dispatchers.setMain(StandardTestDispatcher())
    TSLog.libtailscaleWrapper = mock(TSLog.LibtailscaleWrapper::class.java)
  }

  @After
  fun tearDown() {
    store.clear()
    TSLog.libtailscaleWrapper = originalLogger
    Dispatchers.resetMain()
  }

  private fun account(id: String) =
      IpnLocal.LoginProfile(
          ID = id,
          Name = id,
          Key = id,
          UserProfile = Tailcfg.UserProfile(),
          LocalUserID = id,
      )

  private fun model() =
      ViewModelProvider(store, UserSwitcherViewModelFactory(source, login))[
          UserSwitcherViewModel::class.java]

  private fun FakeUserSwitcherDataSource.answer(current: IpnLocal.LoginProfile) {
    lists.last()(Result.success(listOf(accountA, accountB)))
    currents.last()(Result.success(current))
  }

  @Test
  fun removedAccountLeavesTheListEvenWhenTheReloadFails() = runTest {
    val model = model()
    testScheduler.runCurrent()
    source.answer(current = accountA)
    model.deleteProfile(accountB) {}
    val beforeRemoval = source.lists.last()
    source.deletes.single()(Result.success(""))
    source.lists.last()(Result.failure(Exception("offline")))
    source.currents.last()(Result.failure(Exception("offline")))
    beforeRemoval(Result.success(listOf(accountA, accountB)))
    assertEquals(listOf(accountA), model.loginProfiles.value)
    assertEquals(accountA, model.loggedInUser.value)
  }

  @Test
  fun removingTheCurrentAccountShowsLoggedOutAndAFailedRemovalChangesNothing() = runTest {
    val model = model()
    testScheduler.runCurrent()
    source.answer(current = accountA)
    model.deleteProfile(accountA) {}
    source.deletes.last()(Result.failure(Exception("refused")))
    assertEquals(listOf(accountA, accountB), model.loginProfiles.value)
    assertEquals(accountA, model.loggedInUser.value)
    model.deleteProfile(accountA) {}
    source.deletes.last()(Result.success(""))
    assertEquals(listOf(accountB), model.loginProfiles.value)
    assertNull(model.loggedInUser.value)
    assertTrue(model.currentProfileKnown.value)
  }

  @Test
  fun unknownCurrentAccountIsNotTheSameAsLoggedOut() = runTest {
    val model = model()
    testScheduler.runCurrent()
    source.lists.last()(Result.success(listOf(accountA, accountB)))
    source.currents.last()(Result.failure(Exception("offline")))
    assertNull(model.loggedInUser.value)
    assertFalse(model.currentProfileKnown.value)
  }
}

private class FakeUserSwitcherDataSource : UserSwitcherDataSource {
  override val state = MutableStateFlow(Ipn.State.Running)
  override val netmap = MutableStateFlow<Netmap.NetworkMap?>(null)
  val lists = mutableListOf<(Result<List<IpnLocal.LoginProfile>>) -> Unit>()
  val currents = mutableListOf<(Result<IpnLocal.LoginProfile>) -> Unit>()
  val deletes = mutableListOf<(Result<String>) -> Unit>()

  override fun loadProfiles(
      scope: CoroutineScope,
      onProfiles: (Result<List<IpnLocal.LoginProfile>>) -> Unit,
      onCurrentProfile: (Result<IpnLocal.LoginProfile>) -> Unit,
  ) {
    lists += onProfiles
    currents += onCurrentProfile
  }

  override fun deleteProfile(
      scope: CoroutineScope,
      profile: IpnLocal.LoginProfile,
      completionHandler: (Result<String>) -> Unit,
  ) {
    deletes += completionHandler
  }

  override fun logout(scope: CoroutineScope, completionHandler: (Result<String>) -> Unit) = Unit

  override fun switchProfile(
      scope: CoroutineScope,
      profile: IpnLocal.LoginProfile,
      completionHandler: (Result<String>) -> Unit,
  ) = Unit

  override fun addProfile(scope: CoroutineScope, completionHandler: (Result<String>) -> Unit) = Unit

  override fun startVPN() = Unit
}
