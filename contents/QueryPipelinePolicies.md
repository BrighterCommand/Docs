---
description: "Darker's resilience decorators run a query handler inside a Polly resilience pipeline that you register by name, so a query can retry transient failures and stop calling a failing dependency."
layout:
  description:
    visible: false
---

# Query Pipeline Policies

> **How-to** · Applies to **Darker V5** · Prerequisites: [Query Pipeline and Decorators](/contents/QueryPipeline.md)

Darker's resilience decorators run a query handler inside a [Polly](https://github.com/App-vNext/Polly) resilience pipeline that you register by name, so a query can retry transient failures and stop calling a failing dependency. In Darker V5 you register pipelines with `AddDefaultResiliencePipelines()` or `AddResiliencePipelines(registry)`, and a handler opts in with `[UseResiliencePipelineAttributeAsync]`. The older Polly policy path, `[RetryableQueryAttributeAsync]` with `AddDefaultPolicies()` or `AddPolicies(registry)`, still works in V5 but is obsolete and is removed in V6; [Obsolete Query Policies](#obsolete-query-policies-retryablequery-and-addpolicies) covers it.

## Default Query Resilience Pipelines

The simplest way to add resilience is `AddDefaultResiliencePipelines()`:

```csharp
using Microsoft.AspNetCore.Builder;
using Paramore.Darker;
using Paramore.Darker.Extensions.DependencyInjection;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddDarker()
    .AddHandlersFromAssemblies(typeof(Program).Assembly)
    .AddDefaultResiliencePipelines();  // Adds a default retry pipeline and a default circuit breaker pipeline

var app = builder.Build();
app.Run();
```

It registers two pipelines, under the names in `Paramore.Darker.Policies.Constants`:

- **Default retry** (`Constants.RetryPipelineName`): retries up to three times, waiting 50 milliseconds before the first retry and doubling the wait each time. Like any Polly retry with no `ShouldHandle`, it retries every exception except `OperationCanceledException`
- **Default circuit breaker** (`Constants.CircuitBreakerPipelineName`): opens when at least half the calls fail, once two calls have been made, and stays open for 500 milliseconds

Registering a pipeline does not apply it. A pipeline runs only for a handler whose `ExecuteAsync` carries `[UseResiliencePipelineAttributeAsync]`, and the attribute runs the one pipeline it names:

```csharp
using System;
using System.Threading;
using System.Threading.Tasks;
using Paramore.Darker;
using Paramore.Darker.Policies;
using Paramore.Darker.Policies.Attributes;

public sealed record GetOrderQuery(Guid OrderId) : IQuery<OrderData>;

public sealed record OrderData(Guid OrderId, string Status);

public interface IOrderApi
{
    Task<OrderData> GetOrderAsync(Guid orderId, CancellationToken cancellationToken);
}

public sealed class GetOrderQueryHandler : QueryHandlerAsync<GetOrderQuery, OrderData>
{
    private readonly IOrderApi _orderApi;

    public GetOrderQueryHandler(IOrderApi orderApi)
    {
        _orderApi = orderApi;
    }

    [UseResiliencePipelineAttributeAsync(step: 1, policy: Constants.RetryPipelineName)]
    public override async Task<OrderData> ExecuteAsync(
        GetOrderQuery query,
        CancellationToken cancellationToken = default)
    {
        return await _orderApi.GetOrderAsync(query.OrderId, cancellationToken);
    }
}
```

The attribute takes the step first and the pipeline name second. Name the arguments, as above: Brighter's `[UseResiliencePipelineAsync("name", 1)]` does not carry over, because in Darker that attribute name does not compile (`CS0246`) and the name-first order is `CS1503`. A sync handler puts `[UseResiliencePipeline(1, Constants.RetryPipelineName)]` on `Execute`; see [Query Pipeline and Decorators](/contents/QueryPipeline.md) for how steps order decorators.

The defaults are a starting point. Their waits are short, and their circuit breaker opens after two failures, so consider registering your own.

## Custom Query Resilience Pipeline Registry

For more control, build a Polly `ResiliencePipelineRegistry<string>` and pass it to `AddResiliencePipelines`. Each pipeline is a named builder, composed from Polly's strategies:

