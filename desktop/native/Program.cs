// SPDX-License-Identifier: GPL-3.0-only
// Original restricted Windows host for the Portmaster-derived Angular component.
using System.IO.Pipes;
using System.Runtime.InteropServices;
using System.Security.Principal;
using System.Security.AccessControl;
using System.Text;
using System.Text.Json;
using Microsoft.Web.WebView2.Core;
using Microsoft.Web.WebView2.WinForms;

namespace TailD;

internal sealed class BridgeError(string state) : Exception
{
    public string State {get;}=state is "invalid-query" or "stale-revision" or "invalid-export-destination" or "resource-limit" or "invalid-settings" or
        "explicit-provider-required" or "backpressure" or "write-error" or "credential-not-accepted" or
        "history-corrupt" or "history-busy" or "history-read-failed" or
        "read-only-confirmation-required" or "invalid-command" or "stopping" or
        "management-conflict" or "management-invalid-change" or "management-denied" or "management-rate-limited" or
        "management-write-rejected" or "management-outcome-unknown" or "management-account-mismatch" or
        "management-read-credential-required" or "management-write-credential-required" or "management-resource-unavailable" or
        "connectivity-unavailable" or "connectivity-denied" or "connectivity-conflict" or "connectivity-confirm-required" or
        "connectivity-invalid-resolver" or "connectivity-outcome-unknown" or "taildrop-folder-unavailable" ? state:"unavailable";
}

internal static class Program
{
    [STAThread]
    static void Main(string[] args)
    {
        ApplicationConfiguration.Initialize();
        try
        {
            if(new WindowsPrincipal(WindowsIdentity.GetCurrent()).IsInRole(WindowsBuiltInRole.Administrator))
                throw new UnauthorizedAccessException("unelevated-owner-required");
            var options = new Dictionary<string,string>();
            for (var i=0;i<args.Length;i+=2) options.Add(args[i],args[i+1]);
            var instance=options["--instance"];
            if (!System.Text.RegularExpressions.Regex.IsMatch(instance,"\\A[A-Za-z0-9-]{1,96}\\z"))
                throw new InvalidDataException();
            var pid=uint.Parse(options["--collector-pid"]);
            var data=Path.GetFullPath(options["--user-data"]);
            var sid=WindowsIdentity.GetCurrent().User!.Value;
            using var mutex=new Mutex(false,"Local\\Darkaxt.TailD.Desktop."+sid+"."+instance,out bool created);
            if(!created){DesktopLog.Write("instance "+instance+" already running; existing window owns activation");return;}
            DesktopLog.Write("window opening for instance "+instance);
            Application.Run(new CollectionWindow(instance,pid,data,options));
            DesktopLog.Write("window closed for instance "+instance);
        }
        catch(Exception error)
        {
            DesktopLog.Write("startup failed: "+DesktopLog.Describe(error));
            MessageBox.Show("TailD could not open its collection controls. Check the owning-user collector and reopen TailD.",
                "TailD",MessageBoxButtons.OK,MessageBoxIcon.Warning);
        }
    }
}

// Small owner-only diagnostic log; the message box alone left no evidence when
// the tray could not open TailD. Never record account data or request bodies.
internal static class DesktopLog
{
    private const long Limit=256*1024;
    private static readonly object Gate=new();
    public static string Describe(Exception error)=>error.GetType().Name+" 0x"+error.HResult.ToString("x8");
    public static void Write(string message)
    {
        try
        {
            lock(Gate)
            {
                var directory=Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),"TailD","logs");
                Directory.CreateDirectory(directory);
                var path=Path.Combine(directory,"desktop.log");
                var file=new FileInfo(path);
                if(file.Exists&&file.Length>Limit)File.Move(path,path+".1",true);
                File.AppendAllText(path,DateTime.UtcNow.ToString("yyyy-MM-ddTHH:mm:ss.fffZ")+" pid "+Environment.ProcessId+" "+message+Environment.NewLine);
            }
        }
        catch(Exception){ /* Diagnostics must never affect the window lifecycle. */ }
    }
}

