# P6 — what V5 throws on a missing handler and a missing decorator

**Task:** 2.3 (`design.md` § 9 P6; obligation 10). **Run:** 2026-12-21, `PATH=/usr/local/share/dotnet:$PATH`, .NET SDK 9.0.100
(`global.json` in the scratch project), one `net9.0` console project under the session scratchpad (`p6/`) with `PackageReference`s to
`Paramore.Darker 5.0.0`, `Paramore.Darker.Extensions.DependencyInjection 5.0.0` and `Microsoft.Extensions.Hosting 9.0.0` — no
`ProjectReference` into `../Darker`. `CS0618` (the `[Obsolete]` on both retry attributes) is suppressed. Source read only at the tag:
`git -C ../Darker show 5.0.0:<path>`.

## Method

Five query types, each `IQuery<string>`, and one handler per type, each registered **alone** in its own container so that
`ValidatePipelines()` sees only the pipeline under test (`AddHandlers(r => r.Register<…>())` / `AddAsyncHandlers(…)`, never an assembly scan):

| Handler | Shape |
|---|---|
| `PingHandler` | `QueryHandler<PingQuery, string>`, no attribute |
| *(none)* | `UnhandledQuery` has no handler anywhere; the container holds only `PingHandler` |
| `SyncRetryHandler` | `QueryHandler<,>`, `[RetryableQuery(1)]` on `Execute` |
| `AsyncRetryHandler` | `QueryHandlerAsync<,>`, `[RetryableQueryAttributeAsync(1)]` on `ExecuteAsync` |
| `LegacyAsyncRetryHandler` | `QueryHandlerAsync<,>`, sync `[RetryableQuery(1)]` on `ExecuteAsync` — the form the corpus shows (ledger row 30) |

Both retrying handlers **throw `TimeoutException` on their first attempt and succeed on the second**, so a result reading "succeeded on
attempt 2" proves the retry decorator was in the pipeline and ran: without it, the first exception would reach the caller.

Each configuration runs twice:

- **Runtime** — `ServiceCollection` → `BuildServiceProvider()` → one `IQueryProcessor.Execute`/`ExecuteAsync`. No validation.
- **Startup** — `Host.CreateApplicationBuilder()`, the same registration with `.ValidatePipelines()` last on the chain, `host.StartAsync()`;
  if the host starts, the same single query.

