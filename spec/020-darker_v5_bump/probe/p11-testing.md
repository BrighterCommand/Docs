# P11 — what `Paramore.Darker.Testing` provides, and whether `TestingQueryHandlers.md` reinvents it

**Task:** 2.6 (obligation 10). **Run:** 2026-12-21, `PATH=/usr/local/share/dotnet:$PATH`, .NET SDK 9.0.100 (`global.json`), `net9.0`
projects under the session scratchpad with `PackageReference`s to the released packages only — no `ProjectReference` into `../Darker`:

- `p11/` — the behaviour probe: `Paramore.Darker`, `Paramore.Darker.Extensions.DependencyInjection`, `Paramore.Darker.Testing`,
  `Paramore.Darker.Validation.DataAnnotations` (all `5.0.0`). Run twice: `dotnet run` and `dotnet run -- nologging`
- `p11pos/` — compile only, `Paramore.Darker 5.0.0` alone: the named against the positional `CancellationToken` on `IQueryProcessor`

Source read only at the tag: `git -C ../Darker show 5.0.0:<path>`. The page was read at `bab35e5`.

## The package at the tag

`git -C ../Darker ls-tree -r 5.0.0 --name-only | grep -i testing` finds two source files under `src/`:
`src/Paramore.Darker.Testing/FakeQueryProcessor.cs` and its csproj (plus `.agent_instructions/testing.md`, which is not shipped).

**Package identity, two methods that agree.** The csproj at the tag sets no `PackageId`, so the ID is the project name
`Paramore.Darker.Testing`; the restored nuspec (`~/.nuget/packages/paramore.darker.testing/5.0.0/`) reads `<id>Paramore.Darker.Testing</id>`,
`<version>5.0.0</version>`, `repository commit="1c259a2711f592af93d55e229dcb3093e7f34f91"`, which is
`git -C ../Darker rev-parse 5.0.0^{commit}`. One dependency, `Paramore.Darker 5.0.0`, for `netstandard2.0`, `net8.0`, `net9.0`,
`net10.0` and `net11.0`. Probe line A reads the loaded assembly as `Paramore.Darker.Testing 5.0.0`.

**Exported types, read from the released DLL by reflection (A):** exactly one, `Paramore.Darker.Testing.FakeQueryProcessor`.

## The public surface of `FakeQueryProcessor`

Source at the tag and reflection over the released DLL agree member for member:

| Member | Behaviour, from the source and the run |
|---|---|
| `public class FakeQueryProcessor : IQueryProcessor` | implements the 5.0.0 interface whole (B10) |
| `FakeQueryProcessor()` | parameterless; no DI registration helper exists |
| `IQueryContext LastProvidedContext { get; }` | the context passed to the most recent `Execute`/`ExecuteAsync`, or `null` |
| `TResponse Execute<TResponse>(IQuery<TResponse>, IQueryContext = null)` | records the query, throws a matching configured exception, else returns the first matching configured result, else `default` |
| `Task<TResponse> ExecuteAsync<TResponse>(IQuery<TResponse>, IQueryContext = null, CancellationToken = default)` | `Task.FromResult(Execute(...))` — same setup, same record |
| `IAsyncEnumerable<TResponse> ExecuteStream<TResponse>(IStreamQuery<TResponse>, IQueryContext = null, CancellationToken = default)` | `yield break` — always empty, records nothing, ignores setup |
| `IEnumerable<IQuery> GetExecutedQueries()` | every query `Execute`/`ExecuteAsync` received, in order, including ones that threw |
| `IEnumerable<T> GetExecutedQueries<T>()` | the same, filtered by type |
| `SetupResultFor<TQuery>(Predicate<TQuery>, object)` | **no `where TQuery : IQuery` constraint**, unlike the other five |
| `SetupResultFor<TQuery>(Predicate<TQuery>, Func<TQuery, object>)` | result computed from the query |
| `SetupResultFor<TQuery>(object)` | catch-all for the type |
| `SetupResultFor<TQuery>(Func<TQuery, object>)` | catch-all, computed |
| `SetupExceptionFor<TQuery>(Predicate<TQuery>, Exception)` | throws when the predicate matches |
| `SetupExceptionFor<TQuery>(Exception)` | throws for every query of the type |