internal enum OwnerLane { Analytics, Device, Policy, Recent }
internal sealed class OwnerBridge : IDisposable
{
    private NamedPipeClientStream? pipe;
    private readonly string name;
    private readonly SemaphoreSlim serial=new(1);
    private readonly HashSet<Task> requests=[];
    private readonly uint expectedPid;
    private readonly OwnerLane lane;
    private bool connected;
    [DllImport("kernel32.dll",SetLastError=true)]
    private static extern bool GetNamedPipeServerProcessId(Microsoft.Win32.SafeHandles.SafePipeHandle handle,out uint pid);
    [DllImport("kernel32.dll",CharSet=CharSet.Unicode,SetLastError=true)]
    private static extern Microsoft.Win32.SafeHandles.SafePipeHandle CreateFile(string name,uint access,uint share,
        IntPtr security,uint disposition,uint flags,IntPtr template);
    public static OwnerLane LaneFor(string op)=>op switch {
        "connectivity-read" or "connectivity-edit" or "connectivity-reset" or "connectivity-about" or
        "activity-read" or "activity-configure" or "activity-delete" or "analytics-state" or "analytics-configure" or "taildrop-open-downloads"=>OwnerLane.Device,
        "management-read" or "management-prepare" or "management-apply" or "management-cancel"=>OwnerLane.Policy,
        "recent-dns" or "recent-dns-observe"=>OwnerLane.Recent,_=>OwnerLane.Analytics};
    public OwnerBridge(string instance,uint pid,OwnerLane lane=OwnerLane.Analytics)
    {
        expectedPid=pid;this.lane=lane;
        if(lane!=OwnerLane.Analytics)instance=(lane switch {OwnerLane.Device=>"settings-",OwnerLane.Policy=>"policy-",_=>"recent-"})+
            Convert.ToHexString(System.Security.Cryptography.SHA256.HashData(Encoding.ASCII.GetBytes(instance))).ToLowerInvariant()[..32];
        name="\\\\.\\pipe\\Darkaxt.TailD."+instance;
    }
    public async Task<JsonElement> Request(string op,JsonElement body,Action<JsonElement>? progress=null)
    {
        if(lane!=LaneFor(op))throw new InvalidDataException();
        // Native allowlist: renderer cannot request a session token, arbitrary
        // SQL, path, shell command, source access or arbitrary filesystem operation.
        if(op is not ("state" or "configure" or "pause" or "resume" or "refresh" or "credential" or "shutdown" or "window-closed" or
            "credential-remove" or "view-query" or "view-catalog" or "saved-query" or "export-query" or "app-dns-read" or "app-dns-export" or "app-dns-delete" or "retention" or "delete" or "delete-snapshots" or "cleanup" or
            "management-read" or "management-prepare" or "management-apply" or "management-cancel" or
            "connectivity-read" or "connectivity-edit" or "connectivity-reset" or "connectivity-about" or "recent-dns" or "recent-dns-observe" or
            "activity-read" or "activity-configure" or "activity-delete" or "analytics-state" or "analytics-configure"))
            throw new InvalidDataException();
        var completion=new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);
        lock(requests)requests.Add(completion.Task);
        bool entered=false;
        try
        {
            await serial.WaitAsync();entered=true;
            if(!connected)
            {
                // GenericWrite includes FILE_CREATE_PIPE_INSTANCE. The server
                // deliberately denies that right: open the exact read/write
                // subset, never broaden its DACL to accommodate a client API.
                var handle=CreateFile(name,0x12019b,0,IntPtr.Zero,3,0x40000000|0x100000|0x10000,IntPtr.Zero);
                if(handle.IsInvalid){handle.Dispose();throw new IOException("collector-unavailable");}
                pipe=new NamedPipeClientStream(PipeDirection.InOut,true,true,handle);
                if(!GetNamedPipeServerProcessId(handle,out var pid)||pid!=expectedPid)
                    throw new UnauthorizedAccessException();
                if(lane==OwnerLane.Analytics)await Exchange("{\"op\":\"window-opened\"}"u8.ToArray());
                connected=true;
            }
            // Lifecycle exact operations deliberately omit body for protocol ACK hooks.
            var request=op is "shutdown" or "window-closed" ? JsonSerializer.SerializeToUtf8Bytes(new{op}) :
                JsonSerializer.SerializeToUtf8Bytes(new{op,body});
            return await Exchange(request,op=="view-query"?progress:null);
        }
        finally {if(entered)serial.Release();lock(requests)requests.Remove(completion.Task);completion.SetResult();}
    }
    public Task Drain(){lock(requests)return Task.WhenAll(requests.ToArray());}
    private async Task<JsonElement> Exchange(byte[] request,Action<JsonElement>? progress=null)
    {
        await Write(request);
        while(true)
        {
            var head=new byte[4];await pipe!.ReadExactlyAsync(head);
            var size=System.Buffers.Binary.BinaryPrimitives.ReadUInt32BigEndian(head);
            if(size==0||size>16*1024*1024)throw new InvalidDataException();
            var raw=new byte[size];await pipe.ReadExactlyAsync(raw);
            using var result=JsonDocument.Parse(raw,new JsonDocumentOptions{MaxDepth=24});
            await Write("{\"op\":\"ack\"}"u8.ToArray());
            if(result.RootElement.GetProperty("ok").GetBoolean()!=true)
                throw new BridgeError(result.RootElement.TryGetProperty("state",out var state)?state.GetString()!:"unavailable");
            if(result.RootElement.TryGetProperty("progress",out var partial)&&partial.ValueKind==JsonValueKind.True)
            {
                progress?.Invoke(result.RootElement.GetProperty("data").Clone());
                continue;
            }
            return result.RootElement.GetProperty("data").Clone();
        }
    }
    private async Task Write(byte[] raw)
    {
        if(raw.Length>65536)throw new InvalidDataException();
        var header=new byte[4];System.Buffers.Binary.BinaryPrimitives.WriteUInt32BigEndian(header,(uint)raw.Length);
        await pipe!.WriteAsync(header);await pipe.WriteAsync(raw);await pipe.FlushAsync();
    }
    public void Dispose(){pipe?.Dispose();serial.Dispose();}
}

