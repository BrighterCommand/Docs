# Design: Darker V5 Bump

**Spec:** 020-darker_v5_bump · **Written:** 2026-12-13 · **Requirements:** approved 2026-12-11 (`.requirements-approved`)
**Subject: feature.** All sections apply; none is N/A.

Every figure below carries the command that produced it. **Probes were run in a scratch copy of the repository under the session scratchpad; nothing in the real tree or in `../Darker` was changed.**

## 1. What the design found that the requirements did not know

The requirements were written before anyone built the V5 pin. Building it changed the plan. Each row is *said → measured*.

| # | Requirements said | Measured | Consequence |
|---|---|---|---|
| D1 | Re-pin `refs.csproj` | `tools/blockcheck/refs-v4/refs-v4.csproj` must carry the **same Darker lines**: with only `refs.csproj` changed, `blockcheck --report` stops with *"refs-v4.csproj has drifted … expected, absent: Paramore.Darker 5.0.0 … nothing was checked"* | A second file in Phase 1. `PROMPT.md`'s "`refs-v4` becomes a V5 pin?" was a misreading: `refs-v4` is the AWS V4 twin and mirrors `refs`'s Darker lines |
| D2 | "Phase 1 tooling + banners only" (README, Q1 ruling: tools first, then page repairs) | Re-pinning breaks **43 blocks on 9 pages**, all `BUILT` → `FAILED`, and no block anywhere else moved (§9, probe P1) | The pin and the repairs of those 43 blocks must land in **one PR**: a pin alone leaves `blockcheck --report` with 43 findings. The Q1 ruling (per phase) stands; the phase boundaries moved (§3) |
| D3 | "Namespaces `Policies` and `Logging` survive; only `using Paramore.Darker.AspNetCore` is plainly wrong" | Four V4 namespaces are **gone** at 5.0.0: `AspNetCore` (24 usings), `QueryLogging` (19), `Attributes` (9), `Decorators` (0 usings). `Policies` (32) and `Paramore.Darker` (103) survive (§5.2) | The repair is a four-row namespace map, not one rename |
| D4 | The issue's list of V5 changes | **`IQueryProcessor.ExecuteAsync` gained `IQueryContext queryContext = null` as its second parameter** (`ExecuteAsync(query, queryContext, cancellationToken)`; V4.1.1: `ExecuteAsync(query, cancellationToken)`). Commit `838b240`, #320. A positional `ExecuteAsync(query, cancellationToken)` is `CS1503`. 8 diagnostics in the 43 blocks | **Absent from issue #222 and the requirements.** Every `_queryProcessor.ExecuteAsync(query, ct)` on a page becomes `ExecuteAsync(query, cancellationToken: ct)`. Handler `ExecuteAsync(query, ct)` is **unchanged** (§5.1) |
| D5 | Q3 conditional: pipelines current *if* ADR 0015 and the sample agree | **Met.** `RetryableQueryAttribute`/`…Async` and `RetryableQueryDecorator[Async]` are `[Obsolete("Use UseResiliencePipelineAttribute instead …")]` at 5.0.0; `SampleMinimalApi/Program.cs:19` registers `AddResiliencePipelines(...)`; ADR 0015 §Decision calls policies the "legacy path" kept "usable together" | Pipelines ✅, policies supported-legacy, `[RetryableQuery]` ❌ obsolete. 16 blocks name `RetryableQuery` (§5.1) |
| D6 | `MissingHandlerException` etc. are not mentioned | `MissingHandlerException` and `MissingHandlerDecoratorException` are **dead at 5.0.0 and at `origin/master`**, and each sits in the corpus once (`DarkerBasicConfiguration.md:409`, `QueryPipeline.md:718`). The exception types are now `ConfigurationException`, `RoutingException`, `PipelineValidationException`, `QueryValidationException` | Two prose claims are false. What *does* happen on a missing handler at V5 is a behavioural claim: **run it, with a control** (Phase 2) |
| D7 | Q8 open: pin new packages in Phase 1? | **Decided by measurement:** all nine packages restore beside Brighter's with no conflict, 0 warnings (§9, P2) | Pin all nine in Phase 1. Q8 is closed |
| D8 | Q7: measure `--verify-list` false positives | **None.** `origin/master` equals local `master` equals `9d51a02`, 42 commits past the tag; three candidate dead names resolve dead at both refs; a live control row fails correctly (§9, P3) | Keep both refs, as ruled |
| D9 | Phase 1 adds watchlist rows | The corpus holds two of the dead names today, so `symbolcheck` fails on them until the pages are repaired | The three watchlist rows land with the **page repairs (Phase 2)**, never before |
| D10 | Five new pages nested **beneath *Darker Basic Configuration*** | That page has 1 child; the pages that the features elaborate have 2–5. Placing each feature under the page it extends is sub-topic nesting done properly (§6) | **Placement changed**, with its reasoning. No URL moves: the pages are new |
| D11 | Issue #222: "Newtonsoft.Json is gone … `JsonSerializerSettings`" | **No Darker page mentions either**: `grep -rlE 'Newtonsoft\|JsonSerializerSettings' contents/` hits only Brighter pages (`QuartzScheduler`, `Routing`, `ImplementingExternalBus`). `AddJsonQueryLogging(Action<JsonSerializerOptions>)` is called without arguments on the Darker pages | The Newtonsoft item is **a V4 → V5 note on one page** (§5.1), not a repair |
| D12 | "Brighter's 67 packages" | 79 `Paramore.Brighter*` package references (`grep -cE 'PackageReference Include="Paramore\.Brighter' tools/blockcheck/refs/refs.csproj`), already corrected in the requirements | None |
| D13 | `optioncheck` rises when Reference sections are added | `DarkerConfigurationReference.md` has **0 table rows** (`grep -c '^|'`), and `optioncheck` is pinned to Brighter's packages (`tools/optioncheck/optioncheck.csproj`), not Darker's | Unmeasured: whether a Darker options table is skipped or mis-bound. **Measured at task 3.1, before any table is written** (§8) |

## 2. Subject, audience, and the shape of the work

**Audience.** (a) A developer on Darker 4.x upgrading — needs the namespace map, the `ExecuteAsync` change and ❌/✅ pairs; (b) a new Darker user installing 5.0.0 — needs a config page that compiles; (c) the Brighter series' Darker episode, which links here.

**What a reader needs, in order:** the page they already know is correct for V5; a map from V4 names to V5 names; then the five features V5 added.

**What does not change:** the 23 pages keep their page types, headings and anchors. A page needing only a banner and a `using` gets only that (requirements constraint 4: move text, do not improve it).

## 3. Phases — one PR each (Q1 ruling)

