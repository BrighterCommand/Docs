---
description: "Darker handlers share the Scoped services of an ASP.NET Core request, such as an EF Core DbContext, when you register Scoped handlers and call AddDarkerRequestScope()."
layout:
  description:
    visible: false
---

# Sharing the Request Scope with Darker

> **How-to** · Applies to **Darker V5** · Prerequisites: [How to Implement a Query Handler](/contents/ImplementAQueryHandler.md), [Query Handler Dependencies](/contents/QueryHandlerDependencies.md)

Darker handlers share the Scoped services of an ASP.NET Core request, such as an EF Core `DbContext`, when you register Scoped handlers and call `AddDarkerRequestScope()`. Without both, a handler resolves its Scoped dependencies in a scope of its own, so it does not see the instance your endpoint or middleware already holds.

## Step 1: Understand Why a Handler Gets Its Own DbContext

ASP.NET Core creates one dependency injection scope per HTTP request, and EF Core registers the `DbContext` as Scoped, so everything resolved from the request's services gets the same `DbContext`. Darker does not resolve handlers from that scope by default. Each query gets a scope of its own, so a handler that takes a `DbContext` receives a different instance from the one your endpoint received. A Scoped `QueryProcessor` does not change this: it gets a sibling scope, not the request's.

The default `HandlerLifetime` is `Transient`. A Transient handler cannot join the request's scope, even with the request scope registered: Darker logs one Warning from `Paramore.Darker.Extensions.DependencyInjection.AdoptionDiagnostics` and gives each query its own scope. To share the request's services you need both halves: `HandlerLifetime = ServiceLifetime.Scoped` and `AddDarkerRequestScope()`.

## Step 2: Add the Request Scope Package

`AddDarkerRequestScope()` lives in the ASP.NET Core extensions package:

```bash
dotnet add package Paramore.Darker.Extensions.AspNetCore --version 5.0.0
dotnet add package Paramore.Darker.Extensions.DependencyInjection --version 5.0.0
```

Its namespace is `Paramore.Darker.Extensions.DependencyInjection`, the same as `AddDarker`, so one `using` covers both. The call registers an `IHttpContextAccessor` and a scope provider that offers `HttpContext.RequestServices` to Darker as the ambient scope.

## Step 3: Register the Request Scope Before the Chain

Call `AddDarkerRequestScope()`, then `AddDarker` with a Scoped handler lifetime. Here a Scoped `RequestCorrelation` stands in for a `DbContext`, and the endpoint returns both ids:

```csharp
using System;
using System.Threading;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Builder;
using Microsoft.Extensions.DependencyInjection;
using Paramore.Darker;
using Paramore.Darker.Extensions.DependencyInjection;

var builder = WebApplication.CreateBuilder(args);

// Stands in for an EF Core DbContext: one instance per request
builder.Services.AddScoped<RequestCorrelation>();

builder.Services.AddDarkerRequestScope();
builder.Services.AddDarker(options => options.HandlerLifetime = ServiceLifetime.Scoped)
    .AddHandlersFromAssemblies(typeof(GetRequestCorrelation).Assembly)
    .ValidatePipelines();

var app = builder.Build();

app.MapGet("/request-scope",
    async (IQueryProcessor queryProcessor, RequestCorrelation correlation) =>
        new
        {
            Endpoint = correlation.Id,
            Handler = await queryProcessor.ExecuteAsync(new GetRequestCorrelation())
        });

app.Run();

public sealed class RequestCorrelation
{
    public Guid Id { get; } = Guid.NewGuid();
}

public sealed record GetRequestCorrelation : IQuery<Guid>;

public sealed class GetRequestCorrelationHandler(RequestCorrelation correlation)
    : QueryHandlerAsync<GetRequestCorrelation, Guid>
{
    public override Task<Guid> ExecuteAsync(GetRequestCorrelation query, CancellationToken cancellationToken = default)
        => Task.FromResult(correlation.Id);
}
```

