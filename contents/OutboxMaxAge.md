---
description: "A publication's max age makes a sweep stop sending an undispatched message once it is too old, and the Outbox Archiver then moves it to the archive and raises an Expired notification."
layout:
  description:
    visible: false
---

# Outbox Max Age

> **Reference** · Applies to **Brighter V10** · Prerequisites: [Outbox Support](/contents/BrighterOutboxSupport.md), [Outbox Archiver](/contents/OutboxArchiver.md)

A publication's max age makes a sweep stop sending an undispatched message once it is too old, and the Outbox Archiver then moves it to the archive and raises an `Expired` notification. Without a max age, the sweeper tries a message for as long as the Outbox keeps it, even after the message has lost its value.

> **Available after Brighter 10.8.2.** `Publication.MaxAge` is on master after the 10.8.2 release, and is not in 10.8.2 or earlier.

A max age is the one setting here that changes what Brighter sends, whether or not you turn on [Outbox Notifications](/contents/OutboxNotifications.md). With no publication setting one, Brighter behaves as before.

## Outbox Max Age Configuration

Set `MaxAge` on the publication, and run the Archiver beside the sweeper. A max age needs both: the sweeper leaves the message out, and only the Archiver takes it away.

```csharp
using System;
using System.Data.Common;
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter;
using Paramore.Brighter.Extensions.DependencyInjection;
using Paramore.Brighter.Observability;
using Paramore.Brighter.Outbox.Hosting;

var internalBus = new InternalBus();
var services = new ServiceCollection();

services.AddBrighter()
    .AddProducers(options =>
    {
        options.ProducerRegistry = new InMemoryProducerRegistryFactory(
            internalBus,
            new[]
            {
                new Publication
                {
                    Topic = new RoutingKey("orders"),
                    MaxAge = TimeSpan.FromMinutes(10)
                }
            },
            InstrumentationOptions.All).Create();
        options.Outbox = new InMemoryOutbox(TimeProvider.System);
    })
    .UseOutboxSweeper()
    // CommittableTransaction is the InMemory Outbox's transaction type; see Outbox Archiver for the others
    .UseOutboxArchiver<System.Transactions.CommittableTransaction>(new InMemoryArchiveProvider())
    .UseOutboxNotifications(options =>
    {
        options.Kinds = OutboxNotificationKind.Expired;   // optional: raise Expired when a message expires
    });
```

`Publication.MaxAge` is a `TimeSpan?`. Null, zero or a negative value means no limit, and no value throws.

An age is measured from the message's `MessageHeader.TimeStamp`, not from the time the store wrote it. A message is expired when it is undispatched and its age is greater than the max age. A message exactly as old as the max age is not expired.

The max age applies to a topic, `MessageHeader.Topic` as stored. If several publications share a topic, the topic uses the smallest max age any of them sets, and a publication with no limit does not lift it. A message whose mapper changed its topic, such as a reply, takes the max age of a publication on its new topic if there is one. A max age on a reply publication has no effect, because a reply's topic is set per request. A message on a topic with no publication has no max age.

Brighter reads a publication's max age once, when the mediator, the Archiver and the notification registry are built. A changed max age takes effect after a restart. During a rolling deploy, two instances can run with two different max ages for a while.

## What a Max Age Changes

