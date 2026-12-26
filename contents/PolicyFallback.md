---
description: "A Fallback is a backstop exception handler, which runs when a request has failed and lets you take compensating action."
layout:
  description:
    visible: false
---

# Fallback

> **How-to** · Applies to **Brighter V10**

A Fallback is a backstop exception handler, which runs when a request has failed and lets you take compensating action. You might undo partially committed work, issue a compensating transaction, or queue the work for later delivery (perhaps using the [External Bus](/contents/ImplementingExternalBus.md)).

To support this we provide a **IHandleRequests\<TRequest\>Fallback** method. In the Fallback method you write your code to run in the event of failure.

## Calling the Fallback Pipeline

We provide a **FallbackPolicy** Attribute that you can use on your **IHandleRequests\<TRequest\>.Handle()** method. The implementation of the **Fallback Policy Handler** is straightforward: it creates a backstop exception handler by encompassing later requests in the [Request Handling Pipeline](/contents/BuildingAPipeline.md) in a try\...catch block. You can configure it to catch all exceptions, or just [Broken Circuit Exceptions](/contents/PolicyRetryAndCircuitBreaker.md) when a Circuit Breaker has tripped.

When the **Fallback Policy Handler** catches an exception it calls the **IHandleRequests\<TRequest\>.Fallback()** method of the next Handler in the pipeline, as determined by **IHandleRequests\<TRequest\>.Successor**

The implementation of **RequestHandler\<T\>.Fallback()** uses the same [Russian Doll](/contents/BuildingAPipeline.md) approach as it uses for **RequestHandler\<T\>.Handle()**. This means that the request to take compensating action for failure, flows through the same pipeline as the request for service, allowing each Handler in the chain to contribute.

In addition the **Fallback Policy Handler** makes the originating exception available to subsequent Handlers using the **Context Bag** with the key: **CAUSE_OF_FALLBACK_EXCEPTION**

## Using the FallbackPolicy Attribute

The following example shows a Handler with **Request Handler Attributes** for [Retry and Circuit Breaker policies](/contents/PolicyRetryAndCircuitBreaker.md) that is configured with a **Fallback Policy** which catches a **Broken Circuit Exception** (raised when the Circuit Breaker is tripped) and initiates the Fallback chain.

### Example with Resilience Pipelines (V10)

```csharp
using System;
using Microsoft.Extensions.Logging;
using Paramore.Brighter;
using Paramore.Brighter.Policies.Attributes;
using Paramore.Brighter.Policies.Handlers;
using Polly.CircuitBreaker;

public class MyFallbackProtectedHandler(
    IExternalService externalService,
    IRetryQueue retryQueue,
    IAmACommandProcessor commandProcessor,
    ILogger<MyFallbackProtectedHandler> logger) : RequestHandler<MyCommand>
{
    [FallbackPolicy(backstop: false, circuitBreaker: true, step: 1)]
    [UseResiliencePipeline("MyCircuitBreakerAndRetryPipeline", step: 2)]
    public override MyCommand Handle(MyCommand command)
    {
        // Do some work that can fail
        externalService.Call(command);
        return base.Handle(command);
    }

    public override MyCommand Fallback(MyCommand command)
    {
        if (Context.Bag.ContainsKey(FallbackPolicyHandler<MyCommand>.CAUSE_OF_FALLBACK_EXCEPTION))
        {
            var exception = Context.Bag[FallbackPolicyHandler<MyCommand>.CAUSE_OF_FALLBACK_EXCEPTION] as Exception;

            // Log the failure
            logger.LogError(exception, "Handler failed, executing fallback");

            // Take compensating action
            if (exception is BrokenCircuitException)
            {
                // Circuit breaker is open, queue for later retry
                retryQueue.QueueForRetry(command);
            }
            else
            {
                // Other failure, send compensating transaction
                commandProcessor.Send(new UndoCommand { OriginalCommandId = command.Id });
            }
        }
        return base.Fallback(command);
    }
}
```

### Example with Legacy Policies (V9)