```text
Phase 1  THE BUMP        vocabulary · both pins · 23 banners · the 43 broken blocks      → blockcheck green on the V5 pin
Phase 2  THE AUDIT       what compiles but is no longer true · watchlist · Q3 rewrite    → every behavioural claim run
Phase 3  CACHING+STREAM  DarkerCaching · DarkerStreamingQueries · 2 Reference sections   → reader value first (Q9)
Phase 4  THE REST        DarkerTelemetry · DarkerRequestScope · DarkerStartupPipelineValidation · Q4 links
Phase 5  ACCEPTANCE      the walk, ledgers, the 42-commit triage, README/CLAUDE.md at the finished state
```

Why this order: Phase 1 is the smallest change that turns the gates green on V5 (D2). Phase 2 cannot start before it because it audits against a build that is already V5. Phases 3–4 add pages; a page links only to pages that already exist when it merges (Q9 consequence), so `EFCoreQueryIntegration.md` and `QueryHandlerDependencies.md` are touched for the request-scope link **in Phase 4**, not Phase 2.

### Phase 1 — the bump (P0 items 1–4)

| Task | File | Change |
|---|---|---|
| 1.1 | `tools/pagelint.py:177` and comment `:166–172` | `APPLIES_TO = ('Brighter V10 and Darker V5', 'Brighter V10', 'Darker V5')`; "latest release is 4.1.1" → "5.0.0" |
| 1.2 | `CLAUDE.md:198,208,211,222` | the tuple, the release sentence, the worked banner, "alive in Darker 4.1.1" → "5.0.0". Then **grep `.claude/` for the claims changed** (`grep -rn '4\.1\.1\|Darker V4' .claude/`): no gate walks it |
| 1.3 | `tools/blockcheck/refs/refs.csproj:279–282` and comment `~156–168` | four V4 lines → nine V5 lines (§5.3); the comment's "42 pages" and "four packages" re-derived |
| 1.4 | `tools/blockcheck/refs-v4/refs-v4.csproj` | the **same Darker lines** — the drift check demands it (D1) |
| 1.5 | `tools/symbolcheck.py:105` | `('5.0.0', 'origin/master')` |
| 1.6 | `python3 tools/pagelint.py --fix` | retargets 23 banners. **Predicted:** `pagelint` reports exactly **23 errors** after 1.1 and 0 after `--fix` (measured: 23 errors in the scratch copy, §9 P4; the `--fix` run itself is a Phase 1 task, since it rewrites pages) |
| 1.7 | the 43 blocks on 9 pages (§5.1) | repaired per the namespace map and D4 |
| 1.8 | `tools/blockcheck/baseline.tsv`, `verdicts.tsv`, `scaffold/pages.tsv`, Darker scaffold units | re-derived **with the tool**, never by hand; the units named in the scratch run's `SCAFFOLD RULE` lines (property `builder`, `GetPeopleQuery`, … in `DarkerBasicConfigurationContext.cs`, `QueryPipelineContext.cs`, …) are re-checked, since a unit member not named by a BUILT block is a finding while the blocks are red |
| 1.9 | `tools/README.md` | rows naming the V4 pin, **in the same task as 1.3** (spec 019 friction 103: a gate change and its README row are one task) |

### Phase 2 — the audit (P0 items 5–6, P1 items 7–8, 10)

Everything in the 23 pages that compiles and is no longer true. **Each behavioural claim is run against the released 5.0.0 packages, with a control** (AC5, record in `spec/020-darker_v5_bump/probe/`).

| Item | Page(s) | What is checked |
|---|---|---|
| 2.1 | `QueryPipelinePolicies.md`, `QueryPipeline.md` | Q3: `[UseResiliencePipelineAttributeAsync]` (on `ExecuteAsync`; `[UseResiliencePipeline]` on `Execute`)/`AddResiliencePipelines` is ✅, `[RetryableQueryAttributeAsync]`/`AddPolicies` is ❌-obsolete but works. ❌/✅ pair. **Run:** the obsolete attribute still retries (control: unregistered pipeline name throws `ConfigurationException`) |
| 2.2 | `DarkerBasicConfiguration.md:409`, `QueryPipeline.md:718` | D6: what V5 throws on a missing handler and on a decorator not registered. **Run, with the registered case as control.** Rewrite to the observed behaviour |
| 2.3 | `DarkerBasicConfiguration.md:24–50` | install lines: `dotnet add package Paramore.Darker.Extensions.DependencyInjection` replaces `.AspNetCore`; **`.QueryLogging` and `.Policies` lines are deleted** (folded into core); a ❌/✅ pair for V4 readers (`CLAUDE.md` § *Version markers on code*) |
| 2.4 | `QueryObjectValidation.md` | becomes the V5 validation page: `[ValidateQuery]`, `UseDataAnnotations()`, `UseFluentValidation()` (§5.1). **Run:** invalid query throws `QueryValidationException` (control: valid query reaches the handler) |
| 2.5 | `RequestValidation.md:517–518` | the "planned but not yet shipped" paragraph is rewritten to point at `QueryObjectValidation.md` (AC7). Brighter-banner page; this one paragraph is the only body edit (requirements, out of scope) |
| 2.6 | `TestingQueryHandlers.md`, `EFCoreQueryIntegration.md:121`, `QueryHandlerDependencies.md:52` | `Paramore.Darker.Testing` (`FakeQueryProcessor`) exists at 5.0.0 — does the page reinvent it?; the "Scoped Handler Lifetime" sections are V4 statements about a sibling scope. **Rewritten only where a run shows them false**; links to the request-scope page wait for Phase 4 |
| 2.7 | `tools/symbolwatch.tsv` | three rows: `MissingHandlerException`, `MissingHandlerDecoratorException`, `SimpleInjectorHandlers`, each resolved **two ways at both refs** (§9 P3 shows the output). `LightInjectHandlers` is the matching sibling and is added with it. `AddPolicies` is **not** added: it is live at 5.0.0 (`git -C ../Darker grep -lw AddPolicies 5.0.0 -- 'src/*.cs'` → 2 files) |
| 2.8 | the 42 commits | `git -C ../Darker log --oneline 5.0.0..9d51a02`: read for behaviour a page quotes; the ledger lists those that change documented behaviour, **pages are not edited from `HEAD`** (AC11, P2 item 12) |
| 2.9 | `RetryableQuery` blocks | 16 blocks name it (`grep -c RetryableQuery` of the scratch report); the ones that teach new work move to `UseResiliencePipelineAttributeAsync` (`UseResiliencePipeline` on a sync `Execute`); ones illustrating legacy stay and are marked |

### Phase 3 — caching and streaming (P1 item 9, Q9 first tranche)

`DarkerCaching.md`, `DarkerStreamingQueries.md`, two `DarkerConfigurationReference.md` sections, SUMMARY nesting, Further Reading links **from existing pages to these two** (they exist now). **Task 3.1 runs the `optioncheck` probe** (§8) before any table is written. Samples (Q6): the survey (§7) shows `SampleMinimalApi` covers neither feature; the per-page ask goes to the maintainer **at the start of this phase**, and no page waits on the answer.