| What | Effect of a max age |
|---|---|
| A sweep | Leaves out an undispatched message older than its topic's max age. It does not mark it dispatched and raises nothing for it. Expired messages take no place in the sweep's batch: it sends up to its batch size of unexpired messages that are old enough |
| `Post`, `ClearOutbox` and `ClearOutboxAsync` | Send a message whatever its age. An explicit clear reads by id, so it cannot tell a message that was never sent from one that was sent before |
| The Archiver | Moves each expired message to the archive and removes it from the Outbox. See [The Archiver and Expired Messages](#the-archiver-and-expired-messages) |
| An Outbox with a max age but no Archiver | Expired messages stay in the Outbox. The stale message gauge keeps counting them, every sweep leaves them out again, and where you set `MaxOutStandingMessages` they count toward it until `Post` throws `OutboxLimitReachedException` |

A message that a sweep leaves out stays undispatched until the Archiver moves it.

Causation replay (`ReplayCausation`) clears the dispatched state but keeps the message's `TimeStamp`. With a max age set, a replayed message older than that age is left out of sweeps, and the Archiver archives it as expired.

A RabbitMQ retry that `UseRequeueOutbox` keeps in the Outbox has the topic and `TimeStamp` of the message it retries. So the max age of that topic applies to it, counted from that `TimeStamp`. A max age on the replay publication applies only when the replay topic is that same topic, and the notifications for it, `Expired` included, arrive on the replay publication's channel.

## Running the Archiver With a Max Age

Run the Archiver as well as the sweeper. Without it, a max age only hides messages and does not remove them.

The Archiver may run in another process, or your code may call `OutboxArchiver` itself, so a max age with no Archiver is not an error. On the dependency injection path, when a publication sets a max age and `UseOutboxArchiver` was not called in the same container, a `Warning` log entry naming the topic is written for each such topic when the mediator is built. It needs a logger factory in the container, and it sees only an Archiver registered with the same transaction type as the Outbox. On direct construction you get no warning, so check it yourself.

The Archiver judges each message by the same rule as the sweep, so the two agree on which messages are expired. It looks only at the topics of the publications in its producer registry that set a max age. A message on any other topic, including a topic of another application that shares the Outbox, is never treated as expired. An Archiver built without a producer registry moves no expired message while the sweep still leaves them out. On the `UseOutboxArchiver` path, the producer registry comes from `AddProducers`, so an Archiver in another process needs the same publications.

An archive provider is required. If you want expired messages discarded and not stored, pass a `NullOutboxArchiveProvider`.

`MinimumAge` in `TimedOutboxArchiverOptions` applies to dispatched messages only. It plays no part in expiry.

On direct construction, give the `OutboxArchiver` the same producer registry as the mediator, the `OutboxNotificationRegistry` the mediator holds, and a `TimeProvider`:

```csharp
using System;
using System.Transactions;
using Paramore.Brighter;

// ...
var archiver = new OutboxArchiver<Message, CommittableTransaction>(
    outbox,
    archiveProvider,
    archiveBatchSize: 100,
    producerRegistry: producerRegistry,   // the publications whose max ages apply
    notifications: notificationRegistry,  // the registry the mediator holds, or null to raise nothing
    timeProvider: TimeProvider.System);
```

## The Archiver and Expired Messages

Each run of the Archiver does two passes. The first archives dispatched messages, as it always did. The second finds expired messages, one topic at a time, and for each one:

1. Checks its age again in memory, against the Archiver's own clock. A store that ignores the bound returns messages that are not expired, and the check moves none of them.
2. Sets the entry `paramore.brighter.ExpiredAt` in the message's header bag, `Message.ExpiredAtHeaderName`, with the time of the move in round-trip `O` format. The bag travels to the archive provider with the message, so a reader of the archive can tell when it left.
3. Passes the message to the archive provider.
4. Raises `Expired` on the publication's channel, if the feature is on and `Expired` is chosen, once the provider has accepted the message.

It then deletes the accepted messages of that topic from the Outbox in one call.

`ArchiveBatchSize` bounds the expired messages the Archiver moves in a run, apart from the dispatched pass. Only accepted messages count, so a message the provider rejects does not hold back the others. The Archiver starts each run at the next topic in order, so one topic's backlog cannot starve the others.

### Expired Is At Least Once

`Expired` can repeat. A failed delete leaves archived messages in the Outbox, and the next run archives them and raises `Expired` again. So does a run cancelled after the provider accepted messages and before they were deleted. With several instances and no [distributed lock](/contents/DistributedLock.md), each instance can move and notify the same message. Handle `Expired` for the same id more than once.

### When the Archive Provider Rejects a Message

A message the provider rejects stays in the Outbox. The Archiver logs it at `Error`, goes on to the rest of the batch and the other topics, and deletes the messages the provider accepted. A failure reading one topic does not stop the other topics, and a failure in the dispatched pass does not stop the expired pass. The run still ends with the exception of the first failure, so the caller and the span see the provider's own exception. A cancelled run ends at once.

Two costs follow. While the provider is down, a run calls it for up to a batch of each expiring topic and logs each failure. And a message the provider always rejects keeps its place in the store's order: where such messages fill a whole batch, their topic stops draining until you remove them. On Firestore, which reads the newest first, messages that expire later are archived ahead of the rejected ones, and it is the older messages behind them that wait.

### How Fast an Expired Backlog Drains

With the defaults, a run every 15 seconds and a batch of 100, the Archiver moves at most about 400 expired messages a minute. After a long outage, a backlog of expired messages takes a while to leave the Outbox. A backlog does not stop the sweep, which leaves expired messages out of its page. To drain faster, raise `ArchiveBatchSize` or lower `TimerInterval`:

```csharp
using System;
using System.Transactions;
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter;
using Paramore.Brighter.Extensions.DependencyInjection;
using Paramore.Brighter.Outbox.Hosting;

// ...
services.AddBrighter()
    .UseOutboxArchiver<CommittableTransaction>(
        archiveProvider,
        options =>
        {
            options.ArchiveBatchSize = 500;   // default 100
            options.TimerInterval = 5;        // default 15 seconds
        });
```

The Archiver now deletes undispatched rows, the rows the sweep reads, so the two can contend on the table. The delete is by id, and the sweep no longer reads the rows the Archiver is moving.

### The Order Each Store Drains Expired Messages

The Archiver reads expired messages oldest first where the store allows it, so a backlog larger than a batch drains from its oldest end.

| Outbox | Order of the Archiver's read |
|---|---|
| MSSQL, PostgreSQL, MySQL, Sqlite, Spanner, MongoDB, InMemory | Oldest first |
| DynamoDB | Oldest first within a shard, one shard after another, so not oldest first overall when there is more than one shard |
| Firestore | Newest first |

The order of the sweep's own read does not change on any store.

## A Max Age Shorter Than a Send

A sweep checks the age when it reads its page, before it sends. A send from that page, retries included, can still reach the broker after the Archiver has moved the row. `Expired` does not prove the message was never sent. An explicit clear of an expired message can race the Archiver the same way.

On DynamoDB and Firestore, `MarkDispatched` throws for a row that is gone, so that case raises `MarkDispatchedFailed`. The relational stores, MongoDB and the InMemory Outbox report nothing.

Choose a max age well above the time a sweep takes to send its page, retries included. That narrows the race, and does not close it.

### A Max Age Shorter Than the Sweeper's Minimum Message Age

A sweep sends only messages at least `MinimumMessageAge` old, which defaults to 5 seconds, and leaves out those older than the max age. A max age at or below the minimum leaves no age at which the sweeper sends a message of that topic, so a send that failed is never tried again. It is not an error. `TimedOutboxSweeper` writes one `Warning` log entry for each such topic, naming it, when it starts.

## Outbox Max Age and the Stores

### Firestore Index for Expired Messages

The Archiver's read on Firestore needs a composite index on the collection that holds your Outbox, with the Collection query scope:

| Field | Order |
|---|---|
| `IsDispatched` | Ascending |
| `Topic` | Ascending |
| `TimeStamp` | Descending |

Without it, the Archiver's run fails and logs, as an unindexed query does, and the sweep is unaffected. The emulator does not check indexes, so a missing one shows only against real Firestore. Create the index on the collection named by `Outbox.Name` in your options. With the `gcloud` CLI, for a collection named `outbox`:

```bash
gcloud firestore indexes composite create \
  --database="(default)" \
  --collection-group=outbox \
  --query-scope=collection \
  --field-config=field-path=IsDispatched,order=ascending \
  --field-config=field-path=Topic,order=ascending \
  --field-config=field-path=TimeStamp,order=descending
```

While fewer than a page of unexpired messages wait, every Firestore sweep reads the expired backlog, one read per document, until the Archiver drains it.

### A Store TTL Longer Than the Largest Max Age

DynamoDB, Firestore and MongoDB can delete a row by a time to live that you configure. That deletes an undispatched message whatever its state, and Brighter cannot see it, so no `Expired` is raised and the stale gauge stops counting it. If a TTL is shorter than the max age, the store deletes the message before the Archiver sees it. Set the TTL longer than the largest max age on those stores.

### An Index for the Archiver's Read

The Archiver reads the undispatched rows of one topic, ordered by timestamp. On a large Outbox an index can help. The ones to consider:

| Outbox | Index to consider |
|---|---|
| PostgreSQL, Sqlite | The topic and timestamp of the undispatched rows |
| MySQL | `Dispatched`, topic and timestamp. The query casts the topic to binary, so check the plan with `EXPLAIN` |
| MSSQL | The topic and timestamp of the undispatched rows, as a filtered index. On a test table of 200,000 rows the plan used it but did not seek on topic, because the query compares the topic in a binary collation (`Latin1_General_100_BIN2`). Check the plan on your own data |

No index has been measured for Spanner, so none is listed. Check the plan on your own data before you add one.

### Your Own Outbox Store

Two behaviours depend on your store when you use a max age:

- A third-party relational dialect that does not implement `IRelationalDatabaseOutboxExpiryQueries` makes every sweep throw `NotSupportedException` once a max age is set, and every Archiver run fail in its expired pass, after the dispatched pass.
- A third-party Outbox that ignores `OutboxMaxAges.ExcludeExpiredArgsKey` in its outstanding query keeps sending expired messages from a sweep. The Archiver still moves them, because it checks each age in memory.

## Outbox Max Age and the Archive

The entry `paramore.brighter.ExpiredAt` is in the header bag, and the archive provider decides whether it reaches the archive. The [Azure Blob Archive Provider](/contents/AzureBlobArchiveProvider.md) writes the body only, so its blobs do not carry it. Copy it into a tag, see [Tagging Expired Messages](/contents/AzureBlobArchiveProvider.md#tagging-expired-messages).

## A Consumer That Compares the Age

A consumer can do on the receiving side what Brighter does here. It compares the message's `MessageHeader.TimeStamp` with the age it will accept, and treats a late message as expired, for example in a state machine. Brighter does not do this for the consumer.

## Outbox Max Age and the InMemory Outbox

`OutboxNotificationKind.Expired` and the clean-up the `InMemoryOutbox` does on old dispatched entries both use the word expired. They are unrelated. The InMemory clean-up removes dispatched entries past its own limit and raises nothing, and `Expired` means that the Archiver moved an undispatched message past its max age.

## Further Reading

- [Outbox Notifications](/contents/OutboxNotifications.md) - Subscribe to `Expired` and to failures
- [Outbox Archiver](/contents/OutboxArchiver.md) - The service that moves expired messages
- [Outbox Support](/contents/BrighterOutboxSupport.md) - The Outbox and the sweeper
- [Azure Blob Archive Provider](/contents/AzureBlobArchiveProvider.md) - Keeping the expired time in a blob tag
- [Telemetry](/contents/Telemetry.md#outbox-stale-message-metrics) - How many messages are stale, overall and per topic
