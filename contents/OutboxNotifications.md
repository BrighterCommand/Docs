---
description: "Outbox notifications tell your code when a send from the Outbox fails, a broker does not confirm a message, a sent message cannot be marked as dispatched, or the Archiver expires a message."
layout:
  description:
    visible: false
---

# Outbox Notifications

> **Reference** · Applies to **Brighter V10** · Prerequisites: [Outbox Support](/contents/BrighterOutboxSupport.md)

Outbox notifications tell your code when a send from the Outbox fails, a broker does not confirm a message, a sent message cannot be marked as dispatched, or the Archiver expires a message. Without them, Brighter logs these cases and carries on, and your code finds out from the log or from the age of the message.

> **Available after Brighter 10.8.2.** `UseOutboxNotifications`, `Publication.MaxAge` and the types on this page are on master after the 10.8.2 release, and are not in 10.8.2 or earlier.

The feature is opt-in. With it off, and with no [max age](/contents/OutboxMaxAge.md) set on any publication, Brighter behaves as before: no buffer exists and nothing is raised.

A notification is a signal, not a verdict. It tells you that one attempt on one message ended badly, and the message may still be sent later. Read [Handling Outbox Notifications](#handling-outbox-notifications) before you act on one.

## Outbox Notifications Configuration

Turn the feature on with `UseOutboxNotifications` on the builder that `AddBrighter` returns. It registers one `IAmAnOutboxNotificationRegistry` for the container, built over the publications that `AddProducers` registers.

```csharp
using System;
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter;
using Paramore.Brighter.Extensions.DependencyInjection;
using Paramore.Brighter.Observability;

var internalBus = new InternalBus();
var services = new ServiceCollection();

services.AddBrighter()
    .AddProducers(options =>
    {
        options.ProducerRegistry = new InMemoryProducerRegistryFactory(
            internalBus,
            new[] { new Publication { Topic = new RoutingKey("orders") } },
            InstrumentationOptions.All).Create();
        options.Outbox = new InMemoryOutbox(TimeProvider.System);
    })
    .UseOutboxNotifications(options =>
    {
        options.Capacity = 256;                        // default 1,024
        options.Kinds = OutboxNotificationKind.All;    // the default
    });
```

`OutboxNotificationOptions` has two settings:

| Option | Type | Default | Description |
|---|---|---|---|
| `Capacity` | `int` | `1024` | The most undelivered notifications each channel holds. From 1 to 1,048,576 |
| `Kinds` | `OutboxNotificationKind` | `All` | The kinds Brighter raises. A kind left out is never raised, takes no capacity and does not count as dropped |

`UseOutboxNotifications` checks the options when you call it. A capacity outside the range, or `Kinds` set to `None` or to a value with an undefined flag, throws a `ConfigurationException` that names the setting and its value, while your services are being configured and before anything is registered. If you call the step twice, the first call's options are kept, but the second call's options are still checked, so invalid ones throw.

The step belongs to the builder, not to `AddProducers`, so it works with every `AddProducers` overload, and with your own `IAmProducersConfiguration`.

Without the dependency injection extensions, build an `OutboxNotificationRegistry` from the producer registry and pass it to the `OutboxProducerMediator` constructor. To raise `Expired`, pass the same registry to the `OutboxArchiver` as well. One registry serves one mediator: a second mediator that is given the same registry throws a `ConfigurationException` from its constructor, as does a mediator whose producers are not in the registry's producer registry.

When the feature is off there is no registry. A constructor that asks for `IAmAnOutboxNotificationRegistry` fails when the container resolves it, and `GetService` returns null, so a forgotten step never looks like an empty stream.

## Outbox Notification Channels

Each publication has its own channel, with its own capacity and its own dropped count. A burst of failures on one publication cannot push out the notifications of another. Two publications on one topic, such as typed publications, have separate channels.

A channel is an `IAmAnOutboxNotificationChannel`:

| Member | Description |
|---|---|
| `Key` | The publication's topic and type, as a `ProducerKey` |
| `ReadAllAsync(CancellationToken)` | The notifications, in the order they were raised. The stream ends after the registry is closed, once the buffer is empty |
| `DroppedCount` | How many notifications were raised for this channel and never delivered, since it was created. Readable at any time |

The registry finds a channel by the key you already use for the publication:

| Member | Description |
|---|---|
| `Keys` | One key for each publication |
| `LookupBy(RoutingKey topic, CloudEventsType? type = null)` | The channel for that topic and type. It throws a `ConfigurationException` naming them when no publication has that key |

There is no read across all channels, because that would define no order between them. To receive everything, start one loop for each key in `Keys`.

Several readers can read one channel. They compete, and each notification reaches one of them. If you want every subscriber to see every notification, fan out in your own code.

### Reading Outbox Notifications in a Hosted Service

Resolve the registry in a `BackgroundService`, and pass its stopping token to `ReadAllAsync`. You can resolve and start reading before the mediator exists: the reader waits, and the registry holds what is raised until you read it, up to the capacity.

```csharp
using System;
using System.Threading;
using System.Threading.Tasks;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using Paramore.Brighter;

public class OrderFailureWatcher(
    IAmAnOutboxNotificationRegistry registry,
    ILogger<OrderFailureWatcher> logger) : BackgroundService
{
    protected override async Task ExecuteAsync(CancellationToken stoppingToken)
    {
        var channel = registry.LookupBy(new RoutingKey("orders"));

        try
        {
            await foreach (var notification in channel.ReadAllAsync(stoppingToken))
            {
                try
                {
                    logger.LogWarning(
                        notification.Exception,
                        "Outbox {Kind} for message {MessageId} on {Topic}",
                        notification.Kind, notification.MessageId, notification.Topic);
                }
                catch (Exception e)
                {
                    // Keep the loop alive: an exception that leaves ExecuteAsync stops the host
                    logger.LogError(e, "Could not handle an outbox notification");
                }
            }
        }
        catch (OperationCanceledException) when (stoppingToken.IsCancellationRequested)
        {
            // The host is stopping
        }
    }
}
```

Register it with `services.AddHostedService<OrderFailureWatcher>()`.

Three points matter here:

- Pass the stopping token. It cancels a wait on an empty buffer at once, and it is checked before each notification is taken, so a reader of a full buffer also stops. Without it, the loop ends only when the registry is disposed, which the container does after the host has stopped its hosted services, so the host waits for the service until `HostOptions.ShutdownTimeout`, 30 seconds by default.
- An exception that escapes `ExecuteAsync` of a `BackgroundService` stops the host by default. Catch what your own handling code can throw, as the example does. An exception in your code never reaches the publishing path, but if it ends the loop, you have no subscriber for that publication, and its channel drops its oldest notifications once it is full.
- A loop that ended can start again by calling `ReadAllAsync` again.

When the mediator is disposed it closes the registry after it has closed its producers. You can still read what is buffered, and then the stream ends. Reaching a channel after the dispose does not throw.

## Outbox Notification Kinds

`OutboxNotificationKind` is a flags enum. A notification carries exactly one kind. The options carry a set.

| Kind | Raised when | `Exception` |
|---|---|---|
| `SendFailed` | An attempt to send ended in an exception, after the resilience pipeline's retries | The exception |
| `ConfirmationFailed` | The producer reported that the broker did not confirm the message | None |
| `MarkDispatchedFailed` | The send, or its confirmation, succeeded, and the Outbox was not updated | The exception |
| `Expired` | The Archiver moved a message that was older than its topic's [max age](/contents/OutboxMaxAge.md) | None |

What each one tells you is narrower than its name:

- `SendFailed` does not prove the broker lacks the message. A cancellation, or a client timeout after the broker accepted it, looks the same as a refusal.
- `ConfirmationFailed` means not confirmed, not necessarily not delivered. Kafka reports any status other than persisted as a failure, including possibly persisted.
- `MarkDispatchedFailed` means the message has probably reached the broker. Unless the row is missing, it is still undispatched, so a sweeper sends it again. It is a kind of its own because reporting it as `SendFailed` would invite you to compensate for a message the broker has.
- `Expired` is the only kind after which no later sweep sends the message. It does not prove the message was never sent: see [Outbox Max Age](/contents/OutboxMaxAge.md#a-max-age-shorter-than-a-send).

A send cancelled by the caller's token also raises `SendFailed`, with the `OperationCanceledException`, because the message stays undispatched.

### What an Outbox Notification Carries

An `OutboxNotification` is a record with five fields and nothing else. It has a public constructor, so you can build one to test your subscriber.

| Field | Type | Meaning |
|---|---|---|
| `MessageId` | `Id` | The message that failed or expired. `Id.Empty` when a confirmation carries no id |
| `Topic` | `RoutingKey` | The message's stored topic. `RoutingKey.Empty` when a confirmation carries none |
| `Kind` | `OutboxNotificationKind` | One kind |
| `Exception` | `Exception?` | The exception object that ended the attempt, or null where the table above says none |
| `OccurredAt` | `DateTimeOffset` | When the mediator raised it, or the Archiver for `Expired`, from its `TimeProvider` |

A notification holds no message, body, header bag, request context or span. When you need the message, read it from the Outbox by id with `IAmAnOutboxSync.Get` or `IAmAnOutboxAsync.GetAsync`.

The exception is the exception object itself, which Brighter does not inspect. It can hold a message body: on Kafka's synchronous path the `ChannelFailureException` wraps a `ProduceException` whose delivery result holds the message. Capacity bounds the number of notifications, not their bytes.

A batch that fails raises one notification for each message in it, all carrying the same exception object.

## What Raises an Outbox Notification

A notification is raised for a failed clear: `Post`, an explicit `ClearOutbox` or `ClearOutboxAsync`, or a sweep. It is also raised for the confirmation that follows a send, which usually arrives on another thread, and for a failed `MarkDispatched` after a good send.

The channel of the publication of the producer involved receives it. A message whose mapper changed its topic goes to the publication it was sent through.

These cases raise nothing:

| Case | What reports it |
|---|---|
| An id passed to an explicit clear is not in the Outbox | An `Error` log entry. The rest of the clear continues |
| There is no producer for the topic | The exception, for an explicit clear. For a sweep, a log entry, the topic is tripped and the message stays undispatched |
| The producer lacks the role, or creating batches throws | The exception, for an explicit clear. For a sweep, the sweep fails, and the messages after it wait for the next one |
| A `Call` whose send fails | A log entry only. No notification is raised, and the call goes on to wait for a reply |
| A fetch of messages throws | The exception, for an explicit clear. For a sweep, a failed sweep |
| There is no resilience pipeline registered, or the logger throws inside the pipeline's catch | The exception reaches the caller |
| Writing to the Outbox fails | A `ChannelFailureException` to the caller |
| `OutboxLimitReachedException`, or the check of outstanding messages fails | The exception for the limit. A log entry only when the check itself fails |
| A message on a tripped topic is left out of a sweep | The stale message gauge |
| A confirmation never arrives, or a message is deposited and never cleared | The [stale message metrics](/contents/Telemetry.md#outbox-stale-message-metrics), if you enabled them |
| A clear that succeeds | The [Outbox metrics](/contents/Telemetry.md) |

A notification is raised once for each failed attempt, however many sends the resilience pipeline made inside it. A failed attempt on a sweep that repeats raises a notification each time.

Mediators the control bus builds have no registry, so their failures do not notify.

## Handling Outbox Notifications

### A Notification Is Not Final

Brighter does not remember what it raised, and nothing signals that a message later succeeded. With a sweeper running, a message that fails on five sweeps raises five notifications, and if the sixth sweep sends it, you hear nothing.

So if you compensate on a failure, for example by marking an order as failed, the next sweep can still send the message. Either set a [max age](/contents/OutboxMaxAge.md), since `Expired` is the final signal and no later sweep sends the message while its max age is unchanged, or use a failure only as an alert.

### Remove Duplicates by Id

The same message raises a notification for each failed attempt. If you want one for each message, remove duplicates by `MessageId`.

### Do Not Ask for a Clear on Every Notification

You can ask for a message to be cleared again with `ClearOutbox` or `ClearOutboxAsync`. With a sweeper running, that repeats what the sweep already tries. A clear that fails raises another notification, so a retry on every notification repeats without end. If you retry, bound it.

### Confirmations on a Call, on Some Stores

A `Call` uses the same producers as a clear, and its message is not stored. So a confirmation that fails raises a notification like any other. On a store that throws when `MarkDispatched` finds no row, which are DynamoDB and Firestore, a `Call` that succeeds on a confirming producer also raises `MarkDispatchedFailed`, although nothing failed. A message that your code deleted before its confirmation arrived does the same. The in-memory, relational and MongoDB Outboxes do not.

## What Outbox Notifications Lose

Delivery is best effort. Notifications live in the memory of one process.

- A crash, or a stop before your reader has read them, loses what is buffered. Brighter does not persist or resend them. The messages are still in a persistent Outbox, and the sweeper still tries them.
- A channel at capacity drops its oldest notification, so a failure happening now is not hidden behind old ones. The channel adds 1 to its `DroppedCount` and writes a `Warning` log entry that names the publication and the count, for the first drop and then at most once every 60 seconds. Raising never waits for your reader.
- A notification raised after its channel has closed is discarded and counted as dropped, without a log entry.
- A failure notifies only in the process that sees it. With several instances, a message posted on instance B and retried by the sweeper on instance A notifies on A. `Expired` notifies the process whose Archiver holds the lock for that run.
- With no sweeper, a dropped failure does not repeat. Only the stale gauge can show its message.

Read the dropped count at any time:

```csharp
using System;
using Paramore.Brighter;

// ...
IAmAnOutboxNotificationChannel channel = registry.LookupBy(new RoutingKey("orders"));
long dropped = channel.DroppedCount;
```

A fault inside the feature never fails a publish. The feature catches it and logs the exception type only.

## Choosing Outbox Notification Kinds

`Kinds` takes a set of flags. Choose `Expired` alone, for instance, and a failed send raises nothing while the Archiver's move of a message raises one `Expired`:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter;
using Paramore.Brighter.Extensions.DependencyInjection;

// ...
services.AddBrighter()
    .AddProducers(options => { /* ... */ })
    .UseOutboxNotifications(options =>
    {
        options.Kinds = OutboxNotificationKind.Expired;
    });
```

Combine kinds with `|`, for example `OutboxNotificationKind.SendFailed | OutboxNotificationKind.ConfirmationFailed`.

## Outbox Notifications and Startup Validation

An invalid option stops the application before the mediator is built. With `ValidatePipelines()`, it stops the host at startup whatever `throwOnError` says. Bad options do not appear as a `ValidatePipelines()` finding, because the exception comes first.

A max age on a publication with no archiver in the container is not an error, because the Archiver can run in another process. On the dependency injection path a `Warning` is logged for each such topic when the mediator is built, if the container has a logger factory and the Archiver is registered with the same transaction type as the Outbox. See [Outbox Max Age](/contents/OutboxMaxAge.md#running-the-archiver-with-a-max-age).

## Further Reading

- [Outbox Support](/contents/BrighterOutboxSupport.md) - The Outbox, the sweeper and what a failed `Post` does
- [Outbox Max Age](/contents/OutboxMaxAge.md) - Stop sending a message after a set age, and the `Expired` notification
- [Outbox Archiver](/contents/OutboxArchiver.md) - The service that raises `Expired`
- [Telemetry](/contents/Telemetry.md#outbox-stale-message-metrics) - The stale message metrics, which report messages whose notification was lost