Its audience is **code that consumes `IQueryProcessor`** — a controller, an endpoint, a Brighter handler that runs a query — not a query
handler. ADR 0011 at the tag names it the Darker counterpart of Brighter's `SpyCommandProcessor` and records that the assembly has no
dedicated tests.

## Results — `FakeQueryProcessor` (`p11/`, lines B)

| # | Case | Result |
|---|---|---|
| B1 | nothing set up | `null` (`default`) |
| B2 | `SetupResultFor<GetOrderQuery>(q => q.Id == 7, "seven")`, id 7 | `seven` |
| B3 | **control:** same setup, id 8 | `null` — the predicate decides |
| B4 | catch-all `SetupResultFor<GetOrderQuery>(q => "fn:" + q.Id)` added after B2, id 9 | `fn:9` |
| B4b | id 7 again | `seven` — the earlier-registered match wins |
| B5 | `SetupExceptionFor<GetOrderQuery>(q => q.Id == 7, new KeyNotFoundException(...))`, id 7 | throws `KeyNotFoundException` — an exception setup beats a result setup |
| B5b | **control:** id 9 | `fn:9` — no throw |
| B6 | sync `Execute`, id 9 | `fn:9` — sync and async share one setup |
| B7 | `ExecuteAsync(new OtherQuery(), ctx)` | `LastProvidedContext` is `ctx` |
| B7b | **control:** next call without a context | `LastProvidedContext` is `null` again |
| B8 | `GetExecutedQueries()` after ten calls, one of which threw | `10` |
| B8b | `GetExecutedQueries<GetOrderQuery>()` ids | `1,7,8,9,7,7,9,9` |
| B9 | `SetupResultFor<Countdown>(42)` then `ExecuteStream(new Countdown())` | `0 items` |
| B9b | is the stream query recorded? | `False` |

B9 is a trap for a reader: a fake set up for a stream query yields nothing and records nothing, with no error.

## Results — the page's claims (`p11/`, lines C; `p11pos/`)

The handler is `QueryHandlerAsync<GetOrderQuery, string>` with `[ValidateQueryAttributeAsync(1)]` on `ExecuteAsync` and
`[Range(1, 1000)]` on `Id`, registered with `UseDataAnnotations()`, so the pipeline has an observable decorator.

| # | Case | Result |
|---|---|---|
| C1 | `new GetOrderHandler().ExecuteAsync(new GetOrderQuery(5), CancellationToken.None)` | `order 5`; the handler's `Context` is `null` |
| C2 | the same, direct, invalid id 0 | `order 0`, handler ran once — **the attribute does not run** when a test calls the handler directly |
| C3 | `AddLogging()`, `AddDarker().AddAsyncHandlers(...).UseDataAnnotations()`, `GetRequiredService<IQueryProcessor>()` | `Paramore.Darker.QueryProcessor` |
| C4 | `qp.ExecuteAsync(new GetOrderQuery(5), cancellationToken: CancellationToken.None)` | `order 5`; `Context` is set |
| C5 | **control for C2:** the same processor, invalid id 0 | `QueryValidationException`, handler ran 0 times, property `Id` |
| C6 | **known-absent:** `GetRequiredService<IQueryProcessor>()` with no `AddDarker` | `InvalidOperationException` |
| C3c | **`dotnet run -- nologging`:** C3 without `AddLogging()` | resolves, `ApplicationLogging.LoggerFactory` is `null`, and the first `ExecuteAsync` throws `TypeInitializationException` → `ArgumentNullException: Value cannot be null. (Parameter 'factory')` from `PipelineBuilder<T>..cctor` |
| P1 | `p11pos/`: `qp.ExecuteAsync(new Q(), cancellationToken: CancellationToken.None)` | builds |
| P2 | **control:** `qp.ExecuteAsync(new Q(), CancellationToken.None)` | `error CS1503: Argument 2: cannot convert from 'System.Threading.CancellationToken' to 'Paramore.Darker.IQueryContext'` |

