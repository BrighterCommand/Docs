# P8 — does `AddHandlersFromAssemblies` register stream handlers

**Result for Step 3:** yes — write "register the assembly with `AddHandlersFromAssemblies`, like any other handler"; a public, concrete class implementing `IStreamQueryHandler<TQuery,TResult>` (directly or through `StreamQueryHandler<,>`) is found. `AddStreamHandlers(r => r.Register<TQuery,TResult,THandler>())` is the explicit alternative.
**Gotcha:** a stream query with no handler is not caught by `ValidatePipelines()` and does not fail at the `ExecuteStream` call — it throws `ConfigurationException` ("No stream handler registered for query: …") at the first `MoveNextAsync`.

**Task:** 3.3 (`design.md` § 8.2 Step 3, § 9 P8; obligation 10). **Run:** 2026-12-22 at Docs `0ddfed4`, `PATH=/usr/local/share/dotnet:$PATH`, .NET SDK
9.0.100 (`global.json`). Two `net9.0` projects under the session scratchpad (`p8/`): `app/` (console) with `PackageReference`s to
`Paramore.Darker 5.0.0`, `Paramore.Darker.Extensions.DependencyInjection 5.0.0` and `Microsoft.Extensions.Hosting 9.0.0`; `other/` (class
library, `Paramore.Darker 5.0.0`) holding a second assembly's handler, referenced from `app/` by a scratch-local `ProjectReference` — no
`ProjectReference` into `../Darker`. Source read only at the tag: `git -C ../Darker show 5.0.0:<path>`.

## The source at the tag

The task's grep does not reach the scan, and on its own points the wrong way:

```text
$ git -C ../Darker grep -n 'IStreamQueryHandler' 5.0.0 -- 'src/Paramore.Darker.Extensions.DependencyInjection'
5.0.0:src/Paramore.Darker.Extensions.DependencyInjection/IDarkerHandlerBuilder.cs:14:        IDarkerHandlerBuilder AddStreamHandlers(Action<IStreamQueryHandlerRegistry> registerHandlers);
5.0.0:src/Paramore.Darker.Extensions.DependencyInjection/ServiceCollectionDarkerHandlerBuilder.cs:71:        public IDarkerHandlerBuilder AddStreamHandlers(Action<IStreamQueryHandlerRegistry> registerHandlers)
5.0.0:src/Paramore.Darker.Extensions.DependencyInjection/ServiceCollectionExtensions.cs:71:            IStreamQueryHandlerRegistry handlerRegistryStream,
```

All three hits are the explicit route. The scan is one call away, in the same file:

- `ServiceCollectionDarkerHandlerBuilder.AddHandlersFromAssemblies` calls `_registry.RegisterFromAssemblies`, `_registryAsync.RegisterFromAssemblies`
  **and `_registryStream.RegisterFromAssemblies`** (`ServiceCollectionDarkerHandlerBuilder.cs`).
- `_registryStream` is `ServiceCollectionStreamHandlerRegistry : StreamQueryHandlerRegistry`, built in `AddDarker` with
  `options.HandlerLifetime` (`ServiceCollectionExtensions.cs:24`; `DarkerOptions.HandlerLifetime` defaults to `Transient`). Its `Register`
  adds `new ServiceDescriptor(handlerType, handlerType, _lifetime)` with `TryAdd` — the **concrete type** as the service type.
- `StreamQueryHandlerRegistry.RegisterFromAssemblies` (`src/Paramore.Darker/StreamQueryHandlerRegistry.cs`) takes
  `a.ExportedTypes` (public only, "load-bearing — see ADR 0011 §9-10"), keeps `IsClass && !IsAbstract && !IsInterface`, and matches
  implemented interfaces whose generic definition is `IStreamQueryHandler<,>`. The sync and async scans are the same shape over
  `IQueryHandler<,>` and `IQueryHandlerAsync<,>`.
