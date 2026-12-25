---
description: "ValidatePipelines() makes Darker check every registered handler and its decorators when the host starts, and report all problems at once instead of on the first query."
layout:
  description:
    visible: false
---

# Darker Startup Pipeline Validation

> **How-to** · Applies to **Darker V5** · Prerequisites: [Darker Basic Configuration](/contents/DarkerBasicConfiguration.md)

`ValidatePipelines()` makes Darker check every registered handler and its decorators when the host starts, and report all problems at once instead of on the first query. Without it, a handler whose attribute names a decorator you never registered compiles, starts and fails only when someone runs that query. With it, the same mistake stops the host before it serves anything. Brighter has the same feature for its handler pipelines: see [Pipeline Validation](/contents/PipelineValidation.md).

## Step 1: Add ValidatePipelines to the Darker Chain

`ValidatePipelines()` is part of the dependency injection package. Call it **last** on the builder that `AddDarker()` returns:

```csharp
using Microsoft.Extensions.Hosting;
using Paramore.Darker.Extensions.DependencyInjection;

var builder = Host.CreateApplicationBuilder(args);

builder.Services.AddDarker()
    .AddHandlersFromAssemblies(typeof(Program).Assembly)
    .AddJsonQueryLogging()
    .ValidatePipelines();

using var host = builder.Build();
await host.RunAsync();
```

**The check runs when the host starts, not when you call it.** `ValidatePipelines()` returns the builder and never throws, and neither does `Build()`. It registers a hosted service, and that service validates once as the host starts: a failure comes out of `host.StartAsync()` (or `RunAsync()`, or `app.Run()` in ASP.NET Core), before any query runs. A test that only builds a service provider therefore sees nothing; use `ValidateAll()` from Step 3 instead.

**End the chain with it, after every registration.** `ValidatePipelines()` takes a snapshot of the service collection when you call it, and its checks of the scope configuration read that snapshot. If you share the request scope with `AddDarkerRequestScope()` (see [Darker Request Scope](/contents/DarkerRequestScope.md)), call that before `AddDarker()`, as `Darker/samples/SampleMinimalApi/` does, so that validation sees it.

`throwOnError` defaults to `true`, so `ValidatePipelines()` and `ValidatePipelines(throwOnError: true)` behave the same.

## Step 2: Read a Validation Failure

Here a handler asks for the query logging decorator, but the registration leaves out `AddJsonQueryLogging()`:

```csharp
using System;
using System.Threading;
using System.Threading.Tasks;
using Microsoft.Extensions.Hosting;
using Paramore.Darker;
using Paramore.Darker.Extensions.DependencyInjection;
using Paramore.Darker.Logging.Attributes;
using Paramore.Darker.PipelineValidation;

var builder = Host.CreateApplicationBuilder(args);

builder.Services.AddDarker()
    .AddAsyncHandlers(registry => registry.Register<GetOrder, string, GetOrderHandler>())
    .ValidatePipelines();   // AddJsonQueryLogging() is missing

using var host = builder.Build();

try
{
    await host.StartAsync();
}
catch (PipelineValidationException ex)
{
    Console.WriteLine(ex.Message);
}

public sealed record GetOrder(int Id) : IQuery<string>;

public sealed class GetOrderHandler : QueryHandlerAsync<GetOrder, string>
{
    [QueryLoggingAttributeAsync(1)]
    public override Task<string> ExecuteAsync(GetOrder query, CancellationToken cancellationToken = default)
        => Task.FromResult($"order {query.Id}");
}
```

`StartAsync()` throws `PipelineValidationException`, from the `Paramore.Darker.PipelineValidation` namespace. Its message, as emitted:

```text
Pipeline validation failed with 1 error(s):
[DecoratorResolvable] Handler 'GetOrderHandler': Handler 'GetOrderHandler' for query 'GetOrder' in the registry path 'Async' uses 'QueryLoggingDecoratorAsync<,>', which is not registered. Register it with the container.
```

Each finding is one line, `[RuleId] Source: Message`, and the rule id tells you what to fix. **One exception carries every finding**: two mistakes give `Pipeline validation failed with 2 error(s):` and two lines. The count in the first line counts errors only; warnings are listed below the errors too, so the number of lines can be larger than the count. The exception's `Result` property holds the same findings as objects.

