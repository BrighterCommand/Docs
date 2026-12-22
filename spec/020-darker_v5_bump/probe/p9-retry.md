# P9 — does `[RetryableQuery]` still retry at 5.0.0, and do resilience pipelines replace it

**Task:** 2.4 (`design.md` § 9 P9, § 5 row 2.1; obligation 10). **Run:** 2026-12-21, `PATH=/usr/local/share/dotnet:$PATH`, .NET SDK
9.0.100 (`global.json`), one `net9.0` console project under the session scratchpad (`p9/`) with `PackageReference`s to
`Paramore.Darker 5.0.0`, `Paramore.Darker.Extensions.DependencyInjection 5.0.0` and `Microsoft.Extensions.Hosting 9.0.0` — no
`ProjectReference` into `../Darker`. **`CS0618` is not suppressed** in this project, so the compiler's warnings are part of the evidence.
A second project (`p9spell/`), same packages, checks attribute spellings at compile time. Source read only at the tag:
`git -C ../Darker show 5.0.0:<path>`.

## Method

Every handler **throws `TimeoutException` on attempts 1 and 2 and succeeds on attempt 3**, counting its own attempts. So "succeeded on
attempt 3" proves a retry decorator was in the pipeline and retried twice; "attempts: 1" proves nothing retried; "attempts: 0" proves the
pipeline failed before the handler ran. Each case registers **one** handler alone (`AddAsyncHandlers`/`AddHandlers` with an explicit
`Register`, never an assembly scan) and runs twice, as in p6:

- **Runtime** — `ServiceCollection` → `BuildServiceProvider()` → one `ExecuteAsync`/`Execute`. No validation.
- **Startup** — `Host.CreateApplicationBuilder()`, the same registration with `.ValidatePipelines()` last, `host.StartAsync()`; if the host
  starts, the same single query.

Registrations used: `AddDefaultPolicies()`; `AddPolicies(registry)` with a **sync** `Retry(3)` and `CircuitBreaker(5, 1s)` under the two
well-known names; `AddDefaultResiliencePipelines()`; and `AddResiliencePipelines(registry)` where the registry holds
`Constants.RetryPipelineName` (`AddRetry`, `MaxRetryAttempts = 3`) and `"Orders.OneRetry"` (`MaxRetryAttempts = 1`).

## The source at the tag

| Type | `[Obsolete]` at 5.0.0 (verbatim) |
|---|---|
| `RetryableQueryAttribute` | `"Use UseResiliencePipelineAttribute instead. RetryableQueryAttribute will be removed in V6.", error: false` |
| `RetryableQueryAttributeAsync` | `"Use UseResiliencePipelineAttributeAsync instead. RetryableQueryAttributeAsync will be removed in V6.", error: false` |
| `RetryableQueryDecoratorAsync<,>` | `"Use UseResiliencePipelineHandlerAsync<TQuery, TResult> instead. RetryableQueryDecoratorAsync<TQuery, TResult> will be removed in V6.", error: false` |
| `AddPolicies`, `AddDefaultPolicies`, `Policies`, `DefaultPolicies` | **not** `[Obsolete]` — they wrap their own decorator registration in `#pragma warning disable CS0618 // Retain legacy policy registration until V6.` |

The async resilience attribute is **`UseResiliencePipelineAttributeAsync : QueryHandlerAttributeAsync`**, constructor
`(int step, string policy, bool useTypePipeline = false)` — step **first**, the reverse of Brighter's `(string policy, int step)`. Its sync
twin is `UseResiliencePipelineAttribute : QueryHandlerAttribute`. Both in `src/Paramore.Darker/Policies/Attributes/`.

**ADR 0015 § Decision 3 spells the async attribute `UseResiliencePipelineAsyncAttribute`**, which would make `[UseResiliencePipelineAsync]`
legal. The shipped class is not that, and the compiler is the authority:

