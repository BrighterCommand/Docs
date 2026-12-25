---
description: "Darker streams a query's results through IStreamQuery<TResult> and ExecuteStream, so a caller reads each item as it arrives instead of waiting for a whole list."
layout:
  description:
    visible: false
---

# Darker Streaming Queries

> **How-to** · Applies to **Darker V5** · Prerequisites: [Queries and Query Objects](/contents/QueriesAndQueryObjects.md)

Darker streams a query's results through [`IStreamQuery<TResult>`](/contents/Glossary.md#stream-query) and `ExecuteStream`, so a caller reads each item as it arrives instead of waiting for a whole list. The handler is an async iterator that yields items one at a time, and the query processor hands each item on as the handler produces it.

Streaming is part of the core `Paramore.Darker` package, which the dependency injection package brings with it:

```bash
dotnet add package Paramore.Darker.Extensions.DependencyInjection --version 5.0.0
```

## Step 1: Define a Stream Query

A stream query implements `IStreamQuery<TResult>`, where `TResult` is the type of **one item**, not of the whole sequence:

```csharp
using Paramore.Darker;

// TResult is the item type: each item is an OrderLine, not a list of them
public sealed record GetOrderLines(string OrderId) : IStreamQuery<OrderLine>;

public sealed record OrderLine(string OrderId, int LineNumber, string Sku);
```

**A collection result is not a stream.** A query declared as `IQuery<IEnumerable<OrderLine>>` is an ordinary query: it goes through `ExecuteAsync` and returns the whole collection once its handler has finished. See [Query Result Types](/contents/QueryResultTypes.md) for results of that kind.

`IStreamQuery<TResult>` extends `IQuery<TResult>`, so passing a stream query to `ExecuteAsync` compiles. It then throws `ConfigurationException` (*"No async handler registered for query: …"*), because a stream query's handler is a stream handler. Use `ExecuteStream`, as in Step 4.

## Step 2: Write a Stream Query Handler

Derive the handler from `StreamQueryHandler<TQuery, TResult>` and write `ExecuteAsync` as an async iterator, returning `IAsyncEnumerable<TResult>`:

```csharp
using System.Collections.Generic;
using System.Runtime.CompilerServices;
using System.Threading;
using System.Threading.Tasks;
using Paramore.Darker;

public sealed record GetOrderLines(string OrderId) : IStreamQuery<OrderLine>;

public sealed record OrderLine(string OrderId, int LineNumber, string Sku);

public sealed class GetOrderLinesHandler : StreamQueryHandler<GetOrderLines, OrderLine>
{
    public override async IAsyncEnumerable<OrderLine> ExecuteAsync(
        GetOrderLines query,
        [EnumeratorCancellation] CancellationToken cancellationToken = default)
    {
        for (var line = 1; line <= 3; line++)
        {
            await Task.Delay(10, cancellationToken); // stands in for reading the next row
            yield return new OrderLine(query.OrderId, line, $"SKU-{line}");
        }
    }
}
```

`[EnumeratorCancellation]` marks the parameter that receives the token given to the stream, whichever way Step 4 passes it. You can also implement `IStreamQueryHandler<TQuery, TResult>` directly instead of deriving from the base class.

**Pass the token on.** Darker does not check the token between items: it is your handler that stops a cancelled stream, by handing the token to the calls it awaits, as `Task.Delay` does here, or by checking it. A handler that ignores its token goes on yielding every item after the token is cancelled.

## Step 3: Register the Handler

Register the assembly that holds your stream handlers with `AddHandlersFromAssemblies`, as for any other handler:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Darker.Extensions.DependencyInjection;

var services = new ServiceCollection();
services.AddLogging();

services.AddDarker()
    .AddHandlersFromAssemblies(typeof(Program).Assembly);
```

The scan registers every public, concrete class that implements `IStreamQueryHandler<TQuery, TResult>`, whether directly or through `StreamQueryHandler<TQuery, TResult>`. It skips internal and abstract classes, and classes with the right method but not the interface. To register one handler explicitly instead, use `AddStreamHandlers(r => r.Register<GetOrderLines, OrderLine, GetOrderLinesHandler>())`. If you build a `ServiceCollection` yourself, as here, call `AddLogging()` too: without it the first stream throws a `TypeInitializationException`.

**A missing handler is found late.** If no handler is registered for a stream query, `ExecuteStream` still returns without an error. The first `MoveNextAsync`, that is, the first pass of your `await foreach`, throws `ConfigurationException`: *"No stream handler registered for query: …"*. `ValidatePipelines()` does not report a stream query with no handler, so check that each one runs.

## Step 4: Execute the Stream

Call `ExecuteStream` on `IQueryProcessor` and read the items with `await foreach`:

```csharp
using System;
using System.Threading;
using System.Threading.Tasks;
using Paramore.Darker;

public sealed record GetOrderLines(string OrderId) : IStreamQuery<OrderLine>;

public sealed record OrderLine(string OrderId, int LineNumber, string Sku);