```csharp
using System;
using System.Net.Http;
using Microsoft.AspNetCore.Builder;
using Paramore.Darker;
using Paramore.Darker.Extensions.DependencyInjection;
using Polly;
using Polly.CircuitBreaker;
using Polly.Registry;
using Polly.Retry;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddDarker()
    .AddHandlersFromAssemblies(typeof(Program).Assembly)
    .AddResiliencePipelines(ConfigureResiliencePipelines());

var app = builder.Build();
app.Run();

static ResiliencePipelineRegistry<string> ConfigureResiliencePipelines()
{
    var registry = new ResiliencePipelineRegistry<string>();

    // Retry only the failures worth retrying, with exponential backoff
    registry.TryAddBuilder(QueryPipelines.ExternalApiRetry, (builder, _) =>
        builder.AddRetry(new RetryStrategyOptions
        {
            ShouldHandle = new PredicateBuilder()
                .Handle<HttpRequestException>()
                .Handle<TimeoutException>(),
            MaxRetryAttempts = 3,
            Delay = TimeSpan.FromMilliseconds(200),
            BackoffType = DelayBackoffType.Exponential
        }));

    // Retry, and stop calling the dependency while it keeps failing.
    // The strategy added first is outermost: the retry wraps the circuit breaker.
    registry.TryAddBuilder(QueryPipelines.ExternalApiRetryAndBreak, (builder, _) =>
        builder
            .AddRetry(new RetryStrategyOptions
            {
                MaxRetryAttempts = 3,
                Delay = TimeSpan.FromMilliseconds(50),
                BackoffType = DelayBackoffType.Exponential
            })
            .AddCircuitBreaker(new CircuitBreakerStrategyOptions
            {
                FailureRatio = 0.5,
                MinimumThroughput = 2,
                BreakDuration = TimeSpan.FromSeconds(30)
            }));

    return registry;
}

public static class QueryPipelines
{
    public const string ExternalApiRetry = "Orders.ExternalApiRetry";
    public const string ExternalApiRetryAndBreak = "Orders.ExternalApiRetryAndBreak";
}
```

The registry needs no particular names. Unlike `AddPolicies`, `AddResiliencePipelines` does not require Darker's two default names to be present, so register only the pipelines your handlers use. Polly v8 also offers timeout, rate limiter, hedging and fallback strategies to compose in the same builder; see the [Polly documentation](https://www.pollydocs.org/).

## Query Retry and Circuit Breaker Together

The decorator runs only the pipeline its attribute names, so naming a circuit breaker on its own gives you a breaker with no retry. To retry *and* break, compose both strategies in one pipeline, as `QueryPipelines.ExternalApiRetryAndBreak` does above, and name that:

```csharp
using System;
using System.Threading;
using System.Threading.Tasks;
using Paramore.Darker;
using Paramore.Darker.Policies.Attributes;

public sealed record GetShipmentQuery(Guid OrderId) : IQuery<ShipmentData>;

public sealed record ShipmentData(Guid OrderId, string Carrier);

public interface IShippingApi
{
    Task<ShipmentData> GetShipmentAsync(Guid orderId, CancellationToken cancellationToken);
}

public sealed class GetShipmentQueryHandler : QueryHandlerAsync<GetShipmentQuery, ShipmentData>
{
    private readonly IShippingApi _shippingApi;

    public GetShipmentQueryHandler(IShippingApi shippingApi)
    {
        _shippingApi = shippingApi;
    }

    [UseResiliencePipelineAttributeAsync(step: 1, policy: "Orders.ExternalApiRetryAndBreak")]
    public override async Task<ShipmentData> ExecuteAsync(
        GetShipmentQuery query,
        CancellationToken cancellationToken = default)
    {
        return await _shippingApi.GetShipmentAsync(query.OrderId, cancellationToken);
    }
}
```

The retry is on the outside, so every attempt passes through the breaker. If the shipping API keeps failing, the first two attempts reach your handler and fail, and the breaker opens; the retries left fail at once with Polly's `BrokenCircuitException`, without reaching your handler, and the query throws it. Each query that names the pipeline while the circuit is open fails the same way, until `BreakDuration` has passed.

Naming a pipeline the registry does not hold throws a `ConfigurationException`, *"Resilience pipeline does not exist in the registry: <name>"*, the first time the handler runs. `ValidatePipelines()` does not check pipeline names, so the host still starts.

## Type-Scoped Query Resilience Pipelines

