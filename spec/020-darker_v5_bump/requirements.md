# Requirements: Darker V5 Bump

**Spec:** 020-darker_v5_bump · **Issue:** #222 · **Written:** 2026-12-10 · **Updated:** 2026-12-11 (maintainer answers to Q1–Q7, Q9; Q8 open) · **Status:** awaiting `/spec:review`

**Subject: feature** (Darker V5), with a **process** element — the closed `APPLIES_TO` vocabulary and the
compile pin are the machinery meant to surface this bump. All sections apply; none is N/A.

## Re-derivation of the README

The README's figures were re-measured on 2026-12-10 (`master` at `0860a3c`, clean). All held; one claim in it
and one in `PROMPT.md` did **not**:

| Claim | Command | Result |
|---|---|---|
| 23 pages carry a Darker V4 banner | `grep -lE 'Darker V4' contents/*.md \| wc -l` | **23** |
| 8 / 7 / 6 pages name the three V4-only package IDs | `grep -rlE 'Paramore\.Darker\.(AspNetCore\|Policies\|QueryLogging)' contents/` | 8 / 7 / 6, see Current state |
| `APPLIES_TO` is `('Brighter V10 and Darker V4', 'Brighter V10', 'Darker V4')` | `grep -n '^APPLIES_TO' tools/pagelint.py` | line 177, as stated |
| Compile pin has four Darker packages at 4.1.1 | `grep -n 'Paramore.Darker' tools/blockcheck/refs/refs.csproj` | lines 279–282 |
| **README open question 2 / `PROMPT.md`: "`refs-v4` becomes a V5 pin?"** | `sed -n 85,95p tools/README.md`; `grep -n 'Darker' tools/blockcheck/refs-v4/refs-v4.csproj` | **False premise.** `refs-v4` is the *AWS SDK V4* second pin (four pages, 30 blocks), not a Darker pin. Darker has one pin, in `refs.csproj`. Question 2 is closed |
| **README line "the Brighter-banner middleware pages may wrongly exclude Darker"** | `grep -ciE darker contents/{PolicyRetryAndCircuitBreaker,PolicyFallback,UsingTheContextBag,FeatureSwitches,Telemetry}.md` | **0 mentions each.** They are Brighter pages that never discuss Darker; the banner is true. Question 4 is reframed below |

## Topic overview

Darker **5.0.0** reached NuGet on 2026-11-30 (`git -C ../Darker log -1 --format=%ad 5.0.0`). The docs still claim and
compile against Darker V4 (4.1.1). V5 folded two packages into core, renamed a third, removed two DI integrations,
swapped Newtonsoft for `System.Text.Json`, and added caching, validation, diagnostics, streaming, request-scope and
startup pipeline validation. Every Darker page's banner is now false, the compile gate vouches for packages a reader
can no longer install under those names, and the Brighter series' Darker episode needs docs it can link to.

## Current state

**Pages.** 23 pages carry a Darker V4 banner (`grep -lE 'Darker V4' contents/*.md`). By banner (`grep -hE '^> \*\*' contents/*.md | grep -i darker`):
13 How-to / Darker V4, 3 Explanation / Darker V4, 3 Explanation / Brighter V10 and Darker V4, 2 Reference / Brighter V10 and Darker V4,
1 How-to / Brighter V10 and Darker V4, 1 Reference / Darker V4. Largest by C# blocks (`grep -c '^```csharp'`):
`QueryPipeline.md` 25, `ImplementAQueryHandler.md` 23, `QueriesAndQueryObjects.md` 18, `CQRSWithBrighterAndDarker.md` 14,
`DarkerBasicConfiguration.md` 11. Three of the 23 have no C# (`Glossary.md`, `BasicConcepts.md`, `WhyBrighter.md`).

**V4-only IDs.** The package-ID greps hit `DarkerBasicConfiguration.md` (install lines 29–48 and `using` lines 60–386),
`DarkerConfigurationReference.md` (21, 34, 56), `QueryPipelinePolicies.md` (21–22, 50–51, 105, 188), `QueryPipeline.md`,
`ImplementAQueryHandler.md`, `QueryPatterns.md` and others. **A `using` is not a package**: V5 keeps the namespaces
`Paramore.Darker.Policies` and `Paramore.Darker.Logging` inside core (`git grep -hE '^namespace ' 5.0.0 -- 'src/Paramore.Darker/*.cs'`),
so `using Paramore.Darker.Policies;` stays valid while `dotnet add package Paramore.Darker.Policies` does not. Only
`using Paramore.Darker.AspNetCore;` is plainly wrong (the DI namespace is now `Paramore.Darker.Extensions.DependencyInjection`).