### Phase 4 — telemetry, request scope, startup validation, Brighter links (Q4)

`DarkerTelemetry.md`, `DarkerRequestScope.md`, `DarkerStartupPipelineValidation.md`; two Reference sections; the request-scope link added to `EFCoreQueryIntegration.md` and `QueryHandlerDependencies.md`; the four Q4 Further Reading links (`PolicyRetryAndCircuitBreaker.md`, `PolicyFallback.md` → `QueryPipelinePolicies.md`; `Telemetry.md` → `DarkerTelemetry.md`; `UsingTheContextBag.md` → the page that documents `IQueryContext.Bag`, §5.4). `FeatureSwitches.md` gets no link (no Darker counterpart; the one `git grep` hit is ADR 0010 line 380, a Brighter comparison).

### Phase 5 — acceptance

Walk the criteria **marked "no instrument" first** (3, 5, 6's surviving lines, 11); write the defect and friction ledgers (this document's D-table is their first input); update `README.md` and `tasks.md` header; `.accepted` is the maintainer's.

## 4. The 23 pages: banner, type, what changes

The banners are retargeted by `--fix` (Phase 1) and read by `pagelint`. Types are the pages' existing ones and **do not change** (`grep -hE '^> \*\*' contents/<page>`). "Blocks" is `grep -c '^```csharp'`; "Broke" is the number of blocks the V5 pin turned from BUILT to FAILED (§9 P1).

| Page | Type | Blocks | Broke | Repairs (phase) |
|---|---|---:|---:|---|
| `QueryPipeline.md` | How-to | 25 | 22 | `using` map; `RetryableQuery` → pipelines (2); `MissingHandlerDecoratorException` (2) |
| `DarkerBasicConfiguration.md` | How-to | 11 | 10 | install lines, `using` map, `ExecuteAsync` call sites, `AddDarker` namespace (1); troubleshooting section line 409 (2) |
| `DarkerConfigurationReference.md` | Reference | 4 | 3 | `using` map (1); 2+2 new `##` sections (3, 4) |
| `QueryPipelinePolicies.md` | How-to | 7 | 2 | `using` map (1); Q3 rewrite (2) |
| `ImplementAQueryHandler.md` | How-to | 23 | 2 | `using` map (1) |
| `EFCoreQueryIntegration.md` | How-to | 6 | 1 | `using` map (1); lifetime section (2, 4) |
| `QueryPatterns.md` | How-to | 6 | 1 | `using` map; `ExecuteAsync` call site (1) |
| `ShowMeTheCode.md` | How-to | 2 | 1 | `using` map (1) |
| `TestingQueryHandlers.md` | How-to | 3 | 1 | `ExecuteAsync(query, CancellationToken.None)` (1); `Testing` package check (2) |
| the 14 others | as banner | — | 0 | banner only (1); `QueryObjectValidation.md` rewritten in Phase 2 (2.4) |

Total broke: 22 + 10 + 3 + 2 + 2 + 1 + 1 + 1 + 1 = **43** (`python3` diff of `report-v4.txt` against `report-v5.txt`, §9 P1).

## 5. The API, resolved

State is **live** at 5.0.0, **dead** (a defect the page records), or **forthcoming** (not in the tag). Commands read the tag, not `HEAD`.

### 5.1 The V4 → V5 map the repairs use

```text
V4 (4.1.1)                                   V5 (5.0.0)                                         Command that resolved it
─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
package Paramore.Darker.AspNetCore           Paramore.Darker.Extensions.DependencyInjection     ADR 0007; NuGet
package Paramore.Darker.Policies             folded into Paramore.Darker                         ADR 0011; NuGet NU1102
package Paramore.Darker.QueryLogging         folded into Paramore.Darker                         ADR 0011
using Paramore.Darker.AspNetCore;            using Paramore.Darker.Extensions.DependencyInjection;   git grep ^namespace 5.0.0
using Paramore.Darker.QueryLogging;          using Paramore.Darker.Logging;  (+ .Logging.Attributes for [QueryLogging])
using Paramore.Darker.Attributes;            using Paramore.Darker;  (QueryHandlerAttribute)  +  .Policies.Attributes / .Logging.Attributes
using Paramore.Darker.Decorators;            using Paramore.Darker.Policies.Handlers;
using Paramore.Darker.Policies;              unchanged (namespace survives; FallbackPolicy attributes in .Policies.Attributes)
IQueryProcessor.ExecuteAsync(q, ct)          ExecuteAsync(q, queryContext = null, ct)  →  ExecuteAsync(q, cancellationToken: ct)
IQueryHandlerAsync.ExecuteAsync(q, ct)       unchanged (QueryHandlerAsync.ExecuteAsync(TQuery, CancellationToken))
[X(…)] on ExecuteAsync (any handler attr.)   [XAttributeAsync(…)]: X = QueryLogging, FallbackPolicy, RetryableQuery … ;   probe p19 (a); p9
                                               a sync attribute on ExecuteAsync throws ConfigurationException
[RetryableQuery(step)] on Execute            [Obsolete] → [UseResiliencePipeline(step, "name")]                         probe p9
[RetryableQuery(step)] on ExecuteAsync       [RetryableQueryAttributeAsync(step)] ([Obsolete])                        probe p9
                                               → [UseResiliencePipelineAttributeAsync(step: n, policy: "name")]
MissingHandlerException                      dead (0 files at 5.0.0 and origin/master)
SimpleInjector / LightInject                 packages and extension methods removed (ADR 0006)
Newtonsoft.Json query logging                System.Text.Json; AddJsonQueryLogging(Action<JsonSerializerOptions> = null)
```

`git -C ../Darker grep -hE '^namespace Paramore\.Darker[A-Za-z.]*' 4.1.1 -- 'src/*.cs'` against the same at `5.0.0` gives the V4-only namespaces `AspNetCore, Attributes, Decorators, LightInject, QueryLogging, SimpleInjector`. **Resolve before writing:** the `.Policies.Attributes` vs `.Logging.Attributes` split per attribute, by compiling the repaired block, not by the table above.

### 5.2 `using` census (the 23 pages)

`grep -lE 'Darker V4' contents/*.md | xargs grep -ohE 'using (static )?Paramore\.Darker[A-Za-z.]*;' | sort | uniq -c`: `Paramore.Darker` 103, `.Policies` 32, `.AspNetCore` 24, `.QueryLogging` 19, `.Attributes` 9, `.Builder` 2 (V5 keeps `Paramore.Darker.Builder`). Package-ID mentions: `.AspNetCore` 8 pages, `.QueryLogging` 6, `.Policies` 7.

### 5.3 The pin

Nine lines replace four, in **both** `refs.csproj` and `refs-v4.csproj`:

```xml
<PackageReference Include="Paramore.Darker" Version="5.0.0" />
<PackageReference Include="Paramore.Darker.Extensions.DependencyInjection" Version="5.0.0" />
<PackageReference Include="Paramore.Darker.Extensions.AspNetCore" Version="5.0.0" />
<PackageReference Include="Paramore.Darker.Extensions.Diagnostics" Version="5.0.0" />
<PackageReference Include="Paramore.Darker.Caching" Version="5.0.0" />
<PackageReference Include="Paramore.Darker.Validation" Version="5.0.0" />
<PackageReference Include="Paramore.Darker.Validation.DataAnnotations" Version="5.0.0" />
<PackageReference Include="Paramore.Darker.Validation.FluentValidation" Version="5.0.0" />
<PackageReference Include="Paramore.Darker.Testing" Version="5.0.0" />
```

`Paramore.Darker.Policies.Constants` and `Paramore.Darker.Builder` stay "a namespace and a type, not packages", as the file's comment already says.

### 5.4 The new features — names resolved at 5.0.0

| Feature | Names resolved (all **live**) | Command / source |
|---|---|---|
| Caching | `AddCaching(this IDarkerHandlerBuilder)` and an overload; `CacheableQueryAttribute(int step, int expirationSeconds)`, `CacheableQueryAttributeAsync`; `CacheableQueryAttribute.CacheTag` (const `"Paramore.Darker.Caching.Tag"`); `ICacheKeyGenerator`; `IAmCacheable`; `CachingOptions.KeyGenerator`; `DefaultCacheKeyGenerator`; namespace `Paramore.Darker.Caching`. Backed by `HybridCache` (`services.AddHybridCache()`); eviction is `HybridCache.RemoveByTagAsync` / `RemoveAsync` (`Microsoft.Extensions.Caching.Hybrid`). `CacheTagHelper` is `internal` and `CacheOutcome` is returned by no API — neither is a name a reader uses (probe p14) | `git show 5.0.0:src/Paramore.Darker.Caching/*`; ADR 0021; the package's `README.md` quick start |
| Streaming | `IStreamQuery<out TResult> : IQuery<TResult>` (`TResult` is the **item** type); `IStreamQueryHandler<TQuery,TResult>`; `StreamQueryHandler<TQuery,TResult>.ExecuteAsync(TQuery, CancellationToken)` returning `IAsyncEnumerable<TResult>`; `IQueryProcessor.ExecuteStream<TResult>(IStreamQuery<TResult>, IQueryContext = null, CancellationToken = default)`; `StreamQueryHandlerAttribute`; `StreamQueryLoggingAttribute(int step)` (`Paramore.Darker.Logging.Attributes`) → `StreamQueryLoggingDecorator<,>` (`Paramore.Darker.Logging.Handlers`); `UseResiliencePipelineStreamAttribute(int step, string policy)` (`Paramore.Darker.Policies.Attributes`) → `UseResiliencePipelineStreamHandler<,>` (`Paramore.Darker.Policies.Handlers`) — no `…AttributeAsync` twins, and no package call registers either decorator: a reader calls `IDarkerHandlerBuilder.RegisterDecorator(Type)`, which returns `IQueryProcessorExtensionBuilder` (probe p15 (c)) | `git grep` of `src/Paramore.Darker/*.cs` at 5.0.0; ADR 0019; probes p8, p15 |
| Telemetry | `AddDarkerInstrumentation(this TracerProviderBuilder)`, `AddDarkerInstrumentation(this MeterProviderBuilder, …)` in `Paramore.Darker.Extensions.Diagnostics`; `QueryDbSpanAttribute[Async]` in `Paramore.Darker.Observability.Attributes`; `IAmADarkerTracer` | `git show 5.0.0:src/Paramore.Darker.Extensions.Diagnostics/*`; ADR 0017, 0018 |
| Request scope | `AddDarkerRequestScope(this IServiceCollection, ScopeAffinity affinity = ScopeAffinity.JoinAmbient)` in `Paramore.Darker.Extensions.AspNetCore`; `ScopeAffinity.{AlwaysNew, JoinAmbient}`; `DarkerOptions.DefaultScopeAffinity` (default `AlwaysNew`); `DarkerOptions.HandlerLifetime`; `AddDarkerScopeProvider<TProvider>(affinity)` | `git grep` of `src/Paramore.Darker.Extensions.*` at 5.0.0; `release_notes.md` spec 015; ADR 0023/0024/0026 |
| Startup validation | `ValidatePipelines(this IDarkerHandlerBuilder, bool throwOnError = true)`; `PipelineValidationException`; `ValidateAll(this IServiceProvider)` returning `PipelineValidationResult`; `DarkerPipelineValidationOptions.ThrowOnError` ("the last call sets it") | `git show 5.0.0:src/Paramore.Darker.Extensions.DependencyInjection/PipelineValidationExtensions.cs`; ADR 0025; release notes spec 016 |
| Validation | `ValidateQueryAttribute(int step)`, `…Async`; `UseDataAnnotations()`, `UseFluentValidation()`; `QueryValidationException`; `Paramore.Darker.Validation[.DataAnnotations\|.FluentValidation]` | ADR 0020; `git show 5.0.0:src/Paramore.Darker.Validation/*` |
| Context bag (Q4 link target) | `IQueryContext.Bag` (`IDictionary<string, object>`) — **no Darker page documents it** (`grep -rn 'Bag' contents/Query*.md contents/Darker*.md` is empty) | `git show 5.0.0:src/Paramore.Darker/IQueryContext.cs` |

**Forthcoming (not in the tag, not to be written):** `IQueryContext` carrying the caller's `CancellationToken` (commits `8424643`, `7e2dcae` after 5.0.0) — present in the working tree and **absent from 5.0.0**. Pages must not mention it (`git -C ../Darker show 5.0.0:src/Paramore.Darker/IQueryContext.cs | grep -c Cancellation` → 0).

**Dead:** `MissingHandlerException`, `MissingHandlerDecoratorException`, `DarkerContextBag`, `HandlerSettings`, `NewtonsoftJsonSerializer`, `LightInjectHandlers`, `SimpleInjectorHandlers` — each 0 at 5.0.0 and at `master` (`for n in …; do git -C ../Darker grep -lw "$n" 5.0.0 -- 'src/*.cs' | wc -l; done`). Corpus mentions: only the first two (D6).

## 6. SUMMARY.md — before, after, and which nesting

**Before** (`sed -n 143,162p SUMMARY.md`):