<!-- blockcheck: skip V9 form, shown beside its V10 replacement (under Legacy Policies (V9)) -->
```csharp
public class MyFallbackProtectedHandler: RequestHandler<MyCommand>
{
    [FallbackPolicy(backstop: false, circuitBreaker: true, step: 1)]
    [UsePolicy(new [] {"MyCircuitBreakerStrategy", "MyRetryStrategy"}, step: 2)]
    public override MyCommand Handle(MyCommand command)
    {
        /*Do some work that can fail*/
    }

    public override MyCommand Fallback(MyCommand command)
    {
        if (Context.Bag.ContainsKey(FallbackPolicyHandler<MyCommand>.CAUSE_OF_FALLBACK_EXCEPTION))
        {
            /*Use fallback information to determine what action to take*/
        }
        return base.Fallback(command);
    }
}
```

## Scope of a Fallback

Where you put any **FallbackPolicy** attribute determines what exceptions it will call your Fallback method to guard against. This is controlled by the **Step** parameter. Remember that you encapsulate anything with a higher **Step** and can react to an exception thrown there.

### Pipeline Order

```csharp
using Paramore.Brighter.Policies.Attributes;

[FallbackPolicy(backstop: true, circuitBreaker: false, step: 1)] // Outermost: Catches ALL exceptions
[UseResiliencePipeline("CircuitBreakerAndRetry", step: 2)]        // Inside: circuit breaker, then retry
public override MyCommand Handle(MyCommand command)
{
    // Handler logic
    return base.Handle(command);
}
```

**Execution flow**:

1. Fallback wraps everything (catches all exceptions from step 2 and the handler)
2. The pipeline's circuit breaker wraps its retry and the handler (fails fast if open)
3. The pipeline's retry wraps the handler (retries on failures)
4. Handler executes