A pipeline registered with `TryAddBuilder(name, …)` is one shared instance, so every handler that names it shares one circuit breaker's state. To give each result type its own state, register a builder per result type with `TryAddBuilder<TResult>`, and pass `useTypePipeline: true` to the attribute:

```csharp
using System;
using System.Threading;
using System.Threading.Tasks;
using Paramore.Darker;
using Paramore.Darker.Policies.Attributes;
using Polly;
using Polly.CircuitBreaker;
using Polly.Registry;

public sealed record GetInvoiceQuery(Guid OrderId) : IQuery<InvoiceData>;

public sealed record InvoiceData(Guid OrderId, decimal Total);

public static class TypedQueryPipelines
{
    public const string BillingBreaker = "Orders.BillingBreaker";

    public static ResiliencePipelineRegistry<string> Configure()
    {
        var registry = new ResiliencePipelineRegistry<string>();

        // One circuit breaker per result type registered under this name
        registry.TryAddBuilder<InvoiceData>(BillingBreaker, (builder, _) =>
            builder.AddCircuitBreaker(new CircuitBreakerStrategyOptions<InvoiceData>
            {
                FailureRatio = 0.5,
                MinimumThroughput = 2,
                BreakDuration = TimeSpan.FromSeconds(30)
            }));

        return registry;
    }
}

public sealed class GetInvoiceQueryHandler : QueryHandlerAsync<GetInvoiceQuery, InvoiceData>
{
    [UseResiliencePipelineAttributeAsync(step: 1, policy: TypedQueryPipelines.BillingBreaker, useTypePipeline: true)]
    public override Task<InvoiceData> ExecuteAsync(
        GetInvoiceQuery query,
        CancellationToken cancellationToken = default)
    {
        // ... call the billing service
        return Task.FromResult(new InvoiceData(query.OrderId, 0m));
    }
}
```

Register it with `.AddResiliencePipelines(TypedQueryPipelines.Configure())`. A typed lookup finds only a builder registered for that result type: `useTypePipeline: true` against a name registered with the non-generic `TryAddBuilder`, which includes both of `AddDefaultResiliencePipelines()`'s pipelines, throws the same *"Resilience pipeline does not exist in the registry"* `ConfigurationException`.

## Query Resilience Pipeline Naming Convention

`Paramore.Darker.Policies.Constants` holds the names of the default pipelines:

- `Constants.RetryPipelineName` - the default retry pipeline
- `Constants.CircuitBreakerPipelineName` - the default circuit breaker pipeline

**Best practices:**

- Use the constants when you name a default pipeline
- Name your own pipelines for the dependency they protect, such as `"Orders.ExternalApiRetryAndBreak"`, not for the strategy alone
- Keep the names in one constants class, like `QueryPipelines` above, so a handler's attribute and the registry cannot drift apart

## Obsolete Query Policies (RetryableQuery and AddPolicies)

Before V5, Darker's resilience came from Polly's older `Policy` API: a handler carried `[RetryableQuery]`, and the policies came from `AddDefaultPolicies()` or a `PolicyRegistry` passed to `AddPolicies()`. In V5 that path still runs, but its attributes are obsolete:

- ❌ **Obsolete** — `[RetryableQueryAttributeAsync(1)]` on `ExecuteAsync`, with `AddDefaultPolicies()` or `AddPolicies(registry)`. It still retries in V5, but the compiler warns `CS0618`: *"Use UseResiliencePipelineAttributeAsync instead. RetryableQueryAttributeAsync will be removed in V6."*
- ✅ **Current** — `[UseResiliencePipelineAttributeAsync(step: 1, policy: Constants.RetryPipelineName)]` with `AddDefaultResiliencePipelines()`, or a pipeline of your own with `AddResiliencePipelines(registry)`

The sync `[RetryableQuery]` warns the same way: *"Use UseResiliencePipelineAttribute instead. RetryableQueryAttribute will be removed in V6."* The warning is on the attribute alone; `AddDefaultPolicies()` and `AddPolicies()` are not marked obsolete.

You can register both paths in one application, so you can move handlers to pipelines one at a time:

```csharp
using Microsoft.AspNetCore.Builder;
using Paramore.Darker;
using Paramore.Darker.Extensions.DependencyInjection;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddDarker()
    .AddHandlersFromAssemblies(typeof(Program).Assembly)
    .AddDefaultResiliencePipelines()  // For handlers that use [UseResiliencePipelineAttributeAsync]
    .AddDefaultPolicies();            // Only while handlers still use the obsolete [RetryableQueryAttributeAsync]

var app = builder.Build();
app.Run();
```

The rest of this section describes the obsolete path, for handlers that have not moved yet. Every example in it uses `[RetryableQueryAttributeAsync]` with async Polly policies, which is what `AddDefaultPolicies()` registers.

**Sync handlers.** `[RetryableQuery]` on a sync `Execute` retries only with a registry of **sync** policies, passed to `AddPolicies()`. With `AddDefaultPolicies()`, whose policies are async, the first query throws `InvalidCastException`, and `ValidatePipelines()` does not catch it. A sync attribute on `ExecuteAsync` throws a `ConfigurationException` before the handler runs, with policies registered or not; see [Query Pipeline and Decorators](/contents/QueryPipeline.md).

### Default Query Pipeline Policies

❌ **Obsolete** — `AddDefaultPolicies()` registers the default Polly policies for `[RetryableQueryAttributeAsync]`:

```csharp
using Microsoft.AspNetCore.Builder;
using Paramore.Darker;
using Paramore.Darker.Extensions.DependencyInjection;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddDarker()
    .AddHandlersFromAssemblies(typeof(Program).Assembly)
    .AddDefaultPolicies();  // Obsolete path: serves [RetryableQueryAttributeAsync]

var app = builder.Build();
app.Run();
```

The default policies provide:

- **Default retry policy** (`Constants.RetryPolicyName`): retries three times, waiting 50, 100 and 150 milliseconds
- **Default circuit breaker** (`Constants.CircuitBreakerPolicyName`): opens after a single failure and stays open for 500 milliseconds

`[RetryableQueryAttributeAsync]` runs the one policy it names: `Constants.RetryPolicyName` unless you pass another name.

### Custom Query Policy Registry

❌ **Obsolete** — a `PolicyRegistry` of your own, passed to `AddPolicies()`. It registers the policies that the obsolete examples on [Query Pipeline and Decorators](/contents/QueryPipeline.md) name:

```csharp
using System;
using Microsoft.AspNetCore.Builder;
using Paramore.Darker;
using Paramore.Darker.Extensions.DependencyInjection;
using Paramore.Darker.Policies;
using Polly;
using Polly.Registry;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddDarker()
    .AddHandlersFromAssemblies(typeof(Program).Assembly)
    .AddPolicies(ConfigurePolicies());

var app = builder.Build();
app.Run();

static IPolicyRegistry<string> ConfigurePolicies()
{
    // Retry three times, waiting longer before each attempt
    var defaultRetryPolicy = Policy
        .Handle<Exception>()
        .WaitAndRetryAsync(new[]
        {
            TimeSpan.FromMilliseconds(50),   // First retry after 50ms
            TimeSpan.FromMilliseconds(100),  // Second retry after 100ms
            TimeSpan.FromMilliseconds(150)   // Third retry after 150ms
        });

    // Circuit breaker that opens after 1 failure, stays open for 500ms
    var defaultCircuitBreaker = Policy
        .Handle<Exception>()
        .CircuitBreakerAsync(
            exceptionsAllowedBeforeBreaking: 1,
            durationOfBreak: TimeSpan.FromMilliseconds(500));

    // A circuit breaker per dependency, each more tolerant than the default
    var policyRegistry = new PolicyRegistry
    {
        { Constants.RetryPolicyName, defaultRetryPolicy },
        { Constants.CircuitBreakerPolicyName, defaultCircuitBreaker },
        { QueryPolicies.DatabaseCircuitBreaker, Policy.Handle<Exception>().CircuitBreakerAsync(3, TimeSpan.FromSeconds(30)) },
        { QueryPolicies.CustomerDatabaseCircuitBreaker, Policy.Handle<Exception>().CircuitBreakerAsync(3, TimeSpan.FromSeconds(30)) },
        { QueryPolicies.ExternalApiCircuitBreaker, Policy.Handle<Exception>().CircuitBreakerAsync(5, TimeSpan.FromSeconds(60)) }
    };

    return policyRegistry;
}

public static class QueryPolicies
{
    public const string DatabaseCircuitBreaker = "DatabaseCircuitBreaker";
    public const string CustomerDatabaseCircuitBreaker = "CustomerDatabaseCircuitBreaker";
    public const string ExternalApiCircuitBreaker = "ExternalApiCircuitBreaker";
}
```