Add `.AddJsonQueryLogging()` before `.ValidatePipelines()` and the host starts, with `Pipeline validation found no problems` logged at `Debug`.

## Step 3: Validate Without Stopping the Host

Pass `throwOnError: false` to report problems without stopping the host:

```csharp
using System;
using Microsoft.Extensions.Hosting;
using Paramore.Darker.Extensions.DependencyInjection;

var builder = Host.CreateApplicationBuilder(args);

builder.Services.AddDarker()
    .AddHandlersFromAssemblies(typeof(Program).Assembly)
    .ValidatePipelines(throwOnError: false);

using var host = builder.Build();

var result = host.Services.ValidateAll();
foreach (var error in result.Errors)
    Console.WriteLine($"[{error.RuleId}] {error.Source}: {error.Message}");

await host.RunAsync();
```

Each error is then logged at `Error`, under the category `Paramore.Darker.Extensions.DependencyInjection.DarkerValidationHostedService`, with the template `Pipeline validation [{RuleId}] {Source}: {Message}`. For Step 2's handler:

```text
Pipeline validation [DecoratorResolvable] Handler 'GetOrderHandler': Handler 'GetOrderHandler' for query 'GetOrder' in the registry path 'Async' uses 'QueryLoggingDecoratorAsync<,>', which is not registered. Register it with the container.
```

**The host starts, and the problem is still there.** The first query through that handler throws `ConfigurationException` (*"Decorator could not be created for type: …QueryLoggingDecoratorAsync… Ensure it is registered in the decorator registry."*), exactly as it would with no validation at all. `throwOnError: false` changes how you hear about the problem, not whether the query works.

`ValidateAll()` is the on-demand form: an extension on the built `IServiceProvider` that returns a `PipelineValidationResult` and never throws, whatever it finds. Its `IsValid`, `Errors` and `Warnings` give you the findings, each with a `RuleId`, `Severity`, `Source` and `Message`. Use it in a test or a health check.

## Step 4: Keep Handlers Public

A handler is the public face of a module, and validation enforces that. An `internal` handler that you register explicitly runs, but `ValidatePipelines()` stops the host with:

```text
[HandlerPublic] Handler 'InternalStockHandler': Handler 'InternalStockHandler' is not public. Make it public, because a handler is the public facade of a module.
```

The same handler declared `public` validates clean and runs:

```csharp
using System.Threading;
using System.Threading.Tasks;
using Microsoft.Extensions.Hosting;
using Paramore.Darker;
using Paramore.Darker.Extensions.DependencyInjection;

var builder = Host.CreateApplicationBuilder(args);

builder.Services.AddDarker()
    .AddAsyncHandlers(registry => registry.Register<GetStock, int, StockHandler>())
    .ValidatePipelines();

using var host = builder.Build();
await host.RunAsync();

public sealed record GetStock(string Sku) : IQuery<int>;

public sealed class StockHandler : QueryHandlerAsync<GetStock, int>
{
    public override Task<int> ExecuteAsync(GetStock query, CancellationToken cancellationToken = default)
        => Task.FromResult(7);
}
```

The rule tests whether the type is visible outside its assembly, so a `public` handler nested inside an `internal` class fails `[HandlerPublic]` too.

**Assembly scanning never sees an internal handler.** `AddHandlersFromAssemblies` skips it, so it is never registered and no validation rule reports it. The first query for it throws `ConfigurationException` (*"No async handler registered for query: GetStock. …"*). Making every handler `public` avoids both failures.

## Further Reading

- [Pipeline Validation](/contents/PipelineValidation.md) — Brighter's startup validation for its handler pipelines
- [Query Pipeline and Decorators](/contents/QueryPipeline.md) — the decorators and attributes that validation checks
- [Darker Basic Configuration](/contents/DarkerBasicConfiguration.md) — registering Darker and its handlers
- [Darker Configuration Reference](/contents/DarkerConfigurationReference.md) — query processor lifetime and handler registration options
- Full working example: `Darker/samples/SampleMinimalApi/`, whose registration chain ends with `ValidatePipelines()`
- The design rationale for startup validation: `Darker/docs/adr/0025-pipeline-validation-at-startup.md`
