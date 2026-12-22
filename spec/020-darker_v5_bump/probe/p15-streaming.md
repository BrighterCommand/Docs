# P15 — streaming behaviour at 5.0.0, run with controls

**Results for task 3.8 (`DarkerStreamingQueries.md`):**

- **Exceptions** surface at the `MoveNextAsync` that reaches them, unwrapped and with the handler's own frame on the stack; the items before
  them are delivered. Calling `ExecuteStream` runs nothing — not even a handler that throws before it returns its stream.
- **Cancellation** stops enumeration **because the handler passes its `[EnumeratorCancellation]` token on**: the next `MoveNextAsync` throws
  `TaskCanceledException` (an `OperationCanceledException`). `ExecuteStream` does not check the token between items itself — a handler that
  ignores its token runs to the end after the token is cancelled. `cancellationToken:` by name and `.WithCancellation(token)` behave the same.
- **Stream decorators are not registered by any package call.** `[StreamQueryLogging]` and `[UseResiliencePipelineStream]` each need
  `RegisterDecorator(typeof(StreamQueryLoggingDecorator<,>))` / `RegisterDecorator(typeof(UseResiliencePipelineStreamHandler<,>))` on the
  `AddDarker()` builder; without it the first `MoveNextAsync` throws `ConfigurationException` ("Stream decorator could not be created …"), and
  `ValidatePipelines()` reports it as `DecoratorResolvable`. `AddDefaultResiliencePipelines()` registers the pipelines and the sync/async
  decorators, not the stream one.
- **Resilience on a stream covers establishment only**: a failure before the first item is retried (3 attempts → items delivered once);
  a failure after the first item is not retried (1 attempt).
- **Wrong-kind attributes** (sync, `…AttributeAsync`, `FallbackPolicyAttributeAsync`) on a stream `ExecuteAsync`, and a stream attribute on an
  async handler, throw `ConfigurationException` at first use and are reported by `ValidatePipelines()` as `DecoratorAttributeKind`.
- **`IQuery<IEnumerable<T>>`** goes through `ExecuteAsync` like any other query (ledger row 37 confirmed by run).

**Task:** 3.6 (`design.md` § 8.2 "Run, with controls"; obligation 10). **Run:** 2026-12-22 at Docs `1ddd540`,
`PATH=/usr/local/share/dotnet:$PATH`, .NET SDK 9.0.100 (`global.json`). Two `net9.0` console projects under the session scratchpad,
`PackageReference` only — no `ProjectReference` into `../Darker`:

- `p15/` — `Paramore.Darker 5.0.0`, `Paramore.Darker.Extensions.DependencyInjection 5.0.0`, `Microsoft.Extensions.Hosting 9.0.0` (the probe).
- `p15blocks/` — `Paramore.Darker.Extensions.DependencyInjection 5.0.0` alone (the blocks task 3.8 may use, compiled and run).

Source read only at the tag (`git -C ../Darker show 5.0.0:<path>`). What p8 already ran (registration by scan, the missing-handler
`ConfigurationException` at the first `MoveNextAsync`, `ValidatePipelines()` silent on a handler-less stream query) is cited, not repeated.

## The source at the tag

- `IQueryProcessor.ExecuteStream<TResult>(IStreamQuery<TResult> query, IQueryContext queryContext = null, CancellationToken cancellationToken = default)`
  (`src/Paramore.Darker/IQueryProcessor.cs`). In `QueryProcessor.cs` it is an `async` iterator whose token carries `[EnumeratorCancellation]`,
  so a token passed by name and one passed through `.WithCancellation(…)` arrive combined at the same parameter. It hands that token to the
  decorator chain and the handler (`entryPoint(query, cancellationToken).GetAsyncEnumerator(cancellationToken)`) and **does not test it
  itself** between items. Each fault from getting the enumerator, `MoveNextAsync` or `DisposeAsync` goes through `RecordStreamFault`
  (span exception + `_logger.LogInformation(ex, "An exception was thrown during stream pipeline execution")`) and is rethrown.
- `StreamQueryHandler<TQuery,TResult>` (`src/Paramore.Darker/StreamQueryHandler.cs`): `public abstract IAsyncEnumerable<TResult> ExecuteAsync(TQuery query, CancellationToken cancellationToken = default)`
  and `IQueryContext Context`; no `Fallback`.
- `StreamQueryLoggingAttribute(int step)` (`Paramore.Darker.Logging.Attributes`) → `StreamQueryLoggingDecorator<,>`
  (`Paramore.Darker.Logging.Handlers`): logs `"Executing stream query {QueryName}: {Query}"`, an Error `"… faulted after {ItemCount} items"`
  for any non-`OperationCanceledException` fault, and, in `finally`, `"Stream execution of query {QueryName} completed; {ItemCount} items in {Elapsed}ms"`.
  Its logger is a `static readonly` from `ApplicationLogging`, which `AddDarker`'s processor factory points at the container's `ILoggerFactory`.