- `IStreamQueryHandler<in TQuery, TResult> : IQueryHandler` (the non-generic marker, which carries only `IQueryContext Context`), with
  `IAsyncEnumerable<TResult> ExecuteAsync(TQuery query, CancellationToken cancellationToken = default)`. `StreamQueryHandler<TQuery,TResult>`
  is the abstract base implementing it (no `Fallback`). Neither implements `IQueryHandler<,>` or `IQueryHandlerAsync<,>`, so the sync and
  async scans do not pick a stream handler up.
- `IQueryProcessor.ExecuteStream<TResult>(IStreamQuery<TResult> query, IQueryContext queryContext = null, CancellationToken cancellationToken = default)`
  returns `IAsyncEnumerable<TResult>`; `QueryProcessor.ExecuteStream` is an `async` iterator (`[EnumeratorCancellation]` on the token), so
  nothing in it — including `PipelineBuilder.BuildStream` resolving the handler — runs until the first `MoveNextAsync`. The positional trap is
  D4's: the second parameter is `queryContext`.
- Stream attributes do **not** follow the `<Name>AttributeAsync` pattern: `StreamQueryLoggingAttribute(int step)` and
  `UseResiliencePipelineStreamAttribute(int step, string policy)`, both `: StreamQueryHandlerAttribute` — so `[StreamQueryLogging(1)]` and
  `[UseResiliencePipelineStream(2, "…")]` (task 3.6 runs them).

## Method

One `ServiceCollection`, `AddLogging()`, then **only** `services.AddDarker().AddHandlersFromAssemblies(typeof(OrderLinesHandler).Assembly)`;
`BuildServiceProvider()`; `IQueryProcessor` from the provider. The scanned assembly holds:

| Type | Shape | Expected |
|---|---|---|
| `OrderLinesHandler` | `public sealed : StreamQueryHandler<OrderLinesQuery, string>`, yields `line-1`…`line-N` | found (1a) |
| `PricesHandler` | `public sealed : IStreamQueryHandler<PricesQuery, decimal>` directly, no base class | found (1b) |
| `OrderTotalHandler` | `public sealed : QueryHandlerAsync<OrderTotalQuery, decimal>` | found (3, sanity) |
| `LookalikeHandler` | public class with a matching `IAsyncEnumerable<int> ExecuteAsync(LookalikeQuery, CancellationToken)` and a `Context` property, **no interface** | not found (C2) |
| `InternalHandler` | `internal sealed : StreamQueryHandler<InternalQuery, int>` | not found (C3) |
| `AbstractHandler` | `public abstract : StreamQueryHandler<AbstractQuery, int>` | not found (C4) |
| `NotAHandler` | a plain class, no handler shape at all | not found (C5) |

`OtherAssemblyHandler : StreamQueryHandler<OtherAssemblyQuery, int>` sits in `other/`, an assembly **not** passed (C1). Each stream is read
with `await foreach (… in processor.ExecuteStream(query, cancellationToken: cts.Token))`. The C1 control is then made two-way: the same
handler, unchanged, enumerated after `AddHandlersFromAssemblies(typeof(OtherAssemblyHandler).Assembly)` (`both`) and after
`AddStreamHandlers(r => r.Register<OtherAssemblyQuery, int, OtherAssemblyHandler>())` (`explicit`). Last, a `Host.CreateApplicationBuilder()`
with the same scan and `.ValidatePipelines()`: `host.Services.ValidateAll()`, then `host.StartAsync()`.

## Output (verbatim, `dotnet run`)

