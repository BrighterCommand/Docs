# P18 — startup pipeline validation at 5.0.0, run with controls

**Results for task 4.8 (`DarkerStartupPipelineValidation.md`):**

- **Where it throws.** `ValidatePipelines()` is `ValidatePipelines(this IDarkerHandlerBuilder builder, bool throwOnError = true)`
  and returns the same builder. The call itself never throws on a misconfiguration, and `Build()` does not either. The
  `PipelineValidationException` (namespace `Paramore.Darker.PipelineValidation`) comes out of **`host.StartAsync()`**, from
  `PipelineValidationResult.ThrowIfInvalid()`, before any query runs (`decorator-unregistered`). `ValidatePipelines()` and
  `ValidatePipelines(throwOnError: true)` behave the same.
- **(i) Unregistered decorator.** `[QueryLoggingAttributeAsync(1)]` without `AddJsonQueryLogging()` stops the host with one
  `[DecoratorResolvable]` error. With **`throwOnError: false`** the same finding is **logged at `Error`**, category
  `Paramore.Darker.Extensions.DependencyInjection.DarkerValidationHostedService`, event id 0, template
  `Pipeline validation [{RuleId}] {Source}: {Message}`; the host starts, and the first query then throws the runtime
  `ConfigurationException` p6 recorded (*"Decorator could not be created for type: …QueryLoggingDecoratorAsync…. Ensure it is
  registered in the decorator registry."*), exactly as with no validation at all.
- **(ii) Control.** The same handler with `AddJsonQueryLogging()` starts, logs `Pipeline validation found no problems` at `Debug`, and
  the query runs through the logging decorator.
- **(iii) Internal handler.** An `internal` handler registered explicitly (`r.Register<GetStock, int, InternalStockHandler>()`)
  **runs** without validation (`query -> 7`). With `ValidatePipelines()` the host stops on `[HandlerPublic]`; with
  `throwOnError: false` it logs that error and the query still runs. **Control:** the same handler declared `public` validates clean
  and runs. A `public` handler nested in an `internal` class fails `[HandlerPublic]` too (the rule tests `Type.IsVisible`). The same
  internal handler found by `AddHandlersFromAssemblies` is **not registered at all** — the first query throws *"No async handler
  registered for query: GetStock…"* — so validation has nothing to report (ADR 0025 lists that as out of scope).
- **(iv) Shape.** One exception for every finding: two mistakes give `Pipeline validation failed with 2 error(s):` and one line per
  finding, `[RuleId] Source: Message`. The count is **errors only**; warnings are listed below the errors too (p17
  `singleton+join+validate`: "1 error(s)", five lines). `ValidateAll()` on the built `IServiceProvider` returns the same findings
  without throwing (`IsValid`, `Errors`, `Warnings`, each with `RuleId`, `Severity`, `Source`, `Message`).
- **(v) Not the V4 exception.** Every failure above is `PipelineValidationException` at start or `ConfigurationException` at the first
  query. The V4 decorator exception that `symbolwatch.tsv` lists as dead for `darker` is not thrown, and no such type exists in the
  5.0.0 assemblies: the exception types in `Paramore.Darker` 5.0.0 are `AmbientScopeSourceException`, `ConfigurationException`,
  `RoutingException` and `PipelineValidationException`, and `Paramore.Darker.Extensions.DependencyInjection` 5.0.0 has none (read by
  reflection, below).

**Task:** 4.5 (`design.md` § 8.5; obligation 10; depends on p6). **Run:** 2026-12-25 at Docs `4bfea3c`,
`PATH=/usr/local/share/dotnet:$PATH`, .NET SDK 9.0.100 (`global.json`, `{ "sdk": { "version": "9.0.100", "rollForward":
"latestFeature" } }`), one `net9.0` console project under the session scratchpad (`p18/`), `PackageReference` only (no
`ProjectReference` into `../Darker`). `dotnet list package` → `Paramore.Darker` 5.0.0, `Paramore.Darker.Extensions.DependencyInjection`
5.0.0, `Microsoft.Extensions.Hosting` 9.0.0 — p6's set. Each scenario ran in its own process, twice; `diff` of the two outputs differs
only in the two elapsed-time lines of the logging decorator.

Source read only at the tag (`1c259a2`), with `git -C ../Darker show 5.0.0:<path>`:
`src/Paramore.Darker.Extensions.DependencyInjection/{PipelineValidationExtensions,DarkerValidationHostedService,QueryLoggingDIExtensions}.cs`,
`src/Paramore.Darker/PipelineValidation/{PipelineValidationResult,PipelineValidationException,QueryPipelineRules}.cs`,
`docs/adr/0025-pipeline-validation-at-startup.md`, `README.md` (§ *Validating pipelines at startup*), `release_notes.md` (spec 016),
and the test `When_an_internal_handler_is_registered_explicitly_should_report_handler_public.cs`.

## The source at the tag

- `ValidatePipelines` casts the builder to `ServiceCollectionDarkerHandlerBuilder` (else `InvalidOperationException`), replaces the
  `ServiceRegistrationSnapshot`, and on the first call registers the default ordering rules, two `IAmAPipelineValidator`s (pipelines, over
  the live registries; scope configuration, over the snapshot) and `DarkerValidationHostedService`. The last call sets `ThrowOnError`.
- `DarkerValidationHostedService : IHostedLifecycleService` validates once, from `StartingAsync` (or `StartAsync` on a host that does
  not call the starting phase). It logs warnings at `Warning`, logs `Pipeline validation found no problems` at `Debug` when there are
  no findings, and then either calls `result.ThrowIfInvalid()` or logs each error at `Error`.
- `PipelineValidationException.BuildMessage`: `$"Pipeline validation failed with {result.Errors.Count} error(s):"`, then
  `result.Errors.Concat(result.Warnings)` as `[{RuleId}] {Source}: {Message}`, joined by `Environment.NewLine`. That is why the count
  and the line count can differ.
- `HandlerPublic` passes when `description.HandlerType.IsVisible`; message `"{Source} is not public. Make it public, because a handler
  is the public facade of a module."`.
- `public static PipelineValidationResult ValidateAll(this IServiceProvider provider)` — the on-demand form; findings never make it
  throw.
- `git -C ../Darker grep -n '<the V4 decorator exception>' 5.0.0 -- src` → no match (p6 and `symbolwatch.tsv` row 43 record the same).

## Method

`Host.CreateApplicationBuilder()`, logging providers cleared and replaced by a console sink at `Debug` for `Paramore.*` categories that
prints level, event id, category, the formatted message and the structured state. `AddDarker()` with explicit
`AddAsyncHandlers(r => r.Register<,,>())`, then the scenario's calls; `Build()`, then `StartAsync()`, then one query if the host
started. Each step's outcome is printed, so a throw is attributed to the step that threw.

| Handler | Shape |
|---|---|
| `GetOrderHandler` | `public`, `QueryHandlerAsync<GetOrder, string>`, `[QueryLoggingAttributeAsync(1)]` on `ExecuteAsync` |
| `InternalStockHandler` | `internal`, `QueryHandlerAsync<GetStock, int>`, no attribute |
| `PublicStockHandler` | the same, `public` (the control) |
| `Host_.NestedPublicStockHandler` | `public`, nested in an `internal static class` |

| Scenario | Registration |
|---|---|
| `decorator-unregistered` | `GetOrderHandler`, then `ValidatePipelines()` as a separate statement, printing after it returns |
| `decorator-unregistered-true` / `-false` / `-novalidate` | `GetOrderHandler`, `.ValidatePipelines(throwOnError: true)` / `(throwOnError: false)` / none |
| `control-registered` | `GetOrderHandler`, `.AddJsonQueryLogging().ValidatePipelines()` |
| `internal-novalidate` / `internal-validate` / `internal-validate-false` | `InternalStockHandler`, no validation / `ValidatePipelines()` / `(throwOnError: false)` |
| `control-public-validate` | `PublicStockHandler`, `ValidatePipelines()` |
| `nested-public-in-internal-validate` | `Host_.NestedPublicStockHandler`, `ValidatePipelines()` |
| `internal-scanned` | `AddHandlersFromAssemblies(typeof(P).Assembly)`, query `GetStock` |
| `two-mistakes` | `GetOrderHandler` (no logging registered) and `InternalStockHandler`, `ValidatePipelines()` |
| `validateall` / `validateall-control` | as `two-mistakes` / `control-registered`, with `throwOnError: false`, and `host.Services.ValidateAll()` printed before `StartAsync` |

The `is the V4 exception type` line compares the thrown type's name with the V4 name, built by concatenation in the scratch source.

## Output (verbatim, `p18/run1.txt`)

```text
== decorator-unregistered
  ValidatePipelines() call: returned, no exception
  host built
  StartAsync threw Paramore.Darker.PipelineValidation.PipelineValidationException
    is the V4 exception type: False
    Message:
      | Pipeline validation failed with 1 error(s):
      | [DecoratorResolvable] Handler 'GetOrderHandler': Handler 'GetOrderHandler' for query 'GetOrder' in the registry path 'Async' uses 'QueryLoggingDecoratorAsync<,>', which is not registered. Register it with the container.
    top frame: at Paramore.Darker.PipelineValidation.PipelineValidationResult.ThrowIfInvalid() in /home/runner/work/Darker/Darker/src/Paramore.Darker/PipelineValidation/PipelineValidationResult.cs:line 61
    .Result: IsValid=False Errors=1 Warnings=0
== decorator-unregistered-true
  host built
  StartAsync threw Paramore.Darker.PipelineValidation.PipelineValidationException
    is the V4 exception type: False
    Message:
      | Pipeline validation failed with 1 error(s):
      | [DecoratorResolvable] Handler 'GetOrderHandler': Handler 'GetOrderHandler' for query 'GetOrder' in the registry path 'Async' uses 'QueryLoggingDecoratorAsync<,>', which is not registered. Register it with the container.
    top frame: at Paramore.Darker.PipelineValidation.PipelineValidationResult.ThrowIfInvalid() in /home/runner/work/Darker/Darker/src/Paramore.Darker/PipelineValidation/PipelineValidationResult.cs:line 61
    .Result: IsValid=False Errors=1 Warnings=0
== decorator-unregistered-false
  host built
    log [Error] eventId=0 Paramore.Darker.Extensions.DependencyInjection.DarkerValidationHostedService: Pipeline validation [DecoratorResolvable] Handler 'GetOrderHandler': Handler 'GetOrderHandler' for query 'GetOrder' in the registry path 'Async' uses 'QueryLoggingDecoratorAsync<,>', which is not registered. Register it with the container.
        state {RuleId=DecoratorResolvable, Source=Handler 'GetOrderHandler', Message=Handler 'GetOrderHandler' for query 'GetOrder' in the registry path 'Async' uses 'QueryLoggingDecoratorAsync<,>', which is not registered. Register it with the container., {OriginalFormat}=Pipeline validation [{RuleId}] {Source}: {Message}}
  host started
  query threw Paramore.Darker.Exceptions.ConfigurationException: Decorator could not be created for type: Paramore.Darker.Logging.Handlers.QueryLoggingDecoratorAsync`2[[Paramore.Darker.IQuery`1[[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]], Paramore.Darker, Version=5.0.0.0, Culture=neutral, PublicKeyToken=09af6282c6107b3e],[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]]. Ensure it is registered in the decorator registry.
== decorator-unregistered-novalidate
  host built
  host started
  query threw Paramore.Darker.Exceptions.ConfigurationException: Decorator could not be created for type: Paramore.Darker.Logging.Handlers.QueryLoggingDecoratorAsync`2[[Paramore.Darker.IQuery`1[[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]], Paramore.Darker, Version=5.0.0.0, Culture=neutral, PublicKeyToken=09af6282c6107b3e],[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]]. Ensure it is registered in the decorator registry.
== control-registered
  host built
    log [Debug] eventId=0 Paramore.Darker.Extensions.DependencyInjection.DarkerValidationHostedService: Pipeline validation found no problems
        state {{OriginalFormat}=Pipeline validation found no problems}
  host started
    log [Information] eventId=0 Paramore.Darker.Logging.Handlers.QueryLoggingDecoratorAsync: Executing async query GetOrder: {"Id":7}
        state {QueryName=GetOrder, Query={"Id":7}, {OriginalFormat}=Executing async query {QueryName}: {Query}}
    log [Information] eventId=0 Paramore.Darker.Logging.Handlers.QueryLoggingDecoratorAsync: Async execution of query GetOrder completed in 27.501ms
        state {QueryName=GetOrder, Elapsed=27.501, {OriginalFormat}=Async execution of query {QueryName} completed in {Elapsed}ms}
  query -> order 7
== internal-novalidate
  host built
  host started
  query -> 7
== internal-validate
  host built
  StartAsync threw Paramore.Darker.PipelineValidation.PipelineValidationException
    is the V4 exception type: False
    Message:
      | Pipeline validation failed with 1 error(s):
      | [HandlerPublic] Handler 'InternalStockHandler': Handler 'InternalStockHandler' is not public. Make it public, because a handler is the public facade of a module.
    top frame: at Paramore.Darker.PipelineValidation.PipelineValidationResult.ThrowIfInvalid() in /home/runner/work/Darker/Darker/src/Paramore.Darker/PipelineValidation/PipelineValidationResult.cs:line 61
    .Result: IsValid=False Errors=1 Warnings=0
== internal-validate-false
  host built
    log [Error] eventId=0 Paramore.Darker.Extensions.DependencyInjection.DarkerValidationHostedService: Pipeline validation [HandlerPublic] Handler 'InternalStockHandler': Handler 'InternalStockHandler' is not public. Make it public, because a handler is the public facade of a module.
        state {RuleId=HandlerPublic, Source=Handler 'InternalStockHandler', Message=Handler 'InternalStockHandler' is not public. Make it public, because a handler is the public facade of a module., {OriginalFormat}=Pipeline validation [{RuleId}] {Source}: {Message}}
  host started
  query -> 7
== control-public-validate
  host built
    log [Debug] eventId=0 Paramore.Darker.Extensions.DependencyInjection.DarkerValidationHostedService: Pipeline validation found no problems
        state {{OriginalFormat}=Pipeline validation found no problems}
  host started
  query -> 7
== nested-public-in-internal-validate
  host built
  StartAsync threw Paramore.Darker.PipelineValidation.PipelineValidationException
    is the V4 exception type: False
    Message:
      | Pipeline validation failed with 1 error(s):
      | [HandlerPublic] Handler 'NestedPublicStockHandler': Handler 'NestedPublicStockHandler' is not public. Make it public, because a handler is the public facade of a module.
    top frame: at Paramore.Darker.PipelineValidation.PipelineValidationResult.ThrowIfInvalid() in /home/runner/work/Darker/Darker/src/Paramore.Darker/PipelineValidation/PipelineValidationResult.cs:line 61
    .Result: IsValid=False Errors=1 Warnings=0
== internal-scanned
  host built
  host started
  query threw Paramore.Darker.Exceptions.ConfigurationException: No async handler registered for query: GetStock. If you have a sync handler, use Execute instead.
== two-mistakes
  host built
  StartAsync threw Paramore.Darker.PipelineValidation.PipelineValidationException
    is the V4 exception type: False
    Message:
      | Pipeline validation failed with 2 error(s):
      | [DecoratorResolvable] Handler 'GetOrderHandler': Handler 'GetOrderHandler' for query 'GetOrder' in the registry path 'Async' uses 'QueryLoggingDecoratorAsync<,>', which is not registered. Register it with the container.
      | [HandlerPublic] Handler 'InternalStockHandler': Handler 'InternalStockHandler' is not public. Make it public, because a handler is the public facade of a module.
    top frame: at Paramore.Darker.PipelineValidation.PipelineValidationResult.ThrowIfInvalid() in /home/runner/work/Darker/Darker/src/Paramore.Darker/PipelineValidation/PipelineValidationResult.cs:line 61
    .Result: IsValid=False Errors=2 Warnings=0
== validateall
  host built
  ValidateAll(): IsValid=False Errors=2 Warnings=0
    error   [DecoratorResolvable] Severity=Error Source=Handler 'GetOrderHandler': Handler 'GetOrderHandler' for query 'GetOrder' in the registry path 'Async' uses 'QueryLoggingDecoratorAsync<,>', which is not registered. Register it with the container.
    error   [HandlerPublic] Severity=Error Source=Handler 'InternalStockHandler': Handler 'InternalStockHandler' is not public. Make it public, because a handler is the public facade of a module.
    log [Error] eventId=0 Paramore.Darker.Extensions.DependencyInjection.DarkerValidationHostedService: Pipeline validation [DecoratorResolvable] Handler 'GetOrderHandler': Handler 'GetOrderHandler' for query 'GetOrder' in the registry path 'Async' uses 'QueryLoggingDecoratorAsync<,>', which is not registered. Register it with the container.
        state {RuleId=DecoratorResolvable, Source=Handler 'GetOrderHandler', Message=Handler 'GetOrderHandler' for query 'GetOrder' in the registry path 'Async' uses 'QueryLoggingDecoratorAsync<,>', which is not registered. Register it with the container., {OriginalFormat}=Pipeline validation [{RuleId}] {Source}: {Message}}
    log [Error] eventId=0 Paramore.Darker.Extensions.DependencyInjection.DarkerValidationHostedService: Pipeline validation [HandlerPublic] Handler 'InternalStockHandler': Handler 'InternalStockHandler' is not public. Make it public, because a handler is the public facade of a module.
        state {RuleId=HandlerPublic, Source=Handler 'InternalStockHandler', Message=Handler 'InternalStockHandler' is not public. Make it public, because a handler is the public facade of a module., {OriginalFormat}=Pipeline validation [{RuleId}] {Source}: {Message}}
  host started
  query threw Paramore.Darker.Exceptions.ConfigurationException: Decorator could not be created for type: Paramore.Darker.Logging.Handlers.QueryLoggingDecoratorAsync`2[[Paramore.Darker.IQuery`1[[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]], Paramore.Darker, Version=5.0.0.0, Culture=neutral, PublicKeyToken=09af6282c6107b3e],[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]]. Ensure it is registered in the decorator registry.
== validateall-control
  host built
  ValidateAll(): IsValid=True Errors=0 Warnings=0
    log [Debug] eventId=0 Paramore.Darker.Extensions.DependencyInjection.DarkerValidationHostedService: Pipeline validation found no problems
        state {{OriginalFormat}=Pipeline validation found no problems}
  host started
    log [Information] eventId=0 Paramore.Darker.Logging.Handlers.QueryLoggingDecoratorAsync: Executing async query GetOrder: {"Id":7}
        state {QueryName=GetOrder, Query={"Id":7}, {OriginalFormat}=Executing async query {QueryName}: {Query}}
    log [Information] eventId=0 Paramore.Darker.Logging.Handlers.QueryLoggingDecoratorAsync: Async execution of query GetOrder completed in 24.4909ms
        state {QueryName=GetOrder, Elapsed=24.4909, {OriginalFormat}=Async execution of query {QueryName} completed in {Elapsed}ms}
  query -> order 7
```

`exception-types` (reflection over the two loaded assemblies):

```text
  Paramore.Darker 5.0.0.0: Paramore.Darker.Exceptions.AmbientScopeSourceException, Paramore.Darker.Exceptions.ConfigurationException, Paramore.Darker.Exceptions.RoutingException, Paramore.Darker.PipelineValidation.PipelineValidationException
  Paramore.Darker.Extensions.DependencyInjection 5.0.0.0: 
```

## Reading

| Claim | Case | Control | Result |
|---|---|---|---|
| Unregistered decorator throws `PipelineValidationException` at host start (`throwOnError: true`) | `decorator-unregistered`, `-true`: the `ValidatePipelines()` call returns, `Build()` returns, `StartAsync` throws | `control-registered`: starts | **holds**; at `StartAsync`, not at the call or `Build()` |
| …and only logs with `false` | `-false`: one `Error` log, host starts | `-true` | **holds**; the query then fails at runtime as with no validation (`-novalidate`) |
| Internal handler registered explicitly runs | `internal-novalidate`: `7` | — | **holds** |
| …but fails validation | `internal-validate`: `[HandlerPublic]` stops the host | `control-public-validate`: starts, `7` | **holds** |
| All problems at once | `two-mistakes`: one exception, 2 errors | `control-registered` | holds |
| Not the V4 exception | every failing scenario: `PipelineValidationException` or `ConfigurationException` | the type list | **holds**; the type is absent at 5.0.0 |

Two-way: one program prints *host started* and *StartAsync threw*, *query -> …* and *query threw*, depending only on one registration
or one access modifier.

## As emitted, for the page

`Step 2` (read a failure), with `throwOnError: true`:

```text
Paramore.Darker.PipelineValidation.PipelineValidationException: Pipeline validation failed with 1 error(s):
[DecoratorResolvable] Handler 'GetOrderHandler': Handler 'GetOrderHandler' for query 'GetOrder' in the registry path 'Async' uses 'QueryLoggingDecoratorAsync<,>', which is not registered. Register it with the container.
```

`Step 3` (`throwOnError: false`), the log line, at `Error`, category `Paramore.Darker.Extensions.DependencyInjection.DarkerValidationHostedService`:

```text
Pipeline validation [DecoratorResolvable] Handler 'GetOrderHandler': Handler 'GetOrderHandler' for query 'GetOrder' in the registry path 'Async' uses 'QueryLoggingDecoratorAsync<,>', which is not registered. Register it with the container.
```

`Step 4` (internal handler):

```text
[HandlerPublic] Handler 'InternalStockHandler': Handler 'InternalStockHandler' is not public. Make it public, because a handler is the public facade of a module.
```

The messages name the handler's short type name and the decorator in open-generic notation (`QueryLoggingDecoratorAsync<,>`); the
runtime `ConfigurationException` names the closed generic over `IQuery<TResult>, TResult` (p6 § (b)). Quote the runtime one abridged,
as p6 does.

## Not run

- A `WebApplication` host here. p17 ran `ValidatePipelines()` in one (`transient+join+validate`, `singleton+join+validate`): the exception
  came out of `StartAsync` there too, and warnings were logged at `Warning` before it. Whether a request can be served before validation
  (the README's three limits: a hosted service's constructor, another `StartingAsync`, an older hosting library) was not run.
- Sync handlers and stream handlers under validation (p15 d6–d8 ran the stream decorator case), the warning-only rules (`DuplicateStep`,
  `DecoratorOrdering`) and `RegistryNotInspectable`, and calling `ValidatePipelines()` twice.
- `ValidatePipelines()` on a builder not from `AddDarker` (the `InvalidOperationException`) — read in source only.

## Consequences for task 4.8, and for the design

- **Step 1:** `ValidatePipelines()` last on the `AddDarker` chain; `throwOnError` defaults to `true`. Say the check runs **when the host
  starts** (`StartAsync`), not when `ValidatePipelines()` is called — a test that only builds the provider sees nothing; it calls
  `ValidateAll()`.
- **Step 2:** show the block above as emitted. Say that one exception lists every finding, and that the count in the first line counts
  errors while warnings are listed too.
- **Step 3:** `throwOnError: false` logs each error at `Error` with the template above and lets the host start; the misconfigured query
  still fails on first use with `ConfigurationException`. `provider.ValidateAll()` returns the result without throwing, for a test or a
  health check.
- **Step 4:** an internal handler registered explicitly runs but fails `[HandlerPublic]`; a public handler nested in an internal type
  fails too; assembly scanning skips internal handlers, so they are reported by no rule and fail at the first query. Make handlers public.
- **The V4 advice** (design § 8.5, D6) is replaced by the observed `PipelineValidationException` at start and `ConfigurationException`
  at first query. The page carries a Darker V5 banner, so it must not name the V4 exception: `symbolcheck` reads `contents/` only
  (`PAGES_DIR = 'contents'`; given this file's sibling `p6-missing-handler.md`, which names it, it exits 2 with *"not a page under
  contents/"*), so these probe files cannot trip it, and the page can.
- No § *Defect ledger* row. Nothing in `design.md`, `tasks.md`, `requirements.md` or `contents/` states a fact the run contradicts:
  task 4.5's "only logs with `false`" is true of validation, and the page must add that the query still fails at runtime.