- `UseResiliencePipelineStreamAttribute(int step, string policy)` (`Paramore.Darker.Policies.Attributes`) → `UseResiliencePipelineStreamHandler<,>`
  (`Paramore.Darker.Policies.Handlers`). Its remarks: "Resilience covers only stream *establishment*: the call to `next` and the first
  `MoveNextAsync` run inside the pipeline boundary … subsequent `MoveNextAsync` faults propagate directly to the caller without retry."
  `InitializeFromAttributeParams` throws `ConfigurationException` for no provider and for an unknown pipeline name.
- **Registration.** `git -C ../Darker grep -n 'StreamQueryLoggingDecorator\|UseResiliencePipelineStreamHandler' 5.0.0 -- src` finds only the
  two attribute files and the two decorator files: **no** extension registers either decorator. `AddResiliencePipelines` registers
  `UseResiliencePipelineHandler<,>` and `UseResiliencePipelineHandlerAsync<,>` only (`src/Paramore.Darker/Policies/QueryProcessorBuilderExtensions.cs`);
  `AddJsonQueryLogging` the two non-stream logging decorators; `AddDarker` the two fallback decorators (`RegisterDefaultDecorators`).
  `PipelineBuilder.GetStreamDecorators` throws `ConfigurationException($"Stream decorator could not be created for type: … Ensure it is registered in the decorator registry.")`
  when the container returns `null`. `IDarkerHandlerBuilder.RegisterDecorator(Type)` is public and returns `IQueryProcessorExtensionBuilder`.
- `../Darker/README.md` at the tag, § *Streaming Queries*, shows `[UseResiliencePipelineStream(1, "MyRetryPipeline")]` with no decorator
  registration, and `queryProcessor.ExecuteStream(new GetOrdersStream("C42"), cancellationToken)` — the positional form, which is `CS1503`
  (below, "The page blocks"). Its *Documented semantics* row "cancelling mid-stream stops enumeration and propagates
  `OperationCanceledException`" holds when the handler passes its token on (b2, b3) and not when it does not (b4). Upstream text; recorded,
  not ours to change.

## Method

One fresh `ServiceCollection` per scenario: `AddLogging(b => b.ClearProviders().AddProvider(new Sink()))` (a capturing provider, Information
and above), `AddDarker()`, handlers registered explicitly with `AddStreamHandlers`/`AddAsyncHandlers` (so each scenario's validation sees only
its own handlers), then the registrations the scenario names: `AddDefaultResiliencePipelines()`, `RegisterDecorator(typeof(StreamQueryLoggingDecorator<,>))`,
`RegisterDecorator(typeof(UseResiliencePipelineStreamHandler<,>))`, `ValidatePipelines(throwOnError: false)`. Each stream is read with a manual
`GetAsyncEnumerator()` / `MoveNextAsync()` loop that counts the calls, so the output names the `MoveNextAsync` that threw; the exception's type,
message, `InnerException` and first handler stack frame are printed. Handlers count their own runs and attempts. `ValidateAll()` prints each
finding with its `RuleId`. (d9) uses `Host.CreateApplicationBuilder()` with `ValidatePipelines()` and `StartAsync()`.

| Item | Case | Control |
|---|---|---|
| (a) exceptions | a2: throw after 2 items; a4: a non-iterator handler that throws before returning its stream | a0/a1: throw before item 1 — and the `ExecuteStream` call alone, not enumerated; a3: no throw |
| (b) cancellation | b2: `cancellationToken:` by name, cancel after 2; b3: `.WithCancellation(token)`, cancel after 2; b5: token cancelled before enumerating | b1: uncancelled token, all 6 items; b4: the handler ignores its token; b6: caller `break`s with no token |
| (c1) `[StreamQueryLogging(1)]` | c1.1: attribute + decorator registered; c1.3: a fault; c1.4: a cancellation | c1.0: decorator not registered; c1.2: decorator registered, handler without the attribute |
| (c2) `[UseResiliencePipelineStream(1, Constants.RetryPipelineName)]` | c2.1: fails before item 1 on attempts 1–2; c2.3: on attempts 1–4; c2.4: fails after item 1 | c2.2: same failure, no attribute; c2.5: unregistered pipeline name; c2.0/c2.0b: decorator or pipelines not registered |
| (d) misconfiguration | d1–d4: wrong-kind attributes, run and validated (d5); d6/d7: stream decorator not registered, validated; d9: host start | d8: both decorators and the pipelines registered → 0 findings |
| (f) `IQuery<IEnumerable<int>>` | f1: through `ExecuteAsync` | f2: an `IStreamQuery<int>` through `ExecuteAsync` |