```text
== descriptors for types in P8 / P8.Other (ServiceType -> ImplementationType, Lifetime)
   OrderTotalHandler -> OrderTotalHandler, Transient
   OrderLinesHandler -> OrderLinesHandler, Transient
   PricesHandler -> PricesHandler, Transient
== (1a) StreamQueryHandler<,> via AddHandlersFromAssemblies
   items: 3 [line-1, line-2, line-3]
== (1b) IStreamQueryHandler<,> directly, no base class
   items: 2 [1.5, 2.5]
== (3) QueryHandlerAsync<,> in the same scan
   result: 42.0
== control C1 handler in an assembly not passed
   threw Paramore.Darker.Exceptions.ConfigurationException: No stream handler registered for query: P8.Other.OtherAssemblyQuery
== control C2 lookalike class, no interface
   threw Paramore.Darker.Exceptions.ConfigurationException: No stream handler registered for query: P8.LookalikeQuery
== control C3 internal handler
   threw Paramore.Darker.Exceptions.ConfigurationException: No stream handler registered for query: P8.InternalQuery
== control C4 abstract handler
   threw Paramore.Darker.Exceptions.ConfigurationException: No stream handler registered for query: P8.AbstractQuery
== resolution checks (GetService on the concrete type)
   OrderLinesHandler:    OrderLinesHandler
   PricesHandler:        PricesHandler
   OtherAssemblyHandler: null
   LookalikeHandler:     null
   NotAHandler:          null
   IStreamQueryHandler<OrderLinesQuery,string>: null
   IQueryHandler (non-generic), count: 0
== exception timing: does ExecuteStream throw at the call, or at the first MoveNextAsync?
   call returned without throwing
   first MoveNextAsync threw Paramore.Darker.Exceptions.ConfigurationException
== ValidatePipelines over the same scan (Host, throwOnError default)
   ValidateAll: IsValid=True, errors=0, warnings=0
   host started
```

`dotnet run -- both` and `dotnet run -- explicit` (the C1 positive control; the program's "control did NOT fail" label means the stream
enumerated):

```text
== C1 positive control, mode=both
== control C1 OtherAssemblyQuery
   ENUMERATED 1 items (control did NOT fail)
== C1 positive control, mode=explicit
== control C1 OtherAssemblyQuery
   ENUMERATED 1 items (control did NOT fail)
```

## Reading

- **Found.** Both handler forms — the `StreamQueryHandler<,>` base and a bare `IStreamQueryHandler<,>` implementation — are registered by
  the one `AddHandlersFromAssemblies` call and enumerate every item. The async handler in the same assembly is found by the same call.
- **Not found (the instrument can fail).** A non-handler class (`NotAHandler`) and a look-alike with the right method but no interface
  (`LookalikeHandler`) get no descriptor and resolve `null`. An internal handler, an abstract handler, and a handler in an assembly not
  passed are not registered either; executing their queries throws `ConfigurationException: No stream handler registered for query: <full
  name>`. The C1 handler enumerates once its assembly is scanned, or once it is registered with `AddStreamHandlers` — so C1 failed for
  the scan's reason, not the handler's.
- **Service type.** A stream handler is registered under its **concrete type only**, at `HandlerLifetime` (`Transient` by default). It is
  not registered as `IStreamQueryHandler<,>`, not as the non-generic `IQueryHandler` (count 0), and — from the source — not in the sync or
  async registries, whose scans match `IQueryHandler<,>` / `IQueryHandlerAsync<,>`.
- **When it fails.** `ExecuteStream` returns without throwing for an unregistered query; the `ConfigurationException` arrives at the first
  `MoveNextAsync`. `ValidatePipelines()` with four handler-less stream queries in the scanned assembly reports 0 errors and 0 warnings and
  the host starts: the validator walks what is registered, so a missing stream handler is a first-enumeration failure, not a startup one.

**Result for Step 3:** "register the assembly with `AddHandlersFromAssemblies`, like any other handler" — public, concrete, implementing `IStreamQueryHandler<,>`; `AddStreamHandlers(r => r.Register<TQuery, TResult, THandler>())` registers one explicitly.
**Gotcha:** a missing stream handler is not reported by `ValidatePipelines()` and not at the `ExecuteStream` call; it throws `ConfigurationException` at the first `MoveNextAsync`.
