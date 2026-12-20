using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Paramore.Brighter;
using Paramore.Brighter.Extensions.DependencyInjection;
using Paramore.Brighter.Policies.Attributes;

var host = Host.CreateApplicationBuilder();
host.Services.AddBrighter().AutoFromAssemblies();
var probeHandlers = host.Services
    .Where(d => d.ImplementationType?.Assembly == typeof(SyncOnly).Assembly
             && (typeof(IHandleRequests).IsAssignableFrom(d.ImplementationType) || typeof(IHandleRequestsAsync).IsAssignableFrom(d.ImplementationType)))
    .Select(d => d.ImplementationType!.Name).Distinct().OrderBy(n => n).ToList();
var app = host.Build();
await app.StartAsync();
var cp = app.Services.GetRequiredService<IAmACommandProcessor>();
Console.WriteLine($"HOST STARTED: {probeHandlers.Count} probe handlers registered: {string.Join(", ", probeHandlers)}");

async Task Case(string name, Func<Task> act)
{
    try { await act(); Console.WriteLine($"{name}: ok, handled={Seen.Count.Count}"); }
    catch (Exception e) { var inner = e.InnerException != null ? $" <- {e.InnerException.GetType().Name}: {Trunc(e.InnerException.Message)}" : ""; Console.WriteLine($"{name}: {e.GetType().Name}: {Trunc(e.Message)}{inner}"); }
    Seen.Clear();
}
static string Trunc(string s) => s.Length > 110 ? s[..110] : s;

await Case("1 control   Send, sync handler", () => { cp.Send(new SyncOnly()); return Task.CompletedTask; });
await Case("2 control   SendAsync, async handler", () => cp.SendAsync(new AsyncOnly()));
await Case("3 mix       Send, only an async handler", () => { cp.Send(new AsyncOnly2()); return Task.CompletedTask; });
await Case("4 mix       SendAsync, only a sync handler", () => cp.SendAsync(new SyncOnly2()));
await Case("5 mix       SendAsync, async handler + sync attribute", () => cp.SendAsync(new AsyncSyncAttr()));
await Case("6 mix       Send, sync handler + async attribute", () => { cp.Send(new SyncAsyncAttr()); return Task.CompletedTask; });
await Case("7 control   SendAsync, async handler + async attribute", () => cp.SendAsync(new AsyncAsyncAttr()));
await Case("8 control   Send, sync handler + sync attribute", () => { cp.Send(new SyncSyncAttr()); return Task.CompletedTask; });
await app.StopAsync();
Console.WriteLine("HOST STOPPED");

static class Seen { public static List<string> Count = new(); public static void Clear() => Count.Clear(); }
public class SyncOnly() : Command(Id.Random());   public class SyncOnlyH : RequestHandler<SyncOnly> { public override SyncOnly Handle(SyncOnly c) { Seen.Count.Add("x"); return base.Handle(c); } }
public class AsyncOnly() : Command(Id.Random());  public class AsyncOnlyH : RequestHandlerAsync<AsyncOnly> { public override async Task<AsyncOnly> HandleAsync(AsyncOnly c, CancellationToken t = default) { Seen.Count.Add("x"); return await base.HandleAsync(c, t); } }
public class AsyncOnly2() : Command(Id.Random()); public class AsyncOnly2H : RequestHandlerAsync<AsyncOnly2> { public override async Task<AsyncOnly2> HandleAsync(AsyncOnly2 c, CancellationToken t = default) { Seen.Count.Add("x"); return await base.HandleAsync(c, t); } }
public class SyncOnly2() : Command(Id.Random());  public class SyncOnly2H : RequestHandler<SyncOnly2> { public override SyncOnly2 Handle(SyncOnly2 c) { Seen.Count.Add("x"); return base.Handle(c); } }
public class AsyncSyncAttr() : Command(Id.Random()); public class AsyncSyncAttrH : RequestHandlerAsync<AsyncSyncAttr> { [TimeoutPolicy(milliseconds: 5000, step: 1)] public override async Task<AsyncSyncAttr> HandleAsync(AsyncSyncAttr c, CancellationToken t = default) { Seen.Count.Add("x"); return await base.HandleAsync(c, t); } }
public class SyncAsyncAttr() : Command(Id.Random()); public class SyncAsyncAttrH : RequestHandler<SyncAsyncAttr> { [Paramore.Brighter.Logging.Attributes.RequestLoggingAsync(1, HandlerTiming.Before)] public override SyncAsyncAttr Handle(SyncAsyncAttr c) { Seen.Count.Add("x"); return base.Handle(c); } }
public class AsyncAsyncAttr() : Command(Id.Random()); public class AsyncAsyncAttrH : RequestHandlerAsync<AsyncAsyncAttr> { [Paramore.Brighter.Logging.Attributes.RequestLoggingAsync(1, HandlerTiming.Before)] public override async Task<AsyncAsyncAttr> HandleAsync(AsyncAsyncAttr c, CancellationToken t = default) { Seen.Count.Add("x"); return await base.HandleAsync(c, t); } }
public class SyncSyncAttr() : Command(Id.Random()); public class SyncSyncAttrH : RequestHandler<SyncSyncAttr> { [Paramore.Brighter.Logging.Attributes.RequestLogging(1, HandlerTiming.Before)] public override SyncSyncAttr Handle(SyncSyncAttr c) { Seen.Count.Add("x"); return base.Handle(c); } }