**Not banner pages that mention Darker** (`grep -liE darker contents/*.md`, minus the 23): `DispatchingARequest.md`,
`ReturningResultsFromAHandler.md`, `GetStarted.md`, `FAQ.md`, `RequestValidation.md`. **`RequestValidation.md:517–518` says the
Darker equivalent "is planned but not yet shipped"** — V5 ships it (`ValidateQuery`, ADR 0020), and
`QueryObjectValidation.md` already exists. That is a stale claim independent of the bump. `FAQ.md:66` and `GetStarted.md:72,94`
need reading for V4 assumptions.

**Tooling pinned to V4.**

| Place | Command | Now |
|---|---|---|
| `tools/pagelint.py:177` | `grep -n '^APPLIES_TO' tools/pagelint.py` | V4 tuple; comment lines 166–172 say "latest release is 4.1.1" |
| `tools/blockcheck/refs/refs.csproj:279–282` | `grep -n 'Paramore.Darker' …/refs.csproj` | `Paramore.Darker`, `.AspNetCore`, `.Policies`, `.QueryLogging` at 4.1.1; comment ~156–168 says 42 pages |
| `tools/symbolcheck.py:105` | `grep -n "'darker'" tools/symbolcheck.py` | `('../Darker', ('4.1.1', 'origin/master'))` — a ref list, so V5 means `'5.0.0'` here |
| `tools/symbolwatch.tsv` | `grep -vE '^#\|^symbol' tools/symbolwatch.tsv \| awk -F'\t' '$2=="darker"' \| wc -l` | **0** Darker rows — the file has never watched a Darker name |
| `tools/blockcheck/baseline.tsv`, `verdicts.tsv` | `grep -ciE darker` of each | 38 and 28 rows mention Darker |
| `CLAUDE.md:198,208,211,222` | `grep -nE '4\.1\.1\|Darker V4' CLAUDE.md` | the tuple copy, "latest release is 4.1.1", the worked banner, "alive in Darker 4.1.1" |
| `tools/README.md` | `grep -nE 'Darker' tools/README.md` | gate descriptions that name the V4 pin |

**Darker source state** (`git -C ../Darker describe --tags` → `5.0.0-42-g9d51a02`). `master` is **42 commits past the release**
(`git rev-list --count 5.0.0..origin/master`): bugfixes #420, #425, #427, #430, nullable enablement, and a caller cancellation token on
`IQueryContext`. **This spec documents the 5.0.0 tag** (settled with the maintainer 2026-12-10); `HEAD` is read only to know what the
next release changes. `../Darker` still has `?? Darker.sln` (untracked, not ours). `src/Paramore.Darker.{AspNetCore,Policies,QueryLogging,LightInject,SimpleInjector}`
are `bin/obj` leftovers on disk, not V5 source (`git ls-files src | cut -d/ -f2 | sort -u` lists none).

## V5 surface, as read from tag 5.0.0

Read with `git -C ../Darker show 5.0.0:<path>` and `git grep … 5.0.0`. **Every row is a claim to verify by running, not to
copy** (acceptance criterion 5).