`AddPolicies()` requires both `Constants.RetryPolicyName` and `Constants.CircuitBreakerPolicyName` in the registry, whatever else you register, and throws a `ConfigurationException` when you call it if either is missing.

### Advanced Query Policy Configurations

❌ **Obsolete** — these are Polly `Policy` API patterns, for registries passed to `AddPolicies()`. In a resilience pipeline, the same choices are options on the strategy: `ShouldHandle`, `OnRetry`, and the circuit breaker's `OnOpened` and `OnClosed`.

**Handle specific exceptions:**

```csharp
using System;
using System.Net.Http;
using Polly;

var retryPolicy = Policy
    .Handle<HttpRequestException>()
    .Or<TimeoutException>()
    .WaitAndRetryAsync(3, retryAttempt =>
        TimeSpan.FromSeconds(Math.Pow(2, retryAttempt)));
```

**Retry with callback:**

```csharp
using System;
using Polly;

var retryPolicy = Policy
    .Handle<Exception>()
    .WaitAndRetryAsync(
        new[] { TimeSpan.FromMilliseconds(100), TimeSpan.FromMilliseconds(200) },
        onRetry: (exception, timeSpan, retryCount, context) =>
        {
            // Log retry attempts
            Console.WriteLine($"Retry {retryCount} after {timeSpan}");
        });
```

**Circuit breaker with callbacks:**

```csharp
using System;
using Polly;

var circuitBreaker = Policy
    .Handle<Exception>()
    .CircuitBreakerAsync(
        exceptionsAllowedBeforeBreaking: 5,
        durationOfBreak: TimeSpan.FromSeconds(30),
        onBreak: (exception, duration) =>
        {
            // Log when circuit opens
            Console.WriteLine($"Circuit breaker opened for {duration}");
        },
        onReset: () =>
        {
            // Log when circuit closes
            Console.WriteLine("Circuit breaker reset");
        });
```

**Retry and circuit breaker in one policy:**

`[RetryableQueryAttributeAsync]` runs the one policy it names, so a handler that names a circuit breaker gets no retry. To retry *and* break, wrap the two and register the wrap under its own name:

```csharp
using System;
using Paramore.Darker.Policies;
using Polly;
using Polly.Registry;

var retry = Policy
    .Handle<Exception>()
    .WaitAndRetryAsync(new[]
    {
        TimeSpan.FromMilliseconds(50),
        TimeSpan.FromMilliseconds(100),
        TimeSpan.FromMilliseconds(150)
    });

var breaker = Policy
    .Handle<Exception>()
    .CircuitBreakerAsync(
        exceptionsAllowedBeforeBreaking: 2,
        durationOfBreak: TimeSpan.FromSeconds(30));

var policyRegistry = new PolicyRegistry
{
    { Constants.RetryPolicyName, retry },
    { Constants.CircuitBreakerPolicyName, breaker },
    { "ExternalApiRetryAndBreak", Policy.WrapAsync(retry, breaker) }
};
```

A handler then names the wrap, `[RetryableQueryAttributeAsync(2, "ExternalApiRetryAndBreak")]`. The retry is on the outside, so every attempt passes through the breaker: after two failures the breaker opens, and the retries left fail at once with `BrokenCircuitException`, without reaching your handler. With pipelines, compose the same pair in one builder, as [Query Retry and Circuit Breaker Together](#query-retry-and-circuit-breaker-together) shows.

For more on Polly, see the [Polly documentation](https://www.pollydocs.org/) and the Brighter documentation on [Supporting Retry and Circuit Breaker](/contents/PolicyRetryAndCircuitBreaker.md).

## Further Reading

- [Query Pipeline and Decorators](/contents/QueryPipeline.md) - The decorators these pipelines and policies drive
- [Supporting Retry and Circuit Breaker](/contents/PolicyRetryAndCircuitBreaker.md) - Brighter's equivalent, in more detail
- [Darker and Brighter Pipelines](/contents/DarkerAndBrighterPipelines.md) - Where the two pipelines agree and differ