`Constants.RetryPipelineName` from `AddDefaultResiliencePipelines()` is 3 retries, 50 ms exponential (`DefaultResiliencePipelineRegistry()`).

## Output (verbatim, `p15/run.txt`; scratch path shortened to `<scratch>/`, assembly-qualified names trimmed)

```text
== (a) exceptions
  [a0 ExecuteStream call, not enumerated, handler throws before item 1] call returned <ExecuteStream>d__16`1; handler body ran 0 times
  [a1 control: throw before the first item] items []; MoveNextAsync #1 threw System.InvalidOperationException: line 1 is unreadable
      inner=none; first handler frame: at LinesHandler.ExecuteAsync(Lines query, CancellationToken cancellationToken)+MoveNext() in <scratch>/p15/Program.cs:line 62
      handler body ran 1 times
  [a2: throw after 2 items] items [1,2]; MoveNextAsync #3 threw System.InvalidOperationException: line 3 is unreadable
      inner=none; first handler frame: at LinesHandler.ExecuteAsync(Lines query, CancellationToken cancellationToken)+MoveNext() in <scratch>/p15/Program.cs:line 62
  [a3 known-absent: no throw] items [1,2,3,4,5]; MoveNextAsync #6 returned false — enumeration complete
  [a4 handler that throws before returning its stream] ExecuteStream call returned; handler called 0 times
  [a4] items []; MoveNextAsync #1 threw System.ArgumentException: no stream for you
      inner=none; first handler frame: at EagerHandler.ExecuteAsync(Eager query, CancellationToken cancellationToken) in <scratch>/p15/Program.cs:line 77
  [a, QueryProcessor log] log lines (Information+, PipelineBuilder excluded): 3
      Information QueryProcessor: An exception was thrown during stream pipeline execution [exception System.InvalidOperationException]
      Information QueryProcessor: An exception was thrown during stream pipeline execution [exception System.InvalidOperationException]
      Information QueryProcessor: An exception was thrown during stream pipeline execution [exception System.ArgumentException]
== (b) cancellation
  [b1 control: uncancelled token, 6 items] items [1,2,3,4,5,6]; MoveNextAsync #7 returned false — enumeration complete
      handler finally ran; produced 6; handler token IsCancellationRequested=False; CanBeCanceled=True
  [b2: cancellationToken: passed by name, cancel after 2 items] items [1,2]; MoveNextAsync #3 threw System.Threading.Tasks.TaskCanceledException: A task was canceled.
      inner=none; first handler frame: at TicksHandler.ExecuteAsync(Ticks query, CancellationToken cancellationToken)+MoveNext() in <scratch>/p15/Program.cs:line 97
      handler finally ran; produced 2; handler token IsCancellationRequested=True; CanBeCanceled=True
  [b3: .WithCancellation(token), cancel after 2 items] items [1,2]; MoveNextAsync #3 threw System.Threading.Tasks.TaskCanceledException: A task was canceled.
      inner=none; first handler frame: at TicksHandler.ExecuteAsync(Ticks query, CancellationToken cancellationToken)+MoveNext() in <scratch>/p15/Program.cs:line 97
      handler finally ran; produced 2; handler token IsCancellationRequested=True; CanBeCanceled=True
  [b4: handler ignores its token, cancel after 2 items] items [1,2,3,4,5,6]; MoveNextAsync #7 returned false — enumeration complete
      handler finally ran; produced 6; handler token IsCancellationRequested=True; CanBeCanceled=True
  [b5: token already cancelled before enumeration] items []; MoveNextAsync #1 threw System.Threading.Tasks.TaskCanceledException: A task was canceled.
      inner=none; first handler frame: at TicksHandler.ExecuteAsync(Ticks query, CancellationToken cancellationToken)+MoveNext() in <scratch>/p15/Program.cs:line 97
      handler finally ran; produced 0; handler token IsCancellationRequested=True; CanBeCanceled=True
  [b6: caller breaks after 2 items (no token)] items [1,2]; MoveNextAsync #3 returned false — enumeration complete
      handler finally ran; produced 2; handler token IsCancellationRequested=False; CanBeCanceled=False
  [b, QueryProcessor log] log lines (Information+, PipelineBuilder excluded): 3
      Information QueryProcessor: An exception was thrown during stream pipeline execution [exception System.Threading.Tasks.TaskCanceledException]
      Information QueryProcessor: An exception was thrown during stream pipeline execution [exception System.Threading.Tasks.TaskCanceledException]
      Information QueryProcessor: An exception was thrown during stream pipeline execution [exception System.Threading.Tasks.TaskCanceledException]