The async retry attribute's name at the tag: `git -C ../Darker grep -n 'class RetryableQuery' 5.0.0 -- 'src/*.cs'` →
`RetryableQueryAttribute : QueryHandlerAttribute` and `RetryableQueryAttributeAsync : QueryHandlerAttributeAsync`, both in
`src/Paramore.Darker/Policies/Attributes/`, both `[Obsolete]` in favour of `UseResiliencePipelineAttribute[Async]`.

## The controls — registered handler, registered decorator

| Case | Runtime | Startup with `ValidatePipelines()` |
|---|---|---|
| `PingHandler` registered | `ran: registered handler, no decorator` | `host started`, then `ran: registered handler, no decorator` |
| `[RetryableQueryAttributeAsync]` + `AddDefaultPolicies()` | `ran: async handler through [RetryableQueryAttributeAsync], succeeded on attempt 2` | `host started`, then the same |
| `[RetryableQuery]` on `Execute` + `AddPolicies(registry)`, the registry holding a **sync** `Policy.Handle<Exception>().Retry(3)` under `Constants.RetryPolicyName` and a sync `CircuitBreaker(5, 1s)` under `Constants.CircuitBreakerPolicyName` | `ran: sync handler through [RetryableQuery], succeeded on attempt 2` | `host started`, then the same |

Each control has a failing twin below that differs in one registration, so the instrument is two-way: the same program prints a result for
the control and an exception for the case.

## (a) No handler

| Call | Runtime | Startup with `ValidatePipelines()` |
|---|---|---|
| `Execute(new UnhandledQuery())` | `Paramore.Darker.Exceptions.ConfigurationException: No sync handler registered for query: UnhandledQuery. If you have an async handler, use ExecuteAsync instead.` — thrown at `PipelineBuilder.ResolveHandler` | **`host started`** — validation reports nothing; the query then throws the same `ConfigurationException` |
| `ExecuteAsync(new UnhandledQuery())` | `Paramore.Darker.Exceptions.ConfigurationException: No async handler registered for query: UnhandledQuery. If you have a sync handler, use Execute instead.` — thrown at `PipelineBuilder.ResolveHandlerAsync` | not run separately (the sync row shows validation never sees the query) |

`ValidatePipelines()` describes the pipelines that are **registered**; a query type with no registration has no description, so the
`HandlerRegistered` rule (`QueryPipelineRules.cs`, "No handler type is registered …") never sees it. A page must not promise that startup
validation catches a query nobody registered a handler for.

## (b) `[RetryableQuery]` without `AddPolicies()` / `AddDefaultPolicies()` — runtime

| Attribute on the method | Output of the first query |
|---|---|
| sync `[RetryableQuery(1)]` on `Execute` | ``Paramore.Darker.Exceptions.ConfigurationException: Decorator could not be created for type: Paramore.Darker.Policies.Handlers.RetryableQueryDecorator`2[[Paramore.Darker.IQuery`1[[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]], Paramore.Darker, Version=5.0.0.0, Culture=neutral, PublicKeyToken=09af6282c6107b3e],[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]]. Ensure it is registered in the decorator registry.`` — thrown at `PipelineBuilder.GetDecorators` |
| `[RetryableQueryAttributeAsync(1)]` on `ExecuteAsync` | the same `ConfigurationException`, naming ``RetryableQueryDecoratorAsync`2[…]``, thrown at `PipelineBuilder.GetDecoratorsAsync` |
| sync `[RetryableQuery(1)]` on `ExecuteAsync` (the corpus form) | `Paramore.Darker.Exceptions.ConfigurationException: Async handler has sync attribute(s) on ExecuteAsync. Use async attributes (e.g. QueryHandlerAttributeAsync) for async handlers, or switch to a sync handler with Execute.` — thrown at `PipelineBuilder.ValidateNoMismatchedAttributes` |
| the same, **with** `AddDefaultPolicies()` | the identical wrong-kind `ConfigurationException` |

The message's generic arguments are `IQuery<string>, string`, not the handler's query type: the decorator is closed over the result type
only. Quote it on a page as *"Decorator could not be created for type: …RetryableQueryDecorator…. Ensure it is registered in the decorator
registry."*

**Order of the two failures, for the corpus form.** The wrong-kind check fires first and fires whether or not policies are registered:
with or without `AddDefaultPolicies()` the output is the same line. A reader on the corpus form never sees the missing-policy error until
the attribute is changed to `[RetryableQueryAttributeAsync]`; then (row 2) the missing-policy `ConfigurationException` appears, and
`AddDefaultPolicies()` makes it run (control row 2).

## (c) The same with `ValidatePipelines()` — startup

Every failing case stops the host in `StartAsync`, before any query runs, with
`Paramore.Darker.PipelineValidation.PipelineValidationException`, thrown at `PipelineValidationResult.ThrowIfInvalid`:

| Attribute, policies | `PipelineValidationException.Message` |
|---|---|
| sync `[RetryableQuery(1)]` on `Execute`, none | `Pipeline validation failed with 1 error(s):`<br>`[DecoratorResolvable] Handler 'SyncRetryHandler': Handler 'SyncRetryHandler' for query 'SyncRetryQuery' in the registry path 'Sync' uses 'RetryableQueryDecorator<,>', which is not registered. Register it with the container.` |
| `[RetryableQueryAttributeAsync(1)]` on `ExecuteAsync`, none | `Pipeline validation failed with 1 error(s):`<br>`[DecoratorResolvable] Handler 'AsyncRetryHandler': Handler 'AsyncRetryHandler' for query 'AsyncRetryQuery' in the registry path 'Async' uses 'RetryableQueryDecoratorAsync<,>', which is not registered. Register it with the container.` |
| sync `[RetryableQuery(1)]` on `ExecuteAsync`, none | `Pipeline validation failed with 1 error(s):`<br>`[DecoratorAttributeKind] Handler 'LegacyAsyncRetryHandler': Handler 'LegacyAsyncRetryHandler' for query 'LegacyAsyncRetryQuery' in the registry path 'Async' carries 'RetryableQueryAttribute' on its method, which belongs to another path. Use 'QueryHandlerAttributeAsync' instead.` |
| the same, **with** `AddDefaultPolicies()` | the identical single `[DecoratorAttributeKind]` error |

For the corpus form, validation reports **one** error, the wrong kind, and no `DecoratorResolvable` beside it, even with no policies
registered: the order matches the runtime's. Its advice names the base class `QueryHandlerAttributeAsync`, not
`RetryableQueryAttributeAsync`; a page should name the concrete attribute.

## Beside the three questions — for tasks 2.4 and 2.9, not a page claim today

- **`AddDefaultPolicies()` does not serve a sync handler.** `[RetryableQuery]` on a sync `Execute` with `AddDefaultPolicies()` throws on
  the first query: `System.InvalidCastException: Unable to cast object of type 'Polly.Retry.AsyncRetryPolicy' to type 'Polly.ISyncPolicy'.`,
  at ``RetryableQueryDecorator`2.Execute``. The defaults are `WaitAndRetryAsync`/`CircuitBreakerAsync`
  (`git -C ../Darker show 5.0.0:src/Paramore.Darker.Extensions.DependencyInjection/PolicyDIExtensions.cs`). `ValidatePipelines()` does not
  catch it: the host starts and the query throws. The control with a sync registry (above) runs. No corpus block puts `[RetryableQuery]` on
  a sync `Execute` (every one is on `ExecuteAsync`, row 30), so nothing on a page is false because of this today.
- **`AddPolicies(registry)` requires both well-known names.** A registry holding only `Constants.RetryPolicyName` throws at registration:
  `Paramore.Darker.Exceptions.ConfigurationException: The policy registry is missing the Darker.CircuitBreakerPolicy policy which is required`,
  at `QueryProcessorBuilderExtensions.AddPolicies`. The four corpus registries (`DarkerBasicConfiguration` block 8, `QueryPipeline` block 21,
  `QueryPipelinePolicies` blocks 2 and 7) each carry both names, checked by a Python read of their C# fences.

## What tasks 2.7 and 2.8 print

- **2.7** (`DarkerBasicConfiguration.md:409`): `MissingHandlerException` becomes `ConfigurationException` — *"No sync handler registered for
  query: <Query>. If you have an async handler, use ExecuteAsync instead."* (or the async twin) — at the first query; `ValidatePipelines()`
  does not report an unregistered query.
- **2.8** (`QueryPipeline.md:718`): `MissingHandlerDecoratorException` becomes `ConfigurationException` — *"Decorator could not be created
  for type: …RetryableQueryDecoratorAsync…. Ensure it is registered in the decorator registry."* — at the first query, for
  `[RetryableQueryAttributeAsync]`; with `ValidatePipelines()`, a `PipelineValidationException` carrying a `[DecoratorResolvable]` error at
  host start. The page's own form, sync `[RetryableQuery]` on `ExecuteAsync`, throws the wrong-kind `ConfigurationException` first, policies
  or not.
