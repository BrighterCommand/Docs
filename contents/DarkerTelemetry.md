---
description: "Darker records a trace span for every query and metrics derived from those spans, which you export by adding AddDarkerInstrumentation to your OpenTelemetry setup."
layout:
  description:
    visible: false
---

# Darker Telemetry

> **How-to** · Applies to **Darker V5** · Prerequisites: [Query Pipeline and Decorators](/contents/QueryPipeline.md)

Darker records a trace span for every query and metrics derived from those spans, which you export by adding `AddDarkerInstrumentation` to your OpenTelemetry setup. Both the `ActivitySource` and the `Meter` are named `paramore.darker`. Darker creates no span until a tracer is registered, so without the steps below a query emits nothing at all.

## Step 1: Add Darker Instrumentation

Install the diagnostics package and OpenTelemetry's hosting package, plus an exporter. This page uses the console exporter; swap in the exporter your backend needs:

```bash
dotnet add package Paramore.Darker.Extensions.Diagnostics --version 5.0.0
dotnet add package OpenTelemetry.Extensions.Hosting --version 1.20.1
dotnet add package OpenTelemetry.Exporter.Console --version 1.20.1
```

`Paramore.Darker.Extensions.Diagnostics` depends on `OpenTelemetry`, not on `OpenTelemetry.Extensions.Hosting`, so you add the hosting package yourself: it provides the `services.AddOpenTelemetry()` call the next steps use.

The package has two `AddDarkerInstrumentation()` methods. The one on a `TracerProviderBuilder` registers Darker's tracer, an `IAmADarkerTracer`, and subscribes to the `paramore.darker` source. The one on a `MeterProviderBuilder` registers Darker's meters and subscribes to the `paramore.darker` meter.

**Register them on the same `IServiceCollection` as `AddDarker()`.** Darker looks for its tracer in the application's container. Builders created with `Sdk.CreateTracerProviderBuilder()` or `Sdk.CreateMeterProviderBuilder()` register into a private collection of their own, so next to `services.AddDarker()` they export nothing. `AddSource("paramore.darker")` on its own exports nothing either, because it registers no tracer.

## Step 2: Export Query Traces

In an ASP.NET Core host, also install the ASP.NET Core instrumentation:

```bash
dotnet add package OpenTelemetry.Instrumentation.AspNetCore --version 1.20.1
```

Then add Darker's instrumentation to the tracing builder:

```csharp
using Microsoft.AspNetCore.Builder;
using Microsoft.Extensions.DependencyInjection;
using OpenTelemetry.Resources;
using OpenTelemetry.Trace;
using Paramore.Darker.Extensions.DependencyInjection;
using Paramore.Darker.Extensions.Diagnostics;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddDarker()
    .AddHandlersFromAssemblies(typeof(Program).Assembly);

builder.Services.AddOpenTelemetry()
    .ConfigureResource(resource => resource.AddService("orders-api"))
    .WithTracing(tracing => tracing
        .AddAspNetCoreInstrumentation()
        .AddDarkerInstrumentation()
        .AddConsoleExporter());

var app = builder.Build();
app.Run();
```

**In a web host, `AddAspNetCoreInstrumentation()` is required, not decoration.** A default ASP.NET Core host starts an activity for each request, and a query executed in an endpoint becomes its child. Unless the ASP.NET Core instrumentation records that activity, it is unrecorded, and OpenTelemetry's default sampler, which follows the parent's decision, drops every Darker span beneath it. Without the call, a request exports no Darker span and no Darker metric, and nothing reports why. With it, a request exports the server span, the query span beneath it, and any database span beneath that.

A console host or worker has no request activity, so it needs only `AddDarkerInstrumentation()`; each query span is then a root span.

## Step 3: Export Query Metrics

Darker derives its metrics from its spans, so metrics need `AddDarkerInstrumentation()` on **both** builders. Add `WithMetrics` **above** `WithTracing`, not after it:

```csharp
using Microsoft.AspNetCore.Builder;
using Microsoft.Extensions.DependencyInjection;
using OpenTelemetry.Metrics;
using OpenTelemetry.Resources;
using OpenTelemetry.Trace;
using Paramore.Darker.Extensions.DependencyInjection;
using Paramore.Darker.Extensions.Diagnostics;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddDarker()
    .AddHandlersFromAssemblies(typeof(Program).Assembly);

builder.Services.AddOpenTelemetry()
    .ConfigureResource(resource => resource.AddService("orders-api"))
    .WithMetrics(metrics => metrics           // metrics first...
        .AddDarkerInstrumentation()
        .AddConsoleExporter())
    .WithTracing(tracing => tracing           // ...then tracing
        .AddAspNetCoreInstrumentation()
        .AddDarkerInstrumentation()
        .AddConsoleExporter());

var app = builder.Build();
app.Run();
```

**The order is silent when it is wrong.** The tracing call adds the processor that turns spans into metrics only if Darker's meters are already registered when it runs. With `WithTracing` first, your spans still export, nothing warns, and no Darker metric appears.

Darker records three instruments, all on the `paramore.darker` meter:

| Instrument | Type | Unit | Tags |
|---|---|---|---|
| `paramore.darker.query.duration` | Histogram | `s` | `paramore.darker.querytype`, `paramore.darker.operation`, `error.type` on failure |
| `db.client.operation.duration` | Histogram | `s` | `db.system`, `db.name`, `db.operation`, `db.sql.table`, `error.type` on failure |
| `paramore.darker.cache.requests` | Counter | none | `paramore.darker.querytype`, `paramore.darker.cache.outcome` (`hit` or `miss`) |