The two ids match, for `ExecuteAsync` and for `Execute` alike. Remove `AddDarkerRequestScope()` and they differ on every request; leave it in but drop `HandlerLifetime = ServiceLifetime.Scoped` and they differ too.

**Why before the chain.** At runtime the order does not matter: `AddDarkerRequestScope()` after `AddDarker` shares the instance just the same. The order matters to `ValidatePipelines()`, which checks the scope rules against a snapshot of the service collection taken when it is called, so a registration made afterwards is invisible to it. Register the request scope first, and a Transient handler lifetime stops the host with `[InertScopeAffinity]`; register it after a chain ending in `ValidatePipelines()`, and the same mistake passes validation and then silently does not share. If you would rather keep the request scope after `AddDarker`, hold the builder in a variable and call `ValidatePipelines()` on it last.

**Do not make the handler Singleton.** A Singleton handler that takes a Scoped service is a captive dependency. In Production it captures one instance from the root provider and keeps it for the life of the application, so every request sees the same stale `DbContext`. In Development, ASP.NET Core validates scopes when it builds the container, and the host fails to build: *"Cannot consume scoped service 'RequestCorrelation' from singleton …"*. `ValidatePipelines()` reports it as `[CaptiveDependency]`, one finding per Scoped constructor parameter.

## Step 4: Run Concurrent Queries Safely

Sharing the request's scope means sharing its instances. Two queries started together in one request, for example under `Task.WhenAll`, get the **same** Scoped instance, and the same handler instance too. EF Core's `DbContext` is not thread-safe and does not support a second operation starting on an instance before the first completes, so concurrent queries must not share one.

If your endpoints run queries concurrently, pass `ScopeAffinity.AlwaysNew`:

```csharp
using Microsoft.AspNetCore.Builder;
using Microsoft.Extensions.DependencyInjection;
using Paramore.Darker;
using Paramore.Darker.Extensions.DependencyInjection;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddDarkerRequestScope(ScopeAffinity.AlwaysNew);
builder.Services.AddDarker(options => options.HandlerLifetime = ServiceLifetime.Scoped)
    .AddHandlersFromAssemblies(typeof(Program).Assembly)
    .ValidatePipelines();
```

Each query then gets a scope and a `DbContext` of its own, and concurrent queries no longer collide.

**`ScopeAffinity` is application-wide.** You choose it once, at registration: `AddDarkerRequestScope(affinity)`, `AddDarkerScopeProvider<T>(affinity)` or `DarkerOptions.DefaultScopeAffinity`. Darker reads it when the query processor is built and applies it to every query; nothing on `IQueryProcessor`, `IQueryContext` or a query selects it per call. So `AlwaysNew` also stops a single query sharing with the endpoint, which is the behaviour of Step 1. The default for `AddDarkerRequestScope()` is `ScopeAffinity.JoinAmbient`.

## Step 5: Share the Scope with Brighter

Brighter has its own opt-in for the same thing: `AddBrighterRequestScope()`, from `Paramore.Brighter.Extensions.AspNetCore`, lets Brighter's handlers join the request's scope, as [AddBrighter Options](/contents/CommandProcessorConfigurationReference.md#addbrighter-options) describes. Darker's README states that the two opt-in calls are independent, so an application that uses both frameworks makes both calls.

Each has its own handler lifetime to set as well: `HandlerLifetime = ServiceLifetime.Scoped` in `AddDarker`'s options for queries, and the same option in `AddBrighter`'s for commands and events.

## Further Reading

- [Query Handler Dependencies](/contents/QueryHandlerDependencies.md) — constructor injection and Scoped dependencies in query handlers
- [Entity Framework Core Query Integration](/contents/EFCoreQueryIntegration.md) — reading with EF Core from a query handler
- [Startup Pipeline Validation](/contents/DarkerStartupPipelineValidation.md) — what `ValidatePipelines()` checks, including the scope rules
- [Darker Configuration Reference](/contents/DarkerConfigurationReference.md) — query processor lifetime and handler registration options
- A working example of the request scope, with the `/request-scope` endpoint: `Darker/samples/SampleMinimalApi/`