== (c1) [StreamQueryLogging]
  [c1.0 decorator NOT registered] ExecuteStream call returned without throwing
  [c1.0 decorator NOT registered] items []; MoveNextAsync #1 threw Paramore.Darker.Exceptions.ConfigurationException: Stream decorator could not be created for type: Paramore.Darker.Logging.Handlers.StreamQueryLoggingDecorator`2[[Paramore.Darker.IStreamQuery`1[[System.Int32]]],[System.Int32]]. Ensure it is registered in the decorator registry.
      inner=none; first handler frame: none
  [c1.0] log lines (Information+, PipelineBuilder excluded): 0
  [c1.1 attribute + RegisterDecorator(typeof(StreamQueryLoggingDecorator<,>))] items [1,2,3]; MoveNextAsync #4 returned false — enumeration complete
  [c1.1] log lines (Information+, PipelineBuilder excluded): 2
      Information StreamQueryLoggingDecorator: Executing stream query LoggedLines: {"Count":3,"ThrowAfter":-1,"Slow":false}
      Information StreamQueryLoggingDecorator: Stream execution of query LoggedLines completed; 3 items in 38.895ms
  [c1.2 control: handler without the attribute, decorator registered] items [1,2,3]; MoveNextAsync #4 returned false — enumeration complete
  [c1.2] log lines (Information+, PipelineBuilder excluded): 0
  [c1.3 logged handler throws after 1 item] items [1]; MoveNextAsync #2 threw System.InvalidOperationException: line 2 is unreadable
      inner=none; first handler frame: at LoggedLinesHandler.ExecuteAsync(LoggedLines query, CancellationToken cancellationToken)+MoveNext() in <scratch>/p15/Program.cs:line 125
  [c1.3] log lines (Information+, PipelineBuilder excluded): 4
      Information StreamQueryLoggingDecorator: Executing stream query LoggedLines: {"Count":3,"ThrowAfter":1,"Slow":false}
      Error StreamQueryLoggingDecorator: Stream execution of query LoggedLines faulted after 1 items [exception System.InvalidOperationException]
      Information StreamQueryLoggingDecorator: Stream execution of query LoggedLines completed; 1 items in 0.3903ms
      Information QueryProcessor: An exception was thrown during stream pipeline execution [exception System.InvalidOperationException]
  [c1.4 logged handler, caller cancels after 1 item (behaviour at the tag)] items [1]; MoveNextAsync #2 threw System.Threading.Tasks.TaskCanceledException: A task was canceled.
      inner=none; first handler frame: at LoggedLinesHandler.ExecuteAsync(LoggedLines query, CancellationToken cancellationToken)+MoveNext() in <scratch>/p15/Program.cs:line 126
  [c1.4] log lines (Information+, PipelineBuilder excluded): 3
      Information StreamQueryLoggingDecorator: Executing stream query LoggedLines: {"Count":5,"ThrowAfter":-1,"Slow":true}
      Information StreamQueryLoggingDecorator: Stream execution of query LoggedLines completed; 1 items in 5.7153ms
      Information QueryProcessor: An exception was thrown during stream pipeline execution [exception System.Threading.Tasks.TaskCanceledException]
== (c2) [UseResiliencePipelineStream]
  [c2.0 AddDefaultResiliencePipelines only, stream decorator NOT registered] items []; MoveNextAsync #1 threw Paramore.Darker.Exceptions.ConfigurationException: Stream decorator could not be created for type: Paramore.Darker.Policies.Handlers.UseResiliencePipelineStreamHandler`2[[Paramore.Darker.IStreamQuery`1[[System.Int32]]],[System.Int32]]. Ensure it is registered in the decorator registry.
      inner=none; first handler frame: none
      attempts: 0
  [c2.0b stream decorator registered, NO AddResiliencePipelines] items []; MoveNextAsync #1 threw Paramore.Darker.Exceptions.ConfigurationException: No resilience pipeline provider is configured. Set a resilience pipeline registry on the query context or pass one to the QueryProcessor constructor.
      inner=none; first handler frame: none
      attempts: 0
  [c2.1 fails before item 1 on attempts 1-2, [UseResiliencePipelineStream(1, RetryPipelineName)]] items [1,2,3]; MoveNextAsync #4 returned false — enumeration complete
      attempts: 3
  [c2.2 control: same failure, handler without the attribute] items []; MoveNextAsync #1 threw System.TimeoutException: PlainReadings: attempt 1 could not open the stream
      inner=none; first handler frame: at Flaky.Run(String key, Int32 failFirst, Int32 count, Int32 throwAfter)+MoveNext() in <scratch>/p15/Program.cs:line 139
      attempts: 1
  [c2.3 fails before item 1 on attempts 1-4 (more than 3 retries)] items []; MoveNextAsync #1 threw System.TimeoutException: Readings: attempt 4 could not open the stream
      inner=none; first handler frame: at Flaky.Run(String key, Int32 failFirst, Int32 count, Int32 throwAfter)+MoveNext() in <scratch>/p15/Program.cs:line 139
      attempts: 4
  [c2.4 fails AFTER item 1 on every attempt, with the attribute] items [1]; MoveNextAsync #2 threw System.TimeoutException: Readings: attempt 1 lost the stream after 1 items
      inner=none; first handler frame: at Flaky.Run(String key, Int32 failFirst, Int32 count, Int32 throwAfter)+MoveNext() in <scratch>/p15/Program.cs:line 142
      attempts: 1
  [c2.5 control: unregistered pipeline name] items []; MoveNextAsync #1 threw Paramore.Darker.Exceptions.ConfigurationException: Resilience pipeline does not exist in the registry: Orders.NotRegistered
      inner=none; first handler frame: none
      attempts: 0
