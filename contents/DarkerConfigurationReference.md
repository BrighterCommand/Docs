---
description: "The options AddDarker and AddHandlersFromAssemblies take: the query processor's service lifetime, and the strategies available for registering handlers."
layout:
  description:
    visible: false
---

# Darker Configuration Reference

> **Reference** · Applies to **Darker V5** · Prerequisites: [Basic Configuration](/contents/DarkerBasicConfiguration.md)

The options `AddDarker` and `AddHandlersFromAssemblies` take: the query processor's service lifetime, and the strategies available for registering handlers. For the configuration these options sit inside, see [Basic Configuration](/contents/DarkerBasicConfiguration.md).

## Darker Query Processor Lifetime

By default, the `IQueryProcessor` is registered with a **Singleton** lifetime, meaning one instance serves the whole application. Whatever its lifetime, Darker resolves each query's handler from a scope of its own, so a handler that takes the EF Core `DbContext` gets its own instance, which Darker disposes after the query.

**Default Configuration (Singleton):**

```csharp
using Paramore.Darker.Extensions.DependencyInjection;

builder.Services.AddDarker()
    .AddHandlersFromAssemblies(typeof(Program).Assembly);
```

**Scoped Configuration:**

You can register the Query Processor as Scoped instead. It does not give a handler the request's `DbContext`: the handler still gets its own, as it does with the default.

```csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Darker;
using Paramore.Darker.Extensions.DependencyInjection;

builder.Services.AddDarker(options =>
{
    // A Scoped QueryProcessor: each query's handler still gets its own DbContext
    options.QueryProcessorLifetime = ServiceLifetime.Scoped;
})
.AddHandlersFromAssemblies(typeof(Program).Assembly);
```

To give a handler the request's `DbContext`, set `HandlerLifetime = ServiceLifetime.Scoped` and call `AddDarkerRequestScope()`; see [Scoped Handler Lifetime for EF Core](/contents/EFCoreQueryIntegration.md#scoped-handler-lifetime-for-ef-core).

## Darker Handler Registration Strategies

Darker provides two ways to register query handlers: automatic assembly scanning (recommended) and manual registration.

**Assembly Scanning (Recommended):**

The `AddHandlersFromAssemblies` method scans one or more assemblies and automatically registers all query handlers it finds:

```csharp
using Paramore.Darker.Extensions.DependencyInjection;

// Scan a single assembly
builder.Services.AddDarker()
    .AddHandlersFromAssemblies(typeof(GetPeopleQuery).Assembly);

// Scan multiple assemblies
builder.Services.AddDarker()
    .AddHandlersFromAssemblies(
        typeof(GetPeopleQuery).Assembly,
        typeof(GetOrdersQuery).Assembly);
```

This approach follows convention over configuration and is the easiest way to register handlers.

**Manual Registration:**

For more control over handler registration, you can use `QueryHandlerRegistry` to register handlers explicitly:

```csharp
using System;
using System.Collections.Generic;
using Paramore.Darker;
using Paramore.Darker.Builder;

var registry = new QueryHandlerRegistry();
registry.Register<GetPeopleQuery, IReadOnlyDictionary<int, string>, GetPeopleQueryHandler>();
registry.Register<GetPersonNameQuery, string, GetPersonQueryHandler>();

IQueryProcessor queryProcessor = QueryProcessorBuilder.With()
    .Handlers(
        registry,
        t => (IQueryHandler)Activator.CreateInstance(t)!,
        t => { },
        t => (IQueryHandlerDecorator)Activator.CreateInstance(t)!)
    .InMemoryQueryContextFactory()
    .Build();
```

`Handlers` takes a factory for handlers and one for decorators, each a `Func<Type, …>` returning Darker's interface, so `Activator.CreateInstance`, which returns `object`, needs a cast; it also needs each handler to have a parameterless constructor. Manual registration is useful when you need fine-grained control over which handlers are registered or when you're not using ASP.NET Core's dependency injection.

## Darker Caching Options

Query caching comes from the `Paramore.Darker.Caching` package, and its settings live in three places: the options `AddCaching` takes, the attribute on each cached handler, and the query object. For how to use them, see [Darker Caching](/contents/DarkerCaching.md).

**`AddCaching` and `CachingOptions`:**

- `AddCaching()` and `AddCaching(Action<CachingOptions> configure)` extend the `IDarkerHandlerBuilder` that `AddHandlersFromAssemblies` returns. Both register the sync and async caching decorators and an `ICacheKeyGenerator`. Neither registers a `HybridCache`; you add one with `services.AddHybridCache()`.
- `CachingOptions.KeyGenerator` is an `ICacheKeyGenerator?`, the only property of `CachingOptions`. Default: `null`, which registers `DefaultCacheKeyGenerator`. A generator you set replaces the key strategy for every cached query. `AddCaching` registers it only if no `ICacheKeyGenerator` is registered yet, so one you register in the container before `AddCaching()` wins over `KeyGenerator`.

**`[CacheableQueryAttributeAsync]` and `[CacheableQuery]`:**