**C3c, why.** `BuildQueryProcessor` in `Paramore.Darker.Extensions.DependencyInjection/ServiceCollectionExtensions.cs` at the tag assigns
`ApplicationLogging.LoggerFactory = provider.GetService<ILoggerFactory>()`, overwriting the static's non-null default with `null` when no
logging is registered. A generic or web host registers logging, so applications never see this; a test that builds a bare
`ServiceCollection` does. ADR 0027 at the tag adds the companion trap: the stored factory is process-wide, so a test that disposes a
provider whose `ILoggerFactory` is real breaks static loggers for every later test in the process. No page under `contents/` builds a bare
`ServiceCollection` with `AddDarker` (`grep -ln AddDarker contents/*.md | xargs grep -ln 'new ServiceCollection()'` prints nothing), so this
is not a page defect today — it is what a test fixture must do, and the page's fixture (block 3) is never shown.

**Attribute kinds.** The page's only attributes are xUnit's `[Fact]` (lines 26, 48, 105, 153) and `[Collection("Database")]` (138). No
Darker attribute, no sync-kind attribute on `ExecuteAsync`, no V4 namespace and no V4-only package appears.

**Compile.** `PATH=/usr/local/share/dotnet:$PATH python3 tools/blockcheck.py --explain TestingQueryHandlers_1 TestingQueryHandlers_2
TestingQueryHandlers_3` against the Darker 5.0.0 pin: `3 blocks explained, 0 diagnostics`, second compile `0 diagnostics`. All three are in
`tools/blockcheck/baseline.tsv` (lines 157–159). `verdicts.tsv` still records them `FAILED` — the stale file ledger row 24 already names.

## Does the page reinvent it?

**No.** The page never fakes `IQueryProcessor`: block 1 calls a handler directly, block 2 calls a handler over an in-memory SQLite
`DbContext`, block 3 resolves the real `IQueryProcessor`. `FakeQueryProcessor` serves a different test — the caller of a query — which the
page does not cover. The gap is an omission, not a duplication.

## One sentence per page section — still the right advice at 5.0.0?

- **Opening sentence (line 12):** still right — handlers are plain classes with a query in and a result out (C1).
- **§ *Query Handler Test-Driven Development* (14–65):** still right — a V5 handler is constructed with its dependencies and `ExecuteAsync`
  called directly with a positional `CancellationToken` (C1), but it tests the handler body only: pipeline attributes do not run (C2 against
  control C5) and `Context` is `null` (C1 against C4), neither of which the section says.
- **§ *Replacing Query Handler Dependencies with In-Memory Solutions* (67–125):** still right, and not a Darker claim — it is EF Core over
  SQLite with the handler built by hand; the block builds against the pin and nothing in it changed between V4 and V5 (not run: the
  behaviour asserted is EF Core's, not Darker's).
- **§ *Query Handler Acceptance Tests* (127–169):** still right — `GetRequiredService<IQueryProcessor>()` resolves the real processor after
  `AddDarker` (C3, known-absent C6), and line 160's named `cancellationToken:` is the V5 form (P1; the positional form is CS1503, P2); the
  unseen `DatabaseFixture` must register logging before `AddDarker` or the first query throws (C3c).
- **§ *Further Reading* (171–175):** all three targets exist; no link to `FakeQueryProcessor`, which has no page.

## For task 2.12

- The page is V5-correct as it stands; no line is wrong at 5.0.0. Task 2.12 may record it **unchanged — read at 5.0.0** on that basis.
- If 2.12 adds anything, the evidence above supports three sentences, each run here: direct invocation skips the pipeline (C2/C5); an
  acceptance fixture registers logging (C3c); and `Paramore.Darker.Testing`'s `FakeQueryProcessor` is the fake for code that *calls*
  `IQueryProcessor`, with `ExecuteStream` always empty (B9). Whether that is a bump edit or a "while I'm here" is 2.12's call under
  obligation 12.
- `FakeQueryProcessor.cs` differs between the tag and `HEAD` (`git -C ../Darker diff --stat 5.0.0 HEAD -- src/Paramore.Darker.Testing`:
  2 files, 7 insertions, 6 deletions). Nothing at `HEAD` is documented (obligation 9).

## Observed in passing

`git -C ../Darker rev-list --count 5.0.0..HEAD` prints **66** on 2026-12-21 (`HEAD` `a0be430`, committed 2026-12-21); obligation 9 and the
Phase 2 notes say 42. The sibling moved after the figure was taken; it is not a page defect, and task 2.14 (which triages the commits after
5.0.0) re-derives it.
