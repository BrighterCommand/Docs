# P19 — three claims task 2.2's reading raised, run against the 5.0.0 packages

**Task:** 2.2 (§ Phase notes `### Phase 2 read`; § Defect ledger rows 30–32). **Run:** 2026-12-20, `PATH=/usr/local/share/dotnet:$PATH`,
.NET 9 SDK, scratch projects under the session scratchpad (`p22kind/`, `p22exec/`, `p22names/`), each a `net9.0` project with
`PackageReference`s to the released NuGet packages named below — no `ProjectReference` into `../Darker`.

## (a) A sync Darker attribute on `ExecuteAsync` (ledger row 30)

**Method.** `Paramore.Darker 5.0.0` and `Paramore.Darker.Extensions.DependencyInjection 5.0.0`; three `QueryHandlerAsync<,>`
handlers registered with `services.AddDarker().AddHandlersFromAssemblies(…).AddJsonQueryLogging().AddDefaultPolicies()`, each
executed once through `IQueryProcessor.ExecuteAsync`. `CS0618` (the `[Obsolete]` on `RetryableQuery`) is suppressed.

| Handler method carries | Output |
|---|---|
| `[QueryLogging(1)]` — the form 43 corpus lines use | `Paramore.Darker.Exceptions.ConfigurationException: Async handler has sync attribute(s) on ExecuteAsync. Use async attributes (e.g. QueryHandlerAttributeAsync) for async handlers, or switch to a sync handler with Execute.` |
| `[RetryableQuery(1)]` | the same `ConfigurationException`, same message |
| **control:** `[QueryLoggingAttributeAsync(1)]` | `ran: async attribute` |

Both forms compile, so `blockcheck` reports the failing form `BUILT`. The throw is `PipelineBuilder.ValidateNoMismatchedAttributes`
(`git -C ../Darker show 5.0.0:src/Paramore.Darker/PipelineAttributeReader.cs`, `WrongKindsFor`). The async attribute is spelled
`[QueryLoggingAttributeAsync]`: the class is `QueryLoggingAttributeAsync`, so `[QueryLoggingAsync]` is `CS0246` — the first build of
this probe failed on exactly that.

## (b) `ExecuteAsync(query, cancellationToken)` positionally (ledger row 32)

**Method.** `Paramore.Darker 5.0.0`; one class calling `IQueryProcessor.ExecuteAsync(new GetOrderDetailsQuery(), …)` where
`GetOrderDetailsQuery : IQuery<string>` is declared, built twice.

| Call | Output |
|---|---|
| `ExecuteAsync(query, cancellationToken)` — `CQRSWithBrighterAndDarker.md:476` | `error CS1503: Argument 2: cannot convert from 'System.Threading.CancellationToken' to 'Paramore.Darker.IQueryContext'` |
| **control:** `ExecuteAsync(query, cancellationToken: cancellationToken)` | `Build succeeded. 0 Warning(s)` |

## (c) The design's async attribute shorthand (ledger row 31)

**Method.** `Paramore.Darker 5.0.0` and `Paramore.Darker.Caching 5.0.0`; one `QueryHandlerAsync<,>` built twice.

| Attributes on `ExecuteAsync` | Output |
|---|---|
| `[CacheableQueryAsync(1, 300)]`, `[QueryDbSpanAsync(2)]` — `design.md` §§ 8.1, 8.3 | `CS0246` for `CacheableQueryAsync`/`CacheableQueryAsyncAttribute` and `QueryDbSpanAsync`/`QueryDbSpanAsyncAttribute` |
| **control:** `[CacheableQueryAttributeAsync(1, 300)]` | `Build succeeded.` |

Every async handler attribute at 5.0.0 is named `<Name>AttributeAsync` (`git -C ../Darker grep -h ': QueryHandlerAttributeAsync' 5.0.0
-- 'src/*.cs'`): `CacheableQuery`, `FallbackPolicy`, `QueryDbSpan`, `QueryLogging`, `RetryableQuery`, `UseResiliencePipeline`,
`ValidateQuery` — seven, each beside a sync `<Name>Attribute`.
