// Copyright (c) Tailscale Inc & AUTHORS
// SPDX-License-Identifier: BSD-3-Clause

package libtailscale

import "testing"

// TailD Android never uploads logs to log.tailscale.com, whatever the
// (legacy) user preference says: each upload wakes the radio.
func TestRemoteLogUploadAlwaysDisabled(t *testing.T) {
	for _, pref := range []bool{true, false} {
		if remoteLogUploadEnabled(pref) {
			t.Fatalf("remoteLogUploadEnabled(%v) = true, want false", pref)
		}
	}
}
