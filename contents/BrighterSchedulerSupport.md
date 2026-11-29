---
description: "In distributed applications, it is often necessary to schedule messages for deferred execution—whether for implementing delayed workflows, retry mechanisms, or time-based business processes."
layout:
  description:
    visible: false
---

# Brighter Scheduler Support

> **Explanation** · Applies to **Brighter V10**

In distributed applications, it is often necessary to schedule messages for deferred execution—whether for implementing delayed workflows, retry mechanisms, or time-based business processes. Brighter provides built-in scheduling capabilities to handle these scenarios.

## Brighter Scheduler Overview

Brighter's scheduling support allows you to:

- **Defer message delivery** to a specific time or after a delay
- **Schedule commands and events** for future execution
- **Implement retry with delay** for transient failures
- **Build time-based workflows** and business processes

Scheduling integrates seamlessly with Brighter's messaging infrastructure, supporting both in-process handlers and external message brokers.

## Brighter Scheduler Use Cases

Common scenarios for message scheduling include:

- **Delayed Notifications**: Send reminder emails after a delay (e.g., "Complete your registration")
- **Retry with Backoff**: Retry failed operations with exponential backoff
- **Time-Based Workflows**: Execute business processes at specific times (e.g., "End of day reports")
- **Rate Limiting**: Spread message processing over time to avoid overwhelming downstream systems
- **Grace Periods**: Defer actions to allow for cancellation (e.g., "Cancel order within 30 minutes")
- **Scheduled Jobs**: Trigger recurring or one-time tasks at predetermined times

## Scheduling Methods

The `IAmACommandProcessor` interface provides methods for scheduling delayed messages:

```csharp
using System;
using System.Collections.Generic;
using System.Threading;
using System.Threading.Tasks;
using Paramore.Brighter;

public interface IAmACommandProcessor
{
    // ... the immediate overloads, and the synchronous Send, Publish and Post

    Task<string> SendAsync<TRequest>(DateTimeOffset at, TRequest command, RequestContext? requestContext = null, bool continueOnCapturedContext = true, CancellationToken cancellationToken = default) where TRequest : class, IRequest;
    Task<string> SendAsync<TRequest>(TimeSpan delay, TRequest command, RequestContext? requestContext = null, bool continueOnCapturedContext = true, CancellationToken cancellationToken = default) where TRequest : class, IRequest;
    Task<string> PublishAsync<TRequest>(DateTimeOffset at, TRequest @event, RequestContext? requestContext = null, bool continueOnCapturedContext = true, CancellationToken cancellationToken = default) where TRequest : class, IRequest;
    Task<string> PublishAsync<TRequest>(TimeSpan delay, TRequest @event, RequestContext? requestContext = null, bool continueOnCapturedContext = true, CancellationToken cancellationToken = default) where TRequest : class, IRequest;
    Task<string> PostAsync<TRequest>(DateTimeOffset at, TRequest request, RequestContext? requestContext = null, Dictionary<string, object>? args = null, bool continueOnCapturedContext = true, CancellationToken cancellationToken = default) where TRequest : class, IRequest;
    Task<string> PostAsync<TRequest>(TimeSpan delay, TRequest request, RequestContext? requestContext = null, Dictionary<string, object>? args = null, bool continueOnCapturedContext = true, CancellationToken cancellationToken = default) where TRequest : class, IRequest;
}
```

### Method Parameters

#### DateTimeOffset at

Specifies the **absolute time** when the message should be delivered:

```csharp
using System;
using Paramore.Brighter;

// Schedule for specific date and time
var schedulerId = await commandProcessor.SendAsync(
    new DateTimeOffset(2025, 1, 15, 14, 30, 0, TimeSpan.Zero),
    new ProcessOrderCommand { OrderId = orderId }
);
```

```csharp
using System;
using Paramore.Brighter;

// Schedule for 1 hour from now
var schedulerId = await commandProcessor.SendAsync(
    DateTimeOffset.UtcNow.AddHours(1),
    new SendReminderCommand { UserId = userId }
);
```