| Change | Evidence at 5.0.0 | Docs impact |
|---|---|---|
| `Policies` and `QueryLogging` merged into core `Paramore.Darker` | ADR 0011; `README.md` "included in `Paramore.Darker` in V5" | Drop two `dotnet add package` lines; namespaces survive |
| `Paramore.Darker.AspNetCore` → `Paramore.Darker.Extensions.DependencyInjection` | ADR 0007; `git grep -lE '^namespace Paramore.Darker.Extensions.DependencyInjection' 5.0.0 -- src \| wc -l` is 34 files | Package ID, `using`, every `AddDarker` page |
| SimpleInjector and LightInject removed | ADR 0006; not in `git ls-files src` | Any page offering them: `grep -rlE 'SimpleInjector\|LightInject' contents/` |
| `System.Text.Json`; `AddJsonQueryLogging(Action<JsonSerializerOptions>)` | ADR 0012; `src/**` signature | Query logging examples and the Newtonsoft mention |
| Polly V8 resilience pipelines beside legacy policies | ADR 0015; `AddResiliencePipelines`, `AddDefaultResiliencePipelines`, `UseResiliencePipeline[Async]`, `UseResiliencePipelineStream` | `QueryPipelinePolicies.md` teaches legacy `AddPolicies` only; **which is the V5 recommendation is unresolved** |
| Streaming queries | ADR 0019; `IStreamQuery<T>`, `StreamQueryHandlerAttribute`, `StreamQueryLogging` | New: not documented anywhere |
| Validation | ADR 0020; `ValidateQuery`, `UseDataAnnotations()`, `UseFluentValidation()` | Collides with `RequestValidation.md:517` and `QueryObjectValidation.md` |
| Caching | ADR 0021; `AddCaching()`, `CacheableQuery[Async]`, HybridCache | New |
| Diagnostics / OpenTelemetry | ADR 0017, 0018; `AddDarkerInstrumentation`, `QueryDbSpan[Async]` | New; overlaps `Telemetry.md` (Brighter) |
| Request scope | `release_notes.md` spec 015; `AddDarkerRequestScope()` in `Extensions.AspNetCore`; `ScopeAffinity` | `EFCoreQueryIntegration.md` and `QueryHandlerDependencies.md` talk about lifetimes |
| Startup validation | ADR 0025; `ValidatePipelines()` | New |
| `Paramore.Darker.Testing` | `src/Paramore.Darker.Testing` | `TestingQueryHandlers.md` |
| Handler factory interfaces changed (`ReleaseAsync`, `CreatePipelineScope()`) | `release_notes.md` spec 015 breaking changes | Only if a page shows a custom factory (`grep -rn 'IQueryHandlerFactory' contents/`) |

## Target state

- Every Darker page says **Darker V5** and is true of 5.0.0.
- `APPLIES_TO` is `('Brighter V10 and Darker V5', 'Brighter V10', 'Darker V5')` and `pagelint` is green.
- The compile pin builds Darker blocks against the V5 package set; `blockcheck --report` has 0 findings and a baseline re-derived, not edited.
- A reader who arrives with V4 code finds ❌/✅ pairs on the pages where package IDs or registration changed, per `CLAUDE.md` § *Version markers on code*.
- The V5 features that pages already discuss are described accurately, and **every V5 feature has a page**: caching, streaming queries, diagnostics, request scope and startup pipeline validation (maintainer ruling Q5, 2026-12-11).

## Target audience

Developers on Darker 4.x upgrading (need the ❌/✅ pairs and the package map); new Darker users installing 5.0.0 (need a
config page that builds); the Brighter series' Darker episode, which links to these pages.

## Source material

- Darker `5.0.0`: `docs/adr/0006`–`0027`, `release_notes.md`, `README.md`, `samples/SampleMinimalApi/Program.cs`, `src/**` — all via `git show 5.0.0:`
- Darker `HEAD` (`9d51a02`), for next-release differences only
- Issue #222 and the V5 announcement it cites (<https://ian-cooper.writeas.com/darker>); the issue's claims are inputs, not evidence
- `CLAUDE.md` § *Page banner*, *Version markers on code*, *Compiling an example*; `tools/README.md`; specs 016–019 `tasks.md` for the defect ledgers
- Existing samples: `../Darker/samples/SampleMinimalApi`, `SampleMauiTestApp`. Reuse before extend, extend before new; **no writes to `../Darker/samples` without a per-PR ask**

## Scope

### P0 — the bump (nothing else is true until this lands)

