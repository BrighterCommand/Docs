# P12 — which `DbContext` a Darker query handler gets, by lifetime and request scope

**Task:** 2.12 (obligation 10; § Defect ledger row 34). **Run:** 2026-12-21, `PATH=/usr/local/share/dotnet:$PATH`, .NET SDK
9.0.100 (`global.json`), `net9.0`, `Microsoft.NET.Sdk.Web`, under the session scratchpad (`p12/`, `p12qhd/`). `PackageReference`s
only, to the released packages — no `ProjectReference` into `../Darker`:

- `Paramore.Darker` 5.0.0, `Paramore.Darker.Extensions.DependencyInjection` 5.0.0, `Paramore.Darker.Extensions.AspNetCore` 5.0.0
- `Microsoft.EntityFrameworkCore.Sqlite` 9.0.15

Source read only at the tag (`git -C ../Darker show 5.0.0:<path>`). Pages read at `bfe106b`.

## The API, read at the tag

- `AddDarkerRequestScope(this IServiceCollection services, ScopeAffinity affinity = ScopeAffinity.JoinAmbient)` ships in the
  **`Paramore.Darker.Extensions.AspNetCore`** package, but its class `DarkerRequestScopeServiceCollectionExtensions` is declared in the
  namespace **`Paramore.Darker.Extensions.DependencyInjection`** — the same `using` as `AddDarker`
  (`src/Paramore.Darker.Extensions.AspNetCore/DarkerRequestScopeServiceCollectionExtensions.cs`). It calls `AddHttpContextAccessor()`
  and `AddDarkerScopeProvider<HttpContextScopeProvider>(affinity)`; it adds no middleware. The provider offers
  `HttpContext.RequestServices` in a handle whose `Dispose` does nothing (`HttpRequestScope.cs`).
- `ScopeAffinity` is in `Paramore.Darker` (`src/Paramore.Darker/ScopeAffinity.cs`).
- `DarkerOptions` defaults: `HandlerLifetime = Transient`, `QueryProcessorLifetime = Singleton`, `DefaultScopeAffinity = AlwaysNew`
  (`src/Paramore.Darker.Extensions.DependencyInjection/DarkerOptions.cs`).