#### TimeSpan delay

Specifies a **relative delay** from the current time:

```csharp
using System;
using Paramore.Brighter;

// Schedule for 30 minutes from now
var schedulerId = await commandProcessor.SendAsync(
    TimeSpan.FromMinutes(30),
    new ProcessPaymentCommand { TransactionId = txId }
);
```

```csharp
using System;
using Paramore.Brighter;

// Schedule for 5 seconds from now (useful for retry)
var schedulerId = commandProcessor.Send(
    TimeSpan.FromSeconds(5),
    new RetryOperationCommand { AttemptNumber = 2 }
);
```

### Return Value: Scheduler ID

All scheduling methods return a `string` representing the **scheduler ID**. This ID can be used to:

- **Cancel** a scheduled message before it executes
- **Reschedule** a message to a different time (cancel + schedule new)
- **Track** scheduled messages in your application

```csharp
using System;
using Paramore.Brighter;

// Save the scheduler ID for later use
string schedulerId = await commandProcessor.SendAsync(
    TimeSpan.FromMinutes(30),
    new CancelableOperationCommand { OperationId = opId }
);

// Later, cancel the scheduled message if needed
await scheduler.CancelAsync(schedulerId);
```

**Note:** The ability to cancel/reschedule depends on your chosen scheduler implementation.

## How Scheduling Works Internally

When you call a scheduling method on the Command Processor, Brighter internally creates special scheduling messages that trigger your actual message at the specified time.

### Internal Message Types

Brighter uses two internal message types for scheduling:

1. **FireSchedulerMessage**: Used when scheduling messages to external brokers (with `Post` methods)
2. **FireSchedulerRequest**: Used when scheduling in-process commands/events (with `Send`/`Publish` methods)

### Scheduling Flow

```text
Your Application
       ↓
CommandProcessor.SendAsync(delay, command)
       ↓
[Creates FireSchedulerRequest with your command]
       ↓
Scheduler (e.g., Hangfire, Quartz)
       ↓
[Waits for specified delay/time]
       ↓
Scheduler triggers FireSchedulerRequest
       ↓
CommandProcessor dispatches your original command
       ↓
Your Handler executes
```

### Configuring a Scheduler

To use scheduling, you need to configure a scheduler when setting up Brighter:

```csharp
using Hangfire;
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter.Extensions.DependencyInjection;
using Paramore.Brighter.MessageScheduler.Hangfire;

services.AddBrighter(options =>
    {
        // ...
    })
    // Hangfire's own storage is configured with AddHangfire, not on the factory
    .UseScheduler(provider =>
    {
        // Resolve Hangfire's client first: that initialises its storage (Brighter#4600)
        var client = provider.GetRequiredService<IBackgroundJobClientV2>();
        return new HangfireMessageSchedulerFactory { Client = client };
    })
    .AutoFromAssemblies();
```

## Native Transport Delay Support

Some message transports have **native support for message delay**, eliminating the need for an external scheduler in certain scenarios.

### Transports with Native Delay Support