1. **Vocabulary and tools.** `APPLIES_TO` → V5 in `tools/pagelint.py`; `pagelint --fix` retargets the 23 banners; `symbolcheck.py:105` ref list → `5.0.0`; `CLAUDE.md` § *Page banner* copy of the tuple and the "4.1.1" sentences; `tools/README.md` rows that name the V4 pin.
2. **Compile pin.** `refs.csproj`: drop `.AspNetCore`, `.Policies`, `.QueryLogging`; pin `Paramore.Darker` and `.Extensions.DependencyInjection` at 5.0.0, plus any further package a repaired block needs (`Extensions.AspNetCore`, `Validation*`, `Caching`, `Testing`, `Extensions.Diagnostics`). Update the comment block (≈156–168), which says 42 pages and "four packages". **Restore must be measured with Brighter's packages** (`grep -cE 'PackageReference Include="Paramore\.Brighter' tools/blockcheck/refs/refs.csproj` is 79 today) — the original pin's 'no conflict' finding does not carry over.
3. **Repair what the re-pin breaks** on all 23 pages: package IDs and install commands, `using Paramore.Darker.AspNetCore`, `AddJsonQueryLogging` settings type, removed containers, and anything else `blockcheck --report` reports. Re-derive the 38 baseline rows that mention Darker rather than editing them.
4. **Version markers.** ❌ V4 / ✅ V5 pairs where a reader might hold V4 code: install lines on `DarkerBasicConfiguration.md`, the DI namespace, query logging settings.
5. **Watchlist.** Add the renamed/removed names to `tools/symbolwatch.tsv` with `product` = `darker`, resolved **two ways at both refs** per the file's header (first Darker rows ever): `AddPolicies`-style rows only after checking they are not alive in 5.0.0 (`AddPolicies` is **alive** at 5.0.0 — it is in the extension list above — so it must not be added).
6. **The stale claim.** `RequestValidation.md:517–518` stops saying Darker validation is unshipped and points to `QueryObjectValidation.md`.

### P1 — V5 features (maintainer ruling Q5: all of them are in this spec)

