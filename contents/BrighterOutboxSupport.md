---
description: "Brighter supports storing messages that are sent via an External Bus in an Outbox, as per the Outbox Pattern."
layout:
  description:
    visible: false
---

# Outbox Support

> **Explanation** · Applies to **Brighter V10**

Brighter supports storing messages that are sent via an External Bus in an Outbox, as per the [Outbox Pattern](/contents/OutboxPattern.md).

This allows you to determine that a change to an entity owned by your application should always result in a message being sent i.e. you have Transactional Messaging.

There are two approaches to using Brighter's Outbox:

* Post: This does not offer Transactional Messaging, but does offer replay
* Deposit and Clear: This approach offers Transactional Messaging.

The **Post** method on the CommandProcessor in Brighter writes first to the **Outbox** and if that succeeds to the Message-Oriented Middleware. If you use Post, then your correctness options are **Ignore/Retry** or **Compensation**. You can use **Post** with **Log Tailing** or **Event Change Capture** but you have to implement those yourself.

The **DepositPost** and **ClearOutbox** methods allow you to use the **Outbox** pattern instead.

## Post

In this approach you choose to **CommandProcessor.Post** a message after your Db transaction writes entity state to the Db. **Post** writes the message to the **Outbox** and then tries to send it to the broker. Both steps run in the **CommandProcessor.OutboxProducer** resilience pipeline, which by default retries three times, with a linear back-off that starts at 50 ms. See [Registering Pipelines with CommandProcessor](/contents/PolicyRetryAndCircuitBreaker.md#registering-pipelines-with-commandprocessor) for how pipelines are registered.

What happens when the pipeline gives up depends on the step. If the write to the **Outbox** fails, **Post** throws a **ChannelFailureException**. If the send to the broker fails, no exception leaves **Post**: Brighter logs the failure, **Post** returns normally and the message stays in the **Outbox** as outstanding. The retries in the pipeline are the only attempts **Post** makes, so make sure that your **CommandProcessor.OutboxProducer** pipeline is set up with this in mind.

One caveat here is to look at the interaction of the **ChannelFailureException** and any **UseResiliencePipeline** or **UsePolicy** attribute for the handler. If that attribute catches the exception thrown when the write to the **Outbox** fails, and forces a Retry, you will end up re-running the database transaction, which may result in duplicate entries. That attribute needs to explicitly catch the Db errors you wish to retry, and not errors writing to the **Outbox**.

(As an aside, you should generally write Retry policies to catch specific errors that you know you can retry, not all errors anyway).

In this case, you might also need to consider using a **Fallback** method via the FallbackPolicy attribute to catch the **ChannelFailureException** that **CommandProcessor.Post** throws when it cannot write to the **Outbox**, and issue a reversing transaction to kill any Db entries made
in error, or raise a log to ensure that there will be manual compensation. A **Fallback** method does not see a failed send to the broker, because that does not bubble out of **Post**.

**CommandProcessor.Post** still uses the **Outbox** to store messages you send, but you are not including them in the Db transaction scope, so you have no **guarantees**.

If the send fails, the message stays in the **Outbox** until a **Sweeper** or your own code sends it again, as described in [You always need a Sweeper](#you-always-need-a-sweeper). Without a **Sweeper** or a resend from your own code, nothing sends it, and with the `InMemoryOutbox` it is lost if the application stops.

To hear about a failed send soon after it happens, and not from the log, turn on [Outbox Notifications](/contents/OutboxNotifications.md). A failed send, a broker that does not confirm a message and a sent message that cannot be marked as dispatched each raise a notification that your code can read, whether the clear came from **Post**, from **ClearOutbox** or from the **Sweeper**.

If the failure was on the call to the transport, and not the write to the **Outbox**, you will still have a **Outbox** entry that you can resend via manual compensation later. If the message is posted to the
broker, it **must** have already been written to the **Outbox**.

In you fail to write to the **Outbox**, but have successfully written the entity to the Db, you would need to compensate by reversing the write to the Db in a **Fallback** handler.

## Deposit and Clear

Brighter allows the write to the **Outbox** and the write to the Broker to be separated. This form or Brighter allows you to support Producer-Consumer correctness via the **Outbox Pattern**.

Metaphorically, you can think of this as a post box. You deposit a letter in a post box. Later the postal service clears the post box of letters and delivers them to their recipients.

Within your database transaction you write the message to the Outbox with **CommandProcessor.DepositPost**. This means that if the entity write succeeds, the corresponding write to the **Outbox** will have
taken place. This method returns the Id for that message.

(Note that the write runs in the **CommandProcessor.OutboxProducer** resilience pipeline, but this will only impact the attempt to write within the transaction, not the success or failure of the overall Db transaction, which is under
your control. You can safely ignore Db errors in this pipeline within this approach for this reason.)

You can then call **CommandProcessor.ClearOutbox** to flush one or more messages from the **Outbox** to the broker. We support multiple messages as your entity write might possibly involve sending multiple downstream messages, which you want to include in the transaction. 

It provides a stronger guarantee than the **CommandProcessor.Post** outside Db transaction with Retry approach as the write to the **Outbox** shares a transaction with the persistence of entity state.


## Bulk Deposit

Starting in v9.2.1 Brighter allows a batch of Messages to be written to the **Outbox**. If your outbox supports Bulk (This will become a requirement in v10) **CommandProcessor.DepositPost** can be used to deposit a large number of messages in much quicker than individually.

When creating your **CommandProcessor** you can set an outbox bulk chunk size, if the amount of mesages to be deposited into the **Outbox** is greater than this number it will be broken up into chunks of no more than this size.

## Participating in Transactions

Brighter has the functionality to allow the  **Outbox** to participate in the database transactions of your application so that you can ensure that distributed requests will be persisted (or fail to persist) inline with application changes.

To have the Brighter **Outbox** participate in a relational database's transactions your command handler takes a dependency on an **IAmATransactionConnectionProvider**. (The non-relational stores have their own: see [DynamoDB Outbox](/contents/DynamoOutbox.md) and [MongoDB Outbox](/contents/MongoDBOutbox.md#using-the-outbox-in-handlers).) The provider will be used when **CommandProcessor.DepositPost** is called and if there is an active transaction the **Outbox** will participate in that transaction. You use the **IAmATransactionConnectionProvider** to create the transaction that you use to interact with the Db; you also use it to grab any connection to the Db that you need.  

Below is a handler that uses Dapper:

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using System.Threading;
using System.Threading.Tasks;
using Dapper;
using Microsoft.Extensions.Logging;
using Paramore.Brighter;

public class AddGreetingHandlerAsync : RequestHandlerAsync<AddGreeting>
{
    private readonly IAmATransactionConnectionProvider _transactionProvider;
    private readonly IAmACommandProcessor _postBox;
    private readonly ILogger<AddGreetingHandlerAsync> _logger;

    public AddGreetingHandlerAsync(IAmATransactionConnectionProvider transactionProvider, IAmACommandProcessor postBox, ILogger<AddGreetingHandlerAsync> logger)
    {
        _transactionProvider = transactionProvider;
        _postBox = postBox;
        _logger = logger;
    }

    public override async Task<AddGreeting> HandleAsync(AddGreeting addGreeting, CancellationToken cancellationToken = default)
    {
        var posts = new List<Id>();

        // The transaction provider (unit of work) gives us a connection and transaction
        // that the Outbox can share 'behind the scenes'.
        var conn = await _transactionProvider.GetConnectionAsync(cancellationToken);
        var tx = await _transactionProvider.GetTransactionAsync(cancellationToken);
        try
        {
            var people = await conn.QueryAsync<Person>(
                "select * from Person where name = @name",
                new {name = addGreeting.Name},
                tx
            );
            var person = people.SingleOrDefault();

            if (person != null)
            {
                var greeting = new Greeting(addGreeting.Greeting, person);

                //write the added child entity to the Db
                await conn.ExecuteAsync(
                    "insert into Greeting (Message, Recipient_Id) values (@Message, @RecipientId)",
                    new { greeting.Message, RecipientId = greeting.RecipientId },
                    tx);

                // Now write the message to the Outbox in the same transaction.
                posts.Add(await _postBox.DepositPostAsync(
                    new GreetingMade(greeting.Greet()),
                    _transactionProvider,
                    cancellationToken: cancellationToken));

                //commit both new greeting and outgoing message
                await _transactionProvider.CommitAsync(cancellationToken);
            }
        }
        catch (Exception e)
        {
            _logger.LogError(e, "Exception thrown handling Add Greeting request");
            // Rollback the entity change and the outgoing message.
            await _transactionProvider.RollbackAsync(cancellationToken);
            return await base.HandleAsync(addGreeting, cancellationToken);
        }
        finally
        {
            _transactionProvider.Close();
        }

        // Dispatch the message(s) via a transport.
        // Alternatively, let the Sweeper handle this, at the cost of increased latency.
        await _postBox.ClearOutboxAsync(posts, cancellationToken:cancellationToken);

        return await base.HandleAsync(addGreeting, cancellationToken);
    }
}
```

## Post is Without Transactions

**CommandProcessor.Post** allows you to easily send a message when you are not participating in a transaction with your Db. It is important to note that **CommandProcessor.Post** will never participate in a transaction with your persistent Outbox.

**CommandProcessor.Post** first writes a message to the `InMemoryOutbox` and then immediately attempts to dispatch it to the message broker. If your application crashes between the successful Outbox write and the dispatch, the message will remain in the Outbox for a sweeper or manual process to send later. if your transport uses a callback to indicate that a message has successfully been written to the transport, the InMemoryOutbox will be updated when the message has been written.

However, because the InMemoryOutbox is volatile, you will lose any unsent messages if your application crashes. For this reason we don't recommend use of `Post` and the `InMemoryOutbox` unless you can survive message loss.

This method is intended for scenarios where you do not need transactional guarantees between your database writes and message dispatching.

## Implicit or Explicit Clearing of Messages from the Outbox

There are two approaches to dispatching messages from Brighter's **Outbox**

  * Implicitly: This relies on a **Sweeper** to dispatch messages out of process
  * Explicitly: This ensures that your message is sent sooner but will processing time to your application code.

### Explicit Clear  
  
To explicitly clear a message you can call **CommandProcessor.ClearOutbox** directly in your handler, after the Db transaction completes. This has the lowest latency. You are responsible for tracking the ids of messages that you wish to send in **CommandProcessor.ClearOutbox**, we do not maintain this state for you. 

An explicit clear sends a message whatever its age, including one older than its publication's [max age](/contents/OutboxMaxAge.md), because it reads by id and cannot tell a message that was never sent from one that was.

Note that you cannnot guarantee that this will succeed, although you can Retry. We use the **CommandProcessor.OutboxProducer** resilience pipeline on the write to the Broker, and you should retry errors writing to the Broker in that pipeline. When the send still fails after the retries, Brighter logs it and **ClearOutbox** returns without throwing. However, as the message is now in the **Outbox** you can compensate for eventual failure to write to the Broker by replaying the message from the **Outbox** at a later time.

### Implicit Clear

To implicitly clear messages from your outbox, configure a **Outbox Sweeper** to listen to your **Outbox** and dispatch messages for you.  Once an **Outbox Sweeper** is running you no longer need to call **CommandProcessor.ClearOutbox** however you still have the choice to if you feel a specific message is time sensitive.

The **Outbox Sweeper** is process that monitors an **Outbox** and dispatches messages that have yet to be dispatches. Using **Outbox Sweeper** has a lower latency impact for your application, but because it keeps trying to send the messages until it succeeds is the recommended approach to *Guranteed, At Least Once, Delivery*.

The benefits of using an **Outbox Sweeper** are:

  * If there is a failure dispatch a message after it is committed to the **Outbox** it will be retried until it is dispatches
  * The ability to choose between the implicit and explicit clearing of messages

#### Timed Outbox Sweeper Options

`UseOutboxSweeper` configures the Sweeper with a `TimedOutboxSweeperOptions`:

<!-- optioncheck: Paramore.Brighter.Outbox.Hosting.TimedOutboxSweeperOptions -->

| Option | Type | Default | Description |
|---|---|---|---|
| `TimerInterval` | `int` | `5` | How many seconds the Sweeper waits between checks for undispatched messages. From Brighter 10.8.1, must be at least 1; a lower value throws a `ConfigurationException` when the Sweeper is created. |
| `MinimumMessageAge` | `TimeSpan` | `5000 ms` | How old a message must be before the Sweeper attempts to dispatch it. |
| `BatchSize` | `int` | `100` | How many messages the Sweeper attempts to dispatch in each check. |
| `UseBulk` | `bool` | `false` | Whether the Sweeper dispatches in bulk; not every messaging gateway supports it. |

`Args` is a public field rather than a property: a `Dictionary<string, object>` of extra
arguments a particular flavour of Outbox needs. It is read-only, so add to the dictionary
rather than assigning a new one.

To monitor whether the sweeper is running and keeping to its schedule, see [Outbox Sweeper Metrics](/contents/Telemetry.md#outbox-sweeper-metrics).

To monitor how many messages in the outbox have gone stale, overall and per topic, see [Outbox Stale Message Metrics](/contents/Telemetry.md#outbox-stale-message-metrics).

By default the Sweeper tries a message for as long as the **Outbox** keeps it, even after the message has lost its value. To make it stop, set a [max age](/contents/OutboxMaxAge.md) on the publication: a sweep then leaves out a message older than that age, and the [Outbox Archiver](/contents/OutboxArchiver.md) moves it to the archive. Run the Archiver as well as the Sweeper if you set one. Keep the max age longer than `MinimumMessageAge`, because a Sweeper sends only messages at least that old, and a max age at or below it means a failed send is never tried again.

It is important to note that the lower the Minimum Message age is the more likely it is that your message will be dispatches more than once (as if you are explicitly clearing messages your application may have instructed the clearing of a message at the same time as the **Outbox Sweeper**)

### Singleton Sweeper

You should only have one **Sweeper** instance running for a given Outbox at any time. While running the sweeper on a background thread within your producer application might be acceptable during development, this approach becomes problematic in production. As you scale out your application for resilience and performance, you will end up with multiple conflicting sweeper instances.

The recommended production strategy is to run the **Sweeper** in its own dedicated service. Ensure that only one instance of this service is running at a time, for example by using a [distributed lock](/contents/DistributedLock.md) or by deploying it as a singleton service in your container orchestrator. Brighter supports a range of distributed locks for this purpose.

### You always need a Sweeper

You always need a Sweeper — even the `InMemoryOutbox` relies on one to dispatch its messages. For the `InMemoryOutbox` the Sweeper runs *in-process*, where Brighter's default in-process lock is enough and no distributed lock is required. It is when you use an **external Outbox** (a database, DynamoDB, MongoDB, and so on) **and** scale out to more than one instance that you need a real [distributed lock](/contents/DistributedLock.md) to keep a single Sweeper active.

Even if you use the `Post` method on the `CommandProcessor` instead of an explicit `DepositPost` followed by `ClearOutbox`, under the hood `Post` just does a `DepositPost` followed by a `ClearOutbox`. So if that clear fails, your message will still be in the Outbox. The good news is you can ensure it is sent; the bad news is that you must run a Sweeper to do so.

Without the Sweeper, you have two risks:

- An explicit attempt to clear the Outbox by calling `ClearOutbox` on the `CommandProcessor` can fail. Although it is protected by a Polly resilience policy, if that policy still does not succeed in clearing the Outbox, the messages will linger there. Running a Sweeper means they are eventually sent.
- Some transports, notably RabbitMQ and Kafka, support callbacks to inform the caller that a message has been sent. This happens asynchronously, so at the point of calling `Post` or `ClearOutbox` you do not yet know whether the message was sent; instead you must await the callback. Because the calling code has moved on, the response always returns on a new thread, which has no context for the original call and cannot interactively notify you that the operation failed. However, if you have a Sweeper, the message — still in your Outbox — will be sent.

There is a third case, and it makes the Sweeper unavoidable rather than merely advisable. If you configure an Inbox with `OnceOnlyAction.Replay`, available from Brighter 10.8.0, a duplicate request makes Brighter clear the dispatched marker on the messages the original handling produced — the `Dispatched` column on a relational Outbox — putting them back in the Sweeper's path. That is the *only* way a replayed message ever leaves your application: replay resets rows, it never dispatches anything itself, so without a Sweeper the messages are marked outstanding and stay there. See [Replay On Seen](/contents/ReplayOnSeen.md).


## Outbox Configuration

Your outbox is configured as part of the Brighter extensions to ServiceCollection. See [Outbox Configuration](/contents/CommandProcessorConfigurationReference.md#outbox-support) for more.

## Provisioning the Outbox Table

If your Outbox runs on a relational database (MSSQL, PostgreSQL, MySQL, SQLite, or Spanner), Brighter can create and migrate the table for you at application startup — see [Database Provisioning](/contents/BoxProvisioning.md). The **Outbox Builder** section below describes the alternative: managing the DDL yourself.

## Outbox Builder

Brighter contains DDL to configure your Outbox. For each supported database we include an **OutboxBuilder**. The Inbox Builder **GetDDL** which allows you to obtain the DDL statements required to create an Outbox. You can use this as part of your application start up to configure the Outbox if it does not already exist.

The following example shows creation of a MySql outbox.

The example declares OUTBOX_TABLE_NAME as a constant; share it with the code that configures your outbox.

```csharp
using System;
using Microsoft.AspNetCore.Hosting;
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using MySqlConnector;
using Paramore.Brighter.Outbox.MySql;

public static class OutboxHostExtensions
{
    private const string OUTBOX_TABLE_NAME = "Outbox";

    public static IHost CreateOutbox(this IHost webHost)
    {
        using (var scope = webHost.Services.CreateScope())
        {
            var services = scope.ServiceProvider;
            var env = services.GetService<IWebHostEnvironment>();
            var config = services.GetService<IConfiguration>();

            CreateOutbox(config, env);
        }

        return webHost;
    }

    private static void CreateOutbox(IConfiguration config, IWebHostEnvironment env)
    {
        try
        {
            var connectionString = config.GetConnectionString("Greetings");

            using var sqlConnection = new MySqlConnection(connectionString);
            sqlConnection.Open();

            using var existsQuery = sqlConnection.CreateCommand();
            existsQuery.CommandText = MySqlOutboxBuilder.GetExistsQuery(sqlConnection.Database, OUTBOX_TABLE_NAME);
            bool exists = Convert.ToInt32(existsQuery.ExecuteScalar()) == 1;

            if (exists) return;

            using var command = sqlConnection.CreateCommand();
            command.CommandText = MySqlOutboxBuilder.GetDDL(OUTBOX_TABLE_NAME);
            command.ExecuteScalar();
        }
        catch (System.Exception e)
        {
            Console.WriteLine($"Issue with creating Outbox table, {e.Message}");
            //Rethrow, if we can't create the Outbox, shut down
            throw;
        }
    }
}
```

## Further Reading

- [Outbox Archiver](/contents/OutboxArchiver.md) - Retiring dispatched messages into long-term storage
- [Transactional Messaging with the Outbox](/contents/TransactionalMessagingWithTheOutbox.md) - A complete producer and consumer example
- [Outbox Pattern](/contents/OutboxPattern.md) - The pattern this implements
- [Distributed Lock](/contents/DistributedLock.md) - Keeping a single Sweeper and Archiver active