internal sealed class CollectionWindow : Form
{
    private readonly WebView2 view=new(){Dock=DockStyle.Fill};
    private readonly OwnerBridge bridge;
    private readonly OwnerBridge settingsBridge;
    private readonly OwnerBridge policyBridge;
    private readonly OwnerBridge recentBridge;
    private readonly string userData;
    private readonly Dictionary<string,string> options;
    private readonly string instance;
    private bool disposingWindow;
    private bool closingWindow;
    private readonly int[] active=new int[4];
    private static readonly JsonElement Empty=JsonSerializer.SerializeToElement(new{});
    private const string Origin="https://taild.local/index.html";
    [DllImport("dwmapi.dll")]
    private static extern int DwmSetWindowAttribute(IntPtr handle,int attribute,ref int value,int size);
    [DllImport("user32.dll",CharSet=CharSet.Unicode,SetLastError=true)]
    [return:MarshalAs(UnmanagedType.Bool)]
    private static extern bool SetProp(IntPtr handle,string name,IntPtr value);
    [DllImport("user32.dll",CharSet=CharSet.Unicode)]
    private static extern IntPtr RemoveProp(IntPtr handle,string name);
    protected override void OnHandleCreated(EventArgs e)
    {
        base.OnHandleCreated(e);
        // The owning-user launcher can identify this precise instance without
        // opening the analytics pipe already held by this window.
        if(!SetProp(Handle,"Darkaxt.TailD.Instance."+instance,(IntPtr)1))
            throw new System.ComponentModel.Win32Exception(Marshal.GetLastWin32Error());
        // Match the reference shell's dark native theme while preserving Windows
        // resize, keyboard system-menu, minimize/maximize and accessibility.
        int dark=1,caption=0x1e1e1f,text=0xf6f7f9;
        DwmSetWindowAttribute(Handle,20,ref dark,sizeof(int));
        DwmSetWindowAttribute(Handle,35,ref caption,sizeof(int));
        DwmSetWindowAttribute(Handle,36,ref text,sizeof(int));
    }
    protected override void OnHandleDestroyed(EventArgs e)
    {
        RemoveProp(Handle,"Darkaxt.TailD.Instance."+instance);
        base.OnHandleDestroyed(e);
    }
    public CollectionWindow(string instance,uint pid,string data,Dictionary<string,string> supplied)
    {
        bridge=new OwnerBridge(instance,pid);settingsBridge=new OwnerBridge(instance,pid,OwnerLane.Device);
        policyBridge=new OwnerBridge(instance,pid,OwnerLane.Policy);recentBridge=new OwnerBridge(instance,pid,OwnerLane.Recent);
        userData=data;options=supplied;this.instance=instance;
        Text="TailD · Network analytics";Width=1440;Height=900;MinimumSize=new Size(800,600);
        Icon=System.Drawing.Icon.ExtractAssociatedIcon(Application.ExecutablePath);
        StartPosition=FormStartPosition.CenterScreen;BackColor=Color.FromArgb(31,30,30);
        Controls.Add(view);Shown+=Initialize;FormClosing+=ClosingWindow;
    }
    // Updates run TailD.Setup as SYSTEM in session 0, where WM_CLOSE cannot reach
    // this session's window. Regression 2026-12-12: the updater waited 12 h on an
    // open window after stopping its collector. Honour the owner-bound
    // update-stop event the collector uses, then close normally.
    private EventWaitHandle? updateStop;
    private RegisteredWaitHandle? updateWait;
    private void WatchUpdateStop()
    {
        var name="Global\\Darkaxt.TailD.UpdateStop."+WindowsIdentity.GetCurrent().User!.Value+"."+instance;
        if(!EventWaitHandle.TryOpenExisting(name,out var stop)){DesktopLog.Write("update stop event unavailable");return;}
        updateStop=stop;
        updateWait=ThreadPool.RegisterWaitForSingleObject(stop,(_,_)=>
        {
            // Drop this reference first: a signalled event kept alive by this
            // window would stop the next collector as soon as it starts.
            ReleaseUpdateStop();
            DesktopLog.Write("update requested close");
            try{BeginInvoke(Close);}catch(InvalidOperationException){}
        },null,Timeout.Infinite,true);
    }
    private void ReleaseUpdateStop()
    {
        Interlocked.Exchange(ref updateWait,null)?.Unregister(null);
        Interlocked.Exchange(ref updateStop,null)?.Dispose();
    }
    private async void Initialize(object? sender,EventArgs args)
    {
        try
        {
            WatchUpdateStop();
            var environmentOptions=new CoreWebView2EnvironmentOptions();
#if DEBUG
            // Explicit test-only loopback inspector; never part of release behavior.
            if(options.TryGetValue("--debug-port",out var debug)&&int.TryParse(debug,out int port)&&port is >=1024 and <=65535)
                environmentOptions.AdditionalBrowserArguments="--remote-debugging-port="+port+" --remote-debugging-address=127.0.0.1";
#endif
            var environment=await CoreWebView2Environment.CreateAsync(null,userData,environmentOptions);
            await view.EnsureCoreWebView2Async(environment);
            var core=view.CoreWebView2;
            core.Settings.AreDefaultContextMenusEnabled=false;
            core.Settings.AreDefaultScriptDialogsEnabled=false;
            core.Settings.AreBrowserAcceleratorKeysEnabled=false;
            core.Settings.IsStatusBarEnabled=false;
            core.Settings.IsPasswordAutosaveEnabled=false;
            core.Settings.IsGeneralAutofillEnabled=false;
            core.Profile.PreferredColorScheme=CoreWebView2PreferredColorScheme.Dark;
#if DEBUG
            if(options.TryGetValue("--validation-zoom",out var zoom))
            {
                if(zoom!="150")throw new InvalidDataException();
                view.ZoomFactor=1.5; // User-authorized app-local scaling test, not system DPI mutation.
            }
#endif
#if !DEBUG
            core.Settings.AreDevToolsEnabled=false;
#endif
            // Do not combine virtual-folder mapping with response interception:
            // WebView2 bypasses WebResourceRequested for mapped hosts. Explicit
            // packaged responses below are the sole asset/CSP authority.
            core.NavigationStarting+=(_,e)=>{if(e.Uri!=Origin)e.Cancel=true;};
            core.FrameNavigationStarting+=(_,e)=>e.Cancel=true;
            core.NewWindowRequested+=(_,e)=>e.Handled=true;
            core.PermissionRequested+=(_,e)=>e.State=CoreWebView2PermissionState.Deny;
            core.DownloadStarting+=(_,e)=>e.Cancel=true;
            core.WebMessageReceived+=Message;
#if DEBUG
            core.NavigationCompleted+=(_,e)=>{
                Console.Error.WriteLine("TailD UI navigation: "+e.IsSuccess+" "+e.WebErrorStatus);
                if(options.TryGetValue("--validation-ready-event",out var name)&&
                    name=="Local\\Darkaxt.TailD.UIReady."+instance)
                {
                    using var ready=EventWaitHandle.OpenExisting(name);ready.Set();
                }
            };
#endif
            core.AddWebResourceRequestedFilter("*",CoreWebView2WebResourceContext.All);
            var assets=Directory.EnumerateFiles(Path.Combine(AppContext.BaseDirectory,"ui"),"*",SearchOption.TopDirectoryOnly)
                .Where(path=>Path.GetExtension(path) is ".html" or ".js" or ".css")
                .ToDictionary(path=>"/"+Path.GetFileName(path),path=>File.ReadAllBytes(path));
            if(assets.Values.Sum(bytes=>bytes.Length)>8*1024*1024)throw new InvalidDataException();
            assets["/"]=assets["/index.html"];
            core.WebResourceRequested+=(_,e)=>{
                var uri=new Uri(e.Request.Uri);
                if(uri.Scheme!="https"||uri.Host!="taild.local"||!uri.IsDefaultPort||e.Request.Method!="GET"||uri.Query!="")
                    e.Response=core.Environment.CreateWebResourceResponse(new MemoryStream(),403,"Forbidden","Content-Type: text/plain");
                else if(assets.TryGetValue(uri.AbsolutePath,out var bytes))
                {
                    var mime=uri.AbsolutePath.EndsWith(".js")?"text/javascript":uri.AbsolutePath.EndsWith(".css")?"text/css":"text/html";
                    e.Response=core.Environment.CreateWebResourceResponse(new MemoryStream(bytes,false),200,"OK",
                        "Content-Type: "+mime+"; charset=utf-8\r\nCache-Control: no-store\r\nX-Content-Type-Options: nosniff\r\n"+
                        "Content-Security-Policy: default-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline'; "+
                        "connect-src 'none'; img-src 'self'; font-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; form-action 'none'");
                }
                else e.Response=core.Environment.CreateWebResourceResponse(new MemoryStream(),404,"Not Found","Content-Type: text/plain");
            };
            core.Navigate(Origin);
        }
#if DEBUG
        catch(Exception error){
            Console.Error.WriteLine("TailD UI initialization: "+error.GetType().Name+" "+error.HResult);
#else
        catch(Exception){
#endif
            await FailAndClose();}
    }
    private async void Message(object? sender,CoreWebView2WebMessageReceivedEventArgs e)
    {
        if(e.Source!=Origin||disposingWindow||closingWindow)return;
        long id=0;bool admitted=false;OwnerLane lane=OwnerLane.Analytics;
        try
        {
            if(Encoding.UTF8.GetByteCount(e.WebMessageAsJson)>65536)throw new InvalidDataException();
            using var document=JsonDocument.Parse(e.WebMessageAsJson,new JsonDocumentOptions{MaxDepth=24});
            var root=document.RootElement;
            var properties=root.EnumerateObject().Select(p=>p.Name).ToArray();
            if(properties.Length!=3||properties.Distinct().Count()!=3||!properties.Order().SequenceEqual(new[]{"body","id","op"}))
                throw new InvalidDataException();
            id=root.GetProperty("id").GetInt64();var op=root.GetProperty("op").GetString()!;
            var body=root.GetProperty("body");if(body.ValueKind!=JsonValueKind.Object)throw new InvalidDataException();
            lane=OwnerBridge.LaneFor(op);
            admitted=Interlocked.Increment(ref active[(int)lane])<=(lane==OwnerLane.Analytics?4:2);
            if(!admitted){Interlocked.Decrement(ref active[(int)lane]);throw new BridgeError("backpressure");}
            if(op=="shutdown"){closingWindow=true;await DrainControls();}
            JsonElement data;
#if DEBUG
            // Owned validation captures the real zoomed WebView surface. CDP
            // clips at CSS coordinates when native WebView2 zoom is enabled;
            // desktop rectangle captures can instead contain another window.
            if(op=="validation-capture"&&!body.EnumerateObject().Any()){
                using var png=new MemoryStream();
                await view.CoreWebView2.CapturePreviewAsync(CoreWebView2CapturePreviewImageFormat.Png,png);
                data=JsonSerializer.SerializeToElement(new{png=Convert.ToBase64String(png.ToArray())});
            }else
#endif
            data=op=="taildrop-open-downloads"?OpenDownloads(body):op=="open-product-link"?await OpenProductLink(body):op is "export-query" or "app-dns-export"?await Export(body,op):await
                (lane switch {OwnerLane.Device=>settingsBridge,OwnerLane.Policy=>policyBridge,OwnerLane.Recent=>recentBridge,_=>bridge}).Request(op,body,partial=>{
                if(!view.IsDisposed&&!disposingWindow)view.CoreWebView2.PostWebMessageAsJson(JsonSerializer.Serialize(new{id,ok=true,progress=true,data=partial}));
            });
            view.CoreWebView2.PostWebMessageAsJson(JsonSerializer.Serialize(new{id,ok=true,data}));
            if(op=="shutdown"){disposingWindow=true;Close();}
        }
        catch(Exception error){if(!view.IsDisposed)view.CoreWebView2.PostWebMessageAsJson(JsonSerializer.Serialize(new{
            id,ok=false,state=error is BridgeError known?known.State:error is InvalidDataException?"invalid-command":"unavailable"}));}
        finally{if(admitted)Interlocked.Decrement(ref active[(int)lane]);}
    }
    [DllImport("shell32.dll",CharSet=CharSet.Unicode,PreserveSig=true)]
    private static extern int SHGetKnownFolderPath(in Guid folder,uint flags,IntPtr token,out IntPtr path);
    private static JsonElement OpenDownloads(JsonElement body)
    {
        if(body.EnumerateObject().Any())throw new InvalidDataException();
        var folder=new Guid("374DE290-123F-4565-9164-39C4925E467B");IntPtr pointer=IntPtr.Zero;
        try{
            if(SHGetKnownFolderPath(in folder,0,IntPtr.Zero,out pointer)!=0)throw new IOException();
            var path=Marshal.PtrToStringUni(pointer);
            if(path==null||!Directory.Exists(path))throw new IOException();
            System.Diagnostics.Process.Start(new System.Diagnostics.ProcessStartInfo(path){UseShellExecute=true});
            return JsonSerializer.SerializeToElement(new{opened=true});
        }catch(Exception error)when(error is IOException or System.ComponentModel.Win32Exception or UnauthorizedAccessException){
            throw new BridgeError("taildrop-folder-unavailable");
        }finally{if(pointer!=IntPtr.Zero)Marshal.FreeCoTaskMem(pointer);}
    }
    private async Task<JsonElement> OpenProductLink(JsonElement body)
    {
        if(body.EnumerateObject().Count()!=1||!body.TryGetProperty("target",out var target))throw new InvalidDataException();
        if(target.GetString()=="admin"){
            var current=await settingsBridge.Request("connectivity-read",Empty);
            if(!current.GetProperty("show_admin").GetBoolean())throw new BridgeError("connectivity-denied");
        }
        var url=target.GetString() switch {
            "admin"=>"https://login.tailscale.com/admin/machines",
            "project"=>"https://github.com/Darkaxt/TailD",
            "releases"=>"https://github.com/Darkaxt/TailD/releases",
            "licenses"=>"https://github.com/Darkaxt/TailD/blob/main/desktop/NOTICE.md",
            _=>throw new InvalidDataException()};
        System.Diagnostics.Process.Start(new System.Diagnostics.ProcessStartInfo(url){UseShellExecute=true});
        return JsonSerializer.SerializeToElement(new{opened=true});
    }
    private async Task<JsonElement> Export(JsonElement body,string operation="export-query")
    {
        var format=body.GetProperty("format").GetString();
        if(format is not ("json" or "csv"))throw new InvalidDataException();
        using var dialog=new SaveFileDialog{Title="Export private TailD evidence",DefaultExt=format,
            AddExtension=true,OverwritePrompt=false,CheckPathExists=true,FileName="TailD-evidence."+format,
            Filter=format=="json"?"JSON evidence (*.json)|*.json":"CSV analytics (*.csv)|*.csv"};
        if(dialog.ShowDialog(this)!=DialogResult.OK)return JsonSerializer.SerializeToElement(new{cancelled=true});
        var path=Path.GetFullPath(dialog.FileName);
        if(File.Exists(path)||Directory.Exists(path))throw new BridgeError("invalid-export-destination");
        for(var directory=new DirectoryInfo(Path.GetDirectoryName(path)!);directory!=null;directory=directory.Parent)
            if((directory.Attributes&FileAttributes.ReparsePoint)!=0)throw new BridgeError("invalid-export-destination");
        // Fetch after explicit destination selection; a changed revision fails
        // before creating a file. Renderer never supplies or receives a path.
        var result=await bridge.Request(operation,body);
        var bytes=Encoding.UTF8.GetBytes(result.GetProperty("content").GetString()!);
        if(bytes.Length>6*1024*1024)throw new InvalidDataException();
        var sid=WindowsIdentity.GetCurrent().User!;
        var security=new FileSecurity();security.SetAccessRuleProtection(true,false);security.SetOwner(sid);
        foreach(var identity in new[]{sid,new SecurityIdentifier(WellKnownSidType.LocalSystemSid,null),
            new SecurityIdentifier(WellKnownSidType.BuiltinAdministratorsSid,null)})
            security.AddAccessRule(new FileSystemAccessRule(identity,FileSystemRights.FullControl,AccessControlType.Allow));
        bool created=false;
        try
        {
            using(var file=FileSystemAclExtensions.Create(new FileInfo(path),FileMode.CreateNew,FileSystemRights.Write,
                FileShare.None,4096,FileOptions.WriteThrough,security))
            {created=true;file.Write(bytes);file.Flush(true);}
        }
        catch{if(created)File.Delete(path);throw;}
        return JsonSerializer.SerializeToElement(new{saved=true,name=Path.GetFileName(path),
            revision=result.GetProperty("revision").GetInt64(),row_count=result.GetProperty("row_count").GetInt64(),
            coverage_incomplete=result.GetProperty("coverage_incomplete").GetBoolean()});
    }
    private Task DrainControls()=>Task.WhenAll(settingsBridge.Drain(),policyBridge.Drain(),recentBridge.Drain());
    // A slow collector (2026-12-05: 10 GB history) kept the hidden window alive
    // indefinitely, so the tray ignored every later click. Close is bounded.
    private static readonly TimeSpan CloseTimeout=TimeSpan.FromSeconds(3);
    private async Task Detach()
    {
        // Retitle first: launchers match the title, so a closing window is
        // never mistaken for an open one and resurrected.
        Text="TailD · Closing";
        async Task Notify(){await DrainControls();await bridge.Request("window-closed",Empty);}
        try{await Notify().WaitAsync(CloseTimeout);}
        catch(TimeoutException){DesktopLog.Write("collector did not acknowledge close within "+CloseTimeout.TotalSeconds+" s; exiting");}
        catch(Exception){ /* Broken pipe: runtime owns terminal/disabled cleanup. */ }
    }
    private async void ClosingWindow(object? sender,FormClosingEventArgs e)
    {
        if(disposingWindow)return;
        if(closingWindow){e.Cancel=true;return;}
        closingWindow=true;
        e.Cancel=true;Enabled=false;Hide();
        await Detach();
        disposingWindow=true;Close();
    }
    private async Task FailAndClose()
    {
        closingWindow=true;
        DesktopLog.Write("window initialization failed; closing");
        await Detach();
        disposingWindow=true;Close();
    }
    protected override void Dispose(bool disposing)
    {
        if(disposing){ReleaseUpdateStop();view.Dispose();settingsBridge.Dispose();policyBridge.Dispose();recentBridge.Dispose();bridge.Dispose();}
        base.Dispose(disposing);
    }
}
