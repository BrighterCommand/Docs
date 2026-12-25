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

## Further Reading

- [Basic Configuration](/contents/DarkerBasicConfiguration.md) - The configuration these options sit inside
- [Query Pipeline and Decorators](/contents/QueryPipeline.md) - Configuring decorators and policies
- [Implementing a Query Handler](/contents/ImplementAQueryHandler.md) - The handlers being registered
- [Darker Caching](/contents/DarkerCaching.md) - Using the caching options, step by step
