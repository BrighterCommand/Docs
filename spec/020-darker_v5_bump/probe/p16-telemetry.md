# P16 — telemetry at 5.0.0, run with an in-memory exporter and controls

**Results for task 4.6 (`DarkerTelemetry.md`):**

- **Names, as emitted.** One `ActivitySource` and one `Meter`, both **`paramore.darker`** (source version `5.0.0.0`; the meter has no
  version). A query span is **`"<Type.Name> query"`**, kind **`Internal`**; a `[QueryDbSpanAttributeAsync]` step adds a child span
  **`"<operation> <dbName> <dbTable>"`**, kind **`Client`**. Tags and events are listed in § *Reading* (1), verbatim from the run.
- **Metrics**: `paramore.darker.query.duration` (histogram, unit `s`), `db.client.operation.duration` (histogram, unit `s`) and
  `paramore.darker.cache.requests` (counter, no unit). The histograms use OpenTelemetry's **default bucket bounds
  `[0, 5, 10, 25, … 10000]`**, which were chosen for milliseconds, so every query in the run went into the `(0, 5]` bucket.
- **(a) Without `AddDarkerInstrumentation()` no Darker span or metric is exported.** `AddSource("paramore.darker")` on its own exports
  nothing either, because no `IAmADarkerTracer` gets registered.
- **(b) Order matters, and gets it wrong without telling you.** With `WithTracing` before `WithMetrics` the spans are exported and **no
  Darker metric is**. With `WithMetrics` first, both are exported. Metrics also need Darker instrumentation on **both** builders.
- **(c) The sampler drops Darker spans when the parent activity is not recorded.** In an ASP.NET Core host without
  `AddAspNetCoreInstrumentation()`, a request produced **0 spans and 0 metrics**. With it, the run exported 3 spans
  (server → query → db) and both histograms. `SetSampler(new AlwaysOnSampler())` also brings the spans back, but their parent is never
  exported.
- **(d) A missing decorator registration.** If `QueryDbSpanDecoratorAsync<,>` is not registered, `ValidatePipelines()` stops the host
  with `PipelineValidationException` (`[DecoratorResolvable]`). Without validation, the decorated query throws `ConfigurationException`
  each time it runs, and the error is recorded on its query span. Registering the decorator is the control: the host starts and the
  db span is exported.
- **ADR 0018's wiring snippet (`Sdk.CreateTracerProviderBuilder()…`) exports nothing** next to `services.AddDarker()`. Where the ADR and
  the run disagree is listed in § *ADR against run*.

**Task:** 4.3 (`design.md` § 8.3 Step 5; obligation 10). **Run:** 2026-12-25 at Docs `f69fa52`, `PATH=/usr/local/share/dotnet:$PATH`,
.NET SDK 9.0.100 (`global.json`, `{ "sdk": { "version": "9.0.100", "rollForward": "latestFeature" } }`), both under the session
scratchpad, `PackageReference` only (no `ProjectReference` into `../Darker`). `dotnet list package`:

- `p16/` (console, `net9.0`) has `Paramore.Darker` 5.0.0, `Paramore.Darker.Extensions.DependencyInjection` 5.0.0,
  `Paramore.Darker.Extensions.Diagnostics` 5.0.0, `Paramore.Darker.Caching` 5.0.0 (for the cache counter only),
  `OpenTelemetry.Extensions.Hosting` 1.20.1, `OpenTelemetry.Exporter.InMemory` 1.20.1 and `Microsoft.Extensions.Hosting` 9.0.0.
- `p16web/` (`Microsoft.NET.Sdk.Web`, `net9.0`) has `Paramore.Darker.Extensions.DependencyInjection`,
  `Paramore.Darker.Extensions.Diagnostics` (5.0.0), `OpenTelemetry.Extensions.Hosting`, `OpenTelemetry.Exporter.InMemory` and
  `OpenTelemetry.Instrumentation.AspNetCore` (1.20.1).

Version 1.20.1 is what Darker pins centrally at the tag (`git -C ../Darker show 5.0.0:Directory.Packages.props`: `OpenTelemetry`,
`…Exporter.InMemory` and `…Extensions.Hosting` are all 1.20.1), and every package restored. `Paramore.Darker.Extensions.Diagnostics`
5.0.0's nuspec depends on `Paramore.Darker 5.0.0` and **`OpenTelemetry 1.20.1`**, not on `OpenTelemetry.Extensions.Hosting`. So a
reader who calls `services.AddOpenTelemetry()` has to add the hosting package themselves. Each probe was run twice, and the two outputs
were identical apart from span, trace and instance IDs (`diff` of the scenario, span-count and metric-count lines → identical).

Source was read only at the tag (`1c259a2`), with `git -C ../Darker show 5.0.0:<path>`, and only these files:

- `src/Paramore.Darker.Extensions.Diagnostics/*`
- `src/Paramore.Darker/Observability/*`
- `QueryProcessor.cs`
- `PipelineValidationExtensions.cs`
- `docs/adr/0017-query-tracing-and-database-spans.md`
- `docs/adr/0018-metrics-from-query-traces.md`

## The source at the tag

- `DarkerTracerBuilderExtensions.AddDarkerInstrumentation(this TracerProviderBuilder)` does three things:
  - It creates a `DarkerTracer` and registers it with `ConfigureServices(s => s.TryAddSingleton<IAmADarkerTracer>(tracer))`.
  - It calls `AddSource(tracer.ActivitySource.Name)`.
  - In a second `ConfigureServices`, it calls `AddProcessor(sp => new DarkerMetricsFromTracesProcessor(…))`, but **only if**
    `services.Any(sd => sd.ServiceType == typeof(IAmADarkerQueryMeter))` and the same holds for `IAmADarkerDbMeter`. That test reads the
    collection at the moment the callback runs, which is why order matters in (b).
- `DarkerMetricsBuilderExtensions.AddDarkerInstrumentation(this MeterProviderBuilder, bool emitCacheMetrics = true)` registers
  `QueryMeter` and `DbMeter` with `TryAddSingleton`. It registers `CacheMeter`, or `NoOpCacheMeter` when `emitCacheMetrics` is false.
  Then it calls `AddMeter("paramore.darker")`.