- `CacheableQueryAttributeAsync(int step, int expirationSeconds)` goes on an async handler's `ExecuteAsync`; `CacheableQueryAttribute(int step, int expirationSeconds)`, written `[CacheableQuery]`, goes on a sync handler's `Execute`. Both parameters are required on both.
- `step` is an `int`. Default: none. It places the caching decorator in the pipeline, and a decorator with a higher step runs inside it and is skipped on a cache hit.
- `expirationSeconds` is an `int`. Default: none. It is the entry's lifetime from the moment it is stored, and a read does not extend it. It must be greater than zero: `0` compiles and passes `ValidatePipelines()`, then throws `ConfigurationException` at the first query.
- `CacheableQueryAttribute.CacheTag` is a `const string`, `"Paramore.Darker.Caching.Tag"`, and the `Bag` key for a cache tag on sync and async handlers alike; `CacheableQueryAttributeAsync` has no copy of it. Default: no tag. A non-blank `string` in `IQueryContext.Bag` under this key tags the entry that call stores, and `HybridCache.RemoveByTagAsync` evicts by it. Any other value stores the entry untagged, with no error.

**The query:**

- `IAmCacheable.CacheKey` is a `string`, used verbatim as the key of a query that implements `IAmCacheable`. Default: not implemented, so the default key applies. A null, empty or whitespace `CacheKey` throws `ConfigurationException` before the handler runs.
- The default key, from `DefaultCacheKeyGenerator`, is the query's `Type.FullName`, a `|`, and its public readable properties as JSON in ordinal name order; fields are not part of it.

## Darker Request Scope Options

Whether a query handler shares the Scoped services of the HTTP request that runs it depends on two settings: the scope affinity, and the handler lifetime in `DarkerOptions`. A handler shares the request's instances only with both `JoinAmbient` and `HandlerLifetime = ServiceLifetime.Scoped`. For how to use them, see [Sharing the Request Scope with Darker](/contents/DarkerRequestScope.md).

**`AddDarkerRequestScope` and `ScopeAffinity`:**

- `AddDarkerRequestScope(ScopeAffinity affinity = ScopeAffinity.JoinAmbient)` extends `IServiceCollection`. It comes from the `Paramore.Darker.Extensions.AspNetCore` package, in the `Paramore.Darker.Extensions.DependencyInjection` namespace. It registers `IHttpContextAccessor` and offers each query the request's `HttpContext.RequestServices` as its scope. See [Step 3](/contents/DarkerRequestScope.md#step-3-register-the-request-scope-before-the-chain).
- `ScopeAffinity` is an enum in the `Paramore.Darker` namespace with two members. `JoinAmbient`, the default for `AddDarkerRequestScope`, lets a query join the request's scope, so its handler receives the same Scoped instances as the endpoint. `AlwaysNew` gives every query a scope of its own, so two queries run concurrently in one request do not share a Scoped instance, and no query shares one with the endpoint. See [Step 4](/contents/DarkerRequestScope.md#step-4-run-concurrent-queries-safely).
- The affinity is set once, at registration, and applies to every query the processor runs. There is no per-query affinity.
- `AddDarkerScopeProvider<TProvider>(ScopeAffinity affinity = ScopeAffinity.JoinAmbient)` registers a scope provider of your own, an `IAmAScopeProvider`; `AddDarkerRequestScope` calls it with the ASP.NET Core provider. Read from source at 5.0.0, not run.

**`DarkerOptions`:**

- `HandlerLifetime` is a `ServiceLifetime`. Default: `Transient`. With `JoinAmbient` and a Transient or Singleton lifetime, the handler does not receive the request's instances and Darker logs one Warning, category `Paramore.Darker.Extensions.DependencyInjection.AdoptionDiagnostics`; set `ServiceLifetime.Scoped` to share the request's scope.
- `DefaultScopeAffinity` is a `ScopeAffinity`. Default: `AlwaysNew`. It applies only when no affinity is registered with `AddDarkerRequestScope` or `AddDarkerScopeProvider`, which replace it. `JoinAmbient` here with no scope provider registered fails `ValidatePipelines()` with `[InertScopeAffinity]`.
- Register the request scope before a chain that ends in `ValidatePipelines()`. At runtime the order makes no difference, but `ValidatePipelines()` reads the service collection as it stands when it is called, so it does not see a scope provider registered after it.

## Darker Pipeline Validation Options

Pipeline validation comes from the `Paramore.Darker.Extensions.DependencyInjection` package and checks every registered pipeline once, when the host starts. For how to use it, see [Darker Startup Pipeline Validation](/contents/DarkerStartupPipelineValidation.md).

**`ValidatePipelines` and `ValidateAll`:**