| `p9spell/` line | Result |
|---|---|
| `[UseResiliencePipelineAsync(1, "Orders.Retry")]` (Brighter's and the ADR's spelling) | `error CS0246: The type or namespace name 'UseResiliencePipelineAsync' could not be found` and the same for `'UseResiliencePipelineAsyncAttribute'` |
| `[UseResiliencePipelineAttributeAsync(step: 1, policy: "Orders.Retry")]` — **control** | no diagnostic |
| `[UseResiliencePipelineAttributeAsync("Orders.Retry", 1)]` (Brighter's argument order, positional) | `error CS1503: Argument 1: cannot convert from 'string' to 'int'` and `Argument 2: cannot convert from 'int' to 'string'` |

## Compiler warnings (`dotnet build`, `CS0618` not suppressed)

```text
Program.cs(45,6): warning CS0618: 'RetryableQueryAttributeAsync' is obsolete: 'Use UseResiliencePipelineAttributeAsync instead. RetryableQueryAttributeAsync will be removed in V6.'
Program.cs(50,6): warning CS0618: 'RetryableQueryAttribute' is obsolete: 'Use UseResiliencePipelineAttribute instead. RetryableQueryAttribute will be removed in V6.'
Program.cs(81,6): warning CS0618: 'RetryableQueryAttribute' is obsolete: 'Use UseResiliencePipelineAttribute instead. RetryableQueryAttribute will be removed in V6.'
Build succeeded.
```

One warning per **attribute use**. The calls to `AddDefaultPolicies()` and `AddPolicies(…)` in the same file draw **no** warning: only the
attributes are obsolete, not the registration. It is a warning (`error: false`), so the build succeeds unless the reader's project treats
warnings as errors.

## Results — async handlers

| Case | Runtime | Startup with `ValidatePipelines()` |
|---|---|---|
| **K0 known-absent:** no attribute; `AddDefaultPolicies()` **and** `AddResiliencePipelines(…)` both registered | `THREW System.TimeoutException — attempts: 1` | `host started`, then `TimeoutException — attempts: 1` |
| **A1** `[RetryableQueryAttributeAsync(1)]` + `AddDefaultPolicies()` | `succeeded on attempt 3 — attempts: 3` | `host started`, then the same |
| **A2** sync `[RetryableQuery(1)]` on `ExecuteAsync` + `AddDefaultPolicies()` — **the form the corpus prints** (ledger row 30) | `ConfigurationException: Async handler has sync attribute(s) on ExecuteAsync. Use async attributes (e.g. QueryHandlerAttributeAsync) for async handlers, or switch to a sync handler with Execute.` — `attempts: 0`, at `PipelineBuilder.ValidateNoMismatchedAttributes` | `PipelineValidationException`: `[DecoratorAttributeKind] Handler 'AsyncRetryableSyncKind' … carries 'RetryableQueryAttribute' on its method, which belongs to another path. Use 'QueryHandlerAttributeAsync' instead.` — host does not start |
| **B1** `[UseResiliencePipelineAttributeAsync(1, Constants.RetryPipelineName)]` + `AddResiliencePipelines(registry)` | `succeeded on attempt 3 — attempts: 3` | `host started`, then the same |
| **B1d** the same attribute + `AddDefaultResiliencePipelines()` | `succeeded on attempt 3 — attempts: 3` | `host started`, then the same |
| **B1c count control:** `[UseResiliencePipelineAttributeAsync(1, "Orders.OneRetry")]`, `MaxRetryAttempts = 1` | `THREW System.TimeoutException — attempts: 2` | `host started`, then the same |
| **B2 control:** `[UseResiliencePipelineAttributeAsync(1, "Orders.NotRegistered")]` + `AddResiliencePipelines(registry)` | `ConfigurationException: Resilience pipeline does not exist in the registry: Orders.NotRegistered` — `attempts: 0`, at `UseResiliencePipelineHandlerAsync.InitializeFromAttributeParams` | **`host started`** — validation does not check pipeline names; the first query then throws the same `ConfigurationException` |
| **B3** `[UseResiliencePipelineAttributeAsync]`, no `AddResiliencePipelines` | `ConfigurationException: Decorator could not be created for type: …UseResiliencePipelineHandlerAsync`2[…]. Ensure it is registered in the decorator registry.` — `attempts: 0` | `PipelineValidationException`: `[DecoratorResolvable] … uses 'UseResiliencePipelineHandlerAsync<,>', which is not registered. Register it with the container.` |
| **B4** sync `[UseResiliencePipeline(1, …)]` on `ExecuteAsync` + `AddResiliencePipelines(registry)` | the same wrong-kind `ConfigurationException` as A2 — `attempts: 0` | `[DecoratorAttributeKind] … carries 'UseResiliencePipelineAttribute' on its method, which belongs to another path.` |

**What the controls prove.** K0 shows the handler really fails without a decorator, so the "attempt 3" results are the decorator's work, not
the handler's. B1c shows the attempt count follows the configured retry count (one retry → two attempts → failure), so B1's three
attempts come from the pipeline's `MaxRetryAttempts = 3`, not from a fixed behaviour. B2 differs from B1 in the pipeline name alone and
throws; the instrument is two-way.

## Results — sync handlers (for completeness; no corpus block puts a retry attribute on `Execute`)

| Case | Runtime | Startup |
|---|---|---|
| **D1** `[UseResiliencePipeline(1, Constants.RetryPipelineName)]` on `Execute` + `AddResiliencePipelines(registry)` | `succeeded on attempt 3 — attempts: 3` | `host started`, then the same |
| **D2** `[RetryableQuery(1)]` on `Execute` + `AddPolicies(sync Retry(3) registry)` | `succeeded on attempt 3 — attempts: 3` | `host started`, then the same |
| **D3** `[RetryableQuery(1)]` on `Execute` + `AddDefaultPolicies()` | `System.InvalidCastException: Unable to cast object of type 'Polly.Retry.AsyncRetryPolicy' to type 'Polly.ISyncPolicy'.` — `attempts: 0` | **`host started`**, then the same exception |

D3 repeats p6's side finding with attempt counts: `AddDefaultPolicies()` registers async-only Polly policies, so it serves
`[RetryableQueryAttributeAsync]` and never `[RetryableQuery]`, and `ValidatePipelines()` does not catch it.

## Can the two paths be registered together — yes

| Case | Result |
|---|---|
| **C1** `[RetryableQueryAttributeAsync]`, registration `AddDefaultPolicies()` + `AddResiliencePipelines(registry)` | runtime and startup: `succeeded on attempt 3 — attempts: 3` |
| **C2** `[UseResiliencePipelineAttributeAsync]`, the same two registrations | runtime and startup: `succeeded on attempt 3 — attempts: 3` |
| **C3** **one** container: `AddAsyncHandlers` registering `Q → [RetryableQueryAttributeAsync]` and `Q2 → [UseResiliencePipelineAttributeAsync]`, then `.AddDefaultPolicies().AddResiliencePipelines(registry).ValidatePipelines()` | `host started`; `Q` `succeeded on attempt 3 — attempts: 3`; `Q2` `succeeded on attempt 3 — attempts: 3` |

The registrations are independent at the tag: `AddPolicies` registers `RetryableQueryDecorator[Async]<,>` and the `IPolicyRegistry<string>`
singleton; `AddResiliencePipelines` registers `UseResiliencePipelineHandler[Async]<,>` and the `ResiliencePipelineProvider<string>`
singleton (`PolicyDIExtensions.cs`, `QueryProcessorBuilderExtensions.cs`). ADR 0015 § Decision: "keeping the two paths independent and usable
together". **Task 2.9's stop condition ("if `AddPolicies` is not usable together with pipelines") is not met.**

## Verdict on "obsolete but works"

**True only for the async attribute name, and false for the form the corpus prints.**

- `[RetryableQueryAttributeAsync(n)]` on `ExecuteAsync` with `AddDefaultPolicies()` (or `AddPolicies` with async policies) **retries** at
  5.0.0 (A1: three attempts, the default `WaitAndRetryAsync` of three). `[RetryableQuery(n)]` on a sync `Execute` retries **only with a
  registry of sync policies** (D2); with `AddDefaultPolicies()` it throws `InvalidCastException` on the first query (D3).
- `[RetryableQuery(n)]` on `ExecuteAsync` — every one of the corpus's uses (row 30) — **does not run at all**: `ConfigurationException`
  before the handler, policies or not (A2, and p6 (b)). So a ❌ label reading "obsolete but works" above that form is a false behavioural
  claim.
- Both retry attributes draw `CS0618` with the message quoted above; the build still succeeds.

## What tasks 2.6a and 2.9 print

- **Spelling.** On `ExecuteAsync`: `[UseResiliencePipelineAttributeAsync(step: 1, policy: "…")]` for the current form and
  `[RetryableQueryAttributeAsync(1)]` for the legacy form. On `Execute`: `[UseResiliencePipeline(1, "…")]` and `[RetryableQuery(1)]`. Never
  `[UseResiliencePipelineAsync(…)]` (Brighter's name and ADR 0015's text: `CS0246` in Darker), and never Brighter's positional order
  `("name", 1)` (`CS1503`); named arguments are the safe print.
- **✅ current:** `[UseResiliencePipelineAttributeAsync]` + `AddResiliencePipelines(registry)` (or `AddDefaultResiliencePipelines()`, keys
  `Constants.RetryPipelineName` / `Constants.CircuitBreakerPipelineName`).
- **❌ obsolete — still runs, warns `CS0618`, removed in V6:** `[RetryableQueryAttributeAsync]` + `AddDefaultPolicies()`/`AddPolicies(…)`,
  citing `"Use UseResiliencePipelineAttributeAsync instead. RetryableQueryAttributeAsync will be removed in V6."`. If the ❌ block shows a
  sync handler, its registry must hold sync policies; `AddDefaultPolicies()` does not serve `[RetryableQuery]` on `Execute`.
- **Both together** is supported: one registration may call `AddPolicies`/`AddDefaultPolicies` and `AddResiliencePipelines` (C3), which is
  the migration path the page can describe.
- **Not to promise:** `ValidatePipelines()` does not check that a pipeline name exists (B2) or that a sync attribute has sync policies (D3);
  both surface at the first query as `ConfigurationException` and `InvalidCastException` respectively. It does catch a wrong-kind attribute
  (A2, B4) and an unregistered decorator (B3) at host start. No Darker page claims otherwise today (`grep -rln Darker contents | xargs grep -ln
  ValidatePipelines` → only `RequestValidation.md`, a Brighter page whose one Darker sentence, at 517–518, is task 2.11's).

No defect outside ledger rows 1–37: the corpus's sync attributes on `ExecuteAsync` are row 30 (owned by 2.6a), and no Darker page prints a
`UseResiliencePipeline*` attribute yet (`grep -rn 'UseResiliencePipeline' contents/` hits only Brighter handlers), so the ADR spelling and
argument-order hazards above are guidance for 2.6a/2.9, not a published error.