```markdown
## Darker

* [Darker Basic Configuration](/contents/DarkerBasicConfiguration.md)
  * [Darker Configuration Reference](/contents/DarkerConfigurationReference.md)
* [Queries and Query Objects](/contents/QueriesAndQueryObjects.md)
  * [Query Result Types](/contents/QueryResultTypes.md)
  * [Query Object Validation](/contents/QueryObjectValidation.md)
* [How to Implement a Query Handler](/contents/ImplementAQueryHandler.md)
  * [Query Handler Dependencies](/contents/QueryHandlerDependencies.md)
  * [Testing Query Handlers](/contents/TestingQueryHandlers.md)
* [Query Pipeline and Decorators](/contents/QueryPipeline.md)
  * [Query Pipeline Policies](/contents/QueryPipelinePolicies.md)
  * [Darker and Brighter Pipelines](/contents/DarkerAndBrighterPipelines.md)
* [Query Patterns](/contents/QueryPatterns.md) …
```

**After** (additions marked `+`):

```markdown
* [Darker Basic Configuration](/contents/DarkerBasicConfiguration.md)
  * [Darker Configuration Reference](/contents/DarkerConfigurationReference.md)
+ * [Validating Darker Pipelines at Startup](/contents/DarkerStartupPipelineValidation.md)
* [Queries and Query Objects](/contents/QueriesAndQueryObjects.md)
  * [Query Result Types](/contents/QueryResultTypes.md)
  * [Query Object Validation](/contents/QueryObjectValidation.md)
+ * [Streaming Queries](/contents/DarkerStreamingQueries.md)
* [How to Implement a Query Handler](/contents/ImplementAQueryHandler.md)
  * [Query Handler Dependencies](/contents/QueryHandlerDependencies.md)
  * [Testing Query Handlers](/contents/TestingQueryHandlers.md)
+ * [Sharing the Request Scope with Darker](/contents/DarkerRequestScope.md)
* [Query Pipeline and Decorators](/contents/QueryPipeline.md)
  * [Query Pipeline Policies](/contents/QueryPipelinePolicies.md)
  * [Darker and Brighter Pipelines](/contents/DarkerAndBrighterPipelines.md)
+ * [Caching Query Results](/contents/DarkerCaching.md)
+ * [Darker Telemetry](/contents/DarkerTelemetry.md)
```

**Which nesting: sub-topic** (`CLAUDE.md` § *The two kinds of nesting*). Each page is detail under the page it elaborates: streaming extends the query/result model; caching and telemetry are decorators; request scope is handler lifetime; startup validation is host configuration. **This is not family nesting and needs no parent page.** Rule 3 of that section — "do not nest peers a reader chooses between exactly once" — does not apply: these five are not alternatives to one another. It changes the requirements' placement (D10, all five under *Darker Basic Configuration*): that page would have carried six children against the others' two to five, and a reader looking for "how do I cache?" looks in the pipeline.

**Redirect cost: none.** Nesting moves the published URL of a page that already existed; these are new. Existing entries do not move, so `.gitbook.yaml` gains no entry and `python3 tools/urlmap.py --redirects` prints none. `tools/urlmap.py`'s depth limit: new paths are 3 segments (`darker/<parent>/<page>`), against `MAX_URL_SEGMENTS = 4` (`grep -n MAX_URL_SEGMENTS tools/urlmap.py`). `MAX_TOP_LEVEL_ENTRIES` (20) is untouched: nothing is added at top level.

## 7. Samples (Q6 — survey done, ask deferred to phase start)

`git -C ../Darker ls-tree -r --name-only 5.0.0 samples | grep -v '/obj/\|/bin/'`: two samples, `SampleMinimalApi` (50-line `Program.cs`) and `SampleMauiTestApp`.

| Feature | In `SampleMinimalApi/Program.cs` at 5.0.0? | Evidence |
|---|---|---|
| Request scope | **yes** — `AddDarkerRequestScope()`, Scoped handlers, a `/request-scope` endpoint that compares `DbContext` ids | lines 12–16, 39–40 |
| Startup validation | **yes** — `.ValidatePipelines()` | line 20 |
| Resilience pipelines | **yes** — `.AddResiliencePipelines(DarkerSettings.ConfigureResiliencePipelines())` | line 19 |
| JSON query logging | **yes** — `.AddJsonQueryLogging()` | line 18 |
| Caching | no | `grep -nE 'Cacheable\|AddCaching' Program.cs` → none |
| Streaming | no | `grep -nE 'Stream' Program.cs` → none |
| Telemetry | no | no `AddDarkerInstrumentation` |
| Validation | no | no `ValidateQuery` |

So `DarkerRequestScope.md` and `DarkerStartupPipelineValidation.md` link to the sample as it is; `DarkerCaching.md`, `DarkerStreamingQueries.md` and `DarkerTelemetry.md` have a gap. **The ask to the maintainer is made per page, at the start of the phase that writes it, with this survey attached**, and no page waits (Q6). Inline code on a gapped page is compiled against the released packages either way.

## 8. The outline, file by file

All new pages are **How-to** and take the `## Step N:` shape (`CLAUDE.md` § *File Organization Pattern*; the ruling covers pages written from 2026-09-06). Step headings name what that step does, so they satisfy heading qualification on their own terms. `## Further Reading` is the unqualified navigation heading; every page ends with it. Banners carry `Prerequisites` that are real internal links. Opening sentences are ≤ 200 characters rendered (the five proposed below measure 142, 164, 164, 171 and 169 as typed), end in a full stop, and are **verified at writing** by `pagelint` rule 7 (they are proposals, and the description front matter is derived from them verbatim).

### 8.1 `contents/DarkerCaching.md` — How-to, ~190 lines (Phase 3)

Type: How-to — the reader's goal is "cache this query's result"; why it works as it does is ADR 0021, linked.

*Banner:*

```markdown
> **How-to** · Applies to **Darker V5** · Prerequisites: [Darker Basic Configuration](/contents/DarkerBasicConfiguration.md)
```

*Opening sentence:* "Darker caches a query's result with `[CacheableQueryAttributeAsync]`, so a repeated query is answered from a `HybridCache` without running the handler."

| Heading | Content | Code (source) |
|---|---|---|
| `## Step 1: Add Darker Caching` | package `Paramore.Darker.Caching`; `AddCaching()` on the `AddDarker` chain | `Caching/README.md` quick start, rebuilt |
| `## Step 2: Register a HybridCache` | `services.AddHybridCache()` (or a FusionCache `HybridCache`) — Darker does not choose the backing cache | package README |
| `## Step 3: Mark a Handler Cacheable` | `[CacheableQueryAttributeAsync(step: 1, expirationSeconds: 300)]` on `ExecuteAsync` (named arguments; `[CacheableQueryAsync]` is `CS0246`), `[CacheableQuery(…)]` on a sync `Execute` — the wrong kind throws `ConfigurationException`; step ordering relative to other decorators | `CacheableQueryAttribute*.cs` |
| `## Step 4: Choose the Cache Key` | the default key generator; `ICacheKeyGenerator` via `CachingOptions.KeyGenerator`; `IAmCacheable` | `DefaultCacheKeyGenerator.cs`, `CachingOptions.cs` |
| `## Step 5: Evict a Cache Entry by Tag` | `CacheableQueryAttribute.CacheTag` in the context `Bag`, then `HybridCache.RemoveByTagAsync`; the tag applies only on the call that fills the entry | ADR 0021; probe p14 (c) |
| `## Step 6: Confirm a Cache Hit` | the handler runs only on a miss (a log line in the handler, p14 (a)); the span attribute `paramore.darker.cache.outcome` (`hit`/`miss`), present only when a tracer is registered — no API returns `CacheOutcome`, and the counters are Phase 4's page | ADR 0021/0018; probe p14 (a), (g) |
| `## Further Reading` | `[Query Pipeline and Decorators]`, `[Darker Configuration Reference]`, ADR 0021 (source path form), `[Darker Telemetry]` — **link only if it already exists when this merges (Phase 3: no)** | — |