7. Read `QueryObjectValidation.md`, `QueryPipelinePolicies.md`, `TestingQueryHandlers.md`, `EFCoreQueryIntegration.md`, `QueryHandlerDependencies.md` against V5 for behaviour changes (validation decorator, resilience pipelines, request scope, test doubles), each behavioural claim **run with a control**.
8. `QueryPipelinePolicies.md`: **resilience pipelines are the ✅ path, legacy policies the supported-legacy ❌-adjacent path** (maintainer ruling Q3), *provided* ADR 0015 and `SampleMinimalApi` support it; if they do not, stop and report rather than document against the ruling.
9. Five new pages, one per feature, each written from the 5.0.0 ADR and verified by running: `DarkerStartupPipelineValidation.md` (ADR 0025), `DarkerRequestScope.md` (`release_notes.md` spec 015, ADR 0023/0024/0026), `DarkerCaching.md` (ADR 0021), `DarkerStreamingQueries.md` (ADR 0019), `DarkerTelemetry.md` (ADR 0017/0018). Options for each go in `DarkerConfigurationReference.md` as new `##` sections.
11a. **Darker links on the five Brighter-only pages** (ruling Q4): `PolicyRetryAndCircuitBreaker.md` and `PolicyFallback.md` → `QueryPipelinePolicies.md`; `Telemetry.md` → `DarkerTelemetry.md`; `UsingTheContextBag.md` → the Darker page that documents `IQueryContext.Bag` (Phase 1 finds which; `grep -rn Bag contents/Query*.md contents/Darker*.md` shows none today, so it may be `DarkerAndBrighterPipelines.md` or a new section); `FeatureSwitches.md` → **a counterpart only if one exists at 5.0.0** (`git -C ../Darker grep -liE 'feature.?switch' 5.0.0 -- src docs/adr` finds one hit, `docs/adr/0010-pass-query-context.md:380`, which only describes Brighter's `FeatureSwitches` as a comparison, so Darker has no counterpart), in which case the page is left alone and the ledger says why. Each is a **Further Reading link only**: the page's banner stays `Brighter V10` and no body text changes.
10. `QueryObjectValidation.md` becomes the V5 validation page (`ValidateQuery`, `UseDataAnnotations()`, `UseFluentValidation()`); it is the existing page for that feature, so it is repaired, not duplicated.

### P2 — recorded, not built

11. (Moved to P1 item 11a by ruling Q4.)
12. Anything in the 42 post-5.0.0 commits that changes documented behaviour, reported to the maintainer for the next release.

## Out of scope

- Any change to `../Darker`, including cleaning `Darker.sln`
- Brighter V10 content, except the sentence at `RequestValidation.md:517`
- Brighter pages' banners and body text (Further Reading links on five pages, P1 item 11a, are the only edit)
- A Darker V4 archive space (ruled out, Q2)
- Writing new samples in `../Darker/samples`
- Release-note or ADR text in either source repo

## Deliverables

All edits to existing files unless stated. Types are the page's existing banner type; none changes.

| File | Change | Page type (why) |
|---|---|---|
| `tools/pagelint.py` | `APPLIES_TO`, comments | — |
| `tools/symbolcheck.py` | Darker ref list | — |
| `tools/symbolwatch.tsv` | first Darker rows | — |
| `tools/blockcheck/refs/refs.csproj`, `baseline.tsv`, `verdicts.tsv`, `scaffold/pages.tsv` if a Darker cell names a package | re-pin, re-derive | — |
| `tools/README.md`, `CLAUDE.md` | gate rows and § *Page banner* | — |
| `contents/DarkerBasicConfiguration.md` | install, `using`, registration | **How-to** — a reader gets from nothing to a configured Darker |
| `contents/DarkerConfigurationReference.md` | options, namespace | **Reference** |
| `contents/QueryPipeline.md`, `QueryPipelinePolicies.md`, `QueryObjectValidation.md` | V5 pipeline, resilience, validation | Explanation / How-to as banners now say |
| `contents/ImplementAQueryHandler.md`, `QueryPatterns.md`, `QueriesAndQueryObjects.md`, and the other 15 banner pages | banner and repairs only where measured broken | existing |
| `contents/PolicyRetryAndCircuitBreaker.md`, `PolicyFallback.md`, `Telemetry.md`, `UsingTheContextBag.md` (P1, ruling Q4) | one Further Reading link each | existing types, unchanged |
| `contents/RequestValidation.md` | one paragraph | **How-to** (existing) |
| `contents/DarkerStartupPipelineValidation.md` (new, P1) | `ValidatePipelines()` | **How-to**: a goal (catch a misregistered handler at startup) with short steps; the *why* is ADR 0025 |
| `contents/DarkerRequestScope.md` (new, P1) | `AddDarkerRequestScope()`, `ScopeAffinity`, sharing a `DbContext` with Brighter | **How-to**: the reader's goal is one shared Scoped `DbContext`; `EFCoreQueryIntegration.md` links here |
| `contents/DarkerCaching.md` (new, P1) | `AddCaching()`, `CacheableQuery[Async]`, `ICacheKeyGenerator`, expiry, tag | **How-to**: goal is caching a query result |
| `contents/DarkerStreamingQueries.md` (new, P1) | `IStreamQuery<T>`, stream handlers, `ExecuteStream`, decorators | **How-to**: goal is returning a stream; a distinct pipeline, so not folded into `QueryPipeline.md` |
| `contents/DarkerTelemetry.md` (new, P1) | `AddDarkerInstrumentation`, query spans, metrics | **How-to**: goal is seeing queries in OpenTelemetry. Named `Darker…` because `Telemetry.md` is Brighter's |
| `contents/DarkerConfigurationReference.md` (P1 additions) | one `##` per new feature's options | **Reference**: this is the **Reference** row for all five features, a decision made visible: five How-tos share one Reference page rather than five Reference pages |
| `spec/020-darker_v5_bump/{design,tasks}.md` and probe record | process | — |

A feature with only a How-to page has no Reference row, and that is a decision, not an oversight: the five new features take their option tables in the existing `DarkerConfigurationReference.md` (e.g. `ValidatePipelines()`'s `throwOnError`). No new page is an Explanation: the *why* is in the Darker ADRs, linked from each page's Further Reading. If review wants an Explanation for any of them, it is a deliberate addition.

## SUMMARY.md changes

None for P0. The five P1 pages go under `## Darker` (`SUMMARY.md:143`) as **sub-topic nesting** beneath *Darker Basic Configuration* (`DarkerStartupPipelineValidation`, `DarkerRequestScope`, `DarkerCaching`, `DarkerStreamingQueries`, `DarkerTelemetry`), after the existing nested entries, since each elaborates configuration rather than being a peer a reader chooses between. `SUMMARY.md` is updated in the same commit as each page; `python3 tools/urlmap.py --verify` must agree, and `tools/urlmap.py`'s `MAX_TOP_LEVEL_ENTRIES` is not touched because nothing is added at top level. Nesting moves a URL only for a page that already exists; these are new.

## Constraints

1. **Never modify `../Darker`.** Read the tag with `git show 5.0.0:`.
2. **Document the tag, not `HEAD`.** A claim from `HEAD` is wrong for every reader on 5.0.0.
3. **A behavioural claim is run, with a control** (`CLAUDE.md` § *Compiling an example*), against the **released 5.0.0 packages**, not a `ProjectReference` into `../Darker/src`. The scratch build uses NuGet; the DI package ID is exactly what a reader types.
4. **Move text, do not improve it, on pages only touched for the bump.** A page that needs only a banner gets only a banner.
5. **The closed vocabulary is the instrument.** Change `APPLIES_TO` in `pagelint.py` and nowhere else; `CLAUDE.md` quotes it and must match.
6. **Counts are re-measured at each phase** with the command beside them. Spec 019's friction row 108 names this failure three times.
7. **`PROMPT.md` is gitignored**; do not rely on it for state a PR needs.
8. **Merging needs the maintainer's per-PR sign-off** for site changes; `--admin` is authorised only for the review bypass.

## Acceptance criteria

| # | Criterion | Instrument |
|---|---|---|
| 1 | No Darker V4 claim remains | `grep -rlE 'Darker V4' contents/ tools/ CLAUDE.md \| wc -l` is **0**; `python3 tools/pagelint.py` 0 errors; `python3 tools/pagelint.py --plant` all cases fire |
| 2 | The pin is V5 and builds | `grep -E 'PackageReference Include="Paramore\.Darker\.(AspNetCore\|Policies\|QueryLogging)' tools/blockcheck/refs/refs.csproj` returns nothing (amended 2026-12-26, defect row 53: the unanchored grep matched an XML comment); `dotnet build tools/blockcheck/refs/refs.csproj -c Release` succeeds; `python3 tools/blockcheck.py --report` shows **0 findings** |
| 3 | No page installs a V4-only package as current | `grep -rnE 'dotnet add package Paramore\.Darker\.(AspNetCore\|Policies\|QueryLogging)\|Install-Package Paramore\.Darker\.(AspNetCore\|Policies\|QueryLogging)\|using Paramore\.Darker\.AspNetCore' contents/` returns only lines inside a block marked ❌ — **no instrument for the ❌ marking: checked by reading** (maintainer) |
| 4 | Renamed and removed names are watched | `python3 tools/symbolcheck.py` 0 findings and `--verify-list` agrees on every Darker row; the plant for a Darker row fires. Row count: `awk -F'\t' '$2=="darker"' tools/symbolwatch.tsv \| wc -l` is ≥ the number of dead names the page-repair phase recorded (0 today) |
| 5 | Behavioural claims were run with a control | **No instrument — checked by reading** the probe record under `spec/020-darker_v5_bump/probe/` (maintainer), which lists each claim, the 5.0.0 package it ran against, and its control |
| 6 | `CLAUDE.md` and the tools agree on the vocabulary | `diff <(grep '^APPLIES_TO' tools/pagelint.py) <(grep '^APPLIES_TO = ' CLAUDE.md)` prints nothing (it already prints nothing for the V4 tuple, so criterion 1 is what proves the content is V5); `grep -nE '4\.1\.1' CLAUDE.md tools/pagelint.py tools/blockcheck/refs/refs.csproj tools/symbolcheck.py \| wc -l` is 10 today and falls to 0 except historic measurements — **which lines survive is judged by reading** (maintainer) |
| 7 | `RequestValidation.md` no longer calls Darker validation unshipped | `grep -n 'planned but not yet shipped' contents/RequestValidation.md` returns nothing |
| 8 | Links and navigation intact | `python3 tools/linkcheck.py` 0 faults; `python3 tools/urlmap.py` (prediction, no `--verify`) lists the five new paths and no moved path before merge; **`--verify` compares against the live sitemap, so it reports a disagreement of exactly the new pages until GitBook publishes them, and agrees again only after the merge** |
| 9 | Gates moved only where predicted | After the five pages: `linkcheck` 170 → 175 files, `pagelint` 162 → 167 pages with 0 errors, `urlmap` predicted 161 → 166; `shape` and `redirects` 0 failures with the redirect count unchanged (77). Expected to move with the pin and pages: `blockcheck --report` block count and baseline (Darker rows only: `git diff -U0 tools/blockcheck/baseline.tsv \| grep '^[+-]' \| grep -vi darker \| wc -l` is 0), `optioncheck` tables/rows (new Reference sections add rows; every new row must match). Must not move: `versioncheck` 0 of 18 (unless a pin is added, then its count is stated), `symbolcheck` entries rise by exactly the Darker rows added. A number that moves and was not predicted is a finding |
| 10 | Every V5 feature has a page | `for f in DarkerStartupPipelineValidation DarkerRequestScope DarkerCaching DarkerStreamingQueries DarkerTelemetry; do test -f contents/$f.md && grep -q "contents/$f.md" SUMMARY.md \|\| echo MISSING $f; done` prints nothing; `python3 tools/pagelint.py` 0 errors on each |
| 11 | The 42 post-release commits were triaged | **No instrument — checked by reading** the ledger of `git log 5.0.0..9d51a02` entries that touch documented behaviour (maintainer) |

Criteria 3, 5 and 11 are unmarked-risk criteria by nature; they are marked here so the acceptance walk does not discover them.

## Open questions

**Ruled by the maintainer on 2026-12-11** (numbered as asked; 4, 6, 7, 9 appear below the first block for readability):

1. **PR shape — per phase.** P0 tooling and pin first (banners only), then page repairs by group, then new pages. Phase boundaries are set in the design.
2. **V4 archive — none.** Upgrading readers are served by ❌/✅ pairs. *Closes the README's question 3.*
3. **Resilience default — pipelines are ✅, policies are supported-legacy**, conditional on ADR 0015 and `SampleMinimalApi` agreeing (P1 item 8).
5. **New pages — all V5 features, in this spec.** This enlarges scope from one new page to five and moves the criterion for them (AC10) from "reading" to a command. Consequence: expect more than one phase of page writing, and every behavioural claim in them is run with a control (AC5).

**Ruled, second round, 2026-12-11:**

7. **`symbolcheck` Darker ref — keep both** (ruling Q7): `('5.0.0', 'origin/master')`, documenting only what resolves at `5.0.0`. Phase 1 first measures whether `--verify-list` against `master` gives false positives; if it does, report before changing the ruling.
6. **Samples — survey, then ask per page** (ruling Q6). Phase 1 surveys what `SampleMinimalApi/Program.cs` and `SampleMauiTestApp` show at 5.0.0 for each of the five features. Where a page has a gap, I ask the maintainer per page, with the reuse/extend/new survey done (`brighter-sample-write-authorised-per-pr`). No page waits on a sample: a gap is a question, not a blocker.
4. **Brighter-only pages — add Darker links** (ruling Q4), as P1 item 11a.
8. **Pin the validation, caching, diagnostics and `Extensions.AspNetCore` packages now or only when a block needs them?** **Reframed by Q5:** all five new pages have C# blocks that need those packages, so recommend pinning them in Phase 1 alongside the P0 re-pin, measuring the restore against Brighter's packages once. Depends on that restore succeeding without conflict (`Microsoft.Extensions.Caching.Hybrid` and OpenTelemetry versions are the likely collisions).
9. **Page order — reader value first** (ruling Q9): `DarkerCaching.md` and `DarkerStreamingQueries.md`, then `DarkerTelemetry.md`, then `DarkerRequestScope.md` and `DarkerStartupPipelineValidation.md`. Consequence: `EFCoreQueryIntegration.md` and `QueryHandlerDependencies.md` are repaired in the bump phase *before* the request-scope page exists, so they must not link to it until it lands (a link to a page not yet written is a `linkcheck` MISSING FILE).

## Quality checklist (applied to this document)

- Readable with no prior context: yes — terms are defined where used, and `PROMPT.md` is not required.
- P0 / P1 / P2 distinct: yes (§ Scope).
- Specific files named: yes (§ Deliverables); samples named: `SampleMinimalApi`, `SampleMauiTestApp`.
- A command beside every number: the re-derivation table and § Current state carry them. One figure is quoted, not measured: "42 pages" in the `refs.csproj` comment (today's count is 23 banner pages plus 5 mentioning Darker; re-measure in Phase 1 with `grep -liE darker contents/*.md | wc -l`).
- Criteria each name an instrument or say they have none: yes.