| Transport | Native Delay Support | Max Delay | Notes |
|-----------|---------------------|-----------|-------|
| **RabbitMQ** | Yes, when the exchange has `SupportDelay` set | Unlimited | Uses the [RabbitMQ Delayed Message Plugin](https://github.com/rabbitmq/rabbitmq-delayed-message-exchange); without `SupportDelay`, a delay goes through the scheduler |
| **Azure Service Bus** | Yes | Unlimited | Uses `ScheduledEnqueueTimeUtc` property |
| **AWS SQS** | Limited | 15 minutes on send; 12 hours on defer | On send, a Standard queue delays natively up to 15 minutes; a longer delay, or any delay on a FIFO queue, goes through the scheduler. A defer changes the visibility of the message already in flight, which AWS allows up to [12 hours from its first receive](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_ChangeMessageVisibility.html) |
| **AWS SNS** | No | N/A | Requires scheduler |
| **Kafka** | No | N/A | Requires scheduler |
| **Redis** | No | N/A | Requires scheduler |

### When to Use Native Transport Delay

Use native transport delay when:

- Your transport supports it (RabbitMQ, Azure Service Bus)
- Delays are within transport limits (e.g., up to 15 minutes when sending to an SQS Standard queue)
- You don't need to cancel/reschedule messages
- You want to minimize infrastructure dependencies

Use an external scheduler when:

- Your transport doesn't support native delay
- You need delays beyond transport limits (e.g., over 15 minutes when sending to SQS)
- You need to cancel or reschedule messages
- You need centralized scheduling management

## Requeue with Delay

**Requeue with Delay** is a special feature that allows handlers to defer message processing when encountering transient failures.

### How It Works

When your handler encounters a transient error (e.g., database temporarily unavailable), you can throw a `DeferMessageAction` exception to requeue the message with a delay:

```csharp
using System.Threading;
using System.Threading.Tasks;
using Paramore.Brighter;
using Paramore.Brighter.Actions;

public class ProcessOrderHandlerAsync(IOrderService orderService) : RequestHandlerAsync<ProcessOrderCommand>
{
    public override async Task<ProcessOrderCommand> HandleAsync(
        ProcessOrderCommand command,
        CancellationToken cancellationToken = default)
    {
        try
        {
            await orderService.ProcessAsync(command.OrderId, cancellationToken);
            return await base.HandleAsync(command, cancellationToken);
        }
        catch (DatabaseUnavailableException)
        {
            // Requeue with delay to give database time to recover
            throw new DeferMessageAction();
        }
    }
}
```

### Requeue Delay Configuration

Configure requeue delay in your subscription:

```csharp
using System;
using Paramore.Brighter;

var subscription = new Subscription<ProcessOrderCommand>(
    new SubscriptionName("order.processor"),
    channelName: new ChannelName("orders"),
    routingKey: new RoutingKey("order.process"),
    messagePumpType: MessagePumpType.Proactor,
    requeueCount: 3,                        // Handle at most 3 times: 2 requeues
    requeueDelay: TimeSpan.FromSeconds(5),  // Wait at least 5 seconds between attempts
    timeOut: TimeSpan.FromMilliseconds(200)
);
```

### Transport-Specific Behavior

Not every transport requeues a deferred message the same way. Some hold back the message they already have, some send a new message with a native delay, and the rest use the scheduler. What each one does to message order is in [Handler Failure](/contents/HandlerFailure.md#blocking-retry-and-non-blocking-retry).

**The same message, held on the broker (AWS SQS, PostgreSQL, RocketMQ, GCP Pub/Sub):**

- No scheduler is involved, and no new message is sent
- AWS SQS changes the visibility of the message in flight. AWS allows up to [12 hours from the message's first receive](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_ChangeMessageVisibility.html), so the delay you can use is 12 hours less the time the message has already been in flight. From Brighter 10.8.2 the SQS consumers throw `ArgumentOutOfRangeException` for a requeue delay below zero or above 12 hours, where earlier releases could round it into range; `null` means zero, and a valid delay is still rounded to whole seconds. The 15-minute limit applies only to a delay on send
- PostgreSQL updates the row's `visible_timeout`
- RocketMQ changes the message's invisible duration, and cuts a delay above 12 hours to 12 hours
- GCP Pub/Sub returns the message at once, and the subscription's retry policy decides when it comes back

**A new message, with a native delay (RabbitMQ with `SupportDelay`, Azure Service Bus queues):**

- Uses native transport delay mechanism
- No external scheduler required
- On Azure Service Bus, from Brighter 10.8.1, only a consumer that reads a queue — with
  `UseServiceBusQueue` or `ForwardTo` — can delay a requeue. One that reads a topic subscription
  directly requeues at once and logs a warning that the delay was not applied. A queue consumer can
  use the scheduler you configured instead of the broker's, by setting
  `RequeueScheduler = RequeueSchedulerMode.Global` on the publication it is created with. See
  [Azure Service Bus Configuration](/contents/AzureServiceBusConfiguration.md#azure-service-bus-entity-options)

**Through the scheduler (Kafka, Redis, MQTT, MSSQL, and RabbitMQ without `SupportDelay`):**

- Message is scheduled via the configured scheduler
- If you configure none, Brighter's registration uses the in-memory scheduler, which does not survive a restart; configure a durable scheduler (Quartz, Hangfire, etc.) for production

## Choosing a Scheduler

Brighter supports multiple scheduler implementations. Your choice depends on your deployment environment and requirements.

### Scheduler Comparison

| Feature | Quartz.NET | Hangfire | AWS Scheduler | Azure Service Bus | InMemory |
|---------|------------|----------|---------------|-------------------|----------|
| **Production Use** | Recommended | Recommended | Recommended | Recommended | Dev/Test Only |
| **Persistence** | Database | Database | AWS Managed | Azure Managed | None |
| **Cancellation** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Reschedule** | ✅ | ✅ | ✅ | ❌ Cancel + schedule | ✅ |
| **Cloud Native** | ❌ | ❌ | ✅ AWS only | ✅ Azure only | ❌ |
| **Managed Service** | ❌ | ❌ | ✅ | ✅ | ❌ |
| **Distribution and Clustering** | ✅ | ✅ | ✅ | ✅ | ❌ |
| **Dashboard** | ⚠️ Limited/third-party | ✅ Built-in web UI | AWS Console | Azure Portal | ❌ |
| **Setup Complexity** | ⚠️ Moderate | ✅ Easy | ⚠️ Moderate (IAM) | ✅ Easy | ✅ Minimal |
| **Cost Model** | Infrastructure | Infrastructure | Pay-per-use | Service Bus pricing | Free |
| **Multi-Cloud** | ✅ | ✅ | ❌ | ❌ | ✅ |
| **Strong Naming** | ✅ | ❌ | ✅ | ✅ | ✅ |
| **Native Scheduling** | ❌ | ❌ | ❌ Separate service | ✅ Built-in | ❌ |
| **Automatic Retry** | ⚠️ Manual | ✅ Built-in | — | — | — |
| **Recurring Jobs** | ⚠️ Via triggers | ✅ Native support | — | — | — |
| **Testing** | Overkill | Overkill | ❌ | ❌ | ✅ Ideal |
| **Best For** | General production use | .NET applications with dashboard | AWS deployments | Azure deployments | Testing, development |

A dash means the scheduler pages do not compare that feature for that scheduler.

### Scheduler Recommendations

#### For Production

**Quartz.NET** - Best for general production use:

- Mature, battle-tested scheduling library
- Supports persistent job stores (SQL, MongoDB, etc.)
- Distributed scheduling with clustering
- Full cancellation and reschedule support
- You need advanced trigger types (Cron, Calendar)
- You prefer more control over scheduling logic
- Strong naming is required
- Dashboard is not essential
- See [Quartz Scheduler Documentation](QuartzScheduler.md)

**Hangfire** - Best for .NET applications needing a dashboard:

- Easy setup and configuration
- Built-in web dashboard for monitoring
- Persistent job storage (SQL Server, PostgreSQL, Redis, etc.)
- Background job processing beyond scheduling
- You need automatic retry handling
- Note: `Brighter.Hangfire` assembly is NOT strong-named due to Hangfire limitations
- See [Hangfire Scheduler Documentation](HangfireScheduler.md)

#### For Cloud Providers

**AWS Scheduler** - Best for AWS deployments:

- Native AWS service (EventBridge Scheduler)
- No infrastructure to manage
- Direct integration with SNS/SQS
- IAM-based security
- Prefer serverless/managed services
- Need high scalability
- Cost-effective pay-per-use model
- See [AWS Scheduler Documentation](AwsScheduler.md)

**Azure Service Bus Scheduler** - Best for Azure deployments:

- Built into Azure Service Bus
- No additional infrastructure
- Native message delay support
- Already using Azure Service Bus for messaging
- Want simplicity (no separate scheduler service)
- Don't need reschedule support (cancel+schedule is acceptable)
- See [Azure Scheduler Documentation](AzureScheduler.md)

#### For Development and Testing

**InMemory Scheduler** - Only for dev/test environments:

- No external dependencies
- Fast and simple for unit tests
- Supports cancellation and reschedule
- **NOT durable** - crashes lose all scheduled messages
- **NOT for production** unless data loss is acceptable
- See [InMemory Scheduler Documentation](InMemoryScheduler.md)

### Decision Guide

```text
┌─────────────────────────────────────────┐
│  Are you deploying to AWS?              │
└──────────────┬──────────────────────────┘
               │ Yes → AWS Scheduler
               │
               │ No
               ↓
┌─────────────────────────────────────────┐
│  Are you deploying to Azure?            │
└──────────────┬──────────────────────────┘
               │ Yes → Azure Service Bus Scheduler
               │
               │ No
               ↓
┌─────────────────────────────────────────┐
│  Do you need a management dashboard?    │
└──────────────┬──────────────────────────┘
               │ Yes → Hangfire
               │
               │ No → Quartz.NET
               ↓
┌─────────────────────────────────────────┐
│  Testing/Development only?              │
└──────────────┬──────────────────────────┘
               │ Yes → InMemory Scheduler
               │
               │ No → Choose Quartz or Hangfire
```

## Brighter Scheduler Best Practices

1. **Always store scheduler IDs** if you need to cancel or track scheduled messages
2. **Use DateTimeOffset for absolute times** and TimeSpan for relative delays
3. **Consider time zones** when scheduling with DateTimeOffset (use UTC when possible)
4. **Choose the right scheduler** based on your deployment environment
5. **Use InMemory scheduler only for testing** - it's not durable
6. **Configure requeue delay appropriately** - too short can overwhelm the system, too long delays recovery
7. **Implement idempotency** in handlers that process scheduled messages
8. **Monitor scheduled jobs** using your scheduler's dashboard/tools (Hangfire dashboard, AWS Console, etc.)
9. **Set reasonable max delays** for requeue to avoid indefinite retries
10. **Use native transport delay when available** to simplify infrastructure

## Related Documentation

- [Scheduling a Message](/contents/SchedulingAMessage.md) - Code and configuration examples for scheduling, cancelling and requeueing
- [Switching Schedulers](/contents/SwitchingSchedulers.md) - Moving from one scheduler to another
- [Quartz Scheduler](QuartzScheduler.md) - Quartz.NET scheduler configuration
- [Hangfire Scheduler](HangfireScheduler.md) - Hangfire scheduler configuration
- [AWS Scheduler](AwsScheduler.md) - AWS EventBridge Scheduler configuration
- [Azure Scheduler](AzureScheduler.md) - Azure Service Bus Scheduler configuration
- [InMemory Scheduler](InMemoryScheduler.md) - InMemory scheduler for testing
- [Custom Scheduler](CustomScheduler.md) - Implementing your own scheduler
- [Handler Failure](HandlerFailure.md) - Error handling and retry strategies

## Brighter Scheduler Summary

- Brighter provides comprehensive scheduling support for deferred message execution
- Choose between **absolute time** (DateTimeOffset) or **relative delay** (TimeSpan)
- **Native transport delay** available for RabbitMQ and Azure Service Bus (with limitations on SQS)
- **External schedulers** (Quartz, Hangfire) required for transports without native delay
- **Requeue with Delay** enables sophisticated retry strategies for transient failures
- Use **production schedulers** (Quartz, Hangfire, AWS/Azure) for reliable scheduling
- **InMemory scheduler** is only suitable for development and testing
- All scheduling methods return a **scheduler ID** for cancellation/tracking