Each point also carries the service attributes you set with `ConfigureResource`. `db.client.operation.duration` appears once a handler has a database span (Step 4). `paramore.darker.cache.requests` counts lookups by the caching decorator, so it appears only for queries that [Caching Query Results](/contents/DarkerCaching.md) applies to; `AddDarkerInstrumentation(emitCacheMetrics: false)` on the metrics builder turns it off, while the spans keep their cache outcome.

The histograms record seconds on OpenTelemetry's default bucket bounds, `[0, 5, 10, 25, … 10000]`, so a query that takes less than five seconds lands in the first bucket. Each point's count and sum are still correct.

## Step 4: Add a Database Span to a Handler

To time the database work inside a query, put `[QueryDbSpanAttributeAsync]` on the handler's `ExecuteAsync`, with a pipeline step, the database system, the database name, the table and the operation:

```csharp
using System.Threading;
using System.Threading.Tasks;
using Paramore.Darker;
using Paramore.Darker.Observability;
using Paramore.Darker.Observability.Attributes;

namespace Shop.Orders;

public sealed record GetOrder(int OrderId) : IQuery<string>;

public sealed class GetOrderHandler : QueryHandlerAsync<GetOrder, string>
{
    [QueryDbSpanAttributeAsync(1, DbSystem.PostgreSql, "shop", "orders", "select")]
    public override Task<string> ExecuteAsync(GetOrder query, CancellationToken cancellationToken = default)
        => Task.FromResult($"order {query.OrderId}"); // stands in for the database read
}
```

The attribute names a decorator, `QueryDbSpanDecoratorAsync<,>`, and **no package call registers it**, so register it yourself on the builder that `AddDarker()` returns:

```csharp
using Microsoft.AspNetCore.Builder;
using Microsoft.Extensions.DependencyInjection;
using Paramore.Darker.Extensions.DependencyInjection;
using Paramore.Darker.Observability.Handlers;

var builder = WebApplication.CreateBuilder(args);

var darker = builder.Services.AddDarker()
    .AddHandlersFromAssemblies(typeof(Program).Assembly);
darker.RegisterDecorator(typeof(QueryDbSpanDecoratorAsync<,>));
darker.ValidatePipelines();

// ... AddOpenTelemetry() as in Step 3

var app = builder.Build();
app.Run();
```

**Forget the registration and the query fails, not just its span.** With `ValidatePipelines()` on the chain, the host does not start: it throws `PipelineValidationException` with a `[DecoratorResolvable]` error for each handler that uses the attribute, saying `QueryDbSpanDecoratorAsync<,>` is not registered. Without validation, the host starts and every call to a decorated query throws `ConfigurationException` (*"Decorator could not be created for type: … Ensure it is registered in the decorator registry."*); queries without the attribute are unaffected.

## Step 5: Read a Darker Span

These are the names Darker 5.0.0 emits, read from an in-memory exporter. Darker's ADRs give some of them differently; the tables below are what you will see.

**The query span**, one for every `Execute` or `ExecuteAsync`, is named after the query's short type name plus `query` (`GetOrder query`), with kind `Internal`. Its status is `Ok`, or `Error` when the query throws. Its tags:

| Tag | Value | When |
|---|---|---|
| `paramore.darker.queryid` | a GUID | only when the query derives from `Query<TResult>` |
| `paramore.darker.querytype` | the **full** type name, `Shop.Orders.GetOrder` | always |
| `paramore.darker.operation` | `query` | always, sync and async alike |
| `paramore.darker.query_body` | the whole query serialised as JSON, `{"OrderId":7}` | always, by default |
| `spancontext.<name>` | the value | for each `QueryContext.Bag` entry whose key starts with `spancontext.` |
| `paramore.darker.cache.outcome` | `hit` or `miss` | when the handler is cached |
| `error.type` | the exception's short type name | on failure |

**Treat `paramore.darker.query_body` as data you export.** It holds every property of the query, so whatever a query carries reaches your telemetry backend. It is not a metric tag, nor are `paramore.darker.queryid` and `spancontext.*`, so none of them adds to metric cardinality.

**The span's events** record the pipeline: one event per step, outermost first, named after the step's type name with its generic arity, such as ``QueryDbSpanDecoratorAsync`2``, and ending with the handler, such as `GetOrderHandler`. Each carries `paramore.darker.handlername`, `paramore.darker.handlertype` (`async` or `sync`) and `paramore.darker.is_sink` (`true` for the handler). On a cache hit the handler's event is missing, because the handler did not run. On failure an `exception` event follows, with `exception.type`, `exception.message` and `exception.stacktrace`.

**The database span** from Step 4 is a child of the query span, kind `Client`, named operation, database and table: `select shop orders`. It carries `db.system` (`postgresql`), `db.name` (`shop`), `db.operation` (`select`) and `db.sql.table` (`orders`). Note `db.name` and `db.operation`, not `db.namespace` and `db.operation.name`. When the handler throws, the database span is `Error` with its own `error.type` and `exception` event, and the query span records the exception once.

## Further Reading

- [Query Pipeline and Decorators](/contents/QueryPipeline.md) — how decorators and their steps form the pipeline the database span sits in
- [Caching Query Results](/contents/DarkerCaching.md) — the caching decorator whose lookups `paramore.darker.cache.requests` counts
- [Telemetry](/contents/Telemetry.md) — Brighter's spans, for the command side of the same trace
- [`SampleMinimalApi`](https://github.com/BrighterCommand/Darker/blob/master/samples/SampleMinimalApi/Program.cs) on Darker `master` shows this wiring end to end (merged in pull request #437)
- The design rationale for query tracing and database spans: `Darker/docs/adr/0017-query-tracing-and-database-spans.md`
- The design rationale for metrics derived from traces: `Darker/docs/adr/0018-metrics-from-query-traces.md`