**Behaviour to run, with controls (AC5):** a hit does not run the handler (control: first call runs it; a different key misses); expiry (control: within the window hits, after misses); tag eviction (control: an untagged entry survives). Cross-links: Glossary term *decorator* (existing); define *cache hit* inline.

### 8.2 `contents/DarkerStreamingQueries.md` — How-to, ~170 lines (Phase 3)

Type: How-to — "return a sequence the caller reads as it arrives".

*Banner:* `> **How-to** · Applies to **Darker V5** · Prerequisites: [Queries and Query Objects](/contents/QueriesAndQueryObjects.md)`

*Opening sentence:* "Darker streams a query's results through `IStreamQuery<TResult>` and `ExecuteStream`, so a caller reads each item as it arrives instead of waiting for a whole list."

`## Step 1: Define a Stream Query` (`IStreamQuery<out TResult>` — **`TResult` is the item type**, ADR 0019; an `IQuery<IEnumerable<T>>` is not a stream — it goes through `ExecuteAsync` whole, and an `IStreamQuery` passed to `ExecuteAsync` throws `ConfigurationException`, p15 (f)) · `## Step 2: Write a Stream Query Handler` (`StreamQueryHandler<TQuery,TResult>`, `IAsyncEnumerable<TResult> ExecuteAsync(TQuery, [EnumeratorCancellation] CancellationToken)`; the handler **passes its token on**, because `ExecuteStream` does not check it between items, p15 (b4)) · `## Step 3: Register the Handler` (`AddHandlersFromAssemblies` finds a public concrete stream handler, through the base class or the bare `IStreamQueryHandler<,>`; `AddStreamHandlers(r => r.Register<TQuery,TResult,THandler>())` is the explicit form; a missing handler throws `ConfigurationException` at the first `MoveNextAsync`, not at the call, and `ValidatePipelines()` does not report it — p8) · `## Step 4: Execute the Stream` (`await foreach (var item in processor.ExecuteStream(query, cancellationToken: ct))` or `.WithCancellation(ct)`; the positional token is `CS1503`, D4; nothing runs until the first `MoveNextAsync`; an exception arrives at the `MoveNextAsync` that reaches it, unwrapped; cancelling the token throws `OperationCanceledException` at the next read — p15 (a), (b)) · `## Step 5: Decorate a Stream` (`[StreamQueryLogging(step)]`, `[UseResiliencePipelineStream(step, policy)]`, each with `RegisterDecorator(typeof(StreamQueryLoggingDecorator<,>))` / `RegisterDecorator(typeof(UseResiliencePipelineStreamHandler<,>))`, since no package registers them; the resilience pipeline covers establishment and the first item — a failure before item 1 is retried, one after it is not; wrong-kind attributes compile and throw at the first `MoveNextAsync`; `ValidatePipelines()` reports wrong-kind and unregistered stream decorators, not an unknown pipeline name — p15 (c), (d)) · `## Further Reading`.

**Run, with controls:** an exception thrown mid-stream surfaces at the `MoveNext` that hit it, not at `ExecuteStream` (control: an exception thrown before the first item); cancelling the token stops enumeration **when the handler passes the token on** (control: an uncancelled token enumerates fully; a handler that ignores its token delivers every item — p15 (b4)). **Do not describe caller-cancellation recording on the span: it changed after 5.0.0 (§5.4 forthcoming).**

### 8.3 `contents/DarkerTelemetry.md` — How-to, ~150 lines (Phase 4)

*Banner:* `> **How-to** · Applies to **Darker V5** · Prerequisites: [Query Pipeline and Decorators](/contents/QueryPipeline.md)`

*Opening sentence:* "Darker records a trace span for every query and metrics derived from those spans, which you export by adding `AddDarkerInstrumentation` to your OpenTelemetry setup."

`## Step 1: Add Darker Instrumentation` (package `Paramore.Darker.Extensions.Diagnostics`; both `AddDarkerInstrumentation` overloads) · `## Step 2: Export Query Traces` · `## Step 3: Export Query Metrics` · `## Step 4: Add a Database Span to a Handler` (`[QueryDbSpanAttributeAsync]`, ADR 0017) · `## Step 5: Read a Darker Span` (span name and tags **read from ADR 0017/0018 and verified by a run with an in-memory exporter**, since attribute names are the claim a reader copies) · `## Further Reading` (`Telemetry.md`, the Brighter page, which Phase 4 links back to this one). Page name begins `Darker…` because `Telemetry.md` is Brighter's (a file name that collides in meaning, not in path).

### 8.4 `contents/DarkerRequestScope.md` — How-to, ~150 lines (Phase 4)

*Banner:* `> **How-to** · Applies to **Darker V5** · Prerequisites: [How to Implement a Query Handler](/contents/ImplementAQueryHandler.md), [Query Handler Dependencies](/contents/QueryHandlerDependencies.md)`

*Opening sentence:* "Darker handlers share the Scoped services of an ASP.NET Core request, such as an EF Core `DbContext`, when you register Scoped handlers and call `AddDarkerRequestScope()`."

