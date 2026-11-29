---
description: "Every option for configuring a Brighter Command Processor, in one place."
layout:
  description:
    visible: false
---

# Command Processor Configuration Reference

> **Reference** · Applies to **Brighter V10** · Prerequisites: [Basic Configuration](/contents/BrighterBasicConfiguration.md)

Every option for configuring a Brighter **Command Processor**, in one place. That covers
the service collection extensions, the validation Brighter applies to them, and the
`IBrighterBuilder` fluent interface that configures an External Bus, an Outbox
and JSON serialisation.

This page is consulted rather than read through. For the one path that works,
start at [Basic Configuration](/contents/BrighterBasicConfiguration.md).

## Command Processor Service Collection Extensions

Brighter's package:

* **Paramore.Brighter.Extensions.DependencyInjection** 
 
 provides extension methods for **ServiceCollection** that can be used to add Brighter to the .NET Core DI Framework.

By adding the package you can call the **AddBrighter()** extension method.

If you are using a **Startup** class's **ConfigureServices** method  call the following:

``` csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter.Extensions.DependencyInjection;

// ...
public void ConfigureServices(IServiceCollection services)
{
    services.AddBrighter(options =>
    {
        // ... your BrighterOptions
    });
}

```

if you are using .NET 6 you can make the call directly on your **HostBuilder**'s Services property.

The **AddBrighter()** method takes an **`Action<BrighterOptions>`** delegate. The extension method supplies the delegate with a **BrighterOptions** object that allows you to configure how Brighter runs.