== (d) wrong attribute kinds; ValidatePipelines
  [d1 sync [UseResiliencePipeline] on a stream ExecuteAsync] items []; MoveNextAsync #1 threw Paramore.Darker.Exceptions.ConfigurationException: Stream handler has sync attribute(s) on ExecuteAsync. Use StreamQueryHandlerAttribute for stream handlers.
      inner=none; first handler frame: none
  [d2 [UseResiliencePipelineAttributeAsync] on a stream ExecuteAsync] items []; MoveNextAsync #1 threw Paramore.Darker.Exceptions.ConfigurationException: Stream handler has async attribute(s) on ExecuteAsync. Use StreamQueryHandlerAttribute for stream handlers.
      inner=none; first handler frame: none
  [d3 [FallbackPolicyAttributeAsync] on a stream ExecuteAsync] items []; MoveNextAsync #1 threw Paramore.Darker.Exceptions.ConfigurationException: Stream handler has async attribute(s) on ExecuteAsync. Use StreamQueryHandlerAttribute for stream handlers.
      inner=none; first handler frame: none
  [d4 [StreamQueryLogging] on an async handler's ExecuteAsync] threw Paramore.Darker.Exceptions.ConfigurationException: Async handler has stream attribute(s) on ExecuteAsync. Use StreamQueryHandlerAttribute only on stream handlers implementing IStreamQueryHandler.
  [d5 ValidateAll over d1-d4] ValidateAll: 4 errors, 0 warnings
      ERROR [DecoratorAttributeKind] Handler 'SingleWithStreamAttrHandler': Handler 'SingleWithStreamAttrHandler' for query 'Single' in the registry path 'Async' carries 'StreamQueryLoggingAttribute' on its method, which belongs to another path. Use 'QueryHandlerAttributeAsync' instead.
      ERROR [DecoratorAttributeKind] Handler 'SyncKindHandler': Handler 'SyncKindHandler' for query 'SyncKind' in the registry path 'Stream' carries 'UseResiliencePipelineAttribute' on its method, which belongs to another path. Use 'StreamQueryHandlerAttribute' instead.
      ERROR [DecoratorAttributeKind] Handler 'AsyncKindHandler': Handler 'AsyncKindHandler' for query 'AsyncKind' in the registry path 'Stream' carries 'UseResiliencePipelineAttributeAsync' on its method, which belongs to another path. Use 'StreamQueryHandlerAttribute' instead.
      ERROR [DecoratorAttributeKind] Handler 'FallbackKindHandler': Handler 'FallbackKindHandler' for query 'FallbackKind' in the registry path 'Stream' carries 'FallbackPolicyAttributeAsync' on its method, which belongs to another path. Use 'StreamQueryHandlerAttribute' instead.
  [d6 [StreamQueryLogging] used, StreamQueryLoggingDecorator NOT registered] ValidateAll: 1 errors, 0 warnings
      ERROR [DecoratorResolvable] Handler 'LoggedLinesHandler': Handler 'LoggedLinesHandler' for query 'LoggedLines' in the registry path 'Stream' uses 'StreamQueryLoggingDecorator<,>', which is not registered. Register it with the container.
  [d7 [UseResiliencePipelineStream] used, stream decorator NOT registered (pipelines registered)] ValidateAll: 2 errors, 0 warnings
      ERROR [DecoratorResolvable] Handler 'ReadingsHandler': Handler 'ReadingsHandler' for query 'Readings' in the registry path 'Stream' uses 'UseResiliencePipelineStreamHandler<,>', which is not registered. Register it with the container.
      ERROR [DecoratorResolvable] Handler 'UnknownPipeHandler': Handler 'UnknownPipeHandler' for query 'UnknownPipe' in the registry path 'Stream' uses 'UseResiliencePipelineStreamHandler<,>', which is not registered. Register it with the container.
  [d8 control: both stream decorators registered, pipelines registered] ValidateAll: 0 errors, 0 warnings
  [d9 host + ValidatePipelines(), logging decorator not registered] host did NOT start: Paramore.Darker.PipelineValidation.PipelineValidationException: Pipeline validation failed with 1 error(s):
== (f) IQuery<IEnumerable<int>> through ExecuteAsync; IStreamQuery through ExecuteAsync
  [f1 IQuery<IEnumerable<int>> via ExecuteAsync] returned Int32[] [1,2,3]; handler ran 1 time(s)
  [f2 control: IStreamQuery<int> via ExecuteAsync] threw Paramore.Darker.Exceptions.ConfigurationException: No async handler registered for query: Lines. If you have a sync handler, use Execute instead.
```

## Reading

### (a) An exception surfaces at the `MoveNextAsync` that reached it

- **Mid-stream (a2):** items `1,2` delivered; `MoveNextAsync #3` threw the handler's own `System.InvalidOperationException`, no
  `InnerException`, the top frame `LinesHandler.ExecuteAsync(…)+MoveNext()` — unwrapped, original stack.
- **Control, before the first item (a0/a1):** `ExecuteStream(…)` returned an iterator object and the handler body had run **0** times; the
  exception arrived at `MoveNextAsync #1` and the body had then run once. The known-absent case (a3) completes with `MoveNextAsync #6 → false`.
- **A handler that throws before returning its stream (a4):** the `ExecuteStream` call returned with the handler called 0 times; the
  `ArgumentException` came at `MoveNextAsync #1`, unwrapped (no `TargetInvocationException`).
- `QueryProcessor` logged each at **Information**, `"An exception was thrown during stream pipeline execution"`, with the exception attached.

### (b) Cancellation

- **Control (b1):** an uncancelled token enumerates all 6 items, `MoveNextAsync #7 → false`; the handler's token `CanBeCanceled=True`,
  never cancelled.
- **Cancelled after 2 (b2 by name, b3 `.WithCancellation`):** identical — items `1,2`, then `MoveNextAsync #3` threw
  `System.Threading.Tasks.TaskCanceledException` (the handler's `Task.Delay(…, cancellationToken)`); the handler's `[EnumeratorCancellation]`
  token reported `IsCancellationRequested=True` and its `finally` ran. **The caller sees `OperationCanceledException` (here its subclass
  `TaskCanceledException`) at the next `MoveNextAsync`.**
- **Already cancelled (b5):** `MoveNextAsync #1` threw `TaskCanceledException`, 0 items.
- **The handler ignores its token (b4):** the token was cancelled after item 2 and its `IsCancellationRequested` was `True` in the handler,
  yet all 6 items arrived and `MoveNextAsync #7` returned `false`. So it is the handler, not `ExecuteStream`, that stops a cancelled stream —
  the page's handler must pass the token on (or check it).
- **`break` (b6):** stopping after 2 with no token ran the handler's `finally` (disposal reached it) with `CanBeCanceled=False`.
- **Behaviour at the tag; changes after 5.0.0:** every caller cancellation above was logged by `QueryProcessor` at Information as
  `"An exception was thrown during stream pipeline execution"` with the `TaskCanceledException`, and with `[StreamQueryLogging]` (c1.4) the
  decorator logged the cancelled stream as `"… completed; 1 items in …ms"`. `b224187` and `29e6058` (`probe/p13-post-release.md`) change both
  after the tag. Spans were not run (no tracer registered). Per the task Note, the page describes neither.

### (c) `[StreamQueryLogging]` and `[UseResiliencePipelineStream]` apply — once their decorators are registered

- **Logging applies (c1.1):** two decorator lines, `Executing stream query LoggedLines: {"Count":3,…}` and
  `Stream execution of query LoggedLines completed; 3 items in …ms`. **Control (c1.2):** the same container, a handler without the
  attribute → 0 decorator lines. **A fault (c1.3):** an **Error** `"… faulted after 1 items"` with the exception, then `"completed; 1 items"`,
  and the caller still gets the original `InvalidOperationException` at `MoveNextAsync #2`.
- **Not registered (c1.0):** `ExecuteStream` returned; `MoveNextAsync #1` threw ``ConfigurationException: Stream decorator could not be created
  for type: Paramore.Darker.Logging.Handlers.StreamQueryLoggingDecorator`2[…]. Ensure it is registered in the decorator registry.``
- **Resilience applies to establishment (c2.1):** failing before the first item on attempts 1–2 → 3 attempts, items `1,2,3` delivered once.
  **Control (c2.2):** the same failure with no attribute → 1 attempt, `TimeoutException` at `MoveNextAsync #1`. **Retries run out (c2.3):**
  failing on attempts 1–4 → 4 attempts (1 + 3 retries), then the 4th attempt's `TimeoutException` at `MoveNextAsync #1`.
- **A mid-stream fault is not retried (c2.4):** item `1` delivered, then `MoveNextAsync #2` threw `TimeoutException` with **1** attempt — the
  pipeline had already exited.
- **Control, unknown pipeline name (c2.5):** `ConfigurationException: Resilience pipeline does not exist in the registry: Orders.NotRegistered`
  at `MoveNextAsync #1`, handler never run.
- **Not registered (c2.0):** with `AddDefaultResiliencePipelines()` alone, `MoveNextAsync #1` threw ``ConfigurationException: Stream decorator
  could not be created for type: Paramore.Darker.Policies.Handlers.UseResiliencePipelineStreamHandler`2[…]``, 0 attempts. **No pipelines
  (c2.0b):** with the decorator registered and no `AddResiliencePipelines`, `ConfigurationException: No resilience pipeline provider is
  configured. …`.

### (d) Misconfiguration, and what `ValidatePipelines()` catches

- Sync `[UseResiliencePipeline]` (d1), `[UseResiliencePipelineAttributeAsync]` (d2) and `[FallbackPolicyAttributeAsync]` (d3) on a stream
  `ExecuteAsync` each compile and throw `ConfigurationException` at `MoveNextAsync #1`: `Stream handler has sync attribute(s) on ExecuteAsync.`
  / `… async attribute(s) …` `Use StreamQueryHandlerAttribute for stream handlers.` `[StreamQueryLogging]` on an async handler (d4):
  `Async handler has stream attribute(s) on ExecuteAsync. …`.
- `ValidateAll()` (d5) reports all four as **`DecoratorAttributeKind`** errors. An unregistered stream decorator (d6, d7) is a
  **`DecoratorResolvable`** error (`… uses 'StreamQueryLoggingDecorator<,>', which is not registered. Register it with the container.`), and
  with `ValidatePipelines()` the host does not start (d9, `PipelineValidationException`).
- **Control (d8):** both decorators and the pipelines registered → 0 errors, 0 warnings. That container includes `UnknownPipeHandler`, so
  **`ValidatePipelines()` does not catch an unregistered pipeline name** — the first `MoveNextAsync` does (c2.5).

### (f) `IQuery<IEnumerable<T>>`

`AllLines : IQuery<IEnumerable<int>>` through `ExecuteAsync` returned the whole `Int32[] [1,2,3]` with the handler run once — an ordinary
query with a collection result. **Control (f2):** an `IStreamQuery<int>` through `ExecuteAsync` (it compiles: `IStreamQuery<T> : IQuery<T>`)
threw `ConfigurationException: No async handler registered for query: Lines. …`. Ledger row 37's correction stands as written.

## The page blocks (`p15blocks/`, one package: `Paramore.Darker.Extensions.DependencyInjection 5.0.0`)

Each file below built with 0 errors (`dotnet build`: `Build succeeded.`; the only warnings are NU1903 on the package graph's
`System.Text.Json 10.0.14`), and `Program.cs` ran them. Handler, with its `using`s:

```csharp
using System.Collections.Generic;
using System.Runtime.CompilerServices;
using System.Threading;
using System.Threading.Tasks;
using Paramore.Darker;

// TResult is the item type: each item is an OrderLine, not a list of them
public sealed class GetOrderLines : IStreamQuery<OrderLine>
{
    public GetOrderLines(string orderId) => OrderId = orderId;
    public string OrderId { get; }
}

public sealed record OrderLine(string OrderId, int LineNumber, string Sku);

public sealed class GetOrderLinesHandler : StreamQueryHandler<GetOrderLines, OrderLine>
{
    public override async IAsyncEnumerable<OrderLine> ExecuteAsync(
        GetOrderLines query,
        [EnumeratorCancellation] CancellationToken cancellationToken = default)
    {
        for (var line = 1; line <= 3; line++)
        {
            await Task.Delay(10, cancellationToken); // stands in for reading the next row
            yield return new OrderLine(query.OrderId, line, $"SKU-{line}");
        }
    }
}
```

Registration (a bare `ServiceCollection` needs `AddLogging()`, p11 C3c):

```csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Darker.Extensions.DependencyInjection;

var services = new ServiceCollection();
services.AddLogging();
services.AddDarker()
    .AddHandlersFromAssemblies(typeof(GetOrderLinesHandler).Assembly);
```

Execution, by name and through `WithCancellation` (each inside an `async` method taking `IQueryProcessor queryProcessor, CancellationToken cancellationToken`):

```csharp
await foreach (var line in queryProcessor.ExecuteStream(
    new GetOrderLines("ORD-42"), cancellationToken: cancellationToken))
{
    Console.WriteLine($"{line.LineNumber}: {line.Sku}");
}

await foreach (var line in queryProcessor.ExecuteStream(new GetOrderLines("ORD-42"))
    .WithCancellation(cancellationToken))
{
    Console.WriteLine($"{line.LineNumber}: {line.Sku}");
}
```

Decorated handler and its registration (`Block4.cs`; `using` directives `System.Collections.Generic`, `System.Runtime.CompilerServices`,
`System.Threading`, `System.Threading.Tasks`, `Microsoft.Extensions.DependencyInjection`, `Paramore.Darker`,
`Paramore.Darker.Extensions.DependencyInjection`, `Paramore.Darker.Logging.Attributes`, `Paramore.Darker.Logging.Handlers`,
`Paramore.Darker.Policies`, `Paramore.Darker.Policies.Attributes`, `Paramore.Darker.Policies.Handlers`):

```csharp
public sealed class GetShipmentsHandler : StreamQueryHandler<GetShipments, string>
{
    [StreamQueryLogging(1)]
    [UseResiliencePipelineStream(2, Constants.RetryPipelineName)]
    public override async IAsyncEnumerable<string> ExecuteAsync(
        GetShipments query,
        [EnumeratorCancellation] CancellationToken cancellationToken = default)
    {
        await Task.Yield();
        yield return $"{query.CustomerId}-SHP-1";
        yield return $"{query.CustomerId}-SHP-2";
    }
}

var darker = services.AddDarker()
    .AddHandlersFromAssemblies(typeof(GetShipmentsHandler).Assembly)
    .AddDefaultResiliencePipelines();

// No package registers the stream decorators: register each one the handlers use
darker.RegisterDecorator(typeof(StreamQueryLoggingDecorator<,>));
darker.RegisterDecorator(typeof(UseResiliencePipelineStreamHandler<,>));
```

`RegisterDecorator` returns `IQueryProcessorExtensionBuilder`, not `IDarkerHandlerBuilder`, so it ends a fluent chain; hence the `darker`
variable. Run output (`p15blocks/run.txt`):

```text
-- Block3.ReadLines
1: SKU-1
2: SKU-2
3: SKU-3
-- Block3.ReadLinesWithCancellation
1: SKU-1
2: SKU-2
3: SKU-3
-- Block3.ReadLines, cancelled after 15ms
1: SKU-1
caught System.Threading.Tasks.TaskCanceledException
-- Block4 decorated stream
C7-SHP-1
C7-SHP-2
```

**Control, the positional token** (`Trap.cs`, built only with `-p:Trap=true`):
`queryProcessor.ExecuteStream(new GetOrderLines("ORD-42"), cancellationToken)` →

```text
Trap.cs(9,94): error CS1503: Argument 2: cannot convert from 'System.Threading.CancellationToken' to 'Paramore.Darker.IQueryContext' [p15blocks.csproj]
```

## Not run

- Spans and the `paramore.darker.*` span attributes for a faulted or cancelled stream (no tracer registered) — Phase 4, and the cancellation
  recording is forthcoming behaviour the page does not describe.
- Decorator step ordering between `[StreamQueryLogging]` and `[UseResiliencePipelineStream]`: the blocks put logging at 1 and resilience at 2,
  and the run shows only that both apply. The page must not claim which wraps which on this probe's evidence.
- A Polly fallback *strategy* in a stream pipeline (ADR 0019 § 3a), timeouts, and `Hedging` (README: not supported for streams).
- Re-enumeration of one `IAsyncEnumerable` and a caller-supplied `queryContext` (README *Documented semantics*); routing.

## Consequences for task 3.8, and for the design

- **Step 2:** the handler signature is `public override async IAsyncEnumerable<TResult> ExecuteAsync(TQuery query, [EnumeratorCancellation] CancellationToken cancellationToken = default)`,
  and the handler must **pass the token on** (or check it) — that is what stops a cancelled stream (b4).
- **Step 4:** `cancellationToken:` by name or `.WithCancellation(token)`; positional is `CS1503`. Nothing runs until the first
  `MoveNextAsync`; an exception — including a configuration error (p8) — arrives at the `MoveNextAsync` that reaches it, unwrapped, after the
  items before it; a cancelled stream throws `OperationCanceledException` at the next `MoveNextAsync`.
- **Step 5:** both attributes, **plus** `RegisterDecorator` for each decorator type the handlers use, and `AddDefaultResiliencePipelines()`
  or `AddResiliencePipelines(registry)` for the pipeline; resilience retries a failure **before the first item** only. `ValidatePipelines()`
  catches an unregistered stream decorator and a wrong-kind attribute, not an unknown pipeline name (§ Defect ledger row 45).
- Task 3.8's Output grep `grep -nE 'caller.*cancel|IQueryContext.*Cancellation'` must print 0: a sentence such as "if the caller cancels" on
  one line trips it — write "cancel the token" instead.
- **Task 3.11:** the `QueryResultTypes.md:102` correction (row 37) is confirmed by (f).