`## Step 1: Understand Why a Handler Gets Its Own DbContext` (a Scoped `QueryProcessor` gets a **sibling** scope; README text from the tag) · `## Step 2: Add the Request Scope Package` (`Paramore.Darker.Extensions.AspNetCore`) · `## Step 3: Register the Request Scope Before the Chain` (`AddDarkerRequestScope()` **before** `AddDarker`, so `ValidatePipelines()` sees it; Scoped `HandlerLifetime`) · `## Step 4: Run Concurrent Queries Safely` (`ScopeAffinity.AlwaysNew`; EF Core rejects concurrent use) · `## Step 5: Share the Scope with Brighter` (`AddBrighterRequestScope()`, independent opt-ins) · `## Further Reading`. Sample: `SampleMinimalApi/Program.cs` lines 12–16 and `/request-scope`. **Run, with a control:** same `DbContext` instance inside the handler as in the endpoint (control: without `AddDarkerRequestScope()` the ids differ — the sample's own comment claims it; this page re-measures it).

### 8.5 `contents/DarkerStartupPipelineValidation.md` — How-to, ~120 lines (Phase 4)

*Banner:* `> **How-to** · Applies to **Darker V5** · Prerequisites: [Darker Basic Configuration](/contents/DarkerBasicConfiguration.md)`

*Opening sentence:* "`ValidatePipelines()` makes Darker check every registered handler and its decorators when the host starts, and report all problems at once instead of on the first query."

`## Step 1: Add ValidatePipelines to the Darker Chain` (last on the chain; `throwOnError`) · `## Step 2: Read a Validation Failure` (`PipelineValidationException`; one run with a deliberately unregistered decorator) · `## Step 3: Validate Without Stopping the Host` (`throwOnError: false`; `ValidateAll(IServiceProvider)`) · `## Step 4: Keep Handlers Public` (**an internal handler registered explicitly runs, but fails validation**, release notes spec 016) · `## Further Reading`. Replaces the false V4 claim D6 (`MissingHandlerDecoratorException`). Cross-link the Brighter page for the same feature: `grep -rln 'ValidatePipelines' contents/` finds `PipelineValidation.md`.

### 8.6 `contents/DarkerConfigurationReference.md` — Reference, +4 `##` sections (Phases 3, 4)

Existing `##`: *Darker Query Processor Lifetime*, *Darker Handler Registration Strategies*. Added, qualified: `## Darker Caching Options` (`CachingOptions`, `expirationSeconds`, the tag key) · `## Darker Request Scope Options` (`ScopeAffinity`, `DefaultScopeAffinity`, `HandlerLifetime`) · `## Darker Pipeline Validation Options` (`throwOnError`) · `## Darker Telemetry Options` (instrumentation overloads). Streaming has no option of its own and gets none. **Reference vs How-to:** five How-to pages share one Reference page by design (requirements § Deliverables); no new Explanation — the *why* is the ADRs, linked in each page's *Further Reading*.

### 8.7 Glossary and BasicConcepts

`Glossary.md` and `BasicConcepts.md` carry a Darker V4 banner and no code. Phase 1 retargets the banner. Phase 4 adds Glossary entries only for terms the new pages introduce and no existing entry defines: *Request scope*, *Hybrid cache*, *Stream query* (`grep -n -iE 'request scope\|hybrid\|stream query' contents/Glossary.md` first; edit nothing already defined).

## 9. Probes — method, controls, output

All run in `/private/tmp/claude-501/s/314971292543/scratchpad/` against a copy of the repo (`rsync` excluding `.git`, `bin`, `obj`, `spec`); **`../Darker` was read with `git show`/`git grep` only**.

### P1 — what the V5 pin breaks

**Method.** Copy; replace the four V4 Darker lines in `refs.csproj` and `refs-v4.csproj` with the nine V5 lines; `dotnet build` both; `python3 tools/blockcheck.py --report` to a file; diff against `--report` on the unmodified repo, keyed by (page, ordinal).

| | Output |
|---|---|
| Unmodified | `997 blocks: 893 BUILT, 75 FAILED, 29 SKIPPED`; 969 built / 103 failing on the main pin |
| V5 pin | 969 blocks, **823 built**, **146 failing** (+43); v4 pin 28 built, 0 failing |
| Diff | `Counter({('BUILT','FAILED'): 43})` — **no other transition** |
| By page | `QueryPipeline` 22 · `DarkerBasicConfiguration` 10 · `DarkerConfigurationReference` 3 · `QueryPipelinePolicies` 2 · `ImplementAQueryHandler` 2 · `EFCoreQueryIntegration` 1 · `QueryPatterns` 1 · `ShowMeTheCode` 1 · `TestingQueryHandlers` 1 |

**Controls.** *Should move:* the 43 are all on pages with a Darker V4 banner. *Should not move:* 954 other blocks, 0 changed — including every Brighter block, so the pin does not disturb Brighter's restore. *Instrument can fail:* with only `refs.csproj` edited the gate exits "nothing was checked" (D1), not green.

**First-compile diagnostics of the 43 blocks** (`python3 tools/blockcheck.py --explain <ids>`): `CS0234 …'AspNetCore' does not exist in namespace 'Paramore.Darker'` ×42; `CS0234 'QueryLogging'` ×30; `CS1061 'IServiceCollection' does not contain 'AddDarker'` ×22; `CS0234 'Attributes'` ×18; `CS0246 RetryableQuery`/`RetryableQueryAttribute` ×16 each; `CS0246 QueryLogging`/`QueryLoggingAttribute` ×11 each; `CS0246 FallbackPolicy`/`FallbackPolicyAttribute` ×9 each; `CS1503 Argument 2: cannot convert from CancellationToken to IQueryContext` ×8.

### P2 — does the V5 package set restore beside Brighter's? (decides Q8)

**Method.** `refs.csproj` with the four V4 lines replaced by the nine V5 lines; `dotnet restore`, `dotnet build -c Release`; read `obj/project.assets.json`. **Control:** the same file with `Paramore.Darker.Policies 5.0.0` instead.

| | Output |
|---|---|
| V5 set | `Restored … refs.csproj`; `Build succeeded. 0 Warning(s)`; 323 DLLs in `bin/Release/net9.0`, containing `Microsoft.Extensions.Caching.Hybrid.dll` and nine `Paramore.Darker*.dll`; 708 package entries |
| Control | `error NU1102: Unable to find package Paramore.Darker.Policies with version (>= 5.0.0) … Nearest version: 4.1.1` |

### P3 — does `symbolcheck --verify-list` resolve a Darker row at both refs? (decides Q7)

**Method.** In the copy, `symbolcheck.py:105` → `('5.0.0', 'origin/master')`; append four rows to `symbolwatch.tsv`; run `--verify-list` and the gate. **Control:** a row for a **live** name.

| Row | Result |
|---|---|
| `MissingHandlerException` | `DEAD  0 at 5.0.0, 0 at origin/master` |
| `MissingHandlerDecoratorException` | `DEAD  0 at 5.0.0, 0 at origin/master` |
| `SimpleInjectorHandlers` | `DEAD  0 at 5.0.0, 0 at origin/master` |
| `AddDarker` (control) | `LIVE  1 at 5.0.0, 1 at origin/master` — **fails as it should** |
| Gate | `MissingHandlerException — 1 site … DarkerBasicConfiguration.md:409`; `MissingHandlerDecoratorException — 1 site … QueryPipeline.md:718` |

The gate finding is why the rows wait for the pages (D9). `git -C ../Darker rev-list --count master..origin/master` → 0: the two refs are the same commit (`9d51a02`), 42 past the tag.

### P4 — does bumping `APPLIES_TO` surface the banners, and does `--plant` survive?

**Method.** In the copy, `APPLIES_TO = ('Brighter V10 and Darker V5', …, 'Darker V5')`; `pagelint`; `pagelint --plant`. Result: **`23 errors`**, all banners (before: `0 errors`); `9 of 9 plants behave`. `pagelint --fix` was **not run** here (the session's permission rule refuses it, including in a scratch copy); it is Phase 1 task 1.6, and the documented behaviour is `CLAUDE.md` § *Enforcement*.

### Probes still to run, named so they are not discovered later

| # | Question | When | Method and control |
|---|---|---|---|
| P5 | Does `optioncheck` skip or mis-bind a Darker options table? (D13) | task 3.1, before any table | write a scratch page in the copy with a Darker options table; `dotnet run --project tools/optioncheck -- <page>`. **Control:** the same table shape with a known Brighter option, which must bind. If it mis-binds, Reference sections use prose and a list, not a table |
| P6 | What V5 throws on a missing handler / decorator | Phase 2 item 2.2 | scratch project against the 5.0.0 packages; registered handler is the control |
| P7 | Which of `Policies.Attributes` / `Logging.Attributes` each repaired attribute needs | Phase 1 task 1.7 | compile each repaired block; the compiler decides |
| P8 | Does `AddHandlersFromAssemblies` register stream handlers? | Phase 3 | scratch project; a stream handler and a non-handler class as controls |

## 10. Gates — which move, which do not, and why

`tools/README.md` has the expected numbers and each gate's corpus. Today (this session, `master` `0860a3c`): linkcheck 170 / 0 · pagelint 0 errors / 89 warnings / 162 pages · `--plant` 9 of 9 · blockcheck `--report` 997 / 893 / 75 / 29, 0 findings, baseline 893 · symbolcheck 25 entries / 14 silenced · versioncheck 0 of 18 · optioncheck 0 / 59 / 538 · urlmap 161 / 77 / `--verify` 161 · shape 12 sections, deepest 4 of 4.

| Gate | After Phase 1 | After Phase 2 | After Phase 3 | After Phase 4 | Cause |
|---|---|---|---|---|---|
| linkcheck | 170 / 0 | 170 / 0 | **172** / 0 | **175** / 0 | `tools/` and `contents/` are in its walk; new pages add files, Phase 1 and 2 add none. `spec/` is not in scope |
| pagelint errors | **0** (23 → 0 via `--fix`) | 0 | 0 | 0 | the bump fires 23 first (P4) |
| pagelint pages | 162 | 162 | **164** | **167** | +2, +3 pages |
| pagelint warnings | **≤ 89** (repairs add `using`s, never remove one) | ≤ 89 | ≤ 89 + new blocks without usings: **target 0 new** (new pages carry full `using`s) | same | `--changed` makes them errors on touched blocks |
| `--plant` | 9 of 9 | 9 of 9 | 9 of 9 | 9 of 9 | no rule changes |
| blockcheck | **997 / 893 / 75 / 29**, 0 findings, baseline 893 (**unchanged**: all 43 repaired, no block added) | same, unless 2.x adds or removes blocks — then the new numbers are stated per task | **+N built** (N = new page blocks, each BUILT, baseline +N) | same | the pin moves 43 to FAILED (P1), the repairs return them; `baseline.tsv` re-derived by the tool |
| symbolcheck | 25 / 14 | **28 entries** (+3 or +4 rows; 14 silenced unchanged) | 28 | 28 | rows land with the page repairs (D9) |
| versioncheck | **0 of 18, unchanged** | same | same | same | it scans only `TUTORIAL_PAGES` for `Paramore.Brighter*` (`sed -n 1,30p tools/versioncheck.py`); **no Darker page is in scope — "none" is a prediction** |
| optioncheck | 0 / 59 / 538 | same | **59 / 538 or more** — see P5 | same or more | Darker tables are outside its authority; measured at 3.1 |
| urlmap `--verify` | 161 agree | 161 agree | prediction **163**; `--verify` **disagrees by 2 until published** | **166**; disagrees by 5 until published | `--verify` compares the live sitemap; agrees again after merge and publish |
| shape / redirects | 0 / 0 (77 entries) | same | same | same | nesting depth 3; no redirect needed |

**A number that moves and was not predicted is a finding**, and is recorded before it is fixed (the defect ledger, as spec 019's rows 3–8 were).

## 11. Traceability to the approved acceptance criteria

| AC | Closed by | Instrument is run when |
|---|---|---|
| 1 no Darker V4 | 1.1, 1.2, 1.6 | after Phase 1; `grep -rlE 'Darker V4' contents/ tools/ CLAUDE.md \| wc -l` = 0 (**25 today**: 23 pages + `tools/pagelint.py` + `CLAUDE.md`) |
| 2 pin is V5 and builds | 1.3, 1.4, 1.8 | Phase 1; `blockcheck --report` 0 findings |
| 3 no V4 package as current | 2.3 and the page repairs | Phase 2; the ❌ marking is read by the maintainer |
| 4 watchlist | 2.7 | Phase 2 |
| 5 behaviour run, with a control | P5–P8 and per-page runs | Phases 2–4; record in `spec/020-darker_v5_bump/probe/` |
| 6 vocabulary agrees | 1.1, 1.2 | Phase 1 |
| 7 stale paragraph gone | 2.5 | Phase 2 |
| 8 links and nav | every phase | each; `urlmap` prediction mode before merge, `--verify` after |
| 9 gates moved as predicted | §10 | each phase |
| 10 every V5 feature has a page | 3, 4 | Phase 4 end |
| 11 42 commits triaged | 2.8 | Phase 2, re-read at acceptance |

## 12. Risks the design cannot remove

- **43 is the *compiler's* count of broken blocks, not the count of false statements.** Prose that mentions `[RetryableQuery]`, install steps or V4 exceptions compiles nowhere. Phase 2 exists for that, and its list (2.1–2.9) is built from greps, so a page it did not grep is a page it did not read. AC3's ❌-marking and AC6's surviving lines are read by the maintainer.
- **The `SCAFFOLD RULE` lines are consequences of the 43, not extra breakage:** a scaffold unit that supplies types the page's blocks name reports "named by no BUILT block" while the blocks are red. They clear when the blocks are repaired; re-check at task 1.8 (`grep -c 'SCAFFOLD RULE'` of the V5 scratch report is **57**; of the unmodified report, 0).
- **Q6 can yield "no sample" for three pages.** Then those pages carry inline code compiled against the 5.0.0 packages and no sample link; AC10 is a file-exists-and-nested check and does not inspect that.
- **The 42 post-release commits include behaviour the next release changes** (stream cancellation recording, `IQueryContext` token, a fallback-cancellation fix, null logger factory). Pages written from the tag are correct for 5.0.0 and will be stale at the next release; the ledger names the pages most exposed (`DarkerStreamingQueries.md`, `DarkerTelemetry.md`).
