// Copyright (c) Tailscale Inc & AUTHORS
// SPDX-License-Identifier: BSD-3-Clause

package libtailscale

import (
	"context"
	"github.com/tailscale/tailscale-android/libtailscale/trafficaudit"
	"log"
	"net/http"
	"path/filepath"
	"runtime/debug"

	"tailscale.com/envknob"
	"tailscale.com/health"
	"tailscale.com/logpolicy"
	"tailscale.com/logtail"
	"tailscale.com/logtail/filch"
	"tailscale.com/net/netmon"
	"tailscale.com/types/key"
	"tailscale.com/types/logger"
	"tailscale.com/types/logid"
	"tailscale.com/util/clientmetric"
	"tailscale.com/util/syspolicy/rsop"
	"tailscale.com/util/syspolicy/setting"
)

const (
	logPrefKey               = "privatelogid"
	loginMethodPrefKey       = "loginmethod"
	customLoginServerPrefKey = "customloginserver"
)

func newApp(dataDir, directFileRoot string, hardwareAttestationPref bool, appCtx AppContext) Application {
	a := &App{
		directFileRoot: directFileRoot,
		dataDir:        dataDir,
		appCtx:         appCtx,
	}
	a.traffic = trafficaudit.New(func(protocol int, local, remote string, lp, rp uint16) int32 {
		return int32(appCtx.TrafficOwner(protocol, local, remote, int(lp), int(rp)))
	}, appCtx.CommitTrafficJSON)
	a.ready.Add(2)

	a.store = newStateStore(a.appCtx)
	a.policyStore = &syspolicyStore{a: a}
	netmon.RegisterInterfaceGetter(a.getInterfaces)
	rsop.RegisterStore("DeviceHandler", setting.DeviceScope, a.policyStore)

	hwAttestEnabled := appCtx.HardwareAttestationKeySupported() && hardwareAttestationPref
	if hwAttestEnabled {
		key.RegisterHardwareAttestationKeyFns(
			func() key.HardwareAttestationKey { return emptyHardwareAttestationKey(appCtx) },
			func() (key.HardwareAttestationKey, error) { return createHardwareAttestationKey(appCtx) },
		)
	} else {
		log.Printf("HardwareAttestationKey is not supported on this device")
	}
	go a.watchFileOpsChanges()

	go func() {
		defer func() {
			if p := recover(); p != nil {
				log.Printf("panic in runBackend %s: %s", p, debug.Stack())
				panic(p)
			}
		}()

		ctx := context.Background()
		if err := a.runBackend(ctx, hwAttestEnabled); err != nil {
			fatalErr(err)
		}
	}()

	return a
}

func fatalErr(err error) {
	// TODO: expose in UI.
	log.Printf("fatal error: %v", err)
}

// osVersion returns android.os.Build.VERSION.RELEASE. " [nogoogle]" is appended
// if Google Play services are not compiled in.
func (a *App) osVersion() string {
	version, err := a.appCtx.GetOSVersion()
	if err != nil {
		panic(err)
	}
	return version
}

// deviceName returns the user-set name if available, or MANUFACTURER + MODEL from
// android.os.Build.
func (a *App) deviceName() string {
	model, err := a.appCtx.GetDeviceName()
	if err != nil {
		panic(err)
	}
	return model
}

func (a *App) isChromeOS() bool {
	isChromeOS, err := a.appCtx.IsChromeOS()
	if err != nil {
		panic(err)
	}
	return isChromeOS
}

func (a *App) isClientLoggingEnabled() bool {
	isClientLoggingEnabled, err := a.appCtx.IsClientLoggingEnabled()
	if err != nil {
		panic(err)
	}
	return isClientLoggingEnabled
}

// remoteLogUploadEnabled reports whether TailD Android uploads logs to
// log.tailscale.com. It never does: every upload is an HTTPS request that wakes
// the radio (on cellular it holds the modem in its high-power state for
// seconds afterwards), and TailD has no use for Tailscale's support log
// pipeline. This is the libtailscale equivalent of tailscaled's
// --no-logs-no-support. Logs still reach logcat and the local filch buffer.
func remoteLogUploadEnabled(userPref bool) bool { return false }

// SetupLogs sets up local logging; remote upload is always disabled.
func (b *backend) setupLogs(logDir string, logID logid.PrivateID, logf logger.Logf, health *health.Tracker, enableUpload bool) {
	if b.netMon == nil {
		panic("netMon must be created prior to SetupLogs")
	}
	enableUpload = remoteLogUploadEnabled(enableUpload)
	if !enableUpload {
		// Also turns off network flow logs and advertises NoLogsNoSupport
		// in Hostinfo, exactly like tailscaled --no-logs-no-support.
		envknob.SetNoLogsNoSupport()
	}
	transport := logpolicy.NewLogtailTransport(logtail.DefaultHost, b.netMon, health, log.Printf)

	logcfg := logtail.Config{
		Collection:          logtail.CollectionNode,
		PrivateID:           logID,
		Stderr:              log.Writer(),
		MetricsDelta:        clientmetric.EncodeLogTailMetricsDelta,
		IncludeProcID:       true,
		IncludeProcSequence: true,
		HTTPC:               &http.Client{Transport: transport},
		CompressLogs:        true,
		// Start disabled so not even the internal "logtail started"
		// banner reaches the server.
		Disabled: !enableUpload,
	}
	filchOpts := filch.Options{
		ReplaceStderr: true,
	}

	var filchErr error
	if logDir != "" {
		logPath := filepath.Join(logDir, "ipn.log.")
		logcfg.Buffer, filchErr = filch.New(logPath, filchOpts)
	}

	b.logger = logtail.NewLogger(logcfg, logf)
	if !enableUpload {
		log.Printf("remote log upload disabled (no-logs-no-support)")
	}

	log.SetFlags(0)
	log.SetOutput(b.logger)

	log.Printf("goSetupLogs: success")

	if logDir == "" {
		log.Printf("SetupLogs: no logDir, storing logs in memory")
	}
	if filchErr != nil {
		log.Printf("SetupLogs: filch setup failed: %v", filchErr)
	}

	go func() {
		for {
			select {
			case logstr := <-onLog:
				b.logger.Logf("%s", logstr)
			}
		}
	}()
}