- `AddDarker`'s processor factory calls `provider.GetService<IAmADarkerTracer>()` and passes the result to `QueryProcessor`, along with
  `DarkerOptions.InstrumentationOptions` (default `InstrumentationOptions.All`). With no tracer registered, no span is created.
- `DarkerTracer.CreateQuerySpan` does the following:
  - It returns `null` if the source has no listener.
  - Otherwise it calls `StartActivity($"{query.GetType().Name} query", ActivityKind.Internal, parentActivity?.Id)`. With no explicit
    parent, `StartActivity` uses the ambient `Activity.Current`, which is how a request activity becomes the parent in (c).
  - With `QueryInformation` it sets `paramore.darker.queryid` (only when the query derives from `Query<TResult>`),
    `paramore.darker.querytype` (`GetType().FullName`) and `paramore.darker.operation` = `"query"`.
  - With `QueryBody` it sets `paramore.darker.query_body`, the query serialised to JSON.
  - With `QueryContext` it copies every `Bag` entry whose key starts with `spancontext.`.
- `CreateDbSpan` names the span `"{op} {db} {table}"` (or `"{op} {db}"` when there is no table), kind `Client`. With
  `DatabaseInformation` it sets `db.system`, `db.name` and `db.operation`, plus `db.sql.table`, `server.address`, `db.statement` and
  `db.user` when each is present. `DbSystem.Other` maps to `"other_sql"` (`DbSystem.cs`).
- `WriteQueryEvent` adds one event per pipeline step, named after the step's `GetType().Name`, with `paramore.darker.handlername`,
  `paramore.darker.handlertype` (`"sync"`/`"async"`) and `paramore.darker.is_sink`.
- `AddExceptionToSpan` sets the status to `Error`, calls `Activity.AddException` (the OTel `exception` event) and sets `error.type`
  to the exception's `GetType().Name`. `EndSpan` sets the status to `Ok` if it is still `Unset`.
- The meters, from `QueryMeter.cs`, `DbMeter.cs` and `CacheMeter.cs`, all use `IMeterFactory.Create("paramore.darker")`:

  | Instrument | Kind | Unit | Recorded value | Allowed tags | Service attributes |
  |---|---|---|---|---|---|
  | `paramore.darker.query.duration` | `Histogram<double>` | `"s"` | `activity.Duration.TotalSeconds` | `paramore.darker.querytype`, `paramore.darker.operation`, `error.type` | added from the resource: `service.name`, `service.version`, `service.instance.id`, `service.namespace` |
  | `db.client.operation.duration` | `Histogram<double>` | `"s"` | the same | `db.system`, `db.name`, `db.operation`, `db.sql.table`, `db.collection.name`, `server.address`, `error.type` | the same |
  | `paramore.darker.cache.requests` | `Counter<long>` | none | 1 per span that has `paramore.darker.cache.outcome` | `paramore.darker.querytype`, `paramore.darker.cache.outcome` | the same |

  No instrument passes bucket advice, so the SDK's default boundaries apply.
- `DarkerMetricsFromTracesProcessor.OnEnd` filters on the source name. It sends an `Internal` span to the query and cache meters and a
  `Client` span to the db meter. Being a processor, it sees only spans the sampler recorded.
- `QueryDbSpanAttributeAsync(int step, DbSystem system, string dbName, string dbTable, string operation)`, in
  `Paramore.Darker.Observability.Attributes`, has decorator type `QueryDbSpanDecoratorAsync<,>`, in
  `Paramore.Darker.Observability.Handlers`. `git -C ../Darker grep -n 'QueryDbSpanDecorator' 5.0.0 -- src` finds only the attribute
  and decorator files, so **no package call registers the decorator** (the p15 pattern).

## Method

Each scenario in `p16/` builds a new host:

1. `Host.CreateApplicationBuilder()`, then `Logging.ClearProviders()`.
2. `AddDarker()` with explicit `AddAsyncHandlers`/`AddHandlers`, then whatever the scenario names: `RegisterDecorator(typeof(QueryDbSpanDecoratorAsync<,>))`, `ValidatePipelines(…)`, `AddHybridCache()` + `AddCaching()`.
3. `services.AddOpenTelemetry().ConfigureResource(r => r.AddService("p16"))`, then `WithMetrics(m => [AddDarkerInstrumentation()] .AddInMemoryExporter(List<MetricSnapshot>))` and `WithTracing(t => [AddDarkerInstrumentation()] .AddInMemoryExporter(List<Activity>))`, in the order the scenario names.
4. `StartAsync()`, then the queries. `TracerProvider.ForceFlush()` and `MeterProvider.ForceFlush()` run before `StopAsync()`.

The output prints every exported span (name, kind, source and version, status, parent, `TagObjects`, events with their tags; stack
traces elided) and the last snapshot of each metric stream (name, meter, type, unit, description, each point's tags, count and sum,
every bucket bound, and the non-empty buckets).

The standard workload is four queries:

- `GetOrder : Query<string>` with `[QueryDbSpanAttributeAsync(1, DbSystem.PostgreSql, "shop", "orders", "select")]` and a 20 ms delay
- `GetCustomer : IQuery<string>`, executed with a `QueryContext` whose `Bag` holds `spancontext.tenant` and `not.a.spancontext`
- `GetBrokenOrder : Query<string>`, with the same db step and a handler that throws
- `GetTotal`, run with sync `Execute`

All the queries are in namespace `Shop.Orders`. In `p16web/`, a `WebApplication` on `http://127.0.0.1:0` maps `GET /orders/{id}` to a
`[QueryDbSpanAttributeAsync]` handler, called once with `HttpClient`. The endpoint prints `Activity.Current`.

| Item | Case | Control |
|---|---|---|
| (1) names, as emitted | metrics, then tracing, both with `AddDarkerInstrumentation()`, decorator registered | — (it is the known-present case for (a)–(d)) |
| (a) instrumentation | — | a: no `AddDarkerInstrumentation()` on either builder; a2: `AddSource("paramore.darker")` alone |
| (b) ordering | b: `WithTracing` before `WithMetrics`; b2: tracing only; b3: metrics only | (1): `WithMetrics` first |
| (c) sampling | c1 (web): no `AddAspNetCoreInstrumentation()`, default logging; c-console: an ambient `new Activity(…)` with `ActivityTraceFlags.None` | c2 (web): with it; c-console control: the same parent, `Recorded`; c3: `AlwaysOnSampler`; c4: logging providers cleared |
| (d) decorator | d: attribute, decorator not registered, no validation; d1b: `ValidatePipelines(throwOnError: false)`; d2: `ValidatePipelines()` | d3: decorator registered + `ValidatePipelines()` |
| (e) cache counter | `[CacheableQueryAttributeAsync(1, 60)]`, `GetPrice(1)` ×2, `GetPrice(2)` | e2: `AddDarkerInstrumentation(emitCacheMetrics: false)` |
| (f) ADR 0018 wiring | `Sdk.CreateMeterProviderBuilder()…Build()`, `Sdk.CreateTracerProviderBuilder()…Build()`, `new ServiceCollection().AddDarker()` | (1) |