The **AddBrighter()** method returns an **IBrighterBuilder** interface. **IBrighterBuilder** is a [fluent interface](https://en.wikipedia.org/wiki/Fluent_interface) that you can use to configure additional Brighter properties (see [Brighter Builder Fluent Interface](#brighter-builder-fluent-interface)).

### Adding Polly Resilience Pipelines

**V10**: Brighter supports Polly v8 resilience pipelines for both internal reliability and custom resilience strategies in your handlers.

To use Polly with Brighter, register resilience pipelines with a **ResiliencePipelineRegistry<string>**:

``` csharp
using System;
using Polly;
using Polly.Registry;
using Polly.Retry;
using Polly.CircuitBreaker;

var resiliencePipelineRegistry = new ResiliencePipelineRegistry<string>();

resiliencePipelineRegistry.TryAddBuilder("RetryPipeline",
    (builder, context) => builder.AddRetry(new RetryStrategyOptions
    {
        MaxRetryAttempts = 3,
        Delay = TimeSpan.FromMilliseconds(50),
        BackoffType = DelayBackoffType.Linear
    }));

resiliencePipelineRegistry.TryAddBuilder("CircuitBreakerPipeline",
    (builder, context) => builder.AddCircuitBreaker(new CircuitBreakerStrategyOptions
    {
        FailureRatio = 0.5,
        MinimumThroughput = 10,
        BreakDuration = TimeSpan.FromSeconds(30)
    }));
```

And use them in your handler like this:

``` csharp
using Paramore.Brighter;
using Paramore.Brighter.Policies.Attributes;

// ...
public class MyQoSProtectedHandler : RequestHandler<MyCommand>
{
    [UseResiliencePipeline(policy: "RetryPipeline", step: 1)]
    public override MyCommand Handle(MyCommand command)
    {
        // Do work that could throw errors due to distributed computing reliability
        return base.Handle(command);
    }
}
```

See the section [Policy Retry and Circuit Breaker](/contents/PolicyRetryAndCircuitBreaker.md) for more on using Polly resilience pipelines with handlers.

With the resilience pipeline registry configured, you need to tell Brighter where to find it:

``` csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter;
using Paramore.Brighter.Extensions;
using Paramore.Brighter.Extensions.DependencyInjection;
using Polly;
using Polly.Registry;
using Polly.Retry;

// ...
public void ConfigureServices(IServiceCollection services)
{
    var resiliencePipelineRegistry = new ResiliencePipelineRegistry<string>()
        .AddBrighterDefault();

    resiliencePipelineRegistry.TryAddBuilder("RetryPipeline",
        (builder, _) => builder.AddRetry(new RetryStrategyOptions()));

    services.AddBrighter(options =>
    {
        options.ResiliencePipelineRegistry = resiliencePipelineRegistry;
    });
}
```

**`ResiliencePipelineRegistry` is a property on `BrighterOptions`, not a fluent builder call.**
You set it inside the `AddBrighter` options delegate, as above. Brighter supplies its own
registry only when you leave the property unset — it does so with `??=` — so a registry you
build yourself needs `AddBrighterDefault()`, which backfills the pipelines Brighter requires
without touching yours. Without it, startup fails with a `ConfigurationException` naming the
missing `CommandProcessor.OutboxProducer` pipeline.

`BrighterOptions.PolicyRegistry` still exists for Polly v7 `[UsePolicy]` handlers, but it is
marked obsolete in V10 and compiling against it raises `CS0618`.

> **Note**: For legacy Polly v7 policies using `[UsePolicy]`, see the [migration guide](/contents/MigratingToPollyV8.md#polly-v8-migration-guide-v9-to-v10) for updating to V10 resilience pipelines.

### Configuring Lifetimes

Brighter can register your *Request Handlers* and *Message Mappers* for you (see [IBrighter Builder Fluent Interface](#brighter-builder-fluent-interface)). 

When we register *Request Handlers* and *Message Mappers* for you with ServiceCollection, we need to register them with a given lifetime (see [Dependency Injection Service Lifetimes](https://docs.microsoft.com/en-us/dotnet/core/extensions/dependency-injection#service-lifetimes)).

We recommend the following lifetimes:

* If you are using *Scoped* lifetimes, for example with EF Core, make your *Request Handlers* *Scoped* as well.
* If you are not using *Scoped* lifetimes you can use *Transient* lifetimes for *Request Handlers*.
* You can use the default Transient lifetime for *Message Mappers* but as your *Message Mapper* generally does not have state that persists between invocations you can save allocations by making it a *Singleton*.

(Be cautious about using *Singleton* lifetimes for *Request Handlers*. Even if your *Request Handler* is stateless today, and so does not risk carrying state across requests, a common bug is that state is added to an existing *Request Handler* which has previously been registered as a *Singleton*.)

You configure the lifetimes for the different types that Brighter can create at run-time as follows:

``` csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter.Extensions.DependencyInjection;

// ...
public void ConfigureServices(IServiceCollection services)
{
    services.AddBrighter(options =>
    {
        options.HandlerLifetime = ServiceLifetime.Scoped;
        options.MapperLifetime = ServiceLifetime.Singleton;
    });
}

```

### Service Provider Function Overloads

In addition to the standard `Action<BrighterOptions>` delegate, Brighter provides overloads that accept `Func<IServiceProvider, T>` delegates. These enable **deferred resolution** - your configuration code can access services from the DI container that may be registered later in the setup process.

**Why Use Service Provider Overloads?**

- **Deferred Resolution**: Access services registered elsewhere in your DI configuration
- **Runtime Service Access**: Resolve services like `IConfiguration`, custom factories, or test doubles at runtime
- **Test Isolation**: Each test can have its own isolated configuration without static state conflicts

**AddBrighter with Service Provider**

``` csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter;
using Paramore.Brighter.Extensions.DependencyInjection;

// ...
public void ConfigureServices(IServiceCollection services)
{
    // Register a custom factory first
    services.AddSingleton<IAmARequestContextFactory, MyCustomContextFactory>();

    // Use the Func<IServiceProvider, BrighterOptions> overload
    services.AddBrighter(sp => new BrighterOptions
    {
        HandlerLifetime = ServiceLifetime.Scoped,
        MapperLifetime = ServiceLifetime.Singleton,
        RequestContextFactory = sp.GetRequiredService<IAmARequestContextFactory>()
    })
    .AutoFromAssemblies();
}
```

**AddProducers with Service Provider**

The `AddProducers` method also supports a service provider overload for configuring your external bus producers:

``` csharp
using System;
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter;
using Paramore.Brighter.Extensions.DependencyInjection;
using Paramore.Brighter.MessagingGateway.RMQ.Async;

// ...
public void ConfigureServices(IServiceCollection services)
{
    services.AddBrighter(options =>
    {
        options.HandlerLifetime = ServiceLifetime.Scoped;
    })
    .AddProducers(sp =>
    {
        var configuration = sp.GetRequiredService<IConfiguration>();
        var connectionString = configuration.GetConnectionString("RabbitMQ");

        return new ProducersConfiguration
        {
            ProducerRegistry = new RmqProducerRegistryFactory(
                new RmqMessagingGatewayConnection
                {
                    AmpqUri = new AmqpUriSpecification(new Uri(connectionString)),
                    Exchange = new Exchange("paramore.brighter.exchange"),
                },
                new RmqPublication[]
                {
                    new RmqPublication
                    {
                        Topic = new RoutingKey("GreetingMade"),
                        RequestType = typeof(GreetingMade),
                        MakeChannels = OnMissingChannel.Create
                    }
                }
            ).Create()
        };
    })
    .AutoFromAssemblies();
}
```

**AddConsumers with Service Provider**

Similarly, `AddConsumers` supports deferred resolution:

``` csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Paramore.Brighter.ServiceActivator.Extensions.DependencyInjection;

// ...
private static void ConfigureBrighter(HostBuilderContext hostContext, IServiceCollection services)
{
    services.AddConsumers(sp =>
    {
        var configuration = sp.GetRequiredService<IConfiguration>();

        return new ConsumersOptions
        {
            Subscriptions = GetSubscriptions(sp),
            DefaultChannelFactory = CreateChannelFactory(sp, configuration),
            HandlerLifetime = ServiceLifetime.Scoped
        };
    })
    .AutoFromAssemblies();
}
```

### Using the Options Pattern

Brighter integrates with Microsoft's [Options pattern](https://docs.microsoft.com/en-us/dotnet/core/extensions/options), allowing you to use `Configure<T>` and `PostConfigure<T>` to modify options after initial registration. This is particularly useful for testing scenarios where you need to override specific settings.

**PostConfigure for Test Overrides**

The `PostConfigure<BrighterOptions>` method runs after all `Configure` calls, allowing you to override settings for tests:

``` csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter.Extensions.DependencyInjection;

// ...
// In your test setup
public class MyIntegrationTests
{
    private ServiceProvider BuildTestServiceProvider()
    {
        var services = new ServiceCollection();

        // Standard Brighter configuration (could be shared with production)
        services.AddBrighter(options =>
        {
            options.HandlerLifetime = ServiceLifetime.Scoped;
        })
        .AutoFromAssemblies();

        // Test-specific overrides using PostConfigure
        services.PostConfigure<BrighterOptions>(options =>
        {
            options.RequestContextFactory = new TestRequestContextFactory();
        });

        return services.BuildServiceProvider();
    }
}
```

**Combining with Standard .NET Options Patterns**

You can combine Brighter's configuration with other Options pattern features:

``` csharp
using Microsoft.AspNetCore.Hosting;
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Paramore.Brighter;
using Paramore.Brighter.Extensions.DependencyInjection;

// ...
public class Startup(IConfiguration configuration, IWebHostEnvironment environment)
{
    public void ConfigureServices(IServiceCollection services)
    {
        // Bind from configuration
        services.Configure<BrighterOptions>(configuration.GetSection("Brighter"));

        // Add Brighter with defaults
        services.AddBrighter(options =>
        {
            options.HandlerLifetime = ServiceLifetime.Scoped;
        })
        .AutoFromAssemblies();

        // Environment-specific overrides
        if (environment.IsDevelopment())
        {
            services.PostConfigure<BrighterOptions>(options =>
            {
                options.RequestContextFactory = new DebugRequestContextFactory();
            });
        }
    }
}
```

**Benefits for Parallel Test Execution**

The combination of service provider overloads and the Options pattern enables parallel test execution without the need for test serialization:

- Each test can build its own `ServiceProvider` with isolated configuration
- No static state conflicts between tests running in parallel
- Test-specific overrides don't affect other tests

``` csharp
using System.Threading.Tasks;
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter;
using Paramore.Brighter.Extensions.DependencyInjection;
using Xunit;

// ...
public class ParallelTestsA
{
    [Fact]
    public async Task Test_With_Custom_Context()
    {
        var services = new ServiceCollection();
        services.AddBrighter(options => { })
            .AutoFromAssemblies();

        services.PostConfigure<BrighterOptions>(o =>
            o.RequestContextFactory = new TestContextFactoryA());

        await using var provider = services.BuildServiceProvider();
        var processor = provider.GetRequiredService<IAmACommandProcessor>();
        // Test runs isolated from other parallel tests
    }
}

public class ParallelTestsB
{
    [Fact]
    public async Task Test_With_Different_Context()
    {
        var services = new ServiceCollection();
        services.AddBrighter(options => { })
            .AutoFromAssemblies();

        services.PostConfigure<BrighterOptions>(o =>
            o.RequestContextFactory = new TestContextFactoryB());

        await using var provider = services.BuildServiceProvider();
        var processor = provider.GetRequiredService<IAmACommandProcessor>();
        // Runs in parallel with TestsA without conflicts
    }
}
```

## AddBrighter Options

The `BrighterOptions` object the `AddBrighter` delegate receives.

<!-- optioncheck: Paramore.Brighter.Extensions.DependencyInjection.BrighterOptions
     manual: PolicyRegistry — the property is initialised to a DefaultPolicy, which has no printable value
     manual: RequestContextFactory — the property is initialised to an InMemoryRequestContextFactory, which has no printable value
-->

| Option | Type | Default | Description |
|---|---|---|---|
| `DefaultScopeAffinity` | `ScopeAffinity` | `AlwaysNew` | Whether a pipeline adopts an ambient DI scope its caller already owns (`JoinAmbient`) or always creates and owns its own (`AlwaysNew`). |
| `FeatureSwitchRegistry` | `IAmAFeatureSwitchRegistry?` | `null` | Supplies the feature switches handlers are toggled by. |
| `HandlerLifetime` | `ServiceLifetime` | `Transient` | The lifetime request handlers are registered with. |
| `IsolateTransientHandlerScope` | `bool` | `true` | Whether each transient handler in a pipeline gets its own DI scope. |
| `InstrumentationOptions` | `InstrumentationOptions` | `None` | How much of a request instrumentation records. |
| `MapperLifetime` | `ServiceLifetime` | `Transient` | The lifetime message mappers are registered with. |
| `PolicyRegistry` | `IPolicyRegistry<string>?` | a `DefaultPolicy` | The Polly v7 policies used for retry and circuit breaking. |
| `ResiliencePipelineRegistry` | `ResiliencePipelineRegistry<string>?` | `null` | The Polly v8 resilience pipelines that supersede `PolicyRegistry`. |
| `RequestContextFactory` | `IAmARequestContextFactory` | an `InMemoryRequestContextFactory` | Creates the request context passed down a pipeline. |
| `TransformerLifetime` | `ServiceLifetime` | `Transient` | The lifetime message transformers are registered with. |

`PolicyRegistry` is obsolete in V10; configure `ResiliencePipelineRegistry` instead, as
[Adding Polly Resilience Pipelines](#adding-polly-resilience-pipelines) shows.

`DefaultScopeAffinity` applies only to `Scoped` lifetimes. A handler pipeline joins an ambient
scope when it is `JoinAmbient` and `HandlerLifetime` is `Scoped`; a mapper and transformer
pipeline joins one when it is `JoinAmbient`, at least one of `MapperLifetime` and
`TransformerLifetime` is `Scoped`, and neither is `Transient`. Every other combination creates
a new scope. `AddBrighterRequestScope()`, from `Paramore.Brighter.Extensions.AspNetCore`, offers
the current HTTP request's scope as the ambient one and selects `JoinAmbient`, overriding the
value you assign here.

## Validating Your Configuration

We recommend enabling pipeline validation and diagnostics as part of your standard configuration. This catches common misconfiguration errors — such as sync/async mismatches, incorrect attribute ordering, and missing handlers — at startup rather than at runtime.

``` csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter.Extensions.DependencyInjection;

// ...
builder.Services.AddBrighter(options =>
    {
        options.HandlerLifetime = ServiceLifetime.Scoped;
    })
    .AutoFromAssemblies()
    .ValidatePipelines()
    .DescribePipelines();
```

**ValidatePipelines** checks your configuration and throws a `PipelineValidationException` if errors are found. **DescribePipelines** logs a structured report of your configured pipelines to `ILogger`. Both are opt-in and independent of each other.

For full details on what gets checked, how to configure validation flags, and how to interpret the diagnostic report, see [Pipeline Validation and Diagnostics](/contents/PipelineValidation.md).

## Pipeline Validation Options

The `BrighterPipelineValidationOptions` object `ValidatePipelines` configures.

<!-- optioncheck: Paramore.Brighter.Extensions.DependencyInjection.BrighterPipelineValidationOptions -->

| Option | Type | Default | Description |
|---|---|---|---|
| `ConsumerOwnsValidation` | `bool` | `false` | Whether validation is deferred to the Dispatcher rather than run at host startup. |
| `ThrowOnError` | `bool` | `true` | Whether a validation error stops host startup or is only logged. |

`AddConsumers` sets `ConsumerOwnsValidation` itself, and `ValidatePipelines(throwOnError:)`
sets `ThrowOnError`; neither is usually set by hand.

## Brighter Builder Fluent Interface

### Type Registration

The **IBrighterBuilder** fluent interface can scan your assemblies for your *Request Handlers* (inherit from **IHandleRequests<>** or **IHandleRequestsAsync<>**) and *Message Mappers* (inherit from **IAmAMessageMapper<>**) and register them with the **ServiceCollection**. This is the most common way to register your code. The scan registers only **public** handlers: a handler declared `internal` is never found, and sending its request throws an `ArgumentException`, *"No command handler was found"*.

``` csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter.Extensions.DependencyInjection;

// ...
public void ConfigureServices(IServiceCollection services)
{
    services.AddBrighter(options =>
        {
            // ... your BrighterOptions
        })
        .AutoFromAssemblies();
}

```

The code scans any loaded assemblies. If you need to register types from assemblies that are not yet loaded, you can provide a list of additional assemblies to scan as an argument to the call to **AutoFromAssemblies()**.

``` csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter.Extensions.DependencyInjection;

// ...
public void ConfigureServices(IServiceCollection services)
{
    services.AddBrighter(options =>
        {
            // ... your BrighterOptions
        })
        .AutoFromAssemblies([typeof(MyRequestHandlerAsync).Assembly]);
}

```

Instead of using **AutoFromAssemblies** you can exert more fine-grained control over the registration, by explicitly registering your *Request Handlers* and *Message Mappers*. We recommend this for cases where the automatic registration does not meet your needs, such as using Brighter's support for an Agreement Dispatcher:

* **MapperRegistryFromAssemblies()**, **HandlersFromAssemblies()** and **AsyncHandlersFromAssemblies** are the methods called by **AutoFromAssemblies()** and can be called explicitly.
* **Handlers()**, **AsyncHandlers()** and **MapperRegistry()** accept an **Action<>** delegate that respectively provide you with **IAmASubscriberRegistry** or **IAmAnAsyncSubscriberRegistry** to register your RequestHandlers explicitly or a **ServiceCollectionMapperRegistry** to register your mappers. This gives you explicit control over what you register.

### Using an External Bus

Using an *External Bus* allows you to send messages between processes using a message-oriented middleware transport (such as RabbitMQ or Kafka). (For symmetry, we refer to the usage of the *Command Processor* without an external bus as using an *Internal Bus*).

When raising a message on the *Internal Bus*, you use one of the following methods on the *Command Processor*:

* **Send()** and **SendAsync()** - Sends a *Command* to one *Request Handler*.
* **Publish()** and **PublishAsync()** - Broadcasts an *Event* to zero or more *Request Handlers*.

When raising a message on an *External Bus*, you use the following methods on the *CommandProcessor*:

* **Post()** and **PostAsync()** - Immediately posts a *Command* or *Event* to another process via the external Bus
* **DepositPost()** and **DepositPostAsync()** - Puts one or many *Command*(s) or *Event*(s) in the *Outbox* for later delivery
* **ClearOutbox()** and **ClearOutboxAsync()** - Clears the *Outbox*, posting un-dispatched messages to another process via the *External Bus*.
* **ClearAsyncOutbox()** - Implicitly clears the **Outbox**, similar to above however allows bulk dispatching of messages onto a **Transport**.

The major difference here is whether or not you wish to use an *Outbox* for Transactional Messaging. (See [Outbox Pattern](/contents/OutboxPattern.md) and [Brighter Outbox Support](/contents/BrighterOutboxSupport.md) for more on Brighter and the Outbox Pattern).

### Configuring an External Bus

To use an *External Bus*, you need to supply Brighter with configuration information that tells Brighter what middleware you are using and how to find it. (You don't need to do anything to configure an *Internal Bus*, it is always available.)

The **IBrighterBuilder** interface returned from **AddBrighter** allows you to configure the properties of your external bus, by calling the **AddProducers** extension method. The AddProducers extension method takes a lambda function, whose only parameter is a **ProducersConfiguration**. 

``` csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter.Extensions.DependencyInjection;

// ...
private void ConfigureBrighter(IServiceCollection services)
{
    services.AddBrighter(options =>
        {
            // ... your BrighterOptions
        })
        .AddProducers((configure) =>
        {
            // ... your producer configuration
        })
        .AutoFromAssemblies();
}

```

### Transports

*Transports* are how Brighter supports specific Message-Oriented-Middleware (MoM). *Transports* are provided in separate NuGet packages so that you can take a dependency only on the transport that you need. Brighter supports a number of different *transports*. 

We use the naming convention **Paramore.Brighter.MessagingGateway.{TRANSPORT}** for *transports* where {TRANSPORT} is the name of the middleware. 

In this example we will use the transport for RabbitMQ, provided by the NuGet package: 

* **Paramore.Brighter.MessagingGateway.RMQ.Async**

See the documentation for detail on specific *transports* on how to configure them for use with Brighter, for now it is enough to know that you need to provide a *Messaging Gateway* which tells us how to reach the middleware and a *Publication* which tells us how to configure the middleware.

### Publications

A *Publication* configures a transport for sending a message to it's associated MoM. So an **RmqPublication** configures how we publish a message to RabbitMQ. There are a number of common properties to all publications.

* **MakeChannels**: Do you want Brighter to create the infrastructure? Brighter can create infrastructure that it needs, and is aware of: **OnMissingChannel.Create**. So a publication can create the topic to send messages to. Alternatively if you create the channel by another method, such as IaaC, we can verify the infrastructure on startup: **OnMissingChannel.Validate**. Finally, you can avoid the performance cost of runtime checks by assuming your infrastructure exists: **OnMissingChannel.Assume**.
* **Topic**: A Topic is the key used within the MoM to route messages. Publishers publish to a topic and subscribers, subscribe to it. We use a class **RoutingKey** to encapsulate the identifier used for a topic. The name the MoM uses for a topic may vary. Kafka & SNS use *topic* whilst RMQ uses *routingkey*

**MaxOutStandingMessages** and **MaxOutStandingCheckInterval** are not publication options.
They belong to the producers configuration and are in [AddProducers Options](#addproducers-options).

[Publication Options](#publication-options) is the full list.

### Producer Registry

In order to provide Brighter with the means to send a message via the transport, we need to provide it with an **IAmAProducerRegistry** for the transport you intend to use for the *External Bus*.

A **producer** is the transport specific code that you need to send messages; it implements **IAmAMessageProducer**.

We register a **producer** with a **producer registry**; it needs to implement **IAmAProducerRegistry** but usually you will use the provided **ProducerRegistry**. At runtime,  we lookup the producer to use in the registry by **routing key** (aka topic).

Typically for a transport we implement a **producer registry factory**; it needs to implement **IAmAProducerRegistryFactory**. For example, for the RMQ transport, we provide **RmqProducerRegistryFactory**. A **producer registry factory** typically takes a **connection** to the broker and a collection of **publications**, and it iterates over the **publications** creating a producer for each one and registering it in a **producer registry**. It then returns a configured **producer registry**.

The following code shows an application using the RMQ transport support to create its **producer registry**.

``` csharp
using System;
using Paramore.Brighter;
using Paramore.Brighter.MessagingGateway.RMQ.Async;

// ...
var producerRegistry = new RmqProducerRegistryFactory(
    new RmqMessagingGatewayConnection
    {
        AmpqUri = new AmqpUriSpecification(new Uri("amqp://guest:guest@localhost:5672")),
        Exchange = new Exchange("paramore.brighter.exchange"),
    },
    new RmqPublication[]
    {
        new RmqPublication
        {
            Topic = new RoutingKey("GreetingMade"),
            RequestType = typeof(GreetingMade),
            WaitForConfirmsTimeOutInMilliseconds = 1000,
            MakeChannels = OnMissingChannel.Create
        }
    }
).Create();
```


### Bus Example

Putting this together, an example configuration for an External Bus for a local RabbitMQ instance could look like this:

``` csharp
using System;
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter;
using Paramore.Brighter.Extensions.DependencyInjection;
using Paramore.Brighter.MessagingGateway.RMQ.Async;

// ...
public void ConfigureServices(IServiceCollection services)
{
    services.AddBrighter(options =>
        {
            // ... your BrighterOptions
        })
        .AddProducers((configure) =>
        {
            configure.ProducerRegistry = new RmqProducerRegistryFactory(
                new RmqMessagingGatewayConnection
                {
                    AmpqUri = new AmqpUriSpecification(new Uri("amqp://guest:guest@localhost:5672")),
                    Exchange = new Exchange("paramore.brighter.exchange"),
                },
                new RmqPublication[]{
                    new RmqPublication
                {
                    Topic = new RoutingKey("GreetingMade"),
                    RequestType = typeof(GreetingMade),
                    WaitForConfirmsTimeOutInMilliseconds = 1000,
                    MakeChannels = OnMissingChannel.Create
                }}
            ).Create();

            // Outbox thresholds are producers configuration, not publication
            configure.MaxOutStandingMessages = 5;
            configure.MaxOutStandingCheckInterval = TimeSpan.FromMilliseconds(500);
        })
        .AutoFromAssemblies();
}
```

### Outbox Support

If you intend to use Brighter's *Outbox* support for Transactional Messaging then you need to provide us with details of your *Outbox*.

Brighter provides a number of *Outbox* implementations for common Dbs (and you can write your own for a Db that we do not support). For this discussion we will look at Brighter's support for working with EF Core. See the documentation for working with specific *Outbox* implementations.

EF Core supports a number of databases and you should pick the packages that match the Dy you want to use with EF Core. In this case we will choose MySQL.

For this we will need the *Outbox* packages for the MySQL *Outbox*.

* **Paramore.Brighter.MySql**
* **Paramore.Brighter.Outbox.MySql**

For a given backing store the pattern should be Paramore.Brighter.{DATABASE} and Paramore.Brighter.Outbox.{DATABASE} where {DATABASE} is the name of the Db that you are using.

In addition for an ORM you will need to add the package that supports the ORM, in this case EF Core:

* **Paramore.Brighter.MySql.EntityFrameworkCore**

For a given ORM the pattern should be Paramore.Brighter.{ORM}.{DATABASE} where {ORM} is the ORM you are choosing and {DATABASE} is the Db you are using with the ORM.

### Configuring the Outbox

To configure our *Outbox* we need to use the **ProducersConfiguration**.

An Outbox has three pieces:

* The *Outbox*, which implements **IAmAnOutbox**. Brighter provides implementations for a range of common Dbs. 
* The *Connection Provider* which tells Brighter how to connect to the *Outbox*
* The *Transaction Provider* which allows Brighter to participate in the same transaction that you update an entity with.

In this example, we want to use EF Core with an MySQL Outbox. See the documentation for Outboxes for specific configuration options.

``` csharp
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter;
using Paramore.Brighter.Extensions.DependencyInjection;
using Paramore.Brighter.MySql;
using Paramore.Brighter.MySql.EntityFrameworkCore;
using Paramore.Brighter.Outbox.MySql;

public void ConfigureServices(IServiceCollection services)
{
    var outboxConfiguration = new RelationalDatabaseConfiguration(DbConnectionString());
    services.AddSingleton<IAmARelationalDatabaseConfiguration>(outboxConfiguration);

    services.AddDbContext<GreetingsEntityGateway>(options =>
        options.UseMySql(DbConnectionString(), ServerVersion.AutoDetect(DbConnectionString())));

    services.AddBrighter()
        .AddProducers((configure) =>
        {
            configure.Outbox = new MySqlOutbox(outboxConfiguration);
            configure.TransactionProvider = typeof(MySqlEntityFrameworkTransactionProvider<GreetingsEntityGateway>);
            configure.ConnectionProvider = typeof(MySqlConnectionProvider);
        })
        .AutoFromAssemblies();

    // ...
}

```

Typically **DbConnectionString** would obtain the connection string for the Db from configuration.

### Outbox Sweeper

Finally, if we want the *Outbox* to use a background thread to clear un-dispatched items from the *Outbox*, and we do in most circumstances,  we need to run an *Outbox Sweeper* to do this work. (You can force an immediate clear within the code that produces the outgoing message using **ClearOutbox**, but you should still have a sweeper to guarantee it is sent if that call fails).

Typically you run one sweeper. Brighter provides a variety of distributed lock implementations to help you run a single sweeper at a time, with other sweepers available as a hot standby. Typically, you run the Sweeper in a stand-alone console project. The outbox documentation looks at your strategies for ensuring only one sweeper runs.

For development purposes though, you may wish to add a sweeper to the instance that you are currently running.

To add the *Outbox Sweeper* you will need to take a dependency on another NuGet package:

* **Paramore.Brighter.Outbox.Hosting**

You can then add a sweeper using "UseOutboxSweeper"

For a development version, using an internal sweeper, this results in:

``` csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter.Extensions.DependencyInjection;
using Paramore.Brighter.Outbox.Hosting;

// ...
public void ConfigureServices(IServiceCollection services)
{
    services.AddBrighter(options =>
        {
            // ... your BrighterOptions
        })
        .AddProducers(configure =>
        {
            // ... your producer configuration
        })
        .UseOutboxSweeper()
        .AutoFromAssemblies();
}

```

### Request-Reply

(**AddProducers()** has optional parameters for use with Request-Reply support for some transports. We don't cover that here, instead see [Direct Messaging](/contents/Routing.md#commands) for more).

### Configuring JSON Serialization

Brighter defines a set of serialization options for use when it needs to serialize messages to JSON. Internally we use these options in our transports, when serializing messages to an external bus and deserializing from an external bus. We also use them in default JSON message mappers. You may wish to use these options in your own [*Message Mapper*](/contents/MessageMappers.md) implementation.

By default our JSONSerialization Options are configured as follows. This is the static constructor of `JsonSerialisationOptions` (`src/Paramore.Brighter/JsonConverters/JsonSerialisationOptions.cs`), written as statements that build the same `JsonSerializerOptions`:

``` csharp
using System.Text.Json;
using System.Text.Json.Serialization;
using Paramore.Brighter;
using Paramore.Brighter.JsonConverters;
using Paramore.Brighter.Observability;
using Paramore.Brighter.Serialization;

var opts = new JsonSerializerOptions
{
    PropertyNameCaseInsensitive = true,
    PropertyNamingPolicy = JsonNamingPolicy.CamelCase,
    NumberHandling = JsonNumberHandling.AllowReadingFromString,
    AllowTrailingCommas = true
};

opts.Converters.Add(new JsonStringConverter());
opts.Converters.Add(new DictionaryStringObjectJsonConverter());
opts.Converters.Add(new ObjectToInferredTypesConverter());
opts.Converters.Add(new JsonStringEnumConverter());
opts.Converters.Add(new SubscriptionNameConverter());
opts.Converters.Add(new RoutingKeyConvertor());
opts.Converters.Add(new ChannelNameConverter());
opts.Converters.Add(new BaggageConverter());
opts.Converters.Add(new IdConverter());
opts.Converters.Add(new PartitionKeyConverter());
opts.Converters.Add(new TraceStateConverter());
opts.Converters.Add(new TraceParentConverter());
```

You can use the **IBrighterBuilder** extension **ConfigureJsonSerialisation** to override these values. The method takes an **Action\<JsonSerializerOptions\>** lambda expression, and calls it with a copy of the current options, so that the existing settings and converters are preserved and you override only what you need to. For example:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Brighter.Extensions.DependencyInjection;

// ...
public void ConfigureServices(IServiceCollection services)
{
    services.AddBrighter()
        .ConfigureJsonSerialisation((options) =>
        {
            options.WriteIndented = true;
        });
}
```

If you want to use this configured set of JSON Serialization options in your own code, you can, by using the static property JsonSerialisationOptions.Options. For example:

```csharp
using System.Text.Json;
using Paramore.Brighter;
using Paramore.Brighter.JsonConverters;

// ...
public GreetingMade MapToRequest(Message message)
{
    return JsonSerializer.Deserialize<GreetingMade>(message.Body.Value, JsonSerialisationOptions.Options);
}
```

### Retry and Circuit Breaker with an External Bus

When sending a request via the External Bus we use a Polly policy internally to control Retry and Circuit Breaker in case the External Bus is not available. These policies have defaults but you can configure the behavior using the policy keys:

* **Paramore.RETRYPOLICY**
* **Paramore.CIRCUITBREAKER**

## AddProducers Options

The `ProducersConfiguration` object the `AddProducers` delegate receives, described in
[Configuring an External Bus](#configuring-an-external-bus). It is the second-widest
configuration surface Brighter ships.

<!-- optioncheck: Paramore.Brighter.ProducersConfiguration
     manual: ProducerRegistry — the constructor assigns an empty ProducerRegistry, which has no printable value
-->

| Option | Type | Default | Description |
|---|---|---|---|
| `ArchiveBatchSize` | `int?` | `null` | Messages archived in one batch. |
| `ArchiveProvider` | `IAmAnArchiveProvider?` | `null` | The store dispatched messages are archived to. |
| `ConnectionProvider` | `Type?` | `null` | The connection provider used to reach the Outbox outside a shared transaction. |
| `DistributedLock` | `IDistributedLock?` | `null` | The lock that stops two sweepers clearing the same Outbox. |
| `InstrumentationOptions` | `InstrumentationOptions?` | `null` | How much of a request instrumentation records on the producer side. |
| `MessageMapperRegistry` | `IAmAMessageMapperRegistry?` | `null` | The mappers that turn requests into messages; `AutoFromAssemblies` supplies it. |
| `MaxOutStandingMessages` | `int` | `-1` | Messages allowed to stack up in the Outbox before an `OutboxLimitReachedException`; -1 is unlimited. |
| `MaxOutStandingCheckInterval` | `TimeSpan` | `0 ms` | How often the outstanding-message count is checked. |
| `Outbox` | `IAmAnOutbox?` | `null` | The Outbox messages are deposited in. |
| `OutboxBulkChunkSize` | `int?` | `null` | Messages written to the Outbox in one insert. |
| `OutBoxBag` | `Dictionary<string, object>?` | `null` | Extra arguments an Outbox implementation requires. |
| `OutboxTimeout` | `int?` | `null` | How long a write to the Outbox may take, in milliseconds. |
| `ProducerRegistry` | `IAmAProducerRegistry?` | an empty `ProducerRegistry` | The producers messages are sent through, looked up by routing key. |
| `ReplyQueueSubscriptions` | `IEnumerable<Subscription>?` | `null` | The subscriptions the reply queue uses under Request-Reply. |
| `ResponseChannelFactory` | `IAmAChannelFactory?` | `null` | Creates the channel replies arrive on under Request-Reply. |
| `RequestContextFactory` | `IAmARequestContextFactory?` | `null` | Creates the request context used for producer callbacks. |
| `TransformerFactory` | `IAmAMessageTransformerFactory?` | `null` | Creates the transforms applied by message mappers. |
| `MessageSchedulerFactory` | `IAmAMessageSchedulerFactory?` | `null` | Creates the scheduler that delays messages. |
| `RequestSchedulerFactory` | `IAmARequestSchedulerFactory?` | `null` | Creates the scheduler that delays requests. |
| `TransactionProvider` | `Type?` | `null` | The transaction provider that shares a transaction with the Outbox. |
| `DefaultBoxConfiguration` | `InMemoryBoxConfiguration?` | `null` | Configures the in-memory Outbox used when no Outbox is supplied. |
| `UseRpc` | `bool` | `false` | Whether the bus supports Request-Reply. |

A `null` here usually means Brighter supplies something itself — an in-memory Outbox, an
in-memory scheduler, the mappers `AutoFromAssemblies` registered — rather than that the
feature is off.

## Publication Options

Every publication carries these, whatever the transport, and a transport's own publication
type adds to them rather than replacing them. [Publications](#publications) describes the
ones you meet first.

<!-- optioncheck: Paramore.Brighter.Publication -->

| Option | Type | Default | Description |
|---|---|---|---|
| `DataSchema` | `Uri?` | `null` | The CloudEvents schema the message body adheres to. |
| `MakeChannels` | `OnMissingChannel` | `Create` | Whether Brighter creates missing infrastructure, validates it, or assumes it. |
| `RequestType` | `Type?` | `null` | The request type published on this channel. |
| `Source` | `Uri` | `http://goparamore.io/` | The CloudEvents source that identifies where an event happened. |
| `StaleMessageAge` | `TimeSpan?` | `null` | The age at which this topic's undispatched Outbox messages count as stale, from Brighter 10.8.2. Only the [stale message monitor](/contents/Telemetry.md#outbox-stale-message-metrics) reads it, once, when measurement starts; a topic with several publications uses the smallest age, and a publication without one contributes the monitor's own. |
| `Subject` | `string?` | `null` | The CloudEvents subject of the event within its source. |
| `Topic` | `RoutingKey?` | `null` | The topic or routing key messages are published to. |
| `Type` | `CloudEventsType` | `empty` | The CloudEvents type used for routing and policy. |
| `DefaultHeaders` | `IDictionary<string, object>?` | `null` | Headers the default mappers add to every message. |
| `CloudEventsAdditionalProperties` | `IDictionary<string, object>?` | `null` | Non-standard CloudEvents attributes serialised alongside the standard ones in a structured-mode envelope, by `CloudEventJsonMessageMapper<>`. The default `JsonMessageMapper<>` does not write them. |
| `ReplyTo` | `string?` | `null` | The queue a sender listens on under Request-Reply. |
| `RequeueScheduler` | `RequeueSchedulerMode` | `Native` | Which scheduler delays a requeued message, for a transport whose consumer can schedule a retry onto a queue: `Native`, the consuming broker's own, or `Global`, the scheduler you configured with `UseScheduler`. Azure Service Bus reads it from the publication passed to `AzureServiceBusConsumerFactory`. |

`Source` reads back with a trailing slash, because `Uri` normalises it. `Type` is empty on a
new publication, and Brighter's own doc comment says otherwise — the value above is the one
the assembly has.

## Handler Configuration Options

`HandlerConfiguration` is how you supply a subscriber registry and a handler factory when you
build a Command Processor by hand rather than through dependency injection — see
[How Configuring the Command Processor Works](/contents/HowConfiguringTheCommandProcessorWorks.md).

<!-- optioncheck: Paramore.Brighter.HandlerConfiguration -->

| Option | Type | Default | Description |
|---|---|---|---|
| `subscriberRegistry` | `IAmASubscriberRegistry` | `none` | Maps a request type to the handlers that receive it. |
| `handlerFactory` | `IAmAHandlerFactory` | `none` | Creates a handler instance when the pipeline needs one. |

Both are required, which is what `none` says: the parameterless constructor exists for a
Control Bus sender that posts everything and handles nothing.

## Further Reading

- [Basic Configuration](/contents/BrighterBasicConfiguration.md) — the configuration path most applications should follow
- [Dispatcher Configuration Reference](/contents/DispatcherConfigurationReference.md) — the consumer-side equivalent of this page
- [How Configuring the Command Processor Works](/contents/HowConfiguringTheCommandProcessorWorks.md) — configuring Brighter without .NET Core dependency injection