`CircuitBreakerAndRetry` is one pipeline that adds its circuit breaker before its retry: a handler method takes one `[UseResiliencePipeline]`, and the first strategy added to a pipeline is its outermost. See [Combining Multiple Strategies](/contents/PolicyRetryAndCircuitBreaker.md#combining-multiple-strategies).

If the handler throws an exception:

1. Retry catches it and retries (up to max attempts)
2. If retries are exhausted, the last exception propagates through the circuit breaker, which records the failure, to Fallback, which calls your `Fallback()` method with that exception — including on the call that trips the breaker
3. Once the breaker is open, later calls fail fast with `BrokenCircuitException` without running the handler, and Fallback receives that instead

## Fallback Policy Options

### backstop Parameter

When `backstop: true`, the Fallback Policy catches **all exceptions**, not just circuit breaker exceptions.

```csharp
using Paramore.Brighter.Policies.Attributes;

[FallbackPolicy(backstop: true, circuitBreaker: false, step: 1)]
public override MyCommand Handle(MyCommand command)
{
    // Any exception will trigger fallback
    return base.Handle(command);
}
```

### circuitBreaker Parameter

When `circuitBreaker: true` (and `backstop: false`), the Fallback Policy only catches **BrokenCircuitException** exceptions.

```csharp
using Paramore.Brighter.Policies.Attributes;

[FallbackPolicy(backstop: false, circuitBreaker: true, step: 1)]
[UseResiliencePipeline("MyCircuitBreakerPipeline", step: 2)]
public override MyCommand Handle(MyCommand command)
{
    // Only BrokenCircuitException will trigger fallback
    return base.Handle(command);
}
```

## Common Fallback Patterns

### 1. Compensating Transaction

When a handler fails, issue a compensating transaction to undo any partially committed work.

```csharp
using System;
using Microsoft.Extensions.Logging;
using Paramore.Brighter;
using Paramore.Brighter.Policies.Handlers;

public override MyCommand Fallback(MyCommand command)
{
    if (Context.Bag.ContainsKey(FallbackPolicyHandler<MyCommand>.CAUSE_OF_FALLBACK_EXCEPTION))
    {
        var exception = Context.Bag[FallbackPolicyHandler<MyCommand>.CAUSE_OF_FALLBACK_EXCEPTION] as Exception;
        _logger.LogError(exception, "Handler failed, issuing compensating transaction");

        // Send compensating command to undo changes
        _commandProcessor.Send(new CancelOrderCommand
        {
            OrderId = command.OrderId,
            Reason = "Handler failure"
        });
    }
    return base.Fallback(command);
}
```

### 2. Queue for Later Delivery

When a circuit breaker opens (service is down), queue the message for later retry using the [External Bus](ImplementingExternalBus.md).

```csharp
using System;
using Microsoft.Extensions.Logging;
using Paramore.Brighter;
using Paramore.Brighter.Policies.Handlers;
using Polly.CircuitBreaker;

public override MyCommand Fallback(MyCommand command)
{
    if (Context.Bag.ContainsKey(FallbackPolicyHandler<MyCommand>.CAUSE_OF_FALLBACK_EXCEPTION))
    {
        var exception = Context.Bag[FallbackPolicyHandler<MyCommand>.CAUSE_OF_FALLBACK_EXCEPTION] as Exception;

        if (exception is BrokenCircuitException)
        {
            _logger.LogWarning("Circuit breaker open, queueing message for later delivery");

            // Use External Bus to queue message for later retry
            _commandProcessor.Post(command, new RequestContext());
        }
    }
    return base.Fallback(command);
}
```

### 3. Default Value or Cached Response

When a handler fails, return a default value or cached response for graceful degradation.

```csharp
using Microsoft.Extensions.Logging;
using Paramore.Brighter;
using Paramore.Brighter.Policies.Attributes;
using Paramore.Brighter.Policies.Handlers;

public class GetProductHandler(
    IProductService productService,
    IProductCache cache,
    ILogger<GetProductHandler> logger) : RequestHandler<GetProductQuery>
{
    [FallbackPolicy(backstop: true, circuitBreaker: false, step: 1)]
    [UseResiliencePipeline("ProductServicePipeline", step: 2)]
    public override GetProductQuery Handle(GetProductQuery query)
    {
        // Call external product service
        query.Product = productService.GetProduct(query.ProductId);
        return base.Handle(query);
    }

    public override GetProductQuery Fallback(GetProductQuery query)
    {
        if (Context.Bag.ContainsKey(FallbackPolicyHandler<GetProductQuery>.CAUSE_OF_FALLBACK_EXCEPTION))
        {
            logger.LogWarning("Product service failed, returning cached value");

            // Return cached product or default
            query.Product = cache.GetProduct(query.ProductId) ?? Product.Default;
        }
        return base.Fallback(query);
    }
}
```

### 4. Alert and Fail Gracefully

Log critical errors and alert operations team, then fail gracefully.

```csharp
using System;
using Microsoft.Extensions.Logging;
using Paramore.Brighter;
using Paramore.Brighter.Policies.Handlers;

public class MyAlertingHandler(
    IAlertService alertService,
    IFailedCommandRepository failedCommandRepository,
    ILogger<MyAlertingHandler> logger) : RequestHandler<MyCommand>
{
    // ... Handle, with its FallbackPolicy attribute

    public override MyCommand Fallback(MyCommand command)
    {
        if (Context.Bag.ContainsKey(FallbackPolicyHandler<MyCommand>.CAUSE_OF_FALLBACK_EXCEPTION))
        {
            var exception = Context.Bag[FallbackPolicyHandler<MyCommand>.CAUSE_OF_FALLBACK_EXCEPTION] as Exception;

            // Log critical error
            logger.LogCritical(exception, "Critical handler failure for command {CommandId}", command.Id);

            // Alert operations team (e.g., PagerDuty, Slack, etc.)
            alertService.SendAlert(new Alert
            {
                Severity = AlertSeverity.Critical,
                Message = $"Handler failed: {exception.Message}",
                Context = command
            });

            // Mark command as failed for later investigation
            failedCommandRepository.Add(new FailedCommand
            {
                CommandId = command.Id,
                Exception = exception,
                Timestamp = DateTime.UtcNow
            });
        }
        return base.Fallback(command);
    }
}
```

## Integration with Polly Fallback Strategy

> **Note**: Polly v8 also provides a [Fallback resilience strategy](https://www.pollydocs.org/strategies/fallback.html). Brighter's `FallbackPolicy` attribute and Polly's Fallback strategy serve different purposes:

| Feature | Brighter FallbackPolicy | Polly Fallback Strategy |
|---------|-------------------------|-------------------------|
| **Purpose** | Calls handler's `Fallback()` method for compensating actions | Returns alternative value/result |
| **Use Case** | Compensating transactions, queuing for retry, complex recovery logic | Simple value substitution, cached responses |
| **Flow** | Flows through handler pipeline (Russian Doll) | Returns value directly |
| **Access** | Full access to handler dependencies and context | Limited to callback scope |

You can use both together. A Polly fallback in a pipeline that `[UseResiliencePipeline]` attaches can only substitute the request, so it cannot hand your handler a value. To get a default `Product`, run the service call through a pipeline typed for `Product`, inside the handler, and keep Brighter's `FallbackPolicy` for the order-level recovery:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter;
using Paramore.Brighter.Policies.Attributes;
using Paramore.Brighter.Policies.Handlers;
using Polly;
using Polly.CircuitBreaker;
using Polly.Fallback;
using Polly.Registry;
using Polly.Retry;

// Configure Polly Fallback for simple value substitution, in a pipeline typed for Product
resiliencePipelineRegistry.TryAddBuilder<Product>("ProductServiceWithFallback",
    (builder, context) => builder
        .AddFallback(new FallbackStrategyOptions<Product>
        {
            FallbackAction = args => Outcome.FromResultAsValueTask(Product.Default)
        })
        .AddCircuitBreaker(new CircuitBreakerStrategyOptions<Product>())
        .AddRetry(new RetryStrategyOptions<Product>()));

// Brighter does not put the registry in the container; register the same instance yourself
services.AddSingleton(resiliencePipelineRegistry);

// Use Brighter FallbackPolicy for complex recovery logic
public class ProcessOrderHandler(
    ResiliencePipelineRegistry<string> pipelines,
    IProductService productService,
    IOrderService orderService) : RequestHandler<ProcessOrderCommand>
{
    [FallbackPolicy(backstop: true, circuitBreaker: false, step: 1)]
    public override ProcessOrderCommand Handle(ProcessOrderCommand command)
    {
        // Polly's fallback returns the default product if the service call fails
        var product = pipelines.GetPipeline<Product>("ProductServiceWithFallback")
            .Execute(() => productService.GetProduct(command.ProductId));

        // Process order with product
        orderService.CreateOrder(command, product);

        return base.Handle(command);
    }

    public override ProcessOrderCommand Fallback(ProcessOrderCommand command)
    {
        // Brighter fallback handles order-level compensating actions
        if (Context.Bag.ContainsKey(FallbackPolicyHandler<ProcessOrderCommand>.CAUSE_OF_FALLBACK_EXCEPTION))
        {
            // Cancel order, refund payment, notify customer, etc.
            orderService.CancelOrder(command.OrderId);
        }
        return base.Fallback(command);
    }
}
```

## Fallback Best Practices

1. **Use Backstop Sparingly**: Only catch all exceptions (`backstop: true`) when you have comprehensive recovery logic. Otherwise, use `circuitBreaker: true` to catch only circuit breaker exceptions.

2. **Log Exceptions**: Always log the exception from the context bag for debugging and monitoring.

3. **Idempotent Compensating Actions**: Ensure your compensating actions are idempotent in case the fallback is called multiple times.

4. **Consider Transactional Integrity**: When using compensating transactions, ensure they maintain eventual consistency.

5. **Monitor Fallback Execution**: Add metrics and logging to track how often fallbacks are executed (indicates system health).

6. **Test Fallback Logic**: Unit test your `Fallback()` methods to ensure they handle failures correctly.

7. **Use External Bus for Retry**: When queueing failed commands for retry, use the [External Bus](ImplementingExternalBus.md) to ensure durability.

8. **Combine with Circuit Breakers**: Fallback works well with circuit breakers to prevent cascading failures and provide graceful degradation.

## Further Reading

- [Retry and Circuit Breaker](PolicyRetryAndCircuitBreaker.md)
- [Building a Handler Pipeline](BuildingAPipeline.md)
- [Using the Context Bag](UsingTheContextBag.md)
- [External Bus](ImplementingExternalBus.md)
- [Polly Fallback Strategy](https://www.pollydocs.org/strategies/fallback.html)
- [Query Pipeline Policies](/contents/QueryPipelinePolicies.md) - Polly resilience pipelines on Darker query handlers
