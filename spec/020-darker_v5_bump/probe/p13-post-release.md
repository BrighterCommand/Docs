# P13 — the commits on Darker `master` after the 5.0.0 release

**Task:** 2.14 (AC11; obligation 9). **Run:** 2026-12-22, read-only git against `../Darker` (`log`, `show`, `diff`,
`rev-list`, `merge-base`, `branch --show-current`, `tag --list`); nothing built, nothing in `../Darker` touched (its two pre-existing
local changes are not ours). Pages read at `753c932`.

Pages document the tag. This list is the one place `origin/master` is read, and every row in it is **forthcoming**: not in the
released 5.0.0 packages, so no page describes it and no page's claim about 5.0.0 moves because of it.

## The range, and why it is `origin/master`, not `HEAD`

| Command | Result |
|---|---|
| `git -C ../Darker rev-parse --short 5.0.0^{commit} origin/master` | `1c259a2` (2026-11-30), `9d51a02` (2026-12-08) |
| `git -C ../Darker log --oneline 5.0.0..origin/master \| wc -l` (method 1) | **42** |
| `git -C ../Darker rev-list --count 5.0.0..origin/master` (method 2) | **42** |
| `git -C ../Darker rev-list --count 5.0.0..HEAD` | **66** |
| `git -C ../Darker branch --show-current` | `feature/435-pin_test_logging` (`HEAD` = `a0be430`) |
| `git -C ../Darker rev-list --count origin/master..HEAD` / `HEAD..origin/master` | 24 / 0 |
| `git -C ../Darker tag --list '5.*'` | `5.0.0`, `5.0.0-preview1` — **no release after 5.0.0**, so the scope is unchanged |

66 = 42 + 24: the local checkout sits on a feature branch that contains all of `origin/master` plus 24 unmerged commits. 66 measures
that branch, not `master`; `master` is **42** past the tag. Every command in this file names `origin/master` explicitly.
`git rev-list --merges --count 5.0.0..origin/master` → 7 of the 42 are merges.

## Method

For each of the 42: `git -C ../Darker show --stat --format='%h %s' <sha>` (merges with `-m --first-parent`), then the diff of any
file under `src/` read in full. Classified:

- **(a)** changes behaviour or public API in `src/`
- **(b)** no behaviour or public-API change: docs, ADRs, bugfix records, tests, test-project nullable settings, one internal `src/`
  refactor whose message and diff both say *no behaviour change*, and the 7 merges (`git show --cc --format= <merge> | wc -l` → 0
  for every one: each is a clean merge that only delivers commits listed here)
- **(c)** dependency bumps — `git diff 5.0.0 origin/master -- '*.csproj' '*.props' '*.targets' global.json` changes nothing but 11
  `<Nullable>enable</Nullable>` lines, so there are none

The public surface was cross-checked as a whole by `git diff 5.0.0 origin/master -- src/`, filtered to `public`/`protected` and
interface-member lines: the only members that are **new** are `IQueryContext.CallerCancellationToken`,
`QueryContext.CallerCancellationToken`, `IAmADarkerTracer.AddCancellationToSpan`, `DarkerTracer.AddCancellationToSpan` and
`DarkerSemanticConventions.CancelledEvent`. Every other changed public line is a nullability annotation (`T` → `T?`, `= null!`).

**"A page quotes this"** is decided over the 23 Darker pages — the pages whose banner names Darker V5
(`grep -lE '^> \*\*[A-Za-z-]+\*\* · Applies to \*\*[^*]*Darker V5' contents/*.md | wc -l` → 23; a Python `re.search` of the same
pattern over `contents/*.md` → 23) — by `grep -nE <pattern>` over those pages, with a Python `re.search` per line as method 2. Both
agree on every line count below, and every hit was read.

