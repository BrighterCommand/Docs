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

## Further Reading

- [Basic Configuration](/contents/DarkerBasicConfiguration.md) - The configuration these options sit inside
- [Query Pipeline and Decorators](/contents/QueryPipeline.md) - Configuring decorators and policies
- [Implementing a Query Handler](/contents/ImplementAQueryHandler.md) - The handlers being registered
