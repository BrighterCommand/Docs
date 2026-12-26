# P20 — `IQueryContext.Bag` at 5.0.0, run with controls

**Results for task 4.12 (`DarkerAndBrighterPipelines.md` § *Sharing Data Through the Query Context Bag*):**

- **A decorator writes, the handler reads.** A custom async decorator that sets `Context.Bag["tenant"] = "acme"` before calling
  `next` runs ahead of the handler at step 1; the handler's `Context` is the **same object** (same hash code) and reads `acme` (a).
- **Control: no decorator, no key.** A handler without the attribute sees an empty Bag; `TryGetValue("tenant", …)` is `false` (b).
  The block as published, built alone, returns `acme`; the same block with the attribute removed returns `<no tenant>`.
- **Per query.** Each `ExecuteAsync` without a context gets a **new** `QueryContext` (a new hash code each time) whose Bag is empty
  on entry to the first decorator. Running the decorated query a second time starts empty again, and the plain handler run after a
  decorated query still sees no key (c). With no tracer configured the framework itself puts nothing in the Bag (0 entries on entry).
- **Type.** `IQueryContext.Bag` is declared `IDictionary<string, object> { get; set; }`; the default `QueryContext` (from
  `InMemoryQueryContextFactory`, `DarkerOptions.QueryContextFactory`'s default) initialises it to
  `System.Collections.Generic.Dictionary<string, object>` — read at runtime as ``System.Collections.Generic.Dictionary`2[[System.String…],[System.Object…]]``.
  Not a concurrent dictionary. (Brighter's `RequestContext.Bag` is `ConcurrentDictionary<string, object>`,
  `../Brighter/src/Paramore.Brighter/RequestContext.cs:116`.)
- **Caller-supplied context.** `ExecuteAsync(query, context)` uses the caller's `QueryContext` (same hash code inside the pipeline):
  a value seeded before the call reaches the handler, and a value the decorator writes is in the caller's Bag after it returns (d).
- **Registration.** Without `RegisterDecorator(typeof(StampTenantDecoratorAsync<,>))` the host starts and the first query throws
  `Paramore.Darker.Exceptions.ConfigurationException`: *"Decorator could not be created for type: StampTenantDecoratorAsync`2[…].
  Ensure it is registered in the decorator registry."* (e). With `ValidatePipelines()` the same omission stops `StartAsync` with
  `PipelineValidationException`, one `[DecoratorResolvable]` error naming `StampTenantDecoratorAsync<,>` (f) — p18's finding, for a
  custom decorator. **Control:** registered and validated, the run is the same as (a)–(d).

**Task:** 4.12 (requirements P1 item 11a; § Defect ledger row 50 for the 4.13 link that targets this section). **Run:** 2026-12-26 at
Docs `e4cdc49`, `PATH=/usr/local/share/dotnet:$PATH`, .NET SDK 9.0.100 (`global.json` as p18), two `net9.0` console projects under
the session scratchpad — `p20bag/` (the probe) and `p20block/` (the page's block alone, plus a runner, and `p20block/ctl/`, the block
with the attribute removed) — `PackageReference` only: `dotnet list package` → `Paramore.Darker` 5.0.0,
`Paramore.Darker.Extensions.DependencyInjection` 5.0.0, `Microsoft.Extensions.Hosting` 9.0.0 (p18's set). The probe ran twice;
`diff` of the outputs with hash codes masked → identical.

**Numbering.** `probe/p19-read-audit.md` (task 2.2) already holds p19, and tasks.md cites "probe p19 (a)/(b)/(c)" for it; this
probe is therefore p20.

Source read only at the tag (`1c259a2`), with `git -C ../Darker show 5.0.0:<path>`: `src/Paramore.Darker/{IQueryContext,QueryContext,
InMemoryQueryContextFactory,IQueryContextFactory,IQueryHandlerDecorator,IQueryHandlerDecoratorAsync,QueryHandlerAttributeAsync,
QueryHandlerAsync,QueryProcessor,PipelineBuilder}.cs`, `src/Paramore.Darker/Logging/{Attributes/QueryLoggingAttributeAsync,
Handlers/QueryLoggingDecoratorAsync}.cs`, `src/Paramore.Darker.Extensions.DependencyInjection/{DarkerOptions,
ServiceCollectionDarkerHandlerBuilder}.cs`.

## The source at the tag

- `QueryProcessor.ExecuteAsync<TResult>(IQuery<TResult> query, IQueryContext queryContext = null, CancellationToken = default)`:
  `if (queryContext == null) queryContext = _queryContextFactory.Create();` — so a new context per call unless the caller passes one.
- `PipelineBuilder.BuildAsync` sets `_handler.Context = queryContext` and passes the same `queryContext` to `GetDecoratorsAsync`.
- `IQueryHandlerDecorator` declares `IQueryContext Context { get; set; }` and `InitializeFromAttributeParams(object[])`;
  `IQueryHandlerDecoratorAsync<TQuery, TResult>.ExecuteAsync(query, next, fallback, cancellationToken)`.
- `QueryHandlerAttributeAsync(int step)` — abstract `GetAttributeParams()` and `GetDecoratorType()`; the shape
  `QueryLoggingAttributeAsync` follows.
- `ServiceCollectionDarkerHandlerBuilder.RegisterDecorator(Type)` registers the open decorator type and returns
  `IQueryProcessorExtensionBuilder`.

## Method

`Host.CreateApplicationBuilder()`, logging providers cleared; `AddDarker().AddAsyncHandlers(r => …)` registering `StampedHandler`
(`[StampTenantAttributeAsync(1)]` on `ExecuteAsync`) and `PlainHandler` (no attribute), then `RegisterDecorator(typeof(StampTenantDecoratorAsync<,>))`
unless `NOREG` is set, and `ValidatePipelines()` if `VALIDATE` is set. `StampTenantDecoratorAsync` prints the Bag's count and keys and the
context's hash code on entry, then writes `tenant = acme`. Each handler prints the Bag's runtime type, count, keys, whether `tenant`
is present and the context's hash code, and returns the value or `<absent>`.

## Output (verbatim, `p20bag/run1.txt`; type names shortened only in this note's results above)

```text
== (a) decorated query: decorator writes, handler reads
  decorator: Bag on entry has 0 entries []; context #63642613
  StampedHandler: Bag type System.Collections.Generic.Dictionary`2[[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e],[System.Object, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]]; entries 1 [tenant]; 'tenant' present=True value=acme; context #63642613
  result -> acme
== (b) CONTROL: handler without the decorator
  PlainHandler: Bag type System.Collections.Generic.Dictionary`2[[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e],[System.Object, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]]; entries 0 []; 'tenant' present=False value=<absent>; context #54778057
  result -> <absent>
== (c) per-query: the decorated query a second time, then the plain one again
  decorator: Bag on entry has 0 entries []; context #23240469
  StampedHandler: Bag type System.Collections.Generic.Dictionary`2[[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e],[System.Object, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]]; entries 1 [tenant]; 'tenant' present=True value=acme; context #23240469
  result -> acme
  PlainHandler: Bag type System.Collections.Generic.Dictionary`2[[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e],[System.Object, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]]; entries 0 []; 'tenant' present=False value=<absent>; context #7837633
  result -> <absent>
== (d) caller-supplied context: seed it, pass it, read it after
  caller context #3429838
  PlainHandler: Bag type System.Collections.Generic.Dictionary`2[[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e],[System.Object, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]]; entries 1 [tenant]; 'tenant' present=True value=from-caller; context #3429838
  result -> from-caller
  caller context #30868550, empty before the call: True
  decorator: Bag on entry has 0 entries []; context #30868550
  StampedHandler: Bag type System.Collections.Generic.Dictionary`2[[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e],[System.Object, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]]; entries 1 [tenant]; 'tenant' present=True value=acme; context #30868550
  result -> acme
  caller reads after the call: tenant=acme
== (e) no RegisterDecorator: see separate run
```

`NOREG=1` (`p20bag/run-noreg.txt`):

```text
== (e) no RegisterDecorator: Paramore.Darker.Exceptions.ConfigurationException: Decorator could not be created for type: StampTenantDecoratorAsync`2[[Paramore.Darker.IQuery`1[[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]], Paramore.Darker, Version=5.0.0.0, Culture=neutral, PublicKeyToken=09af6282c6107b3e],[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]]. Ensure it is registered in the decorator registry.
```

`NOREG=1 VALIDATE=1` (`p20bag/run-noreg-validate.txt`):

```text
== (f) no RegisterDecorator, ValidatePipelines(): StartAsync threw Paramore.Darker.PipelineValidation.PipelineValidationException: Pipeline validation failed with 1 error(s):
[DecoratorResolvable] Handler 'StampedHandler': Handler 'StampedHandler' for query 'GetStamped' in the registry path 'Async' uses 'StampTenantDecoratorAsync<,>', which is not registered. Register it with the container.
```

The page's block (`p20block/`, built alone with a runner that calls `AddTenantQueries()`, starts the host and executes
`GetTenantName`):

```text
p20block/      -> acme
p20block/ctl/  -> <no tenant>      (the same block with [StampTenantAttributeAsync(1)] removed)
```