- The tag `README.md`: *"A Scoped `QueryProcessor` gets a sibling scope, so it does **not** share the request's `DbContext`. To share
  it, use Scoped handlers and opt in to the request scope with the `Paramore.Darker.Extensions.AspNetCore` package."* ADR 0024's table
  (*A query handler cannot see the request's Scoped services*) predicts the four rows marked † below; ADR 0014's "`QueryProcessorLifetime
  = Scoped` interaction" paragraph is marked incorrect by ADR 0014's own status line and superseded by ADR 0024. ADR 0023 (the pipeline
  scope is decided once per query in `CreatePipelineScope()`) and ADR 0026 (the `InertScopeAffinity`/`CaptiveDependency` validation
  rules) were read; neither changes which scope a handler resolves from.

## Method

One web app, started on `127.0.0.1:5917` and driven by an `HttpClient` in the same process. `AppDbContext` is registered with
`AddDbContext` (Scoped, SQLite in memory). Two handlers take `AppDbContext` in their constructor and return
`Seen(db.ContextId.InstanceId, db)`: `WhichDbContextAsyncHandler : QueryHandlerAsync<…>` and `WhichDbContextSyncHandler :
QueryHandler<…>`. Endpoints take `AppDbContext` by injection — the request's instance — and `IQueryProcessor`:

- `/async` — `ExecuteAsync(…, cancellationToken: ct)`; `/sync` — `Execute(…)`. Each prints both instance ids and
  `ReferenceEquals(endpoint's, handler's)`, then whether the handler's `DbContext` is disposed **after the query** (inside the request)
  and **after the request** (`ChangeTracker` access throws `ObjectDisposedException` or not).
- `/pair` — two `ExecuteAsync` calls under `Task.WhenAll` in one request: do the two handlers share one `DbContext`?

Arguments are `QueryProcessorLifetime`, `HandlerLifetime`, and the request scope: `no`, `yes` (`AddDarkerRequestScope()`), or
`alwaysnew` (`AddDarkerRequestScope(ScopeAffinity.AlwaysNew)`). Requests per run: `/async`, `/sync`, `/async`, `/pair`.

## Results (`p12/run.txt`)

Every row printed the same verdict for all three single-query requests, sync and async alike; ids differed between requests.

| # | Processor | Handler | Request scope | Handler's `DbContext` vs the endpoint's | Handler's after the query | After the request | `/pair` |
|---|---|---|---|---|---|---|---|
| R1 † | Singleton (default) | Transient (default) | no | **DIFFERENT** | disposed | disposed | SEPARATE |
| R2 † | **Scoped** (the pages' setting) | Transient | no | **DIFFERENT** | disposed | disposed | SEPARATE |
| R3 | **Scoped** | Scoped | no | **DIFFERENT** | disposed | disposed | SEPARATE |
| R4 | Singleton | Scoped | no | **DIFFERENT** | disposed | disposed | SEPARATE |
| R5 † | Singleton | Scoped | `yes` | **SAME** | live | disposed | **SHARED** |
| R6 | Scoped | Scoped | `yes` | **SAME** | live | disposed | **SHARED** |
| R7 † | Singleton | Transient | `yes` | **DIFFERENT** | disposed | disposed | SEPARATE |
| R8 | Scoped | Transient | `yes` | **DIFFERENT** | disposed | disposed | SEPARATE |
| R9 | Singleton | Scoped | `alwaysnew` | **DIFFERENT** | disposed | disposed | SEPARATE |
| R10 | Singleton | **Singleton** | no | **DIFFERENT** — and the handler's id is one value across all four requests | live | live | SHARED |

**The control is two-way.** R3 (a Scoped handler, the pages' Scoped processor, no `AddDarkerRequestScope()`) prints DIFFERENT; R5 and
R6 (the same handler with `AddDarkerRequestScope()`) print SAME, so the instrument can say either. The disposal column is two-way too:
*disposed* after the query in R1–R4 and R7–R9, *live* after the query and *disposed* after the request in R5–R6.

**What the runs establish:**

- A Scoped `QueryProcessor` gives the handler a `DbContext` of its own, not the request's — with a Transient (R2) or a Scoped (R3)
  handler. The claim at ledger row 34 is false at 5.0.0. It is the default's behaviour (R1).
- The request's `DbContext` reaches the handler only with `HandlerLifetime = Scoped` **and** `AddDarkerRequestScope()` (R5, R6),
  whatever the processor lifetime. A Transient handler with `AddDarkerRequestScope()` still gets its own (R7, R8).
- Without the request scope, Darker disposes the handler's `DbContext` after the query; with it, ASP.NET Core disposes it at the end of
  the request.
- Under the request scope, two queries in one request share one `DbContext`, including under `Task.WhenAll` (R5, R6 `/pair`);
  `AddDarkerRequestScope(ScopeAffinity.AlwaysNew)` separates them again (R9).
- R10 is not a page claim: a Singleton handler captures one `DbContext` for the life of the app. Recorded for task 2.12a and Phase 4;
  no page under the three advises it.

The control rows verbatim:

```text
[Scoped Scoped no]
  200 async: endpoint=c9d2fe21 handler=d89ed3f4 same=DIFFERENT handlerCtxAfterQuery=disposed afterRequest=disposed
  200 sync: endpoint=f7b5c144 handler=a29342cf same=DIFFERENT handlerCtxAfterQuery=disposed afterRequest=disposed
  200 async: endpoint=3efa9da9 handler=86674f4e same=DIFFERENT handlerCtxAfterQuery=disposed afterRequest=disposed
  200 pair: q1=1f2c7582 q2=dac58aa0 SEPARATE
[Singleton Scoped yes]
  200 async: endpoint=76140bf2 handler=76140bf2 same=SAME handlerCtxAfterQuery=live afterRequest=disposed
  200 sync: endpoint=3f9e2552 handler=3f9e2552 same=SAME handlerCtxAfterQuery=live afterRequest=disposed
  200 async: endpoint=7204a63d handler=7204a63d same=SAME handlerCtxAfterQuery=live afterRequest=disposed
  200 pair: q1=fc4b54c4 q2=fc4b54c4 SHARED
```

An earlier run of the same program, before the disposal and `/pair` columns were added, also ran R7 and R5 with
`ValidatePipelines(throwOnError: false)` appended: DIFFERENT and SAME, as without it (logging cleared, so its findings were not read;
they are not a page claim here).

## Compile checks

- `EFCoreQueryIntegration.md` C# 4 (the rewritten section's block): `blockcheck --explain EFCoreQueryIntegration_4` → 0 diagnostics;
  `--report` → BUILT.
- `QueryHandlerDependencies.md` C# 3 (the rewritten section's block), extracted verbatim, with `var builder =
  WebApplication.CreateBuilder(args);` supplied (`p12qhd/`): **verbatim** → `CS0234` on line 2, `using Paramore.Darker.AspNetCore;`
  (ledger row 33, task 2.12a); **with that line replaced by `using Paramore.Darker.Extensions.DependencyInjection;`** → `0 Error(s)`. In
  `blockcheck` the block is FAILED with `CS0234` and `CS0103` (`builder`; the page's scaffold unit `DarkerQueryPatternsContext.cs`
  declares none) — the same block that was FAILED with no baseline row before this task.

## `QueryProcessorLifetime` sites, and who owns each

`grep -n QueryProcessorLifetime contents/*.md`, before this task (at `bfe106b`) → 6 lines, after → 5 (one now names the setting in
prose to say what it does *not* do):

| Site at `bfe106b` | Owner | State after 2.12 |
|---|---|---|
| `EFCoreQueryIntegration.md:133` | **2.12** | gone — section rewritten (R1–R6, R9); `:125` names the setting in prose |
| `QueryHandlerDependencies.md:101` (claim 54, 93) | **2.12** | gone — prose and block 3 rewritten (R2, R3, R5) |
| `CQRSWithBrighterAndDarker.md:418` (claim 417) | 2.12a | unchanged |
| `DarkerBasicConfiguration.md:374` and `:423` | 2.12a | unchanged (ledger row 34 cites 369, 418 — the positions before task 2.7) |
| `DarkerConfigurationReference.md:40` | 2.12a | unchanged |

## Other V4 constructs on the two pages

`EFCoreQueryIntegration.md`: none — six blocks, all BUILT; no Darker attribute; no V4 namespace. `QueryHandlerDependencies.md`: only
line 97's `using Paramore.Darker.AspNetCore;` (ledger row 33 → task 2.12a, left as it was).

## For the maintainer (not page edits; obligation 12)

`TestingQueryHandlers.md` is unchanged (p11). The two traps p11 recorded remain unwritten anywhere: `FakeQueryProcessor.ExecuteStream`
always yields nothing and records nothing (p11 B9), and a bare `ServiceCollection` without `AddLogging()` makes the first query throw
`TypeInitializationException` (p11 C3c).