| Pattern (the changed name or behaviour) | Lines on Darker pages | What the hits are |
|---|---|---|
| `CallerCancellationToken` | 0 | — |
| `AddCancellationToSpan` | 0 | — |
| `IAmADarkerTracer\|DarkerTracer` | 0 | — |
| `paramore\.darker\.cancelled\|CancelledEvent` | 1 | `CQRSWithBrighterAndDarker.md:984`, `OrderCancelledEvent` — a domain-event naming example, not the span event |
| `StreamQueryLoggingDecorator\|cancelled after\|completed; ` | 0 | — |
| `ExecuteStream\|IStreamQuery\|StreamQueryHandler` | 1 | `CQRSWithBrighterAndDarker.md:238` names streaming as a 5.0.0 feature; says nothing about cancellation |
| `OperationCanceled\|TaskCanceled` | 1 | `QueryPipelinePolicies.md:35`: the default **retry** pipeline does not retry `OperationCanceledException` — Polly behaviour, untouched by any commit here (the fallback commit changes fallback, not retry) |
| `Fallback` lines that also say cancel / exception type (`grep … \| grep -iE 'cancel\|exception type\|all exceptions\|any exception'`) | 1 | `ImplementAQueryHandler.md:372`, the `FallbackAsync(TQuery, CancellationToken)` signature — no claim about cancellation skipping or taking the fallback |
| `TypeInitializationException\|NullLoggerFactory\|ApplicationLogging` | 0 | — |
| `new ServiceCollection\(\)` (where the #430 defect bites) | 2 | `QueryObjectValidation.md:70, 137` — both call `services.AddLogging()` on the next line, so neither hits the defect at the tag |
| `#nullable\|<Nullable>` | 0 | (`Nullable Reference Types` / `Nullable Query Results` headings in `Glossary.md` and `QueryResultTypes.md` are about C# nullability, not Darker's annotations) |
| `[Cc]ancellationToken` | 196 lines on 18 pages | read by `grep -nE '[Cc]ancel' … \| grep -vE '<parameter-passing forms>'`: every hit passes or accepts a token (`ExecuteAsync(…, cancellationToken: …)`, handler signatures, `ThrowIfCancellationRequested`). The behavioural sentences — `DarkerBasicConfiguration.md:197`, `ImplementAQueryHandler.md:147`, `QueryPatterns.md:339`, `QueryPipeline.md:900` — say only that passing the token lets a query be cancelled, which holds at the tag and at `origin/master` alike. None describes how `IQueryContext` carries the token, how a cancelled span or stream is recorded, or how `ExecuteStream` cancellation is logged |

The whole corpus, not only the Darker pages:
`grep -rlE 'CallerCancellationToken|AddCancellationToSpan|paramore\.darker\.cancelled|IAmADarkerTracer|StreamQueryLoggingDecorator|NullLoggerFactory' contents/ README.md SUMMARY.md | wc -l` → **0**.

`contents/DarkerStreamingQueries.md` does not exist yet (`ls` → *No such file or directory*); it is written in Phase 3, so
`grep -rnE 'CancellationToken' contents/DarkerStreamingQueries.md` — the check that the streaming page teaches the 5.0.0 cancellation
behaviour and not the forthcoming one — is **a Phase 3 check**, not run here.

## (a) Behaviour or public-API changes — 14

All **forthcoming** (post-5.0.0 by construction). The `IQueryContext` caller-token commits are **7e2dcae** and **8424643**; the
stream-cancellation commits are **b224187, a16d39f, 4fa9e3a, 29e6058, 264e26e** (with 8424643 for the stream's token).

| sha | Subject | Surface changed | Forthcoming | A page quotes this |
|---|---|---|---|---|
| c6187a8 | fix: do not record a caller-cancelled async query as an error on its span (#425) | **New** `IAmADarkerTracer.AddCancellationToSpan(Activity?)` (a break for implementers), `DarkerTracer.AddCancellationToSpan`, `DarkerSemanticConventions.CancelledEvent = "paramore.darker.cancelled"`; `ExecuteAsync` marks a caller-cancelled span Unset with the event and writes no log; `EndSpan` no longer promotes a cancelled span to Ok | yes | no |
| b224187 | fix: do not record a caller-cancelled stream as an error on its span (#425) | **stream cancellation:** `ExecuteStream`, OCE from `MoveNextAsync` with the caller's token cancelled → `AddCancellationToSpan`, no log (was `RecordStreamFault`, Error) | yes | no |
| 7e2dcae | feat: carry the caller's cancellation token on IQueryContext for async queries (#425) | **`IQueryContext` caller token:** new `IQueryContext.CallerCancellationToken { get; set; }` (a break for implementers) and `QueryContext.CallerCancellationToken`; set by `ExecuteAsync` | yes | no |
| 8424643 | feat: carry the caller's cancellation token on IQueryContext for streams (#425) | **`IQueryContext` caller token, stream path:** `ExecuteStream` sets `CallerCancellationToken` to its `[EnumeratorCancellation]` token (includes `WithCancellation`) | yes | no |
| b336c44 | fix: do not record a caller-cancelled async DB step as an error on its DB span (#425) | `QueryDbSpanDecoratorAsync`: caller-cancelled OCE → `AddCancellationToSpan` on the DB span, not an error | yes | no |
| a16d39f | fix: do not record an eager caller cancellation as an error on the stream span (#425) | **stream cancellation:** OCE from `GetStreamEnumerator` (handler checks the token before returning its stream) → cancelled, not fault | yes | no |
| 4fa9e3a | fix: do not record a caller cancellation at stream dispose as an error (#425) | **stream cancellation:** OCE from the enumerator's `DisposeAsync` after caller cancel → cancelled, not fault (private `DisposeStreamAsync` gains the token) | yes | no |
| 29e6058 | fix: log a caller-cancelled stream as cancelled, not completed (#425) | **stream cancellation:** `StreamQueryLoggingDecorator` logs `"Stream execution of query {QueryName} cancelled after {ItemCount} items in {Elapsed}ms"` at Information; at the tag it logs `"… completed; …"` | yes | no |
| 264e26e | fix: log a stream cancellation the caller did not ask for as a fault (#425) | **stream cancellation:** `StreamQueryLoggingDecorator` now logs an OCE the caller did not request at Error; at the tag every OCE is filtered out of the Error log | yes | no |
| cfaefe6 | refactor: enable nullable reference types in Paramore.Darker (#429) | Nullability annotations only, no runtime change: e.g. `IQueryProcessor.Execute/ExecuteAsync/ExecuteStream(…, IQueryContext? queryContext = null, …)`, `IQueryContext.Policies`/`ResiliencePipeline` → `?`, `IQueryHandlerRegistry.Get` → `Type?`, handler and decorator `Context { get; set; } = null!`, `JsonQueryLogging(…, Action<JsonSerializerOptions>? configure = null)` | yes | no |
| 953b432 | refactor: enable nullable reference types in Extensions.DependencyInjection (#429) | Annotations only: `AddDarker(Action<DarkerOptions>? configure = null)`, `AddJsonQueryLogging(…?)`; the `ILoggerFactory` line gains `!` with a comment naming #430 (behaviour unchanged) | yes | no |
| e51cef6 | refactor: enable nullable reference types in Paramore.Darker.Testing (#429) | Annotations only: `FakeQueryProcessor.LastProvidedContext` → `IQueryContext?`, `Execute*(…, IQueryContext? queryContext = null, …)` | yes | no |
| 980389a | fix: propagate caller cancellation through async fallback (#427) | `FallbackPolicyDecoratorAsync` (`[FallbackPolicyAttributeAsync]`): an OCE with `Context.CallerCancellationToken` cancelled now propagates, even when the OCE type is listed; at the tag it takes the fallback. `release_notes.md` *Master* section records it | yes | no |
| 80b8795 | fix: fall back to NullLoggerFactory when the container registers no ILoggerFactory | `AddDarker`'s `BuildQueryProcessor`: `provider.GetService<ILoggerFactory>() ?? NullLoggerFactory.Instance`. **Corrects a 5.0.0 defect — see below** | yes | no |

### For the maintainer: one commit corrects behaviour a probe observed at the tag

**80b8795 (#430) fixes exactly what probe p11 row C3c recorded against the released 5.0.0 packages**: a bare `ServiceCollection`
without `AddLogging()` resolves `IQueryProcessor` with `ApplicationLogging.LoggerFactory` set to `null`, and the first query throws
`TypeInitializationException` → `ArgumentNullException (Parameter 'factory')`. The tag's line is
`git -C ../Darker show 5.0.0:src/Paramore.Darker.Extensions.DependencyInjection/ServiceCollectionExtensions.cs | grep -n LoggerFactory`
→ `76: var loggerFactory = provider.GetService<ILoggerFactory>();` / `77: ApplicationLogging.LoggerFactory = loggerFactory;`.

**No page is wrong against the tag**, so this is not a ledger row: the only Darker blocks that build a bare `ServiceCollection`
(`QueryObjectValidation.md:70, 137`) call `AddLogging()`, and p11 found no page that omits it. Pages stay right for 5.0.0; once a
release carries 80b8795, the p11/p12 note *"a bare `ServiceCollection` without `AddLogging()` makes the first query throw"* stops
being true and should not be written into a page as permanent advice.

The #425 commits change behaviour at the tag too — at 5.0.0 a caller-cancelled `ExecuteAsync`/`ExecuteStream` span is recorded as
**Error** (`git -C ../Darker show 5.0.0:src/Paramore.Darker/QueryProcessor.cs`: the catch is `AddExceptionToSpan` with no
caller-cancel filter), and a caller-cancelled stream is logged as *completed*. ADR 0017 was amended for it (a550314). No page
describes either (the table above), so neither is a page defect; Phase 3 (streaming) and Phase 4 (telemetry) must describe the
**tag's** behaviour, or say nothing, and must not name `CallerCancellationToken`, `AddCancellationToSpan` or
`paramore.darker.cancelled`. The same holds for #427: at 5.0.0 `[FallbackPolicyAttributeAsync]` runs the fallback on a
caller-cancelled `OperationCanceledException`.

## (b) No behaviour or public-API change — 28 · (c) dependency bumps — 0

| Kind | Count | Commits (sha subject) |
|---|---|---|
| ADR / docs / bugfix records | 8 | 66a1273 docs: record the #423 review outcomes in the #420 bugfix record · a550314 docs: amend ADR 0017 so caller-requested cancellation is not an error (#425) · 2277074 docs: carry the caller's token on IQueryContext for the cancellation rule (#425) · f9ec1e1 docs: triage and confirm #425 in bugfix record 0007 · cebc11b docs: record the #425 regression tests in bugfix record 0007 · b6a066e docs: mark bugfix record 0007 verified (#425) · d069e20 docs: state the project-wide nullable convention (#429) · 1cfe835 docs: record bugfix 0008 (#430) (bugfix record plus two test-collection doc comments under `test/`) |
| Tests only | 4 | 762dde6 test: pin caller cancellation through WithCancellation on the stream span (#425) · 7ab1988 test: pin that the async DB span tests the caller's token, not its own (#425) · 89d39f0 test: pin that a cancellation the caller did not ask for stays an error (#425) · 9795bb3 test: make the no-log assertions in the caller-cancellation tests effective (#425) |
| Test-project nullable (`test/` only) | 8 | 5990b24 (Validation.Tests) · 39053ba (Validation.DataAnnotations.Tests) · b806677 (Validation.FluentValidation.Tests) · 1c0400c (Extensions.AspNetCore.Tests) · 2859d1f (Benchmarks) · 4210dcf (Caching.Tests) · 36b41ac (Extensions.Tests) · 803727d (Core.Tests) — each `refactor: enable nullable reference types in Paramore.Darker.<project> (#431)` |
| `src/` refactor, no behaviour change | 1 | 8dbc9b0 refactor: inline the per-item read step in ExecuteStream (private helper `ReadNextStreamItemAsync` inlined; message: *"No behaviour change: the full suite is green before and after"*) |
| Merges (`--cc` diff empty) | 7 | 9a9df1c Merge pull request #426 (bugfix/420) · b98c617 (#425 branch, subject is an e-mail address) · b144c9f (#429 branch, same) · 7263a7b (#431 branch, same) · 7518903 Merge pull request #434 (fix/427) · 42b20ae Merge branch 'master' into bugfix/430-… · 9d51a02 (#430 branch, same) |
| **(c) dependency bumps** | **0** | — |

## Reconciliation

(a) 14 + (b) 8 + 4 + 8 + 1 + 7 = 28 + (c) 0 = **42** = `git log --oneline 5.0.0..origin/master | wc -l` = `git rev-list --count
5.0.0..origin/master`. The merges counted alone: `git rev-list --merges --count 5.0.0..origin/master` → 7, matching the merge row.

**Result for AC11:** 14 commits change behaviour or public API after 5.0.0; **a page quotes this: no** for all 14. No release
newer than 5.0.0 exists. One commit (80b8795) corrects a 5.0.0 defect that probe p11 observed; no page documents that defect, so it
is noted for the maintainer and is not a ledger row.