- `ValidatePipelines(bool throwOnError = true)` extends the `IDarkerHandlerBuilder` that `AddDarker` returns, and returns the same builder. The call registers the validators and a hosted service; it does not throw, and neither does building the host. The check runs in `StartAsync`, before any query. See [Step 1](/contents/DarkerStartupPipelineValidation.md#step-1-add-validatepipelines-to-the-darker-chain).
- `throwOnError` is a `bool`. Default: `true`, which stops the host with one `PipelineValidationException`, namespace `Paramore.Darker.PipelineValidation`, listing every finding as `[RuleId] Source: Message`. Its first line counts errors only; warnings are listed below them. See [Step 2](/contents/DarkerStartupPipelineValidation.md#step-2-read-a-validation-failure).
- With `throwOnError: false`, each error is logged at `Error`, category `Paramore.Darker.Extensions.DependencyInjection.DarkerValidationHostedService`, and the host starts; a misconfigured query still fails when it runs. Warnings are logged at `Warning` either way. See [Step 3](/contents/DarkerStartupPipelineValidation.md#step-3-validate-without-stopping-the-host).
- Called more than once, the last call's `throwOnError` applies. On a builder that `AddDarker` did not return, `ValidatePipelines` throws `InvalidOperationException`. Both read from source at 5.0.0, not run.
- `ValidateAll()` extends the built `IServiceProvider` and returns a `PipelineValidationResult` with `IsValid`, `Errors` and `Warnings`, each finding carrying `RuleId`, `Severity`, `Source` and `Message`. It never throws. It runs the validators `ValidatePipelines()` registers, so without that call it has nothing to run.

**Rule ids:**

- Errors seen in a run: `DecoratorResolvable`, a decorator an attribute names is not registered; `HandlerPublic`, a handler type is not public, including a public handler nested in an internal type (see [Step 4](/contents/DarkerStartupPipelineValidation.md#step-4-keep-handlers-public)); `InertScopeAffinity`, the affinity is `JoinAmbient` but the handler lifetime is not Scoped or no scope provider is registered.
- Warning seen in a run: `CaptiveDependency`, a Singleton handler takes a Scoped constructor parameter.
- Errors read from source at 5.0.0, not run: `HandlerRegistered`, `HandlerMatchesPath`, `DecoratorAttributeKind`, `PipelineDescribable` and `HandlerResolvable`.
- Warnings read from source at 5.0.0, not run: `DuplicateStep`, `DecoratorOrdering` (a Fallback must wrap a Retry), `DuplicateScopeProvider` and `RegistryNotInspectable`.

## Darker Telemetry Options

Telemetry comes from the `Paramore.Darker.Extensions.Diagnostics` package, whose `AddDarkerInstrumentation` overloads extend OpenTelemetry's two provider builders, and from one property of `DarkerOptions`. For how to use them, see [Darker Telemetry](/contents/DarkerTelemetry.md).

**`AddDarkerInstrumentation`:**

- `AddDarkerInstrumentation()` on a `TracerProviderBuilder` takes no parameters. It registers Darker's tracer and subscribes to its `ActivitySource`, `paramore.darker`. Without it Darker creates no span; `AddSource("paramore.darker")` alone exports nothing. See [Step 2](/contents/DarkerTelemetry.md#step-2-export-query-traces).
- `AddDarkerInstrumentation(bool emitCacheMetrics = true)` on a `MeterProviderBuilder` registers Darker's meters and subscribes to its `Meter`, also `paramore.darker`. See [Step 3](/contents/DarkerTelemetry.md#step-3-export-query-metrics).
- `emitCacheMetrics` is a `bool`. Default: `true`, which emits the `paramore.darker.cache.requests` counter for queries the caching decorator handles. `false` drops the counter; the spans keep `paramore.darker.cache.outcome`.
- Darker derives its metrics from its spans, so metrics need both calls, with `WithMetrics` registered before `WithTracing`. In the other order the spans are exported and no Darker metric is, with no warning.

**`DarkerOptions.InstrumentationOptions`:**

- `InstrumentationOptions` is a `[Flags]` enum in the `Paramore.Darker.Observability` namespace. Default: `All`, under which a query span carries `paramore.darker.query_body`, the whole query serialised as JSON. See [Step 5](/contents/DarkerTelemetry.md#step-5-read-a-darker-span).
- Its members, read from source at 5.0.0, not run: `None`; `QueryInformation`, the query id, type and operation tags and the per-step events; `QueryBody`, `paramore.darker.query_body`; `QueryContext`, the `Bag` entries whose keys start with `spancontext.`; `DatabaseInformation`, the `db.*` tags on a database span; and `All`, the four combined.

## Further Reading

- [Basic Configuration](/contents/DarkerBasicConfiguration.md) - The configuration these options sit inside
- [Query Pipeline and Decorators](/contents/QueryPipeline.md) - Configuring decorators and policies
- [Implementing a Query Handler](/contents/ImplementAQueryHandler.md) - The handlers being registered
- [Darker Caching](/contents/DarkerCaching.md) - Using the caching options, step by step
- [Sharing the Request Scope with Darker](/contents/DarkerRequestScope.md) - Using the request scope options, step by step
- [Darker Startup Pipeline Validation](/contents/DarkerStartupPipelineValidation.md) - Using the validation options, step by step
- [Darker Telemetry](/contents/DarkerTelemetry.md) - Using the telemetry options, step by step