public sealed class OrderLinePrinter(IQueryProcessor queryProcessor)
{
    public async Task PrintAsync(string orderId, CancellationToken cancellationToken = default)
    {
        await foreach (var line in queryProcessor.ExecuteStream(
            new GetOrderLines(orderId), cancellationToken: cancellationToken))
        {
            Console.WriteLine($"{line.LineNumber}: {line.Sku}");
        }
    }
}
```

**Pass the token by name.** The second parameter of `ExecuteStream` is the query context, not the token, so a token passed second does not compile (`CS1503`).

Name the argument, as here, or pass the token with `.WithCancellation(cancellationToken)` on the stream; the two behave the same.

How a stream behaves as you read it:

- **Nothing runs until you read.** Calling `ExecuteStream` only creates the stream. Darker builds the pipeline and runs the handler when the `await foreach` asks for the first item.
- **An exception arrives at the item that hit it.** The items before it are delivered first, and the exception reaches your loop as the handler threw it, not wrapped. A configuration error, such as Step 3's missing handler, arrives the same way at the first item. Put the `try` around the `await foreach`, not around the `ExecuteStream` call.
- **Cancel the token and the next read throws.** With Step 2's handler, cancelling the token makes the next `MoveNextAsync` throw `OperationCanceledException` (here `TaskCanceledException`, from `Task.Delay`). A token that is already cancelled throws before the first item.
- **Leaving the loop ends the stream.** A `break` disposes the stream, and the handler's `finally` blocks run.

## Step 5: Decorate a Stream

A stream handler takes stream attributes: `[StreamQueryLogging(step)]` and `[UseResiliencePipelineStream(step, policy)]`. They have no `…AttributeAsync` twins. **Each stream decorator must also be registered**, because no package call registers them:

```csharp
using System.Collections.Generic;
using System.Runtime.CompilerServices;
using System.Threading;
using System.Threading.Tasks;
using Microsoft.Extensions.DependencyInjection;
using Paramore.Darker;
using Paramore.Darker.Extensions.DependencyInjection;
using Paramore.Darker.Logging.Attributes;
using Paramore.Darker.Logging.Handlers;
using Paramore.Darker.Policies;
using Paramore.Darker.Policies.Attributes;
using Paramore.Darker.Policies.Handlers;

var services = new ServiceCollection();
services.AddLogging();

var darker = services.AddDarker()
    .AddHandlersFromAssemblies(typeof(GetShipmentsHandler).Assembly)
    .AddDefaultResiliencePipelines();

// No package registers the stream decorators: register each one your handlers use
darker.RegisterDecorator(typeof(StreamQueryLoggingDecorator<,>));
darker.RegisterDecorator(typeof(UseResiliencePipelineStreamHandler<,>));

public sealed record GetShipments(string CustomerId) : IStreamQuery<string>;

public sealed class GetShipmentsHandler : StreamQueryHandler<GetShipments, string>
{
    [StreamQueryLogging(1)]
    [UseResiliencePipelineStream(2, Constants.RetryPipelineName)]
    public override async IAsyncEnumerable<string> ExecuteAsync(
        GetShipments query,
        [EnumeratorCancellation] CancellationToken cancellationToken = default)
    {
        await Task.Yield();
        yield return $"{query.CustomerId}-SHP-1";
        yield return $"{query.CustomerId}-SHP-2";
    }
}
```

`RegisterDecorator` returns `IQueryProcessorExtensionBuilder`, not the builder `AddDarker()` returns, so it ends a fluent chain: hence the `darker` variable. Without the registration the attribute still compiles, and the first `MoveNextAsync` throws `ConfigurationException`: *"Stream decorator could not be created for type: … Ensure it is registered in the decorator registry."* `AddDefaultResiliencePipelines()` registers the pipelines and the resilience decorators for ordinary handlers, not the stream one.

What each decorator does:

- **`[StreamQueryLogging]`** logs the query when the stream starts and, when it ends, the number of items and the elapsed time. If the handler throws, it also logs an Error with the number of items delivered, and the exception still reaches your loop unchanged.
- **`[UseResiliencePipelineStream]`** covers opening the stream and producing the first item, not the whole enumeration. A failure before the first item is retried: with `Constants.RetryPipelineName`, up to three times, after which the last attempt's exception reaches your loop. A failure after the first item is not retried, so items already delivered are not delivered again. The pipelines come from `AddDefaultResiliencePipelines()` or `AddResiliencePipelines(registry)`, as [Query Pipeline Policies](/contents/QueryPipelinePolicies.md) describes; without either, the first read throws `ConfigurationException` (*"No resilience pipeline provider is configured."*).

**Use the stream attributes only on stream handlers.** A query attribute such as `[UseResiliencePipelineAttributeAsync]` or `[FallbackPolicyAttributeAsync]` on a stream handler's `ExecuteAsync` compiles, then throws `ConfigurationException` at the first `MoveNextAsync` (*"Stream handler has async attribute(s) on ExecuteAsync. …"*); a stream attribute on an async handler's `ExecuteAsync` throws `ConfigurationException` on its first query.

`ValidatePipelines()` reports both mistakes at startup: a wrong-kind attribute as `DecoratorAttributeKind`, an unregistered stream decorator as `DecoratorResolvable`. It does not check the pipeline name, so a name missing from the registry throws `ConfigurationException` (*"Resilience pipeline does not exist in the registry: …"*) at the first `MoveNextAsync`.

## Further Reading

- [Query Pipeline and Decorators](/contents/QueryPipeline.md) — how decorators and their steps form a query pipeline
- [Query Pipeline Policies](/contents/QueryPipelinePolicies.md) — registering resilience pipelines and naming them in an attribute
- [Query Result Types](/contents/QueryResultTypes.md) — results that are returned whole, including collections
- [Darker Configuration Reference](/contents/DarkerConfigurationReference.md) — query processor lifetime and handler registration options
- The design rationale for streaming queries: `Darker/docs/adr/0019-streaming-query-pipeline.md`
