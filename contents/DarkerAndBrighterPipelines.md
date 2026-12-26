---
description: "Darker's query pipeline shares many similarities with Brighter's request pipeline, as both implement the same Russian Doll Model for middleware composition."
layout:
  description:
    visible: false
---

# Darker and Brighter Pipelines

> **Explanation** · Applies to **Darker V5** · Prerequisites: [Query Pipeline and Decorators](/contents/QueryPipeline.md)

Darker's query pipeline shares many similarities with [Brighter's request pipeline](/contents/BuildingAPipeline.md), as both implement the same Russian Doll Model for middleware composition. However, there are some key differences to be aware of when working with both frameworks.

## Darker and Brighter Pipeline Similarities

**Russian Doll Model:**
Both frameworks use the same pipeline architecture where each handler/decorator wraps the next one in the chain, allowing cross-cutting concerns to execute before and after the core handler logic.

**Attribute-Based Ordering:**
Both use attributes with step numbers to control decorator execution order:

<!-- blockcheck: skip a method signature shown for comparison, with no body or class to compile in -->
```csharp
// ...
// Brighter
[RequestLoggingAsync(1, HandlerTiming.Before)]
[UseResiliencePipelineAsync("RetryPolicy", 2)]
public override Task<AddGreetingCommand> HandleAsync(AddGreetingCommand command, CancellationToken cancellationToken = default)

// Darker
[QueryLoggingAttributeAsync(1)]
[RetryableQueryAttributeAsync(2)]
public override Task<string> ExecuteAsync(GetPersonNameQuery query, CancellationToken cancellationToken = default)
```

**Policy Integration:**
Both integrate with Polly for resilience policies (retry, circuit breaker, timeout).

**Extensible Architecture:**
Both support custom decorators for application-specific cross-cutting concerns.

## Darker and Brighter Pipeline Differences

**Return Values:**

- **Darker**: Query handlers return results (`TResult`), and the pipeline preserves and returns these results
- **Brighter**: Command handlers typically return `void` or the command itself; events are used to signal results

**External Bus Support:**

- **Brighter**: Supports external messaging through service activators, message mappers, and external bus integration
- **Darker**: Focuses on in-process query handling only; no external messaging support

**Decorator Focus:**

- **Darker**: Decorators are query-specific (QueryLogging, UseResiliencePipeline, FallbackPolicy; the older RetryableQuery still works in V5 but is obsolete)
- **Brighter**: Decorators are request-specific (RequestLogging, UsePolicy, UseInbox, UseOutbox)

**Use Cases:**

- **Darker**: Read-side operations, queries that don't change state
- **Brighter**: Write-side operations, commands that change state, event publishing

When using both Brighter and Darker together in a CQRS architecture, you'll apply similar patterns but with framework-specific decorators. For more information on using both frameworks together, see [CQRS with Brighter and Darker](/contents/CQRSWithBrighterAndDarker.md).

## Sharing Data Through the Query Context Bag

Darker's counterpart to Brighter's [Context Bag](/contents/UsingTheContextBag.md) is `IQueryContext.Bag`, an `IDictionary<string, object>`. Every decorator and the handler in one query's pipeline share the same `IQueryContext`, through their `Context` property, so a decorator can write a value that the handler reads later.

The Bag belongs to one query. When you call `ExecuteAsync` without a context, Darker creates a new `QueryContext` whose Bag is an empty `Dictionary<string, object>`, so nothing a decorator wrote for one query is visible to the next. Brighter's `RequestContext.Bag` is a `ConcurrentDictionary<string, object>`; Darker's default is not.

In this example a decorator stamps a tenant into the Bag, and the handler reads it:

```csharp
using System;
using System.Threading;
using System.Threading.Tasks;
using Microsoft.Extensions.DependencyInjection;
using Paramore.Darker;
using Paramore.Darker.Extensions.DependencyInjection;

// The attribute places the decorator in the handler's pipeline at its step
public sealed class StampTenantAttributeAsync : QueryHandlerAttributeAsync
{
    public StampTenantAttributeAsync(int step) : base(step) { }
    public override object[] GetAttributeParams() => Array.Empty<object>();
    public override Type GetDecoratorType() => typeof(StampTenantDecoratorAsync<,>);
}

// The decorator writes to the Bag, then calls the rest of the pipeline
public sealed class StampTenantDecoratorAsync<TQuery, TResult> : IQueryHandlerDecoratorAsync<TQuery, TResult>
    where TQuery : IQuery<TResult>
{
    public IQueryContext Context { get; set; }
    public void InitializeFromAttributeParams(object[] attributeParams) { }

    public Task<TResult> ExecuteAsync(TQuery query,
        Func<TQuery, CancellationToken, Task<TResult>> next,
        Func<TQuery, CancellationToken, Task<TResult>> fallback,
        CancellationToken cancellationToken = default)
    {
        Context.Bag["tenant"] = "acme";
        return next(query, cancellationToken);
    }
}

public sealed class GetTenantName : IQuery<string> { }

// The handler reads what the decorator wrote
public sealed class GetTenantNameHandler : QueryHandlerAsync<GetTenantName, string>
{
    [StampTenantAttributeAsync(1)]
    public override Task<string> ExecuteAsync(GetTenantName query, CancellationToken cancellationToken = default)
        => Task.FromResult(Context.Bag.TryGetValue("tenant", out var tenant) ? (string)tenant : "<no tenant>");
}

public static class TenantQueries
{
    public static void AddTenantQueries(this IServiceCollection services) =>
        services.AddDarker()
            .AddAsyncHandlers(registry => registry.Register<GetTenantName, string, GetTenantNameHandler>())
            .RegisterDecorator(typeof(StampTenantDecoratorAsync<,>));
}
```

Executing `GetTenantName` returns `acme`. Remove the attribute and it returns `<no tenant>`: the key is absent, because only a decorator in the pipeline puts it there. Read with `TryGetValue` rather than the indexer for that reason. A custom decorator must also be registered with `RegisterDecorator`; without it, the first query throws a `ConfigurationException` saying the decorator could not be created, and [startup pipeline validation](/contents/DarkerStartupPipelineValidation.md) reports the same mistake before any query runs.

The caller can share the Bag too. Pass your own `QueryContext` as the second argument, `ExecuteAsync(query, context)`, and the pipeline uses that context: values you put in its Bag beforehand reach the handler, and values the pipeline writes are there when the call returns. [Darker Caching](/contents/DarkerCaching.md) uses this to tag cache entries.

## Further Reading

- [Query Pipeline and Decorators](/contents/QueryPipeline.md) - Darker's pipeline in full
- [Building a Pipeline of Request Handlers](/contents/BuildingAPipeline.md) - Brighter's pipeline in full
- [CQRS with Brighter and Darker](/contents/CQRSWithBrighterAndDarker.md) - Why there are two pipelines at all