## Output (verbatim, `p16/run.txt`; scratch path shortened to `<scratch>/`)

```text
== (1) case: WithMetrics(AddDarkerInstrumentation) then WithTracing(AddDarkerInstrumentation), decorator registered
    host started; IAmADarkerTracer registered in app container: True
    GetOrder(7) -> order 7
    GetCustomer(ada, bag) -> customer ada
    GetBrokenOrder -> threw System.InvalidOperationException: orders table is locked
    GetTotal (sync Execute) -> 42
    exported spans: 6
    - name="select shop orders" kind=Client source=paramore.darker v5.0.0.0 status=Ok parent="GetOrder query"
        tag db.system = "postgresql"
        tag db.name = "shop"
        tag db.operation = "select"
        tag db.sql.table = "orders"
    - name="GetOrder query" kind=Internal source=paramore.darker v5.0.0.0 status=Ok parent=none (root)
        tag paramore.darker.queryid = "7a6d7e80-8c51-486e-be25-3bc7321bcd26"
        tag paramore.darker.querytype = "Shop.Orders.GetOrder"
        tag paramore.darker.operation = "query"
        tag paramore.darker.query_body = "{"OrderId":7,"Id":"7a6d7e80-8c51-486e-be25-3bc7321bcd26"}"
        event "QueryDbSpanDecoratorAsync`2" { paramore.darker.handlername="QueryDbSpanDecoratorAsync`2", paramore.darker.handlertype="async", paramore.darker.is_sink=false }
        event "GetOrderHandler" { paramore.darker.handlername="GetOrderHandler", paramore.darker.handlertype="async", paramore.darker.is_sink=true }
    - name="GetCustomer query" kind=Internal source=paramore.darker v5.0.0.0 status=Ok parent=none (root)
        tag paramore.darker.querytype = "Shop.Orders.GetCustomer"
        tag paramore.darker.operation = "query"
        tag paramore.darker.query_body = "{"Name":"ada"}"
        tag spancontext.tenant = "acme"
        event "GetCustomerHandler" { paramore.darker.handlername="GetCustomerHandler", paramore.darker.handlertype="async", paramore.darker.is_sink=true }
    - name="select shop orders" kind=Client source=paramore.darker v5.0.0.0 status=Error parent="GetBrokenOrder query"
        tag db.system = "postgresql"
        tag db.name = "shop"
        tag db.operation = "select"
        tag db.sql.table = "orders"
        tag error.type = "InvalidOperationException"
        event "exception" { exception.message="orders table is locked", exception.stacktrace=<stack>, exception.type="System.InvalidOperationException" }
    - name="GetBrokenOrder query" kind=Internal source=paramore.darker v5.0.0.0 status=Error parent=none (root)
        tag paramore.darker.queryid = "bfc5c862-955c-4755-82e3-1103ba2eab6b"
        tag paramore.darker.querytype = "Shop.Orders.GetBrokenOrder"
        tag paramore.darker.operation = "query"
        tag paramore.darker.query_body = "{"Id":"bfc5c862-955c-4755-82e3-1103ba2eab6b"}"
        tag error.type = "InvalidOperationException"
        event "QueryDbSpanDecoratorAsync`2" { paramore.darker.handlername="QueryDbSpanDecoratorAsync`2", paramore.darker.handlertype="async", paramore.darker.is_sink=false }
        event "GetBrokenOrderHandler" { paramore.darker.handlername="GetBrokenOrderHandler", paramore.darker.handlertype="async", paramore.darker.is_sink=true }
        event "exception" { exception.message="orders table is locked", exception.stacktrace=<stack>, exception.type="System.InvalidOperationException" }
    - name="GetTotal query" kind=Internal source=paramore.darker v5.0.0.0 status=Ok parent=none (root)
        tag paramore.darker.querytype = "Shop.Orders.GetTotal"
        tag paramore.darker.operation = "query"
        tag paramore.darker.query_body = "{}"
        event "GetTotalHandler" { paramore.darker.handlername="GetTotalHandler", paramore.darker.handlertype="sync", paramore.darker.is_sink=true }
    exported metric streams: 2 [paramore.darker.query.duration, db.client.operation.duration]
    - name=paramore.darker.query.duration meter=paramore.darker v type=Histogram unit="s" description="Duration of Darker query executions."
        point { paramore.darker.operation="query", paramore.darker.querytype="Shop.Orders.GetOrder", service.instance.id="f9a7eb52-6e50-42f4-8313-7e54dd9e642e", service.name="p16" } count=1 sum=0.060955s
          bounds [0, 5, 10, 25, 50, 75, 100, 250, 500, 750, 1000, 2500, 5000, 7500, 10000, +Inf]; non-empty buckets (≤5):1
        point { paramore.darker.operation="query", paramore.darker.querytype="Shop.Orders.GetCustomer", service.instance.id="f9a7eb52-6e50-42f4-8313-7e54dd9e642e", service.name="p16" } count=1 sum=0.000743s
          bounds [0, 5, 10, 25, 50, 75, 100, 250, 500, 750, 1000, 2500, 5000, 7500, 10000, +Inf]; non-empty buckets (≤5):1
        point { error.type="InvalidOperationException", paramore.darker.operation="query", paramore.darker.querytype="Shop.Orders.GetBrokenOrder", service.instance.id="f9a7eb52-6e50-42f4-8313-7e54dd9e642e", service.name="p16" } count=1 sum=0.007566s
          bounds [0, 5, 10, 25, 50, 75, 100, 250, 500, 750, 1000, 2500, 5000, 7500, 10000, +Inf]; non-empty buckets (≤5):1
        point { paramore.darker.operation="query", paramore.darker.querytype="Shop.Orders.GetTotal", service.instance.id="f9a7eb52-6e50-42f4-8313-7e54dd9e642e", service.name="p16" } count=1 sum=0.001247s
          bounds [0, 5, 10, 25, 50, 75, 100, 250, 500, 750, 1000, 2500, 5000, 7500, 10000, +Inf]; non-empty buckets (≤5):1
    - name=db.client.operation.duration meter=paramore.darker v type=Histogram unit="s" description="Duration of database client operations."
        point { db.name="shop", db.operation="select", db.sql.table="orders", db.system="postgresql", service.instance.id="f9a7eb52-6e50-42f4-8313-7e54dd9e642e", service.name="p16" } count=1 sum=0.02289s
          bounds [0, 5, 10, 25, 50, 75, 100, 250, 500, 750, 1000, 2500, 5000, 7500, 10000, +Inf]; non-empty buckets (≤5):1
        point { db.name="shop", db.operation="select", db.sql.table="orders", db.system="postgresql", error.type="InvalidOperationException", service.instance.id="f9a7eb52-6e50-42f4-8313-7e54dd9e642e", service.name="p16" } count=1 sum=0.007034s
          bounds [0, 5, 10, 25, 50, 75, 100, 250, 500, 750, 1000, 2500, 5000, 7500, 10000, +Inf]; non-empty buckets (≤5):1
== (a) control: no AddDarkerInstrumentation on either builder (in-memory exporters still attached)
    host started; IAmADarkerTracer registered in app container: False
    GetOrder(7) -> order 7
    GetCustomer(ada, bag) -> customer ada
    GetBrokenOrder -> threw System.InvalidOperationException: orders table is locked
    GetTotal (sync Execute) -> 42
    exported spans: 0
    exported metric streams: 0 []
== (a2) control: tracing AddSource("paramore.darker") without AddDarkerInstrumentation
    host started; IAmADarkerTracer registered in app container: False
    GetOrder(7) -> order 7
    GetCustomer(ada, bag) -> customer ada
    GetBrokenOrder -> threw System.InvalidOperationException: orders table is locked
    GetTotal (sync Execute) -> 42
    exported spans: 0
    exported metric streams: 0 []
== (b) ordering: WithTracing(AddDarkerInstrumentation) BEFORE WithMetrics(AddDarkerInstrumentation)
    host started; IAmADarkerTracer registered in app container: True
    GetOrder(7) -> order 7
    GetCustomer(ada, bag) -> customer ada
    GetBrokenOrder -> threw System.InvalidOperationException: orders table is locked
    GetTotal (sync Execute) -> 42
    exported spans: 6 [select shop orders, GetOrder query, GetCustomer query, select shop orders, GetBrokenOrder query, GetTotal query]
    exported metric streams: 0 []
== (b2) tracing only (no WithMetrics Darker instrumentation)
    host started; IAmADarkerTracer registered in app container: True
    GetOrder(7) -> order 7
    GetCustomer(ada, bag) -> customer ada
    GetBrokenOrder -> threw System.InvalidOperationException: orders table is locked
    GetTotal (sync Execute) -> 42
    exported spans: 6 [select shop orders, GetOrder query, GetCustomer query, select shop orders, GetBrokenOrder query, GetTotal query]
    exported metric streams: 0 []
== (b3) metrics only (no WithTracing Darker instrumentation)
    host started; IAmADarkerTracer registered in app container: False
    GetOrder(7) -> order 7
    GetCustomer(ada, bag) -> customer ada
    GetBrokenOrder -> threw System.InvalidOperationException: orders table is locked
    GetTotal (sync Execute) -> 42
    exported spans: 0
    exported metric streams: 0 []
== (c-console) sampler: an unrecorded ambient parent Activity (ActivityTraceFlags.None) around the query
    host started; IAmADarkerTracer registered in app container: True
    parent Recorded=False IsAllDataRequested=True
    GetOrder(1) -> order 1
    exported spans: 0 []
    exported metric streams: 0 []
== (c-console control) the same parent, ActivityTraceFlags.Recorded
    host started; IAmADarkerTracer registered in app container: True
    parent Recorded=True
    GetOrder(1) -> order 1
    exported spans: 2 [select shop orders parent=54f6c965394120c5, GetOrder query parent=1ffd550554f7459c]
== (d) [QueryDbSpanAttributeAsync] used, QueryDbSpanDecoratorAsync<,> NOT registered, no ValidatePipelines (so ValidateAll has no validators registered)
    host started; IAmADarkerTracer registered in app container: True
    GetOrder(7) -> threw Paramore.Darker.Exceptions.ConfigurationException: Decorator could not be created for type: Paramore.Darker.Observability.Handlers.QueryDbSpanDecoratorAsync`2[[Paramore.Darker.IQuery`1[[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]], Paramore.Darker, Version=5.0.0.0, Culture=neutral, PublicKeyToken=09af6282c6107b3e],[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]]. Ensure it is registered in the decorator registry.
    GetCustomer (no attribute) -> customer ada
    [d ValidateAll] ValidateAll: 0 errors, 0 warnings
    exported spans: 2
    - name="GetOrder query" kind=Internal source=paramore.darker v5.0.0.0 status=Error parent=none (root)
        tag paramore.darker.queryid = "7bfed12e-43c5-47e3-80b4-0ca3536e25a5"
        tag paramore.darker.querytype = "Shop.Orders.GetOrder"
        tag paramore.darker.operation = "query"
        tag paramore.darker.query_body = "{"OrderId":7,"Id":"7bfed12e-43c5-47e3-80b4-0ca3536e25a5"}"
        tag error.type = "ConfigurationException"
        event "exception" { exception.message="Decorator could not be created for type: Paramore.Darker.Observability.Handlers.QueryDbSpanDecoratorAsync`2[[Paramore.Darker.IQuery`1[[Syste…", exception.stacktrace=<stack>, exception.type="Paramore.Darker.Exceptions.ConfigurationException" }
    - name="GetCustomer query" kind=Internal source=paramore.darker v5.0.0.0 status=Ok parent=none (root)
        tag paramore.darker.querytype = "Shop.Orders.GetCustomer"
        tag paramore.darker.operation = "query"
        tag paramore.darker.query_body = "{"Name":"ada"}"
        event "GetCustomerHandler" { paramore.darker.handlername="GetCustomerHandler", paramore.darker.handlertype="async", paramore.darker.is_sink=true }
== (d1b) the same with ValidatePipelines(throwOnError: false)
    host started; IAmADarkerTracer registered in app container: True
    GetOrder(7) -> threw Paramore.Darker.Exceptions.ConfigurationException: Decorator could not be created for type: Paramore.Darker.Obs…
    [d1b ValidateAll] ValidateAll: 2 errors, 0 warnings
      ERROR [DecoratorResolvable] Handler 'GetOrderHandler': Handler 'GetOrderHandler' for query 'GetOrder' in the registry path 'Async' uses 'QueryDbSpanDecoratorAsync<,>', which is not registered. Register it with the container.
      ERROR [DecoratorResolvable] Handler 'GetBrokenOrderHandler': Handler 'GetBrokenOrderHandler' for query 'GetBrokenOrder' in the registry path 'Async' uses 'QueryDbSpanDecoratorAsync<,>', which is not registered. Register it with the container.
== (d2) the same with ValidatePipelines() (throwOnError default)
    host did NOT start: Paramore.Darker.PipelineValidation.PipelineValidationException: Pipeline validation failed with 2 error(s): | [DecoratorResolvable] Handler 'GetOrderHandler': Handler 'GetOrderHandler' for query 'GetOrder' in the registry path 'Async' uses 'QueryDbSpanDecoratorAsync<,>', which is not registered. Register it with the container. | [DecoratorResolvable] Handler 'GetBrokenOrderHandler': Handler 'GetBrokenOrderHandler' for query 'GetBrokenOrder' in the registry path 'Async' uses 'QueryDbSpanDecoratorAsync<,>', which is not registered. Register it with the container.
== (d3) control: decorator registered + ValidatePipelines()
    host started; IAmADarkerTracer registered in app container: True
    GetOrder(7) -> order 7
    [d3 ValidateAll] ValidateAll: 0 errors, 0 warnings
    exported spans: 2 [select shop orders, GetOrder query]
== (f) ADR 0018's wiring: Sdk.CreateMeterProviderBuilder()/Sdk.CreateTracerProviderBuilder() + AddDarkerInstrumentation, beside services.AddDarker() in a plain ServiceCollection
    IAmADarkerTracer in app container: False
    GetCustomer -> customer ada
    exported spans: 0
    exported metric streams: 0 []
== (e) cache counter: [CacheableQueryAttributeAsync] GetPrice(1) twice, GetPrice(2) once
    host started; IAmADarkerTracer registered in app container: True
    three GetPrice calls done
    exported spans: 3
    - name="GetPrice query" kind=Internal source=paramore.darker v5.0.0.0 status=Ok parent=none (root)
        tag paramore.darker.querytype = "Shop.Orders.GetPrice"
        tag paramore.darker.operation = "query"
        tag paramore.darker.query_body = "{"Sku":1}"
        tag paramore.darker.cache.outcome = "miss"
        event "CacheableQueryDecoratorAsync`2" { paramore.darker.handlername="CacheableQueryDecoratorAsync`2", paramore.darker.handlertype="async", paramore.darker.is_sink=false }
        event "GetPriceHandler" { paramore.darker.handlername="GetPriceHandler", paramore.darker.handlertype="async", paramore.darker.is_sink=true }
    - name="GetPrice query" kind=Internal source=paramore.darker v5.0.0.0 status=Ok parent=none (root)
        tag paramore.darker.querytype = "Shop.Orders.GetPrice"
        tag paramore.darker.operation = "query"
        tag paramore.darker.query_body = "{"Sku":1}"
        tag paramore.darker.cache.outcome = "hit"
        event "CacheableQueryDecoratorAsync`2" { paramore.darker.handlername="CacheableQueryDecoratorAsync`2", paramore.darker.handlertype="async", paramore.darker.is_sink=false }
    - name="GetPrice query" kind=Internal source=paramore.darker v5.0.0.0 status=Ok parent=none (root)
        tag paramore.darker.querytype = "Shop.Orders.GetPrice"
        tag paramore.darker.operation = "query"
        tag paramore.darker.query_body = "{"Sku":2}"
        tag paramore.darker.cache.outcome = "miss"
        event "CacheableQueryDecoratorAsync`2" { paramore.darker.handlername="CacheableQueryDecoratorAsync`2", paramore.darker.handlertype="async", paramore.darker.is_sink=false }
        event "GetPriceHandler" { paramore.darker.handlername="GetPriceHandler", paramore.darker.handlertype="async", paramore.darker.is_sink=true }
    exported metric streams: 2 [paramore.darker.query.duration, paramore.darker.cache.requests]
    - name=paramore.darker.query.duration meter=paramore.darker v type=Histogram unit="s" description="Duration of Darker query executions."
        point { paramore.darker.operation="query", paramore.darker.querytype="Shop.Orders.GetPrice", service.instance.id="f9a7eb52-6e50-42f4-8313-7e54dd9e642e", service.name="p16" } count=3 sum=0.013826s
          bounds [0, 5, 10, 25, 50, 75, 100, 250, 500, 750, 1000, 2500, 5000, 7500, 10000, +Inf]; non-empty buckets (≤5):3
    - name=paramore.darker.cache.requests meter=paramore.darker v type=LongSum unit="" description="Number of cache lookups performed by Darker."
        point { paramore.darker.cache.outcome="miss", paramore.darker.querytype="Shop.Orders.GetPrice", service.instance.id="f9a7eb52-6e50-42f4-8313-7e54dd9e642e", service.name="p16" } value=2
        point { paramore.darker.cache.outcome="hit", paramore.darker.querytype="Shop.Orders.GetPrice", service.instance.id="f9a7eb52-6e50-42f4-8313-7e54dd9e642e", service.name="p16" } value=1
== (e2) control: AddDarkerInstrumentation(emitCacheMetrics: false)
    host started; IAmADarkerTracer registered in app container: True
    three GetPrice calls done
    exported spans: 3
    exported metric streams: 1 [paramore.darker.query.duration]
    - name=paramore.darker.query.duration meter=paramore.darker v type=Histogram unit="s" description="Duration of Darker query executions."
        point { paramore.darker.operation="query", paramore.darker.querytype="Shop.Orders.GetPrice", service.instance.id="f9a7eb52-6e50-42f4-8313-7e54dd9e642e", service.name="p16" } count=3 sum=0.000604s
          bounds [0, 5, 10, 25, 50, 75, 100, 250, 500, 750, 1000, 2500, 5000, 7500, 10000, +Inf]; non-empty buckets (≤5):3
```

## Output (verbatim, `p16web/run.txt`)

```text
  [c1 no AddAspNetCoreInstrumentation, default sampler, default logging (Warning+)] GET /orders/7 -> order 7
      in endpoint: Activity.Current="Microsoft.AspNetCore.Hosting.HttpRequestIn" source="" Recorded=False IsAllDataRequested=True
      exported spans: 0
      exported metric streams: 0 []
  [c2 control: AddAspNetCoreInstrumentation, default sampler] GET /orders/7 -> order 7
      in endpoint: Activity.Current="Microsoft.AspNetCore.Hosting.HttpRequestIn" source="Microsoft.AspNetCore" Recorded=True IsAllDataRequested=True
      exported spans: 3
        - "select shop orders" kind=Client source=paramore.darker parent="GetOrder query"
        - "GetOrder query" kind=Internal source=paramore.darker parent="GET /orders/{id:int}"
        - "GET /orders/{id:int}" kind=Server source=Microsoft.AspNetCore parent=none
      exported metric streams: 2 [paramore.darker.query.duration, db.client.operation.duration]
  [c3 no AddAspNetCoreInstrumentation, SetSampler(AlwaysOnSampler)] GET /orders/7 -> order 7
      in endpoint: Activity.Current="Microsoft.AspNetCore.Hosting.HttpRequestIn" source="" Recorded=False IsAllDataRequested=True
      exported spans: 2
        - "select shop orders" kind=Client source=paramore.darker parent="GetOrder query"
        - "GetOrder query" kind=Internal source=paramore.darker parent=unexported d8f2646e0bebfc14
      exported metric streams: 2 [paramore.darker.query.duration, db.client.operation.duration]
  [c4 no AddAspNetCoreInstrumentation, default sampler, Logging.ClearProviders()] GET /orders/7 -> order 7
      in endpoint: Activity.Current=null
      exported spans: 2
        - "select shop orders" kind=Client source=paramore.darker parent="GetOrder query"
        - "GetOrder query" kind=Internal source=paramore.darker parent=none
      exported metric streams: 2 [paramore.darker.query.duration, db.client.operation.duration]
```

## Reading

### (1) What a query emits

**Query span**, one per `Execute`/`ExecuteAsync`:

- name **`"GetOrder query"`**. This is `Type.Name` plus `" query"`, with no namespace.
- kind **`Internal`**, source `paramore.darker` `5.0.0.0`.
- status `Ok`, or `Error` when the query throws.
- a root span when there is no ambient activity; otherwise a child of that activity (c2: parent `"GET /orders/{id:int}"`).

Its tags, in the order emitted:

| Tag | Value in the run | When |
|---|---|---|
| `paramore.darker.queryid` | a GUID | only for `Query<TResult>` subclasses (`GetOrder`, `GetBrokenOrder`); absent on the plain `IQuery<T>` `GetCustomer` and `GetTotal` |
| `paramore.darker.querytype` | `"Shop.Orders.GetOrder"` | always; the **full** name |
| `paramore.darker.operation` | `"query"` | always, sync and async alike |
| `paramore.darker.query_body` | `"{"OrderId":7,"Id":"…"}"` | always under the default `InstrumentationOptions.All`. **The whole query, serialised** |
| `spancontext.tenant` | `"acme"` | for each `Bag` key with the `spancontext.` prefix; `not.a.spancontext` was not copied |
| `error.type` | `"InvalidOperationException"` | on failure; the short type name |
| `paramore.darker.cache.outcome` | `"miss"` / `"hit"` | under `[CacheableQuery…]` (e); p14 (g) agrees |

**Events** on the query span:

- One event per pipeline step, outermost first, each named after the step's CLR type name, **generic arity suffix included**:
  `` "QueryDbSpanDecoratorAsync`2" ``, `` "CacheableQueryDecoratorAsync`2" ``, then the handler (`"GetOrderHandler"`).
- Each step event has `paramore.darker.handlername` (the same string), `paramore.darker.handlertype` = `"async"`/`"sync"` (the sync
  `GetTotal` reads `"sync"`), and `paramore.darker.is_sink` = `false` for a decorator, `true` for the handler.
- On a cache hit, the handler event is missing (e).
- On failure, an **`"exception"`** event follows, with `exception.type` (full name), `exception.message` and `exception.stacktrace`.

**Db span**, from `[QueryDbSpanAttributeAsync(1, DbSystem.PostgreSql, "shop", "orders", "select")]`:

- name **`"select shop orders"`**, which is operation, database and table.
- kind **`Client`**, a child of the query span.
- tags `db.system` = `"postgresql"`, `db.name` = `"shop"`, `db.operation` = `"select"` and `db.sql.table` = `"orders"`.
- on failure: status `Error`, `error.type`, and its own `exception` event. The query span records the exception too, **once**.

### Metrics, as emitted

| Name | Meter | Type | Unit | Description | Point tags in the run |
|---|---|---|---|---|---|
| `paramore.darker.query.duration` | `paramore.darker` | Histogram | `s` | Duration of Darker query executions. | `paramore.darker.operation`, `paramore.darker.querytype`, `error.type` on the failed query, and `service.instance.id` and `service.name` (from `ConfigureResource`) |
| `db.client.operation.duration` | `paramore.darker` | Histogram | `s` | Duration of database client operations. | `db.name`, `db.operation`, `db.sql.table`, `db.system`, `error.type` on failure, and the service tags |
| `paramore.darker.cache.requests` | `paramore.darker` | LongSum (counter) | *(none)* | Number of cache lookups performed by Darker. | `paramore.darker.cache.outcome` (`miss` = 2, `hit` = 1), `paramore.darker.querytype`, and the service tags |

`paramore.darker.query_body`, `paramore.darker.queryid` and `spancontext.*` are **not** metric tags. The allowed-tag filter removes
them, so they do not add to cardinality.

**Buckets, read from the run:** every histogram point has the bounds
`[0, 5, 10, 25, 50, 75, 100, 250, 500, 750, 1000, 2500, 5000, 7500, 10000, +Inf]`. Those are OpenTelemetry's defaults, designed for
millisecond values. Values are recorded in **seconds**: the sums were 0.000604 s to 0.060955 s. So **all 8 printed histogram points fell in
the `(0, 5]` bucket**, and the distribution shows nothing below five seconds. Count and sum are still correct. A reader who wants
useful latency buckets has to add a view (`AddView(name, new ExplicitBucketHistogramConfiguration { Boundaries = … })`). **That fix was
not run** (§ *Not run*). This was recorded and not filed upstream.

### (a) Control: no `AddDarkerInstrumentation()`, no Darker telemetry

- **Case (1):** 6 spans, 2 metric streams.
- **Control (a):** the same host and workload, the same in-memory exporters, but no `AddDarkerInstrumentation()`. The result is **0
  spans, 0 metric streams**, and `IAmADarkerTracer` was not registered in the app container (`False`).
- **Control (a2):** `AddSource("paramore.darker")` without `AddDarkerInstrumentation()` also gives **0 spans**, because there is still no
  tracer. Darker creates no span unless `AddDarkerInstrumentation()` has put an `IAmADarkerTracer` into the app container. Subscribing
  to the source name does nothing on its own.

The queries returned the same results in every scenario. Telemetry never changed a result.

### (b) Ordering: `WithMetrics` before `WithTracing`

| Scenario | Spans | Metric streams |
|---|---|---|
| (1) `WithMetrics(AddDarkerInstrumentation)` → `WithTracing(AddDarkerInstrumentation)` | 6 | 2 (`paramore.darker.query.duration`, `db.client.operation.duration`) |
| (b) `WithTracing(…)` → `WithMetrics(…)` | 6 | **0** |
| (b2) tracing only | 6 | 0 |
| (b3) metrics only | 0 | 0 (no tracer, so no spans and nothing to derive metrics from) |

PR #437's claim holds when run. Tracing's `AddDarkerInstrumentation()` adds the metrics-from-spans processor only if the meter
registrations are already in the service collection when it runs. With the wrong order, the spans still export, nothing warns, and no
Darker metric appears. Metrics need **both** calls, with metrics registered first. Metrics also come from spans, so a span that is not
recorded produces no metric: c1 and c-console show 0 metric streams as well as 0 spans.

### (c) The sampler drops Darker spans beneath an unrecorded parent

| Scenario (`p16web`) | `Activity.Current` in the endpoint | Spans exported | Metric streams |
|---|---|---|---|
| c1: no `AddAspNetCoreInstrumentation()`, default sampler, default logging providers (min level Warning) | `Microsoft.AspNetCore.Hosting.HttpRequestIn`, source `""`, **`Recorded=False`** | **0** | **0** |
| c2 **control**: `AddAspNetCoreInstrumentation()` | the same activity, source `Microsoft.AspNetCore`, `Recorded=True` | **3**: `GET /orders/{id:int}` (Server) → `GetOrder query` (Internal) → `select shop orders` (Client) | 2 |
| c3: no ASP.NET Core instrumentation, `SetSampler(new AlwaysOnSampler())` | unrecorded, as c1 | 2; the query span's parent is never exported | 2 |
| c4: no ASP.NET Core instrumentation, `Logging.ClearProviders()` | **`null`** | 2, the query span a root | 2 |

The console reproduction ran in `p16/` with no ASP.NET Core involved. A `new Activity("unrecorded-parent")` with
`ActivityTraceFlags.None`, started around `ExecuteAsync`, gave **0 spans and 0 metrics**. The same parent with
`ActivityTraceFlags.Recorded` gave 2 spans. So the drop comes from the default parent-based sampler following its parent's *recorded*
flag, and ASP.NET Core is only one way to supply such a parent. c4 shows that ASP.NET Core does not always create the request activity:
with no logging providers it created none, and the Darker spans became roots and were exported.

**What the page can claim:** in a default web host, without `AddAspNetCoreInstrumentation()`, nothing from Darker is exported. The
fix is to add that instrumentation. The probe does not establish the exact condition under which ASP.NET Core creates its activity
beyond "default logging: yes; no providers: no".

### (d) `[QueryDbSpanAttributeAsync]` without `RegisterDecorator(typeof(QueryDbSpanDecoratorAsync<,>))`

- **d: no validation.** The host starts. `GetOrder` throws **`Paramore.Darker.Exceptions.ConfigurationException`**: "Decorator could
  not be created for type: `` …QueryDbSpanDecoratorAsync`2[…] ``. Ensure it is registered in the decorator registry." This happens on
  every call. The query span is exported with `status=Error`, `error.type="ConfigurationException"` and an `exception` event, and no
  db span. Undecorated queries (`GetCustomer`) are unaffected. `ValidateAll()` here reports 0, but that proves nothing:
  `ValidatePipelines()` is what registers the validators (`RegisterValidation`, `PipelineValidationExtensions.cs` at the tag), so
  without it there is nothing to run. The two scenarios that follow are the meaningful ones.
- **d1b: `ValidatePipelines(throwOnError: false)`.** The host starts. `ValidateAll()` gives **2 errors**, both
  `[DecoratorResolvable] … uses 'QueryDbSpanDecoratorAsync<,>', which is not registered. Register it with the container.` (one per
  handler with the attribute), and the query still throws `ConfigurationException`.
- **d2: `ValidatePipelines()`.** **The host does not start**: `PipelineValidationException: Pipeline validation failed with 2
  error(s)`, the same two `[DecoratorResolvable]` findings.
- **d3, the control: decorator registered, plus `ValidatePipelines()`.** The host starts, `ValidateAll()` gives 0 errors, and both
  spans are exported (`select shop orders`, `GetOrder query`).

### (e) Cache counter

`GetPrice(1)` ×2 and `GetPrice(2)` gave `paramore.darker.cache.requests` points `miss` = 2 and `hit` = 1. The hit span has no
handler event. **Control (e2):** `emitCacheMetrics: false` gives only `paramore.darker.query.duration`. The spans still carry
`paramore.darker.cache.outcome`. `Paramore.Darker.Caching` is needed only to produce a cache outcome; the counter belongs to
`…Extensions.Diagnostics`.

### (f) ADR 0018's wiring exports nothing beside `services.AddDarker()`

`Sdk.CreateMeterProviderBuilder().AddDarkerInstrumentation()…Build()` and `Sdk.CreateTracerProviderBuilder().AddDarkerInstrumentation()…Build()`,
next to a separate `ServiceCollection` with `AddDarker()`, gave `IAmADarkerTracer` **not** in the app container, **0 spans and 0
metrics**. The `Sdk.Create…` builders register into their own private service collections, which `AddDarker`'s factory never sees.
The working form is `services.AddOpenTelemetry().WithMetrics(…).WithTracing(…)` on the same `IServiceCollection` as `AddDarker()`,
which needs `OpenTelemetry.Extensions.Hosting`.

## ADR against run

ADR 0017 and ADR 0018 are upstream text at the tag. The differences are recorded here and are not ours to change. Where the two
disagree, the page uses the run.

| ADR text at 5.0.0 | Emitted at 5.0.0 |
|---|---|
| 0017: span name `"<QueryType> query"` | `"GetOrder query"`: the type's short `Name`, whereas the `querytype` tag is the `FullName`. Agrees once "QueryType" is read as the short name |
| 0017: DB span `"<operation> <dbName> <dbTable>"`, kind `Client`, parent the query span | agrees (`"select shop orders"`) |
| 0018 §3: DB meter allowed tags `db.system`, `db.namespace`/`db.name`, **`db.operation.name`**, `db.collection.name`, `error.type`, `server.address`, `server.port`, `network.peer.*` | emitted `db.system`, **`db.name`**, **`db.operation`**, **`db.sql.table`** (and `error.type`). `db.namespace`, `db.operation.name`, `server.port` and `network.peer.*` are in neither the span nor the allowed set (`DarkerSemanticConventions.DbClientOperationDurationAllowedTags`); `db.collection.name` is allowed but never set by `CreateDbSpan` |
| 0018 §2: query allowed tags written `query.type`, `operation`, `error.type` | the keys are **`paramore.darker.querytype`** and **`paramore.darker.operation`** (the ADR gives the constant in parentheses for the first only) |
| 0018 wiring: `Sdk.CreateTracerProviderBuilder().AddDarkerInstrumentation()…; Sdk.CreateMeterProviderBuilder().AddDarkerInstrumentation()…; services.AddDarker(...)` | exports nothing (f). The ADR does not mention order; (b) shows it matters |
| 0018: unit `s` | agrees. The ADR does not mention bucket boundaries; the defaults are millisecond-shaped (§ *Buckets*) |

## PR #437's sample against this run

The PR's tests and description (built from `src/` past 5.0.0) state the following. Each is checked against what the run above
measured on the released 5.0.0 packages:

- A `GetPeopleQuery query` span with one Client child `select people person` agrees with the naming in (1).
- The child's `db.system=other_sql`, `db.name=people` and `db.sql.table=person` agree with the tag keys in (1). `"other_sql"` is
  `DbSystem.Other`'s mapping in source; this probe ran `PostgreSql`, not `Other`.
- `WithMetrics` before `WithTracing` matches (b).
- `AddAspNetCoreInstrumentation()` being required matches c1/c2.
- `AlwaysOnSampler` bringing the spans back matches c3.
- `[DecoratorResolvable]` when the decorator is not registered matches d2.

The run contradicts none of the PR's claims. The sample was not built or run here, because it compiles against `src/`, and the page
documents the released 5.0.0.

## Not run

- `InstrumentationOptions` other than the default `All`, set with `AddDarker(o => o.InstrumentationOptions = …)`. In particular,
  turning `QueryBody` off to keep the serialised query out of spans was not run. The page may name the option from source; it must
  not claim the effect on this probe's evidence.
- A histogram view that changes the bucket boundaries.
- The sync `[QueryDbSpan]` attribute and decorator, and calling `IAmADarkerTracer.CreateDbSpan` directly from a handler.
- Stream queries under tracing.
- `DbSystem` values other than `PostgreSql`, and the optional `server.address`, `db.statement` and `db.user` tags.
- Exporters other than in-memory, such as console or OTLP. PR #437 uses console.

## Consequences for task 4.6, and for the design

- **Step 1:** install `Paramore.Darker.Extensions.Diagnostics` **and** `OpenTelemetry.Extensions.Hosting`. Register on the same
  `IServiceCollection` as `AddDarker()` with `services.AddOpenTelemetry()`; the `Sdk.Create…Builder()` form exports nothing (f).
- **Steps 2–3:** design § 8.3 orders the steps traces first and metrics second. The block has to call **`WithMetrics` before
  `WithTracing`**, and say why: the other order silently loses every Darker metric (b). Write one block with both calls, or have the
  metrics step insert its call above the tracing call; do not append it. A web host needs `AddAspNetCoreInstrumentation()`, or
  nothing is exported (c).
- **Step 4:** `[QueryDbSpanAttributeAsync(step, DbSystem…, dbName, dbTable, operation)]`, with `using Paramore.Darker.Observability`
  and `.Attributes`, **plus** `darker.RegisterDecorator(typeof(QueryDbSpanDecoratorAsync<,>))` (`…Observability.Handlers`) on the
  `AddDarker()` builder. `ValidatePipelines()` catches the omission at startup (d2). Without validation, every call throws (d).
- **Step 5:** copy the names from § *Reading* (1), not from the ADRs. The DB tags are `db.name`/`db.operation`/`db.sql.table`, not
  `db.namespace`/`db.operation.name`. The query type tag is the full name; the span name is the short name. Step events carry the
  generic arity suffix (`` `2 ``). `query_body` is on by default.
- **Metrics:** name the three instruments. Say that the histograms are in seconds on default bucket bounds, so a reader who wants
  latency buckets adds a view. That wording claims no run.
- **Sample:** per task 4.2, name `SampleMinimalApi` only as "at Darker#437, until merged".
- No § *Defect ledger* row. Nothing in `design.md`, `requirements.md` or `contents/` states a name the run contradicts:
  `DarkerCaching.md:202`'s `paramore.darker.cache.outcome` is confirmed by (e), and ledger row 44's `paramore.darker.cache.requests`
  is confirmed too. The differences with ADR 0017 and 0018 are upstream text.
