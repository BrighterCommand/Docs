# Spec 020: Darker V5 Bump — Tasks

**Status:** Tasks approved 2026-12-20 — Phase 2 closed at `543abe6`; Phase 3 closed at `7618bd9`; Phase 4 opened (60 of 76 done).
**Requirements:** approved 2026-12-11 · **Design:** approved 2026-12-13 · **Tasks:** approved 2026-12-20 · **Last close:** spec 019, `0860a3c`

**Five phases, 76 tasks, one pull request per phase.** Phases merge under `tools/README.md`
§ *One phase is one pull request*, in order, each before the next branch starts. Phases 1–4 change
published pages, so each needs the maintainer's merge sign-off **with the head-ref deletion asked
for by name in the same breath**. Phase 5 changes no page under `contents/`.

The phases are shaped by the design's deliverables, not by Research → Core → Supporting → Polish
(`design.md` § 3 gives the reasons). Phase 1 is a *tool and the corpus it checks in one PR*: the V5
pin and the repairs of the 43 blocks it breaks cannot merge apart, or `master` reddens. Phases 3 and 4
each open with their own probes, because the design names the numbers they rest on. Phase 2 is a
repair phase and its evidential product is the defect ledger.

---

## 1. Standing obligations — stated once, binding every task

They are not repeated per task. A task that seems to need one restated has forgotten this section.

**The programme's:**

1. **Re-derive any count before quoting it**, with the command beside the figure and **two methods
   that agree**. A figure inherited from `requirements.md`, `design.md`, `tools/README.md` or an
   earlier phase is stale until re-derived
2. **Record the mismatch before fixing it**, once, as a fact (*said A; measured B*), in § *Defect
   ledger* below. Then rewrite the text. Do not narrate how it was found, and do not leave the
   original standing beside the correction
3. **A check that has never failed has not been shown to work.** Every new check gets a red-proof
   with its output recorded, and **every control is two-way**: a known-present case and a
   known-absent one
4. **Prose and permission ship together**, read in both directions. Any command file a phase touches
   is checked: every tool its prose names is in its `allowed-tools`, and every grant is reached by
   its prose. **Anything a permission rule refuses is asked for, never worked around**
5. **Cite `CLAUDE.md`, `tools/README.md` and `design.md`; never restate them**
6. **Predict gate movement before the work, including "none"**, from `design.md` § 10 (the per-phase
   table), with the mechanism. Then reconcile, and explain any difference rather than adopting the
   new number
7. **A phase opens by reading what merged since the last close.** Run
   `git diff --name-only 0860a3c <phase base> -- contents` and read every block a non-programme PR
   changed as the phase's own (018 friction row 86); the helper is in `/spec:implement` step 3
8. **A recurrence check is a shape check over blocks, not a grep for the words**: fences read through
   `pagelint.Page`, committed, and red-proven three ways before its row is written — it reads the
   defect at *Before*, 0 at *After*, and a planted recurrence in the repaired shape (018 friction row 94)

**This spec's subject adds nine:**

9. **Document the 5.0.0 tag, never `HEAD`.** `master` of `../Darker` is 42 commits past the release
   (`git -C ../Darker rev-list --count 5.0.0..origin/master`). Read with `git -C ../Darker show 5.0.0:<path>`
   and `git -C ../Darker grep … 5.0.0`; a name present only at `HEAD` is **forthcoming** and no page
   mentions it. **Never modify `../Darker`**, and never run a build inside it
10. **A behavioural claim is run, with a control, against the released NuGet packages** — never a
    `ProjectReference` into `../Darker/src`. Probes live under `spec/020-darker_v5_bump/probe/`, one
    file each recording method, control and output (AC5). A scratch project goes under the session
    scratchpad, not under `contents/` or `tools/`
11. **A page links only to pages that exist when its PR merges.** A forward link is a `linkcheck`
    MISSING FILE. Phase 3 pages link to nothing Phase 4 writes (design § 3, Q9 consequence)
12. **A page touched only for the bump gets only the bump.** Move the text; do not improve it
    (requirements constraint 4). A prose change outside Phases 2–4's named items is a "while I'm here"
    and the backwards check (task 5.3) will report it
13. **Move the figure with its row.** Every commit that changes a gate figure changes the
    `tools/README.md` row in the same commit; a gate change and its README row are one task
    (019 friction row 103)
14. **Run `python3 tools/pagelint.py --plant` after any rule or vocabulary edit** and record the
    count it prints (9 of 9 today)
15. **Name a block by page and ordinal, and re-measure the ordinal at the commit you cite**

16. **Predictions are deltas on the count measured at the phase's opening.** A non-programme PR can merge between phases and move every absolute (`linkcheck`, `pagelint` pages, `urlmap`): #229 adds six pages and edits `SUMMARY.md`. Task N.1 of each phase records the opening counts; the prediction is "+k" against them, and `design.md` § 10's absolute figures are the counts as of `0860a3c`
17. **This spec writes no recurrence check of its own.** The four `symbolwatch.tsv` rows (task 2.13) are watchlist rows, red-proven two-way under obligation 3; AC3 is a grep that the maintainer reads (it has no instrument, and says so). Obligation 8 therefore binds only if a task adds a block-shape check — none is planned, and one that appears is red-proven three ways before its row is written

**Merge discipline:** branch before committing (`spec/020-phase-N-<slug>`); green gates before the PR
opens, and the gates predicted *unmoved* checked too; ask for sign-off and the head-ref deletion by
name in one sentence; then `gh pr checks N --watch` and `gh pr merge N --merge --admin --delete-branch`
once CI is green. **Every commit ends with the attribution lines the session carries.**

**Inherited, by citation:** 016's obligations 8–12 (`spec/016-compile_gate/tasks.md` § 1), 017's 13, 14,
16 and 17, 018's list and 019's § 1.

---

## 2. Predicted gate movement

`design.md` § 10 holds the per-phase table and the mechanism for each cell; it is cited, not copied.
The two figures that must be reconciled **first** in every phase are `blockcheck --report` and
`urlmap --verify`, the only gates whose movement the design predicts *without* a fixed number. A
number that moves and was not predicted is a **finding**, recorded in the defect ledger before it is
fixed.

---

## 3. Phase 1 — the bump (21 tasks, one PR) · changes pages, needs sign-off

**Branch:** `spec/020-phase-1-darker-v5-pin` · **Deliverable-shape:** a tool (the closed vocabulary and
both compile pins) and the corpus it checks — banners on 23 pages and the 43 blocks the pin breaks —
**in one PR** (`tools/README.md` rule 3; design D2). **Order:** 1.1–1.3 first; 1.4–1.8 may run in
parallel; 1.9 follows 1.4; 1.10–1.18 follow 1.6 and 1.7 and are independent of each other; 1.19–1.21
last.

- [x] **Task 1.1:** Open the phase: read what merged since `0860a3c`
  - Input: `git diff --name-only 0860a3c HEAD -- contents`; `/spec:implement` step 3
  - Output: a `### Phase 1 opening` note in § Phase notes listing every path under `contents/` changed since, and for each non-programme change the blocks read; or the line "none changed"
  - Notes: obligation 7. Run from the repo root; end the call at the repo root

- [x] **Task 1.2:** Re-derive the phase's inherited counts by two methods
  - Input: `design.md` §§ 1, 5.2, 9 (P1); the commands beside each figure there
  - Output: a table in § Phase notes under `### Phase 1 counts` with: pages with a Darker V4 banner (23), pages naming each V4-only package ID (8/7/6), usings by namespace (103/32/24/19/9/2), blocks the pin breaks (43) and the nine pages they sit on — **each by two methods** (e.g. blocks: report-diff, and a count of FAILED rows whose first-compile diagnostics name a V4-only namespace or `IQueryContext`), and the committed list `spec/020-darker_v5_bump/probe/p1-broken-blocks.tsv` (page, ordinal, first diagnostic)
  - Notes: obligation 1. If a figure differs from the design's, record *said A; measured B* in § Defect ledger before proceeding

- [x] **Task 1.3:** Record the phase's predicted gate movement
  - Input: `design.md` § 10, "After Phase 1" column; `tools/README.md` gate rows
  - Output: a `### Phase 1 prediction` table in § Phase notes with one row per gate (nine) — predicted value, mechanism, and a blank *measured* column that 1.20 fills
  - Notes: includes "none" rows (versioncheck, optioncheck, shape, redirects, `--plant`). Obligation 6

- [x] **Task 1.4:** Bump `APPLIES_TO` to Darker V5 and red-prove it
  - Input: `tools/pagelint.py:166–177`; `CLAUDE.md` § *Page banner*
  - Output: `grep -n '^APPLIES_TO' tools/pagelint.py` prints `('Brighter V10 and Darker V5', 'Brighter V10', 'Darker V5')`; the comment "latest release is 4.1.1" reads 5.0.0; a § Red-proof record red-proof row: **before `--fix`, `python3 tools/pagelint.py` prints `23 errors`** (known-present: the 23 V4 banners) **and, on a page whose banner already says Brighter V10, no error** (known-absent)
  - Notes: obligations 3 and 14. `python3 tools/pagelint.py --plant` recorded as `9 of 9`

- [x] **Task 1.5:** Update `CLAUDE.md` § *Page banner* and read `.claude/` for the claims changed
  - Input: `CLAUDE.md:198,208,211,222` (`grep -nE '4\.1\.1|Darker V4' CLAUDE.md`); `.claude/commands/spec/*.md`
  - Output: `grep -nE '4\.1\.1|Darker V4' CLAUDE.md | wc -l` prints 0 except lines that are a *historic measurement* (each listed in § Phase notes with its reason); `grep -rnE '4\.1\.1|Darker V4|Darker 4' .claude/ | wc -l` recorded with every hit read
  - Notes: no gate walks `.claude/`; the review checklist names this grep. The tuple in `CLAUDE.md` and `pagelint.py` must match: `diff <(grep '^APPLIES_TO' tools/pagelint.py) <(grep '^APPLIES_TO = ' CLAUDE.md)` prints nothing

- [x] **Task 1.6:** Re-pin `refs.csproj` to the nine V5 packages, with its README row
  - Input: `tools/blockcheck/refs/refs.csproj:156–168,279–282`; `design.md` § 5.3; `tools/README.md` row 9
  - Output: `grep -cE 'Paramore\.Darker[^"]*" Version="5\.0\.0"' tools/blockcheck/refs/refs.csproj` prints 9 and the three V4-only IDs print 0; the comment block says nine packages and the page count re-derived by `grep -liE darker contents/*.md | wc -l`; `dotnet build tools/blockcheck/refs/refs.csproj -c Release` succeeds with 0 warnings; the `tools/README.md` row that names the V4 Darker pin is changed in the same commit
  - Notes: obligation 13. The restore against Brighter's `grep -cE 'PackageReference Include="Paramore\.Brighter' tools/blockcheck/refs/refs.csproj` packages was measured in design P2; re-record the DLL count

- [x] **Task 1.7:** Mirror the Darker lines into `refs-v4.csproj`
  - Input: `tools/blockcheck/refs-v4/refs-v4.csproj`; the drift check in `tools/blockcheck.py` (`grep -n 'drifted' tools/blockcheck.py`)
  - Output: `blockcheck --report` runs (no "drifted … nothing was checked"); a § Red-proof record red-proof row: with 1.6 applied and 1.7 reverted the gate exits "nothing was checked" (known-present), with both applied it runs (known-absent)
  - Notes: depends on 1.6. Design D1

- [x] **Task 1.8:** Point `symbolcheck` at 5.0.0 and `origin/master`
  - Input: `tools/symbolcheck.py:105`
  - Output: line 105 reads `('5.0.0', 'origin/master')`; `python3 tools/symbolcheck.py --verify-list` still prints `All 25 entries still dead at both refs`; a § Red-proof record row proving the ref change takes effect, with a **temporary** `symbolwatch.tsv` row for `MissingHandlerException` (dead at 5.0.0, live at 4.1.1): **known-present** — with the ref list at `5.0.0`, `--verify-list` reports it `DEAD`; **known-absent** — with the ref list temporarily at `4.1.1`, it reports it `LIVE`; the row and the temporary ref are then removed (`git diff -U0 tools/symbolwatch.tsv` empty)
  - Notes: no permanent rows here (design D9: they wait for the page repairs in Phase 2)

- [x] **Task 1.9:** Retarget the 23 banners with `pagelint --fix`
  - Input: task 1.4's red state; `CLAUDE.md` § *Enforcement*
  - Output: `grep -rlE 'Darker V4' contents/ tools/ CLAUDE.md | wc -l` prints 0; `grep -rlE 'Darker V5' contents/ | wc -l` prints 23; `python3 tools/pagelint.py` prints `0 errors`; `git diff --stat -- contents` shows 23 files each changed by one banner line
  - Notes: `--fix` was refused by a permission rule in a scratch copy during design. **Ask for the grant, do not route around it** (obligation 4)

- [x] **Task 1.10:** Repair `QueryPipeline.md` (22 blocks)
  - Input: `spec/020-darker_v5_bump/probe/p1-broken-blocks.tsv`; `design.md` § 5.1 (the map); `python3 tools/blockcheck.py --explain QueryPipeline_<n>`
  - Output: every block in the TSV for this page is `BUILT` in `python3 tools/blockcheck.py --report`; `git diff contents/QueryPipeline.md` shows only `using` lines, `ExecuteAsync(…, cancellationToken: …)` call sites and namespace changes, no prose
  - Notes: obligation 12. Which of `Policies.Attributes`/`Logging.Attributes` each attribute needs is decided by the compiler (design P7). `[RetryableQuery]` stays here (Phase 2 moves it)

- [x] **Task 1.11:** Repair `DarkerBasicConfiguration.md` (10 blocks)
  - Input: the TSV; design § 5.1
  - Output: the page's 10 listed blocks `BUILT`; diff shows only compile repairs. The prose install lines (24–50) are **left for task 2.7**
  - Notes: includes the `using Paramore.Darker.AspNetCore` → `Extensions.DependencyInjection` change that is `AddDarker`'s receiver namespace

- [x] **Task 1.12:** Repair `DarkerConfigurationReference.md` (3 blocks)
  - Input: the TSV; design § 5.1
  - Output: the 3 listed blocks `BUILT`

- [x] **Task 1.13:** Repair `QueryPipelinePolicies.md` (2 blocks)
  - Input: the TSV; design § 5.1
  - Output: the 2 listed blocks `BUILT`; Q3's rewrite of this page is task 2.9, not here

- [x] **Task 1.14:** Repair `ImplementAQueryHandler.md` (2 blocks)
  - Input: the TSV
  - Output: the 2 listed blocks `BUILT`

- [x] **Task 1.15:** Repair `EFCoreQueryIntegration.md` (1 block)
  - Input: the TSV
  - Output: the listed block `BUILT`; the "Scoped Handler Lifetime" section prose untouched (task 2.12)

- [x] **Task 1.16:** Repair `QueryPatterns.md` (1 block)
  - Input: the TSV; the `ExecuteAsync(query, cancellationToken)` call at line 312
  - Output: the listed block `BUILT`

- [x] **Task 1.17:** Repair `ShowMeTheCode.md` (1 block)
  - Input: the TSV
  - Output: the listed block `BUILT`

- [x] **Task 1.18:** Repair `TestingQueryHandlers.md` (1 block)
  - Input: the TSV; `contents/TestingQueryHandlers.md:160` (`_queryProcessor.ExecuteAsync(query, CancellationToken.None)`)
  - Output: the listed block `BUILT`. **Handler** `ExecuteAsync(query, CancellationToken.None)` calls at lines 40, 62, 112 are *unchanged* (design D4), so only the processor call changes

- [x] **Task 1.19:** Re-derive the baseline and scaffold units with the tool
  - Input: `python3 tools/blockcheck.py --report` output; the `SCAFFOLD RULE` lines; `tools/blockcheck/scaffold/pages.tsv`; `tools/README.md` § blockcheck
  - Output: `blockcheck --report` ends `997 blocks: 893 BUILT, 75 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE` and `0 findings`; `scaffold rule: 97 units checked, 0 violations`; `git diff -U0 tools/blockcheck/baseline.tsv tools/blockcheck/verdicts.tsv | grep -E '^[+-][^+-]' | grep -vFf <(grep -lE 'Darker V[45]' contents/*.md) | wc -l` prints 0 (it prints 2 for a changed non-Darker row, 0 for a changed Darker-page row, and does not count the `---`/`+++` headers)
  - Notes: the baseline is re-derived by the tool, never edited by hand. The scratch run listed 57 `SCAFFOLD RULE` lines (design § 12); record that they clear

- [x] **Task 1.20:** Red-prove the V5 pin, then run all nine gates and reconcile
  - Input: tasks 1.3, 1.19; `tools/README.md` gate rows
  - Output: (a) § Red-proof record row — **known-present:** a temporary untracked page under `contents/` with a Darker block `using Paramore.Darker.AspNetCore;` makes `blockcheck --report` report a finding; **known-absent:** the same block with `using Paramore.Darker.Extensions.DependencyInjection;` builds; the page is then deleted (`git status --short contents` clean of it). (b) the *measured* column of the § Phase notes prediction table filled for all nine gates, every difference explained
  - Notes: obligation 3 and 6. `urlmap --verify` is expected `161 agree`: Phase 1 adds no page

- [x] **Task 1.21:** Open the Phase 1 PR and ask for the merge sign-off
  - Input: tasks 1.4–1.20; `.github/workflows/docs.yml`
  - Output: a PR whose body lists the nine gate results and the reconciliation; the question "Merge #N and delete `spec/020-phase-1-darker-v5-pin`?" put to the maintainer in its own paragraph; after merge, `git log -1 --format=%h master` recorded as the Phase 1 close in § Phase notes
  - Notes: commits end with the attribution lines the session carries

---

## 4. Phase 2 — the audit (19 tasks, one PR) · changes pages, needs sign-off

**Branch:** `spec/020-phase-2-darker-audit` · **Shape:** a repair phase — what compiles and is no longer true.
Its evidential product is § Defect ledger. **Order:** 2.1–2.2 first; probes 2.3–2.6 are independent and precede the
pages they decide; 2.7–2.12 follow their probe; 2.13 follows all page tasks; 2.14–2.17 last.

- [x] **Task 2.1:** Open the phase: readings, counts, prediction
  - Input: obligations 1, 6, 7; `git diff --name-only <Phase 1 close> HEAD -- contents`
  - Output: `### Phase 2 opening` in § Phase notes with the path list, re-derived counts by two methods (blocks naming `RetryableQuery`: design says 16, `grep -c RetryableQuery` per page against the repaired pages; the two corpus lines naming `MissingHandler*`; pages naming `Paramore.Darker.(AspNetCore|Policies|QueryLogging)` and `SimpleInjector|LightInject`) and the prediction table for "After Phase 2"
  - Notes: the unfixed `dotnet add package` lines are the AC3 baseline (30 lines today)

- [x] **Task 2.2:** Read the 14 pages that did not break and list every V4-specific claim
  - Input: the 14 banner pages with 0 broken blocks (`AggregationQueryPatterns`, `BasicConcepts`, `CQRSWithBrighterAndDarker`, `CQRSUseCasesAndPatterns`, `DarkerAndBrighterPipelines`, `Glossary`, `ParameterizedQueryPatterns`, `PaginationQueryPatterns`, `ProjectionQueryPatterns`, `QueriesAndQueryObjects`, `QueryHandlerDependencies`, `QueryObjectValidation`, `QueryResultTypes`, `WhyBrighter`); the 5 non-banner pages that mention Darker (`DispatchingARequest`, `FAQ`, `GetStarted`, `ReturningResultsFromAHandler`, `RequestValidation`)
  - Output: a 19-row table in § Phase notes `### Phase 2 read`, one row per page: *read; nothing V4-specific* or *claim at line N: …*; every claim becomes a task or a § Defect ledger row
  - Notes: greps find strings; this is the reading that finds the rest (design § 12, first risk). `CQRSWithBrighterAndDarker.md` has `ExecuteAsync(query, cancellationToken)` at 476 — it did not appear in the 43, so confirm why before assuming it is correct

- [x] **Task 2.3:** Probe P6 — what V5 does on a missing handler and a missing decorator
  - Input: `design.md` § 9 (P6); scratch project against `Paramore.Darker 5.0.0` and `.Extensions.DependencyInjection 5.0.0`; ADR 0025; `QueryPipelineRules.cs`
  - Output: `spec/020-darker_v5_bump/probe/p6-missing-handler.md` with method, the **control** (a registered handler and a registered decorator, which run) and the output: the exception type and message for (a) no handler, (b) `[RetryableQuery]` without `AddPolicies()`/`AddDefaultPolicies()`, (c) the same with `ValidatePipelines()`
  - Notes: obligation 10. The result is what tasks 2.7 and 2.8 print

- [x] **Task 2.4:** Probe — does `[RetryableQuery]` still retry at 5.0.0, and does the pipeline replace it
  - Input: ADR 0015; `RetryableQueryAttribute.cs` `[Obsolete]` text; scratch project
  - Output: `spec/020-darker_v5_bump/probe/p9-retry.md`: a handler that fails twice then succeeds under (a) `[RetryableQuery]` + `AddDefaultPolicies()` and (b) `[UseResiliencePipeline]` + `AddResiliencePipelines`, with attempt counts; **control:** an unregistered pipeline name throws `ConfigurationException`; **known-absent:** a handler with neither attribute fails on the first attempt
  - Notes: decides how task 2.9 words ❌/✅ — "obsolete but works" is a behavioural claim

- [x] **Task 2.5:** Probe — `[ValidateQuery]`, `UseDataAnnotations()` and `UseFluentValidation()`
  - Input: ADR 0020; `src/Paramore.Darker.Validation*` at 5.0.0; scratch project
  - Output: `spec/020-darker_v5_bump/probe/p10-validation.md`: an invalid query throws `QueryValidationException` (names the property); **control:** a valid query reaches the handler; **known-absent:** an invalid query without `[ValidateQuery]` also reaches the handler
  - Notes: decides task 2.10

- [x] **Task 2.6:** Probe — what `Paramore.Darker.Testing` provides and whether the testing page reinvents it
  - Input: `git show 5.0.0:src/Paramore.Darker.Testing/FakeQueryProcessor.cs`; `contents/TestingQueryHandlers.md`
  - Output: `spec/020-darker_v5_bump/probe/p11-testing.md`: the public surface of `FakeQueryProcessor` read from the tag, and one sentence per page section saying whether it is still the right advice; any claim run gets a control
  - Notes: no page edit here; task 2.12 uses it

- [x] **Task 2.6a:** Repair every sync Darker attribute on `ExecuteAsync` and correct the design's attribute names (ledger rows 30, 31)
  - Input: ledger rows 30–31; probe `probe/p19-read-audit.md` (a), (c); the 43 lines (`QueryPipeline.md` 31, `CQRSWithBrighterAndDarker.md` 4, `DarkerAndBrighterPipelines.md` 2, `ImplementAQueryHandler.md` 2, `QueryPatterns.md` 2, `ShowMeTheCode.md` 2); `design.md` § 5.1, § 8.1, § 8.3; probes p6 and p9 if already run
  - Output: every Darker attribute above an `ExecuteAsync` is its `<Name>AttributeAsync` form, or the block is a labelled ❌ sync example; `design.md` § 8.1 and § 8.3 and § 5.1 name `CacheableQueryAttributeAsync`, `QueryDbSpanAttributeAsync` and the async resilience attribute the compiler accepts; a new sync-attribute-on-`ExecuteAsync` count by two methods is 0 outside ❌ blocks; a **control** run shows one repaired block executes (does not throw `ConfigurationException`)
  - Notes: compile-and-run repair of lines only (obligation 12: no prose here — 2.8 and 2.9 own prose). Where the resilience attribute's name is not settled, wait for probe 2.4. Filing a `pagelint` rule 8 extension for Darker is **later work**, not this task. Ledger rows 30–31 are closed here, not by 2.8/2.9/3.7/4.6

- [x] **Task 2.7:** Rewrite the install and troubleshooting prose in `DarkerBasicConfiguration.md`
  - Input: lines 24–50 and 403–436; probe p6; design § 5.1 (map); `CLAUDE.md` § *Version markers on code*
  - Output: `grep -nE 'dotnet add package Paramore\.Darker\.(AspNetCore|Policies|QueryLogging)|Install-Package Paramore\.Darker\.(AspNetCore|Policies|QueryLogging)' contents/DarkerBasicConfiguration.md | wc -l` prints 0 outside a block labelled ❌; a ✅ block installs `Paramore.Darker` and `Paramore.Darker.Extensions.DependencyInjection`; line 409's `MissingHandlerException` is replaced by the exception probe p6 observed
  - Notes: obligations 9–12. A V4 reader's package list is a ❌ block, not a deletion

- [x] **Task 2.8:** Update `QueryPipeline.md` prose for V5
  - Input: probes p6, p9; the page's `RetryableQuery` blocks (`grep -n RetryableQuery contents/QueryPipeline.md`); line 718
  - Output: `MissingHandlerDecoratorException` no longer appears (`grep -c MissingHandlerDecoratorException contents/QueryPipeline.md` is 0); blocks that *teach new work* use `[UseResiliencePipeline]`; blocks that illustrate the legacy path stay and are labelled; ❌/✅ where both forms show
  - Notes: the page is 889 lines — over the ~500-line guideline. **Do not split it here**; record "split candidate" in § Friction ledger

- [x] **Task 2.9:** Rewrite `QueryPipelinePolicies.md` — resilience pipelines current, policies supported-legacy (Q3)
  - Input: ADR 0015; probe p9; `SampleMinimalApi/Program.cs` at 5.0.0; `contents/PolicyRetryAndCircuitBreaker.md` for how Brighter's page frames the same
  - Output: the page's `##` headings stay qualified and unique (`python3 tools/pagelint.py contents/QueryPipelinePolicies.md` 0 errors); an `[UseResiliencePipeline]` section is first, the `[RetryableQuery]`/`AddPolicies` section is labelled ❌ obsolete-but-works citing the `[Obsolete]` message from the source; every code block `BUILT`
  - Notes: Q3 ruling, conditional on the ADR and the sample, both already met (design D5). If the probe shows `AddPolicies` is not usable together with pipelines, stop and report

- [x] **Task 2.10:** Rewrite `QueryObjectValidation.md` as the V5 validation page
  - Input: probe p10; ADR 0020; the page's three `##` sections
  - Output: the page shows `[ValidateQuery]`, `UseDataAnnotations()`, `UseFluentValidation()` with blocks `BUILT` against the pin; `grep -nE 'ValidateQuery|QueryValidationException' contents/QueryObjectValidation.md | wc -l` ≥ 3; constructor validation stays (it is still advice)
  - Notes: the page's opening sentence changes, so the `description:` front matter is re-derived by `python3 tools/pagelint.py --fix` and the opening-sentence rule (`CLAUDE.md` § *The opening sentence*) is met

- [x] **Task 2.11:** Replace the stale paragraph in `RequestValidation.md`
  - Input: `contents/RequestValidation.md:517–518`; task 2.10's page
  - Output: `grep -n 'planned but not yet shipped' contents/RequestValidation.md` prints nothing; the paragraph links `[Query Object Validation](/contents/QueryObjectValidation.md)`; `git diff --stat contents/RequestValidation.md` shows one hunk
  - Notes: a Brighter-banner page; this paragraph is its only edit (requirements, out of scope). AC7

- [x] **Task 2.12:** Audit the lifetime and testing pages against V5
  - Input: probe p11; `contents/EFCoreQueryIntegration.md:121` ("Scoped Handler Lifetime for EF Core"); `contents/QueryHandlerDependencies.md:52`; `contents/TestingQueryHandlers.md`; ADR 0023, 0024, 0026; the `README.md` of the tag
  - Output: for each of the three pages, either "unchanged — read at 5.0.0, claim true because …" or a rewritten section whose behavioural claim is backed by a run recorded in `spec/020-darker_v5_bump/probe/p12-lifetimes.md` with the control (a Scoped handler gets a **different** `DbContext` than the controller without `AddDarkerRequestScope()`)
  - Notes: **no link to a request-scope page** — it does not exist until Phase 4 (obligation 11). Say only what 5.0.0 does

- [x] **Task 2.12a:** Repair the residue pages no other Phase 2 task owns (ledger rows 32–36)
  - Input: ledger rows 32, 33, 34, 35, 36; probes p9, p12, p19 (b); pages `CQRSWithBrighterAndDarker.md` (216–240, 250, 393–395, 417–418, 476, 880), `ImplementAQueryHandler.md` (167, 441), `QueryHandlerDependencies.md` (97), `DarkerBasicConfiguration.md` (369, 418), `DarkerConfigurationReference.md` (40), `Glossary.md` (73), `DarkerAndBrighterPipelines.md` (56)
  - Output: (32) `ExecuteAsync(query, cancellationToken: cancellationToken)` at `CQRSWithBrighterAndDarker.md:476` and the block builds; (33) the 7 gone-namespace `using` lines removed or inside ❌ blocks; (34) each remaining Scoped-`QueryProcessor` claim says what probe p12 observed, with no link to a request-scope page (obligation 11); (35) *What Darker Provides* names validation, resilience pipelines, caching, streaming, telemetry and startup validation, linking only to pages that exist today; (36) `RetryableQuery` in the two prose lines reads as probe p9 found it ("obsolete but works"), not as current advice
  - Notes: runs after 2.12 because it uses p12. Rows 32–36 are closed here. Obligations 9–12. One sentence per site; do not rewrite the pages

- [x] **Task 2.13:** Add the Darker rows to `symbolwatch.tsv` and red-prove them
  - Input: `tools/symbolwatch.tsv` header; design § 9 P3; `git -C ../Darker grep -lw <name> 5.0.0 -- 'src/*.cs'` and at `origin/master`
  - Output: `awk -F'\t' '$2=="darker"' tools/symbolwatch.tsv | wc -l` prints 4 (`MissingHandlerException`, `MissingHandlerDecoratorException`, `SimpleInjectorHandlers`, `LightInjectHandlers`), each resolved **two ways at both refs** with the commands and 0/0 counts in § Red-proof record; `python3 tools/symbolcheck.py` prints `No watchlisted symbols found (29 entries, …)`; `--verify-list` prints `All 29 entries still dead`. **Red-proof, two-way:** a temporary page containing `MissingHandlerException` fails the gate (known-present); one containing `AddDarker` passes (known-absent, a live name); the page is deleted
  - Notes: `AddPolicies` is **not** a row — it is live at 5.0.0. Depends on 2.7 and 2.8, which remove the only two corpus hits. Obligation 13: the `tools/README.md` symbolcheck row's entry count moves in the same commit

- [x] **Task 2.14:** Triage the 42 commits after 5.0.0
  - Input: `git -C ../Darker log --oneline 5.0.0..9d51a02` (42 lines); the pages' claims
  - Output: `spec/020-darker_v5_bump/probe/p13-post-release.md`: one row per commit that changes behaviour or public API (`git show --stat`), each marked *a page quotes this: yes/no*; the `IQueryContext` caller-token and stream-cancellation commits are listed as **forthcoming** and no page mentions them (`grep -rnE 'CancellationToken' contents/DarkerStreamingQueries.md` is a Phase 3 check)
  - Notes: AC11. **Read the tag for pages, `HEAD` only for this list** (obligation 9)

- [x] **Task 2.15:** Prove the AC3 grep and the AC6 residue
  - Input: AC3 and AC6 in `requirements.md`
  - Output: § Phase notes `### Phase 2 AC3` with the full AC3 grep output (every line inside a ❌ block, each by file:line), and `grep -nE '4\.1\.1' CLAUDE.md tools/pagelint.py tools/blockcheck/refs/refs.csproj tools/symbolcheck.py` with each surviving line read and justified
  - Notes: AC3 and the AC6 residue are "no instrument — checked by reading": the maintainer reads this table at acceptance

- [x] **Task 2.16:** Run all nine gates and reconcile against the Phase 2 prediction
  - Input: task 2.1's prediction; `tools/README.md`
  - Output: the *measured* column of § Phase notes `### Phase 2 prediction` for every gate; `python3 tools/pagelint.py --plant` recorded; the `symbolcheck` row's entry count changed in the same commit as 2.13
  - Notes: `urlmap --verify` expected `161 agree` (no page added)

- [x] **Task 2.17:** Open the Phase 2 PR and ask for the merge sign-off
  - Input: tasks 2.1–2.16
  - Output: a PR whose body lists the gate reconciliation and the probe files; the sign-off question with the head-ref deletion named; the Phase 2 close recorded in § Phase notes

---

## 5. Phase 3 — caching and streaming (13 tasks, one PR) · changes pages, needs sign-off

**Branch:** `spec/020-phase-3-caching-streaming` · **Shape:** a probe first (unmeasured number P5), then two
pages and the Reference sections they own (reader value first, Q9). **Order:** 3.1–3.3 first; 3.4–3.7 are
independent probes/asks; pages follow.

- [x] **Task 3.1:** Open the phase: readings, counts, prediction
  - Input: obligations 1, 6, 7; `design.md` § 10 "After Phase 3"
  - Output: `### Phase 3 opening` in § Phase notes, with the path list since the Phase 2 close and the prediction table

- [x] **Task 3.2:** Probe P5 — does `optioncheck` skip or mis-bind a Darker options table?
  - Input: `design.md` § 9 (P5); `tools/optioncheck/` (`Binding.cs`, `Synthesise.cs`); an existing Brighter options table for the *known-present* shape
  - Output: `spec/020-darker_v5_bump/probe/p5-optioncheck.md`: a scratch page (outside `contents/`, passed by path to `dotnet run --project tools/optioncheck -- <path>`) with (a) a Brighter options table, which must bind, and (b) a Darker options table; the result for (b); the decision "Reference sections use tables / use prose lists"
  - Notes: the design rests on this number; it is measured **before any table is written**. If (b) mis-binds, tasks 3.9 and 4.9 use lists, and the § Phase notes prediction for `optioncheck` is "unmoved"

- [x] **Task 3.3:** Probe P8 — does `AddHandlersFromAssemblies` register stream handlers?
  - Input: `git grep -n 'IStreamQueryHandler' 5.0.0 -- 'src/Paramore.Darker.Extensions.DependencyInjection'`; scratch project
  - Output: `spec/020-darker_v5_bump/probe/p8-stream-registration.md`: a stream handler is found by `AddHandlersFromAssemblies`; **control:** a class that is not a handler is not
  - Notes: decides the content of the streaming page's Step 3

- [x] **Task 3.4:** Ask the maintainer per page about samples (Q6) for caching and streaming
  - Input: `design.md` § 7 (the survey); `SampleMinimalApi/Program.cs` at 5.0.0
  - Output: the question put to the maintainer for each of `DarkerCaching.md` and `DarkerStreamingQueries.md`, with the survey attached; the answers recorded in § Phase notes; no page waits
  - Notes: a sample PR to `../Darker/samples` needs a fresh ask with the reuse/extend/new survey done (memory: per-PR). The default if unanswered: inline code, no sample link

- [x] **Task 3.5:** Probe the caching behaviour with controls
  - Input: ADR 0021; `Caching/README.md` at 5.0.0; `CacheableQueryAttribute*.cs`, `CachingOptions.cs`; scratch project with `Paramore.Darker.Caching 5.0.0`
  - Output: `spec/020-darker_v5_bump/probe/p14-caching.md`: (a) a hit does not run the handler — **control:** the first call runs it, a different key misses; (b) expiry — **control:** a call inside the window hits; (c) tag eviction via `CacheableQueryAttribute.CacheTag` in `Bag` — **control:** an untagged entry survives; (d) the default key for a query with and without `IAmCacheable`
  - Notes: obligation 10

- [x] **Task 3.6:** Probe the streaming behaviour with controls
  - Input: ADR 0019; `StreamQueryHandler.cs`, `QueryProcessor.ExecuteStream` at 5.0.0; scratch project
  - Output: `spec/020-darker_v5_bump/probe/p15-streaming.md`: (a) an exception thrown mid-stream surfaces at the `MoveNextAsync` that reached it — **control:** an exception before the first item; (b) cancellation stops enumeration — **control:** an uncancelled token enumerates fully; (c) `[StreamQueryLogging]` and `[UseResiliencePipelineStream]` apply
  - Notes: the cancellation *span recording* behaviour changed after 5.0.0 (design § 5.4, forthcoming) and is not described

- [x] **Task 3.7:** Write `contents/DarkerCaching.md`
  - Input: `design.md` § 8.1 (outline, banner, opening sentence); probe p14; task 3.4's answer
  - Output: the page exists with the banner `> **How-to** · Applies to **Darker V5** · Prerequisites: [Darker Basic Configuration](/contents/DarkerBasicConfiguration.md)`, six `## Step N:` headings and `## Further Reading`, its opening sentence ≤ 200 rendered characters, `description:` front matter from `python3 tools/pagelint.py --fix`; every `csharp` block `BUILT` in `blockcheck --report` with `using` directives; ~190 lines (`wc -l`)
  - Notes: Further Reading links only pages that exist (no Telemetry page yet — obligation 11)

- [x] **Task 3.8:** Write `contents/DarkerStreamingQueries.md`
  - Input: `design.md` § 8.2; probes p8, p15; task 3.4's answer
  - Output: the page exists, five `## Step N:` headings plus `## Further Reading`, banner as design § 8.2, blocks `BUILT`; `grep -nE 'caller.*cancel|IQueryContext.*Cancellation' contents/DarkerStreamingQueries.md | wc -l` prints 0 (forthcoming behaviour not described); ~170 lines
  - Notes: the `ExecuteStream` call uses `cancellationToken:` by name (design D4)

- [x] **Task 3.9:** Add the caching Reference section to `DarkerConfigurationReference.md`
  - Input: `design.md` § 8.6; probe p5's decision; `CachingOptions.cs`
  - Output: a `## Darker Caching Options` section (qualified, unique: `python3 tools/pagelint.py contents/DarkerConfigurationReference.md` 0 errors), with a table or list per probe p5
  - Notes: streaming has no option of its own and gets none

- [x] **Task 3.10:** Nest the two pages in `SUMMARY.md` and check the prediction
  - Input: `design.md` § 6; `SUMMARY.md:143–162`
  - Output: `* [Caching Query Results](/contents/DarkerCaching.md)` nested under *Query Pipeline and Decorators* and `* [Streaming Queries](/contents/DarkerStreamingQueries.md)` under *Queries and Query Objects*; `python3 tools/urlmap.py | grep -E 'darkercaching|darkerstreamingqueries'` prints both at 3 segments; `git diff -U0 .gitbook.yaml` is empty; `python3 tools/urlmap.py --redirects` prints no new block
  - Notes: sub-topic nesting; no URL of an existing page moves

- [x] **Task 3.11:** Link the new pages from the pages that elaborate them
  - Input: `contents/QueryPipeline.md`, `contents/QueriesAndQueryObjects.md`, `contents/QueryResultTypes.md` § *Further Reading*
  - Output: one added `[Caching Query Results](/contents/DarkerCaching.md)` link in `QueryPipeline.md` and one `[Streaming Queries](…)` in `QueriesAndQueryObjects.md`; `python3 tools/linkcheck.py` 0 faults
  - Notes: Further Reading lines only; no body edit (obligation 12), **with one recorded exception:** the single sentence at `QueryResultTypes.md:102` ("`IEnumerable` (for streaming scenarios)", ledger row 37) is corrected to point at `IStreamQuery`/`ExecuteStream` and the new streaming page, because that is the page that makes the claim wrong

- [x] **Task 3.12:** Glossary check for terms the two pages introduce
  - Input: `grep -n -iE 'hybrid|stream query|cache hit' contents/Glossary.md`
  - Output: either "already defined: <entry>" in § Phase notes or new entries for *Hybrid cache* and *Stream query* in `contents/Glossary.md`, linked from the new pages' first mention
  - Notes: edit nothing already defined

- [x] **Task 3.13:** Run all nine gates, reconcile, open the PR and ask for sign-off
  - Input: task 3.1's prediction; `tools/README.md`
  - Output: the *measured* column of `### Phase 3 prediction` filled; `blockcheck --report` block and baseline counts moved by exactly the new blocks (each `BUILT`) with `tools/README.md` row 9 changed in the same commit; `urlmap --verify` disagrees by exactly 2 until publish (recorded, not hidden); `urlmap` predicted is **+2 paths** over task 3.1's count; `linkcheck` **+2 files** and `pagelint` **+2 pages** against the counts recorded at task 3.1; the PR and the sign-off question with the head-ref deletion named
  - Notes: obligation 13

---

## 6. Phase 4 — telemetry, request scope, startup validation, Brighter links (16 tasks, one PR) · changes pages, needs sign-off

**Branch:** `spec/020-phase-4-telemetry-request-scope` · **Shape:** three pages, three Reference sections, the Q4 links and the
two deferred links from Phase 2. **Order:** 4.1 first; 4.2–4.5 independent; pages follow their probe.

- [x] **Task 4.1:** Open the phase: readings, counts, prediction
  - Input: obligations 1, 6, 7; `design.md` § 10 "After Phase 4"
  - Output: `### Phase 4 opening` in § Phase notes, with the path list since the Phase 3 close and the prediction table

- [x] **Task 4.2:** Ask the maintainer per page about samples (Q6) for telemetry
  - Input: `design.md` § 7
  - Output: the question for `DarkerTelemetry.md` and the answer recorded in § Phase notes
  - Notes: `DarkerRequestScope.md` and `DarkerStartupPipelineValidation.md` link to `SampleMinimalApi` as it is — no ask

- [x] **Task 4.3:** Probe telemetry with an in-memory exporter
  - Input: ADR 0017, 0018; `Extensions.Diagnostics` at 5.0.0; scratch project with `OpenTelemetry` in-memory exporters
  - Output: `spec/020-darker_v5_bump/probe/p16-telemetry.md`: the span name, kind and tags for a query and for a `[QueryDbSpan]` step, and the metric names — as emitted, not as the ADR states; **control:** without `AddDarkerInstrumentation` no Darker span is exported
  - Notes: attribute names are what a reader copies, so they come from the run

- [x] **Task 4.4:** Probe the request scope with a control
  - Input: `SampleMinimalApi/Program.cs:12–16,39–40`; `release_notes.md` spec 015 at the tag; scratch project
  - Output: `spec/020-darker_v5_bump/probe/p17-request-scope.md`: the `DbContext` instance in the handler equals the one in the endpoint with `AddDarkerRequestScope()`; **control:** without it the instances differ; and `ScopeAffinity.AlwaysNew` with two concurrent queries does not share
  - Notes: the sample's own comment makes this claim; the page re-measures it

- [x] **Task 4.5:** Probe startup validation with controls
  - Input: ADR 0025; `PipelineValidationExtensions.cs`; scratch project
  - Output: `spec/020-darker_v5_bump/probe/p18-validate-pipelines.md`: an unregistered decorator throws `PipelineValidationException` at host start with `throwOnError: true` and only logs with `false`; **control:** a correct registration starts; and an `internal` handler registered explicitly runs but fails validation
  - Notes: depends on probe p6's wording

- [x] **Task 4.6:** Write `contents/DarkerTelemetry.md`
  - Input: `design.md` § 8.3; probe p16; task 4.2's answer; `contents/Telemetry.md` (Brighter) for cross-link
  - Output: the page exists with banner `… Prerequisites: [Query Pipeline and Decorators](/contents/QueryPipeline.md)`, five `## Step N:` headings plus `## Further Reading`, blocks `BUILT`, ~150 lines; the page links `[Telemetry](/contents/Telemetry.md)` and **Caching Query Results** (which now exists)
  - Notes: the file name begins `Darker…` because `Telemetry.md` is Brighter's

- [x] **Task 4.7:** Write `contents/DarkerRequestScope.md`
  - Input: `design.md` § 8.4; probe p17; `SampleMinimalApi/Program.cs`
  - Output: the page exists with the two-link banner from design § 8.4, five `## Step N:` headings plus `## Further Reading` linking the sample path `Darker/samples/SampleMinimalApi/`; blocks `BUILT`; ~150 lines
  - Notes: `AddDarkerRequestScope()` is shown **before** `AddDarker`, per the README at the tag

- [ ] **Task 4.8:** Write `contents/DarkerStartupPipelineValidation.md`
  - Input: `design.md` § 8.5; probes p6, p18; `contents/PipelineValidation.md` (Brighter's page for the same feature)
  - Output: the page exists, four `## Step N:` headings plus `## Further Reading`, banner as design § 8.5, blocks `BUILT`, links `[Pipeline Validation](/contents/PipelineValidation.md)`; ~120 lines
  - Notes: replaces V4's `MissingHandlerDecoratorException` advice with observed behaviour

- [ ] **Task 4.9:** Add the three Reference sections to `DarkerConfigurationReference.md`
  - Input: `design.md` § 8.6; probe p5's decision; probes p16–p18
  - Output: `## Darker Request Scope Options`, `## Darker Pipeline Validation Options`, `## Darker Telemetry Options`; the page now has five unique qualified `##` headings plus *Further Reading* (`grep -c '^## ' contents/DarkerConfigurationReference.md`); `pagelint` 0 errors

- [ ] **Task 4.10:** Nest the three pages in `SUMMARY.md`
  - Input: `design.md` § 6
  - Output: the three entries nested under *Darker Basic Configuration*, *How to Implement a Query Handler* and *Query Pipeline and Decorators* as in the design; `python3 tools/urlmap.py | grep -E 'darkertelemetry|darkerrequestscope|darkerstartuppipelinevalidation'` prints three paths of 3 segments; `.gitbook.yaml` diff empty; `python3 tools/urlmap.py` shape line still `deepest 4 of 4` or less
  - Notes: sub-topic nesting

- [ ] **Task 4.11:** Link the request-scope page from the two pages Phase 2 left alone
  - Input: `contents/EFCoreQueryIntegration.md:121`, `contents/QueryHandlerDependencies.md:52`; task 2.12's note
  - Output: a `[Sharing the Request Scope with Darker](/contents/DarkerRequestScope.md)` link in each page's relevant section or *Further Reading*; `python3 tools/linkcheck.py` 0 faults

- [ ] **Task 4.12:** Decide and write the `IQueryContext.Bag` documentation (Q4 target for `UsingTheContextBag.md`)
  - Input: `grep -rn 'Bag' contents/Query*.md contents/Darker*.md` (empty today); `contents/UsingTheContextBag.md`; `git show 5.0.0:src/Paramore.Darker/IQueryContext.cs`; `contents/DarkerAndBrighterPipelines.md` (70 lines)
  - Output: a short `##` section on `IQueryContext.Bag` in the page where it fits (default `DarkerAndBrighterPipelines.md`), backed by a run with a control (a decorator writes, the handler reads; a handler without the decorator sees nothing); the choice and its reason recorded in § Phase notes
  - Notes: if no existing page fits, **ask the maintainer** rather than creating a sixth page

- [ ] **Task 4.13:** Add the Q4 Further Reading links to the four Brighter pages
  - Input: `contents/PolicyRetryAndCircuitBreaker.md`, `PolicyFallback.md`, `Telemetry.md`, `UsingTheContextBag.md`; requirements P1 item 11a
  - Output: one link each (→ `QueryPipelinePolicies.md`, `QueryPipelinePolicies.md`, `DarkerTelemetry.md`, the task 4.12 page); `git diff --stat -- contents/PolicyRetryAndCircuitBreaker.md contents/PolicyFallback.md contents/Telemetry.md contents/UsingTheContextBag.md` shows only *Further Reading* hunks and **no banner change** (`grep -m1 '^> \*\*' <each>` still `Applies to **Brighter V10**`); `FeatureSwitches.md` is untouched and the decision (no Darker counterpart; the one ADR 0010 hit is a Brighter comparison) is recorded in § Phase notes
  - Notes: obligation 12

- [ ] **Task 4.14:** Glossary check for terms the three pages introduce
  - Input: `grep -n -iE 'request scope|scope affinity|pipeline validation' contents/Glossary.md`
  - Output: "already defined" lines in § Phase notes or new entries for *Request scope* and *Scope affinity*

- [ ] **Task 4.15:** Run all nine gates, reconcile against the Phase 4 prediction
  - Input: task 4.1's prediction; `tools/README.md`
  - Output: the *measured* column filled: `linkcheck` **+3 files** and `pagelint` **+3 pages** against the counts recorded at task 4.1, `urlmap` predicted **+3 paths** over task 4.1's count and `--verify` disagreeing by exactly the pages added in Phases 3 and 4 (5) until publish, `blockcheck` row 9 changed in the same commit, `optioncheck` per probe p5; every difference explained
  - Notes: obligations 6 and 13

- [ ] **Task 4.16:** Open the Phase 4 PR and ask for the merge sign-off
  - Input: tasks 4.1–4.15
  - Output: a PR with the reconciliation; the sign-off question with the head-ref deletion named; the Phase 4 close in § Phase notes; **after publish**, `python3 tools/urlmap.py --verify` run again and recorded as `agree` at task 4.1's recorded count plus 5
  - Notes: the post-publish `--verify` is the only place the redirect deliverable is seen to be unneeded

---

## 7. Phase 5 — acceptance (7 tasks, one PR) · changes no page

**Branch:** `spec/020-phase-5-acceptance`. The phase owns the walk, the backwards check, both ledgers and
the closing. **The maintainer approves the walk and writes `.accepted`.**

- [ ] **Task 5.1:** Walk the criteria marked "no instrument" first
  - Input: `requirements.md` § *Acceptance criteria* — 3, 5, 6 (surviving lines) and 11
  - Output: § Acceptance walk `### Acceptance walk` rows for each, in this order, each naming the file read, the command, its output and who read it: AC3 → the full grep and the ❌ labelling (task 2.15); AC5 → the probe files `p5` … `p18` and their controls (`ls spec/020-darker_v5_bump/probe/`); AC6 residue → the surviving `4.1.1` lines; AC11 → `p13-post-release.md`
  - Notes: both criteria ever found unmet at a close were unmarked

- [ ] **Task 5.2:** Walk the instrumented criteria
  - Input: AC 1, 2, 4, 7, 8, 9, 10 and AC6's first half in `requirements.md`
  - Output: one row each in § Acceptance walk with the command run **at close** and its output: AC1 `grep -rlE 'Darker V4' contents/ tools/ CLAUDE.md | wc -l`; AC2 the pin grep and `blockcheck --report`; AC4 the `awk` row count and `symbolcheck`; AC7 the `planned but not yet shipped` grep; AC8 `linkcheck` and `urlmap`; AC9 the nine gates against § 2; AC10 the five-page loop (prints nothing)
  - Notes: obligation 1 — every figure re-derived, two methods

- [ ] **Task 5.3:** Backwards check — what changed that should not have
  - Input: `git diff --stat 0860a3c HEAD -- contents tools CLAUDE.md SUMMARY.md .gitbook.yaml`
  - Output: § Acceptance walk `### Backwards check`: every changed path mapped to a task number; any path with no task is listed as a finding with its disposition; `git diff --stat 0860a3c HEAD -- ../Darker` is not applicable and `git -C ../Darker status --short` shows only `?? Darker.sln`
  - Notes: obligation 12. "While I'm here" is how a spec quietly widens

- [ ] **Task 5.4:** Write the defect ledger
  - Input: § Defect ledger (seeded rows D1–D13 from `design.md` § 1); every mismatch recorded in Phases 1–4
  - Output: § Defect ledger complete: every defect with a *found by* column that distinguishes the instrument's wins (the pin, `pagelint` 23, `symbolcheck`) from the re-derivation's (D1, D4, D12), and the final state of each
  - Notes: obligation 2

- [ ] **Task 5.5:** Write the friction ledger
  - Input: the session record; spec 019's ledger for the numbering (it ended at 111)
  - Output: § Friction ledger rows numbered from **112**, each a fact (*what got in the way; what it cost; what would have prevented it*), including at minimum the `--fix` permission refusal, the 269.6 s blockcheck against the 12 s measured in scratch, and the `PROMPT.md` premise about `refs-v4`
  - Notes: the next spec inherits these

- [ ] **Task 5.6:** Bring `README.md`, `CLAUDE.md` and `tools/README.md` to the finished state
  - Input: § Acceptance walk; `README.md` checklist
  - Output: the spec `README.md` status and checklist at "Writing complete / Documentation reviewed", the figures re-measured; `grep -cE '^- \[x\] \*\*Task' spec/020-darker_v5_bump/tasks.md` equals the totals line; `PROMPT.md` (gitignored; saved on disk only) updated for the next session
  - Notes: obligation 13

- [ ] **Task 5.7:** Close: name the residual gap, then ask the maintainer to approve the walk
  - Input: § Acceptance walk, § Friction ledger
  - Output: **one sentence** in `README.md` naming the residual gap the next spec starts from; the maintainer's approval asked for in its own paragraph; on approval `.accepted` written (`ls -a spec/020-darker_v5_bump | grep accepted`); the Phase 5 PR merged with sign-off, head-ref deletion named
  - Notes: the candidate gaps already known: `QueryPipeline.md` over the 500-line guideline (§ Friction ledger), and the permission-file residual from spec 019

---

## Red-proof record

*(Filled by the red-proof tasks: 1.4, 1.7, 1.8, 1.20, 2.13. Each row: the check, the known-present case and its output, the known-absent case and its output, and the date.)*

| Task | Check | Known-present | Known-absent | Date |
|---|---|---|---|---|
| 1.4 | `APPLIES_TO` bump to Darker V5 (`tools/pagelint.py:177`) | `python3 tools/pagelint.py` → `23 errors, 89 warnings … across 164 pages`; `python3 tools/pagelint.py 2>&1 \| grep -c 'BANNER MALFORMED'` → 23, the 23 Darker V4 banners | `python3 tools/pagelint.py contents/AgreementDispatcher.md contents/AnalyzerSupport.md` (banners `Applies to **Brighter V10**`) → `0 errors` | 2026-12-20 |
| 1.4 | `--plant` with the V5 tuple | `python3 tools/pagelint.py --plant` → `9 of 9 plants behave` | | 2026-12-20 |
| 1.7 | `pin_drift()` in `tools/blockcheck.py` (refs-v4 must mirror refs but for the seven `.V4` swaps) | 1.6 applied, `refs-v4.csproj` at its `HEAD` content (mirrored file copied to the scratchpad, `git show HEAD:… >` the path, then copied back): `python3 tools/blockcheck.py --report` → exit **2**, `refs-v4.csproj has drifted from refs.csproj`, nine `expected, absent: Paramore.Darker… 5.0.0`, four `present, unexpected: … 4.1.1`, `nothing was checked` | 1.6 and 1.7 applied, v4 pin rebuilt: `--report` runs → `1005 blocks: 850 BUILT, 126 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, exit 1 on the 43 known breaks; no "drifted" line | 2026-12-20 |
| 1.8 | `PRODUCT_REFS['darker']` pin moved to `5.0.0` (`tools/symbolcheck.py:105`), with a temporary `symbolwatch.tsv` row `MissingHandlerException`, product `darker`, replacement `(temporary red-proof row, task 1.8)` — prose replacement, so only the row itself is resolved | ref list at `5.0.0`: `python3 tools/symbolcheck.py --verify-list` → `MissingHandlerException darker DEAD 0 at 5.0.0, 0 at origin/master`, `All 26 entries still dead at both refs`, exit 0 | ref list temporarily at `4.1.1`: → `MissingHandlerException darker WITHDRAWN 2 at 4.1.1, 0 at origin/master`, `1 entry needs attention`, exit 1 (`WITHDRAWN`, not the `LIVE` the Output predicted: § Defect ledger row 21). Row and temporary ref then removed: `git diff -U0 tools/symbolwatch.tsv` → empty | 2026-12-20 |
| 1.20 | The Darker 5.0.0 pin (`refs.csproj`, mirrored in `refs-v4.csproj`), through `python3 tools/blockcheck.py --report`, with a temporary untracked page `contents/RedProofDarkerPin.md` (banner `Darker V5`, one `csharp` block: `using Microsoft.Extensions.DependencyInjection;`, the namespace under test, and a `static class` whose method calls `services.AddDarker()`), not in `SUMMARY.md` | `using Paramore.Darker.AspNetCore;` → `1006 blocks: 893 BUILT, 84 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `0 findings`, exit 0; the row `FAILED contents/RedProofDarkerPin.md 1 … CS0234,CS1061`; `--explain RedProofDarkerPin_1` → `CS0234 2:23 The type or namespace name 'AspNetCore' does not exist in the namespace 'Paramore.Darker'`, then `CS1061 … 'AddDarker'`. A FAILED block with no row is debt, so this case is **not** a finding (§ Defect ledger row 26) | `using Paramore.Darker.Extensions.DependencyInjection;` → `1006 blocks: 894 BUILT, 83 FAILED, 29 SKIPPED`, `1 findings`, exit 1: `contents/RedProofDarkerPin.md:13 block 1 -- BUILT, not in the baseline. Add: …`; the row `BUILT … RedProofDarkerPin_1 0`. Page then deleted: `git status --short` → empty, `git status --short contents \| wc -l` → 0 | 2026-12-20 |
| 2.13 | The four `darker` rows of `tools/symbolwatch.tsv`, through `python3 tools/symbolcheck.py`, with a temporary untracked page `contents/RedProofDarkerWatchlist.md` (H1, a banner, one prose line naming the symbol in inline code), not in `SUMMARY.md` | banner `Darker V5`, `` `MissingHandlerException` `` → exit **1**, `===== MissingHandlerException — 1 site(s) across 1 page(s) =====`, `ConfigurationException [020 design §9 P3; probe p6, listed 2026-12-22]`, `contents/RedProofDarkerWatchlist.md:5`, `1 site(s) across 1 page(s), from 29 watchlist entries over 164 pages.` Also: banner `Brighter V10 and Darker V5`, same line → exit 1, `1 site(s)`; banner `Darker V5`, `builder.SimpleInjectorHandlers(container);` in a `csharp` block → exit 1, `===== SimpleInjectorHandlers — 1 site(s) …`, `:8` | banner `Darker V5`, `` `AddDarker` `` (a live name: 4 files at `5.0.0`, 4 at `origin/master`) → exit **0**, `No watchlisted symbols found (29 entries, 164 pages checked, 14 silenced).` **Product scope** (`Entry.applies_to`, `tools/symbolcheck.py:151`; module docstring lines 31–33): banner `Brighter V10`, `` `MissingHandlerException` `` → exit **0**, the same line. Page then deleted (each run under `trap 'rm -f …' EXIT`): `git status --short` → ` M tools/symbolwatch.tsv` only, `git status --short contents \| wc -l` → 0 | 2026-12-22 |

## Phase notes — openings, counts, predictions, reconciliations

*(Filled by each phase's opening and closing tasks.)*

### Phase 1 opening

**Base:** branch `spec/020-phase-1-darker-v5-pin` from `master` at `327d023`. **Last close:** `0860a3c`.

`git diff --name-only 0860a3c HEAD -- contents` lists six paths, all from non-programme PR **#229** (`docs/4489-outbox-failure-channel`):
`AzureBlobArchiveProvider.md`, `BrighterOutboxSupport.md`, `FirestoreOutbox.md`, `OutboxArchiver.md`, `OutboxMaxAge.md` (new), `OutboxNotifications.md` (new). #228 changed no `contents/` path (it added `spec/019-teaching_brighter_series/`, `AGENTS.md`, `PLAN.md`, `tools/depcheck.py`).

Read as the phase's own: the 8 C# blocks the PR added (`git diff 0860a3c HEAD -- contents | grep -cE '^\+```csharp'` → 8: `OutboxMaxAge.md` 3, `OutboxNotifications.md` 4, `AzureBlobArchiveProvider.md` 1). All are Brighter blocks (`services.AddBrighter().AddProducers(…)`, `UseOutboxSweeper()`, `UseOutboxArchiver<…>`, `UseOutboxNotifications(…)`); **none names Darker** (`grep -lE 'Paramore\.Darker|AddDarker'` of the six prints 0 files). The other four hunks are prose and links. Nothing in them touches the Darker pin, the `APPLIES_TO` tuple or the 43 broken blocks.

**Consequence for the spec:** the absolute gate counts moved without a Darker cause — linkcheck 170 → 174, pagelint 162 → 164 pages, urlmap 161 → 163 (`python3 tools/linkcheck.py`, `pagelint.py`, `urlmap.py --verify`, measured at `327d023`). Predictions are deltas on these (obligation 16). The blockcheck baseline at `327d023` is measured by task 1.2.

### Phase 1 counts

Measured at `327d023`; every figure by two methods that agree. Commands are run from the repo root.

| Figure | Method 1 | Method 2 | Value |
|---|---|---|---|
| Pages with a Darker V4 banner | `grep -lE 'Darker V4' contents/*.md \| wc -l` | a Python read of each page's banner line for `Applies to **…Darker V4**` | **23** |
| Pages naming `Paramore.Darker.AspNetCore` / `.Policies` / `.QueryLogging` | `grep -rlE 'Paramore\.Darker\.<id>' contents/ \| wc -l` | Python `re.search` over every page | **8 / 7 / 6** |
| `using` by namespace (23 pages) | `grep -lE 'Darker V4' contents/*.md \| xargs grep -ohE 'using (static )?Paramore\.Darker[A-Za-z.]*;' \| sort \| uniq -c` | Python `re.finditer` over all 163 pages | `Paramore.Darker` 103 · `.Policies` 32 · `.AspNetCore` 24 · `.QueryLogging` 19 · `.Attributes` 9 · `.Builder` 2 |
| Blocks the V5 pin turns BUILT → FAILED | `blockcheck --report` at the base against `--report` with the nine-line pin on a copy of the same tree: **893 → 850 BUILT, 83 → 126 FAILED, no other transition** | a Python read of the 23 pages' C# fences for a V4 construct (`using Paramore.Darker.(AspNetCore\|QueryLogging\|Attributes\|Decorators);`, `[RetryableQuery(`, `[QueryLogging(`, `[FallbackPolicy(`, or `<processor>.ExecuteAsync(query, <token>)`) that is BUILT at the base | **43**, and the two sets are identical (`only in method 1: []`, `only in method 2: []`) |
| …by page | `p1-broken-blocks.tsv` | | `QueryPipeline` 22 · `DarkerBasicConfiguration` 10 · `DarkerConfigurationReference` 3 · `QueryPipelinePolicies` 2 · `ImplementAQueryHandler` 2 · `EFCoreQueryIntegration` 1 · `QueryPatterns` 1 · `ShowMeTheCode` 1 · `TestingQueryHandlers` 1 |

The 43 blocks are listed with their first compiler diagnostic in `spec/020-darker_v5_bump/probe/p1-broken-blocks.tsv` (44 lines: header and 43 rows).

Two things the second method taught the first: (a) `[RetryableQuery]`, `[QueryLogging]` and `[FallbackPolicy]` fail with `CS0246` even where a block has `using Paramore.Darker.Policies;`, because the attributes now live in `Paramore.Darker.Policies.Attributes` and `Paramore.Darker.Logging.Attributes` — three blocks on `QueryPipeline.md` (8, 14, 20) fail with no V4 `using` at all; (b) a handler's `ExecuteAsync(query, CancellationToken.None)` is **not** a V4 construct, and a method that counts it overshoots by two (`TestingQueryHandlers.md` blocks 1 and 2).

**The blockcheck base at `327d023`** (`python3 tools/blockcheck.py --report`, 269 s cold): `1005 blocks: 893 BUILT, 83 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `0 findings`, baseline 893. The 8 added blocks of #229 are the +8 over 997 and sit in the FAILED count unbaselined (`OutboxMaxAge.md` 3, `OutboxNotifications.md` 4, `AzureBlobArchiveProvider.md` 1): not required to build, not this spec's.

### Phase 1 prediction

Deltas against the values measured at `327d023` (obligation 16). Measured: 2026-12-20, branch `spec/020-phase-1-darker-v5-pin`.

| Gate | At `327d023` | Predicted after Phase 1 | Mechanism | Measured |
|---|---|---|---|---|
| linkcheck | 174 files / 0 faults | **unchanged** | no page or file added; edits are banners and block lines | 174 files / 0 faults (`No broken internal links (174 files checked).`) — as predicted |
| pagelint | 0 errors / 89 warnings / 164 pages | **0 errors** (23 appear after task 1.4, 0 after 1.9) · warnings **≤ 89** · pages **164** | the vocabulary bump fires on the 23 banners; repaired blocks add `using`s, never remove one | `0 errors, 89 warnings (using-directive debt: 89 blocks across 29 pages) across 164 pages.`; `--changed origin/master` the same — as predicted |
| `--plant` | 9 of 9 | **9 of 9** | the vocabulary changes; no rule does | `9 of 9 plants behave.` — as predicted |
| blockcheck `--report` | 1005 blocks: 893 BUILT, 83 FAILED, 29 SKIPPED; 0 findings; baseline 893 | **unchanged**: 893 / 83 / 29, 0 findings, baseline 893 | the 43 broken blocks are repaired and return to BUILT; no block added or removed; baseline rows change only on the 23 Darker pages (the corrected instrument of task 1.19 prints 0) | `1005 blocks: 893 BUILT, 83 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `0 findings, 29 skipped`, `baseline: 893 blocks required to build`, exit 0; `scaffold rule: 97 units checked, 0 violations`; `pin rule: 4 pages on the v4 pin, 0 violations` — as predicted |
| symbolcheck | 25 entries / 14 silenced / 163 pages | **unchanged** | no watchlist row is added until Phase 2 (design D9) | `No watchlisted symbols found (25 entries, 163 pages checked, 14 silenced).` — as predicted |
| versioncheck | 0 stale of 18 | **unchanged — "none"** | it scans `TUTORIAL_PAGES` for `Paramore.Brighter*` only; no Darker page is in its scope | `0 stale pins of 18 examined across 5 page(s).` — as predicted |
| optioncheck | 0 mismatches / 59 tables / 538 rows | **unchanged — "none"** | no options table is edited | `0 mismatches across 59 tables and 538 rows.` — as predicted |
| urlmap `--verify` | 163 predicted, 163 published, 163 agree | **unchanged** | no page added, no `SUMMARY.md` entry changed | `predicted 163, published 163, 163 agree` — as predicted (the task 1.20 Note's `161`: § Defect ledger row 25) |
| `--check-shape` / `--check-redirects` | 0 failures (163 pages, deepest 4 of 4) / 0 failures (77 entries) | **unchanged** | nothing nests | `0 shape failures — 163 pages, 12 sections, deepest 4 of 4 segments, widest 12 of 20 top-level entries` / `0 redirect failures — 77 entries, 7858 bytes, all printable ASCII` — as predicted |

**Reconciliation (task 1.20, measured 2026-12-20 at `ff8b0f8`, tasks 1.4–1.19 committed):** all nine gates read what the *Predicted* column says; no figure differs, so nothing is adopted. The two the design leaves unfixed are reconciled first (§ 2): `blockcheck --report` returns to the base 893 / 83 / 29 with the same 893-row baseline (the 43 blocks went BUILT → FAILED → BUILT, task 1.19), and `urlmap --verify` stays at the base's 163. `pagelint`'s warnings sit at the bound, 89, not below it, the same total as the base: the repairs changed which namespaces blocks import, so the bound, not a fall, was the expected reading (3 of the 89 are on two of the nine repaired pages — `python3 tools/pagelint.py` over the nine → `3 warnings … across 2 pages`). `symbolcheck` counts 163 pages to `pagelint`'s 164 because `pagelint` also reads the root `README.md` (`tools/README.md` § *What each gate actually checks*). The predictions that disagree with *other* text are recorded, not adopted: the task 1.20 Note's `161 agree` (§ Defect ledger row 25), and `tools/README.md` rows 1, 2, 3, 7 and 8, which still read the counts before #229 (row 27).

### Phase 1 as executed

**Task 1.5 — `CLAUDE.md` § *Page banner* and `.claude/`.** Measured 2026-12-20 on `spec/020-phase-1-darker-v5-pin`.

- `grep -nE '4\.1\.1|Darker V4' CLAUDE.md | wc -l` → **0**. No line is kept as a historic measurement: all four hits (198, 208, 211, 222) were live claims. Line 222's claim that `.AddPolicies(` is alive in Darker was re-checked at the tag before the version was changed (`git -C ../Darker grep -n 'AddPolicies(' 5.0.0 -- src` → `PolicyDIExtensions.cs:11`, `Policies/QueryProcessorBuilderExtensions.cs:20`).
- Two further lines in the section stated the vocabulary wrongly and were rewritten to the tuple: 253 (*Applies to* "is required — `Darker V10`, or `Brighter and Darker V10`") and the worked-example row for `CQRSWithBrighterAndDarker.md` at 271 (`Brighter and Darker V10`). Both are recorded in § Defect ledger.
- `diff <(grep '^APPLIES_TO' tools/pagelint.py) <(grep '^APPLIES_TO = ' CLAUDE.md)` → prints nothing.
- `grep -rnE '4\.1\.1|Darker V4|Darker 4' .claude/ | wc -l` → **0**; there is no hit to read. Widened to the phrases the edit changed (`grep -rnE 'Darker V10|Brighter and Darker V|latest release|AddPolicies|APPLIES_TO|Page banner' .claude/`) → 2 hits, both read: `.claude/commands/spec/implement.md:38` and `.claude/commands/spec/design.md:58` cite § *Page banner* by name and state no version — citations, not claims; left as they are.

**Task 1.6 — `refs.csproj` on the nine V5 packages, and README row 9.** Measured 2026-12-20 on `spec/020-phase-1-darker-v5-pin`.

- The four 4.1.1 lines became the nine of `design.md` § 5.3. All nine IDs carry 5.0.0 on nuget.org (`https://api.nuget.org/v3-flatcontainer/<id>/index.json`); feed speed `curl -w %{speed_download}` on `paramore.darker.5.0.0.nupkg` → ~3.7 MB/s.
- `grep -cE 'Paramore\.Darker[^"]*" Version="5\.0\.0"' tools/blockcheck/refs/refs.csproj` → **9**; a Python `re.findall` of `Include="Paramore\.Darker[^"]*" Version="5\.0\.0"` → **9**. `grep -cE 'PackageReference Include="Paramore\.Darker\.(AspNetCore|Policies|QueryLogging)"'` → **0** for each of the three V4-only IDs; `grep -cE 'Version="4\.1\.1"'` → **0**. (An unanchored `Paramore\.Darker\.Policies` matches once, in the comment's `Paramore.Darker.Policies.Constants`, the type the comment says is not a package.)
- The comment says nine packages, Darker 5.0.0, the **28** pages that name Darker (`grep -liE darker contents/*.md | wc -l` → 28; Python `re.search` over `contents/*.md` → 28) and the 79 Brighter references (`grep -cE 'PackageReference Include="Paramore\.Brighter'` → 79). The "42 pages" and "67" it carried are § Defect ledger row 20. `Paramore.Darker.Builder` (namespace, `src/Paramore.Darker/Builder/`) and `Paramore.Darker.Policies.Constants` (type, `src/Paramore.Darker/Policies/Constants.cs`) re-read at the tag with `git -C ../Darker grep … 5.0.0`.
- `dotnet build tools/blockcheck/refs/refs.csproj -c Release` → `Restored … (in 1.33 sec)`, `Build succeeded. 0 Warning(s) 0 Error(s)`. Run with `PATH=/usr/local/share/dotnet:$PATH`: Homebrew's `dotnet` is linked again at `/opt/homebrew/bin/dotnet` and shadows the official install. Both resolve SDK 11.0.101; the project targets `net9.0`.
- **DLL count re-recorded:** `ls bin/Release/net9.0/*.dll | wc -l` → **323**, and `find … -maxdepth 1 -name '*.dll' | wc -l` → 323 — as P2. Nine `Paramore.Darker*.dll`, none of the V4 IDs; `Microsoft.Extensions.Caching.Hybrid.dll` present. P2's "708 package entries" is `grep -c '"type": "package"' obj/project.assets.json` → 708, which is **354** packages counted twice (`targets` and `libraries`, 354 each by a Python read).
- **Reference assemblies, main pin: 579 → 585.** `dotnet tools/blockcheck/bin/Release/net9.0/blockcheck.dll --types <refs.txt>` → `585 reference assemblies` on the new pin, `579` on `HEAD`'s `refs.csproj` built in the scratchpad; `refs.txt` line counts 586 and 580 (one header line each). The six: nine Darker assemblies in place of four, plus `Microsoft.Extensions.Caching.Hybrid` (`diff` of the two lists' basenames).
- `python3 tools/blockcheck.py --report` → exit **2**, `refs-v4.csproj has drifted from refs.csproj` listing the nine expected 5.0.0 lines and the four present 4.1.1 lines, then `nothing was checked` — task 1.7's work (§ Defect ledger row 1); `refs-v4.csproj` untouched. The 43 BUILT → FAILED transitions are therefore not observable until 1.7 lands.
- `tools/README.md` row 9 now names the Darker 5.0.0 main pin and its 585 assemblies, and a *Row 9 moved at spec 020 phase 1* paragraph records the change (obligation 13).


**Task 1.7 — `refs-v4.csproj` mirrors the Darker lines.** Measured 2026-12-20 on `spec/020-phase-1-darker-v5-pin`.

- The two hunks of 1.6's `refs.csproj` diff (the DARKER comment and the four → nine `PackageReference` lines) applied verbatim to `refs-v4.csproj`; no Brighter line touched (`git diff tools/blockcheck/refs-v4/refs-v4.csproj` → 23 insertions, 14 deletions, all in those two hunks). `grep -cE 'Paramore\.Darker[^"]*" Version="5\.0\.0"' tools/blockcheck/refs-v4/refs-v4.csproj` → **9**; `grep -c 'Version="4\.1\.1"'` → **0**.
- Red-proof (§ Red-proof record row 1.7): with `HEAD`'s `refs-v4.csproj` the gate exits **2**, *drifted … nothing was checked*; with the mirror it runs. Between the two, before rebuilding, it exits 2 on the stale stamp (`refs.txt was written by a different refs-v4.csproj`), which `dotnet build tools/blockcheck/refs-v4/refs-v4.csproj -c Release` clears.
- That build: `0 Error(s)`, **1 warning**, `System.IO.Hashing 11.0.0 doesn't support net9.0`. Not Darker's: `obj/project.assets.json` shows `AWSSDK.Core 4.1.1.2 → System.IO.Hashing 11.0.0`, the AWS V4 family only this pin carries; the main pin resolves 10.0.9 via `Azure.Storage.Common`.
- **`python3 tools/blockcheck.py --report` → exit 1:** `1005 blocks: 850 BUILT, 126 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `100 findings, 29 skipped`, `baseline: 893 blocks required to build`, `stopped building (43)`; `585 reference assemblies` (main), `586 reference assemblies (v4 pin)` (580 before), `28 blocks, 28 built … (v4 pin)`, `scaffold rule: 97 units checked, 57 violations, 0 compile errors`, `pin rule: 4 pages on the v4 pin, 0 violations`. The predicted red state: 893 → 850 BUILT, 83 → 126 FAILED.
- The 43 *stopped building* rows equal `probe/p1-broken-blocks.tsv` exactly (a Python set comparison of page and ordinal: 43 and 43, nothing only in either). The 57 scaffold violations (`… is named by no BUILT block`) sit in eight units, all serving pages with one of the 43 (`grep -o 'SCAFFOLD RULE: [A-Za-z]*Context.cs' | sort | uniq -c`: `QueryPipeline` 22, `ImplementAQueryHandler` 10, `DarkerBasicConfiguration` 9, `TestingQueryHandlers` 6, `DarkerQueryPatterns` 4, `ShowMeTheCode` 3, `DarkerConfigurationReference` 2, `EFCoreQueryIntegration` 1): members the now-FAILED blocks were the only BUILT users of. They are expected to clear as tasks 1.10–1.19 repair the blocks.
- `tools/README.md` row 9 changed in the same task: it said the v4 pin was still on 4.1.1 and refused; it now gives this run's figures and both pins' assembly counts, and the *Row 9 moved* paragraph records the v4 pin's 586.

**Task 1.8 — `symbolcheck` reads Darker at `5.0.0`.** Measured 2026-12-20 on `spec/020-phase-1-darker-v5-pin`.

- Both refs resolve in `../Darker` (read only): `git -C ../Darker rev-parse 5.0.0 4.1.1 origin/master` → `1c259a2…`, `ddb71ee…`, `9d51a02…`. `sed -n 105p tools/symbolcheck.py` → `'darker': ('../Darker', ('5.0.0', 'origin/master')),`; `git diff -U0 tools/symbolcheck.py` is that one line. No other live claim to move with it: the `PRODUCT_REFS` comment names no version, `CENSUS_PINS` is a recorded `origin/master` SHA (census-scoped, unchanged), and `tools/README.md`'s `symbolcheck` prose and row 8 name no Darker tag (`grep -n '4\.1\.1' tools/README.md` → row 9 and its *Row 9 moved* paragraph only, both task 1.6's).
- `python3 tools/symbolcheck.py --verify-list` → `All 25 entries still dead at both refs of their product, and every named replacement still live.`, exit 0. No row is `darker` (`awk -F'\t' '$2=="darker"' tools/symbolwatch.tsv | wc -l` → 0), which is why the ref change needed a temporary row to be observed at all.
- Red-proof (§ Red-proof record row 1.8): the temporary `MissingHandlerException` row reads `DEAD 0 at 5.0.0, 0 at origin/master` with the new ref and `WITHDRAWN 2 at 4.1.1, 0 at origin/master` (exit 1) with the old one — the 4.1.1 files are `src/Paramore.Darker/Exceptions/MissingHandlerException.cs` and `src/Paramore.Darker/PipelineBuilder.cs`. The Output predicted `LIVE`; § Defect ledger row 21. Row and temporary ref removed (watchlist restored from a scratchpad copy): `git diff -U0 tools/symbolwatch.tsv` → empty.
- `python3 tools/symbolcheck.py` → `No watchlisted symbols found (25 entries, 163 pages checked, 14 silenced).` — unchanged, as predicted (design D9: no permanent row until task 2.13).

**Task 1.9 — the 23 banners retargeted.** Measured 2026-12-20. `python3 tools/pagelint.py --fix` was refused by two `deny` rules in `.claude/settings.json`; the maintainer chose to lift them for this task only, so they were removed, `--fix` run once, and the file restored byte for byte from a copy (`git status --short | grep -c settings` → 0). Output: `grep -rlE 'Darker V4' contents/ tools/ CLAUDE.md | wc -l` → 0 (after the `pagelint.py:783` comment, ledger row 22); `grep -rlE 'Darker V5' contents/ | wc -l` → 23; `git diff --stat -- contents` → `23 files changed, 23 insertions(+), 23 deletions(-)`, every added line a banner; `python3 tools/pagelint.py` → `0 errors, 89 warnings … across 164 pages`; `--plant` → 9 of 9; `--changed origin/master` → 0 errors; linkcheck 174 / 0. Banner mix: 5 `Brighter V10 and Darker V5`, 18 `Darker V5` (with their Prerequisites segments intact).

**Task 1.19 — baseline and scaffold units re-derived with the tool.** Measured 2026-12-20 at `c36500a` (tasks 1.4–1.18 committed), `PATH=/usr/local/share/dotnet:$PATH`.

- `python3 tools/blockcheck.py --report <scratch>/verdicts.tsv` → exit **0**: `1005 blocks: 893 BUILT, 83 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `baseline: 893 blocks required to build`, `scaffold rule: 97 units checked, 0 violations, 0 compile errors`, `pin rule: 4 pages on the v4 pin, 0 violations`, `0 findings, 29 skipped`; `585 reference assemblies`, `27 analyzer assemblies, 7 source generators` (main), `586`, `29, 7`, `28 blocks, 28 built` (v4 pin). Second method: `cut -f1` of the verdicts file, `sort | uniq -c` → 893 / 83 / 29, 1005 rows.
- **The Output's `997 … 75 FAILED` is stated against the measured base, 1005 / 83** (§ Defect ledger row 23). The 8 over 75 are exactly #229's blocks, FAILED with no row — debt, not a finding (`tools/README.md` § *What each gate actually checks*): `OutboxMaxAge.md` 1–3, `OutboxNotifications.md` 1–4, `AzureBlobArchiveProvider.md` 2 (`awk -F'\t' '$1=="FAILED"'` of the three pages → 8). Not this spec's to adopt, and no row was needed for them.
- **The 57 `SCAFFOLD RULE` lines of task 1.7 clear**: `grep -c 'SCAFFOLD RULE'` of the run's stderr → **0**, and the scope line reads `0 violations`. The repaired blocks name the members again; no unit and no `scaffold/pages.tsv` cell changed.
- **The tool asks for no baseline change, so `baseline.tsv` is unchanged.** `--report` prints an `Add:` row for a BUILT block with no row and a finding for a row whose block stopped building or changed scaffold; it printed neither. Second method: the BUILT set of the verdicts file (`page`, `ordinal`) equals `baseline.tsv`'s 893 rows (`diff` of the two sorted lists → silent). The 43 rows kept their scaffold names and their `ref`, the commit they were first measured BUILT at.
- **`verdicts.tsv` is unchanged, and re-deriving it would break the Output** (§ Defect ledger row 24): it is spec 016 phase 2's committed corpus run (985 rows, 68 BUILT / 917 FAILED, `e766dd5`, never rewritten since), and no gate, tool or workflow reads it (`grep -rln 'verdicts\.tsv' tools/ .github/ CLAUDE.md` → nothing). Rewritten from this run, nearly every row on non-Darker pages would move.
- The Output instrument, run exactly: `git diff -U0 tools/blockcheck/baseline.tsv tools/blockcheck/verdicts.tsv | grep -E '^[+-][^+-]' | grep -vFf <(grep -lE 'Darker V[45]' contents/*.md) | wc -l` → **0** (the diff is empty; `git diff -U0 origin/master -- tools/blockcheck/baseline.tsv tools/blockcheck/verdicts.tsv tools/blockcheck/scaffold | wc -l` → 0). Its two-way control, re-run so the 0 is not vacuous: the `ref` of one `QueryPipeline.md` row changed → **0**; of one `AnalyzerSupport.md` row → **2**; the file restored (`git diff --quiet` → clean).
- `tools/README.md` row 9 moved with the figure (obligation 13): it read the red state, 850 / 126 / 100 findings / 57 violations; it now reads this run, with the red state kept as the row's history.

**Task 1.20 — the V5 pin red-proven, and the nine gates.** Measured 2026-12-20 at `ff8b0f8`, `PATH=/usr/local/share/dotnet:$PATH`.

- **Red-proof** (§ Red-proof record row 1.20): a temporary untracked page, `contents/RedProofDarkerPin.md`, carrying a valid banner, description and one `types`-shaped block (`--list` → `contents/RedProofDarkerPin.md 1 types`, 1006 blocks). With `using Paramore.Darker.AspNetCore;` the block is `FAILED`, first diagnostic `CS0234` on `'AspNetCore'`; with `using Paramore.Darker.Extensions.DependencyInjection;` it is `BUILT`. The two cases differ by exactly that block (893 → 894 BUILT, 84 → 83 FAILED), so the pin, not the scaffold, decides it.
- **The finding is on the other side from the Output's wording** (§ Defect ledger row 26): an unbaselined FAILED block is debt, so the V4 `using` gives `0 findings`, exit 0; the V5 `using` gives `1 findings`, exit 1, `BUILT, not in the baseline`. The observable that differs two-way is the block's verdict and its diagnostic, recorded both ways.
- The page was deleted before any other gate ran, so `linkcheck` never saw it as an ORPHAN: `git status --short` → empty.
- **The nine gates**, each run fresh after the deletion: § *Phase 1 prediction*, *Measured* column, and the reconciliation under it. `--report` second method: `cut -f1` of its verdicts file, `sort | uniq -c` → 893 BUILT / 83 FAILED / 29 SKIPPED. `pagelint --changed origin/master` → `0 errors, 89 warnings … across 164 pages`.
- `tools/README.md` is unchanged: no gate figure moved in this phase that its row does not already give (row 9 moved with tasks 1.6, 1.7 and 1.19). Rows 1, 2, 3, 7 and 8 are stale against #229, not against this phase (§ Defect ledger row 27).

**Task 1.21 — Phase 1 closed.** PR #230 (`spec/020-phase-1-darker-v5-pin`) merged 2026-12-20 on the maintainer's sign-off, with the head ref deleted at the same time. `git log -1 --format=%h master` → **`94e1117`**, the Phase 1 close and the base of Phase 2. Phase 2's branch is `spec/020-phase-2-darker-audit`.

**Task 2.17 — Phase 2 closed.** PR #231 (`spec/020-phase-2-darker-audit`) merged 2026-12-22 on the maintainer's sign-off, with the head ref deleted at the same time (`git ls-remote --heads origin 'spec/020-phase-2*'` → 0). All eight checks passed on both the push and the pull_request runs. `git log -1 --format=%h master` → **`543abe6`**, the Phase 2 close and the base of Phase 3. Phase 3's branch is `spec/020-phase-3-caching-streaming`.

### Phase 2 opening

**Base:** branch `spec/020-phase-2-darker-audit` from `master` at the Phase 1 close `94e1117`, plus task 1.21's local commit `a898bb1` (`spec/020-darker_v5_bump/tasks.md` only). **Last close:** `94e1117`.

`git diff --name-only 94e1117 HEAD -- contents` → **none changed**; `git diff --name-only 94e1117 HEAD` → `spec/020-darker_v5_bump/tasks.md` only. No non-programme PR merged since the close, so there is no block to read as the phase's own, and the opening gate counts equal the Phase 1 close's.

**The opening gate counts**, measured 2026-12-20 at `a898bb1` (identical to `94e1117` under `contents/`, `tools/`, `SUMMARY.md` and `.gitbook.yaml`), `PATH=/usr/local/share/dotnet:$PATH`. Predictions below are deltas on these (obligation 16):

- `python3 tools/linkcheck.py` → `No broken internal links (174 files checked).`
- `python3 tools/pagelint.py` → `0 errors, 89 warnings (using-directive debt: 89 blocks across 29 pages) across 164 pages.`; `--plant` → `9 of 9 plants behave.`
- `python3 tools/blockcheck.py --report <scratch>/p2verdicts.tsv` → exit 0, `1005 blocks: 893 BUILT, 83 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `baseline: 893 blocks required to build`, `scaffold rule: 97 units checked, 0 violations, 0 compile errors`, `pin rule: 4 pages on the v4 pin, 0 violations`, `0 findings, 29 skipped`. Second method: `cut -f1` of the verdicts file, `sort | uniq -c` → 893 BUILT / 83 FAILED / 29 SKIPPED
- `python3 tools/symbolcheck.py` → `No watchlisted symbols found (25 entries, 163 pages checked, 14 silenced).`; `--verify-list` → `All 25 entries still dead at both refs …`; `awk -F'\t' '$2=="darker"' tools/symbolwatch.tsv | wc -l` → 0
- `python3 tools/versioncheck.py` → `0 stale pins of 18 examined across 5 page(s).`
- `dotnet run --project tools/optioncheck` → `0 mismatches across 59 tables and 538 rows.`
- `python3 tools/urlmap.py --verify` → `predicted 163, published 163, 163 agree`; `--check-shape` → `0 shape failures — 163 pages, 12 sections, deepest 4 of 4 segments, widest 12 of 20 top-level entries`; `--check-redirects` → `0 redirect failures — 77 entries, 7858 bytes, all printable ASCII`

### Phase 2 counts

Measured at `a898bb1`; every figure by two methods that agree. Commands run from the repo root.

| Figure | Method 1 | Method 2 | Value |
|---|---|---|---|
| C# blocks naming `RetryableQuery` | a Python read of every page's fences through `pagelint.Page`, C# info strings only | `python3 tools/blockcheck.py --stage <scratch>/p2stage`, then `grep -l RetryableQuery <scratch>/p2stage/*.cs` (blockcheck's own extraction, one `.cs` per block) | **19**, the same 19 ordinals both ways: `QueryPipeline` 13 (1, 5, 7, 8, 9, 10, 11, 12, 14, 16, 17, 20, 21) · `CQRSWithBrighterAndDarker` 2 (4, 11) · `DarkerAndBrighterPipelines` 1 (1) · `ImplementAQueryHandler` 1 (6) · `QueryPatterns` 1 (5) · `ShowMeTheCode` 1 (3). 15 are baseline rows (BUILT); the four not in `baseline.tsv` are `CQRSWithBrighterAndDarker` 4 and 11, `DarkerAndBrighterPipelines` 1, `ImplementAQueryHandler` 6. The design's 16: § Defect ledger row 29 |
| …lines naming it, per page | `grep -c RetryableQuery contents/*.md` | the `pagelint.Page` read, split into lines inside fences and lines in prose or headings | **38** lines on 8 pages: `QueryPipeline` 27 · `QueryPipelinePolicies` 3 · `CQRSWithBrighterAndDarker` 2 · `DarkerAndBrighterPipelines` 2 · `Glossary` 1 · `ImplementAQueryHandler` 1 · `QueryPatterns` 1 · `ShowMeTheCode` 1. Split: 22 in fences (20 fences — the 19 C# blocks and one `text` fence on `QueryPipeline.md`) + 16 in prose (`QueryPipeline` 11, `QueryPipelinePolicies` 3, `DarkerAndBrighterPipelines` 1, `Glossary` 1). `QueryPipelinePolicies.md` names it in prose only |
| Corpus lines naming `MissingHandler*` | `grep -rn 'MissingHandler' contents/` | Python `re.search(r'MissingHandler\w*')` over `contents/*.md` | **2**: `DarkerBasicConfiguration.md:409` (`MissingHandlerException`) and `QueryPipeline.md:723` (`MissingHandlerDecoratorException`). The second was **718** when the design and task 2.8 were written; Phase 1's repairs above it moved it (`git diff --stat 327d023 94e1117 -- contents/QueryPipeline.md` → 57 lines changed). `README.md` and `SUMMARY.md` name neither |
| Pages naming `Paramore.Darker.AspNetCore` / `.Policies` / `.QueryLogging` | `grep -rlE 'Paramore\.Darker\.<id>' contents/ \| wc -l` | Python `re.finditer(r'Paramore\.Darker\.<id>(?![A-Za-z])')` over every page, classifying each hit | **4 / 7 / 3** (were 8 / 7 / 6 at `327d023`, § *Phase 1 counts*) |
| …by kind of mention | | the same Python read | `AspNetCore`: `DarkerBasicConfiguration` 2 install + 1 prose; a `using` on `CQRSWithBrighterAndDarker`, `ImplementAQueryHandler`, `QueryHandlerDependencies`. `QueryLogging`: `DarkerBasicConfiguration` 2 install + 1 prose; `using` on `CQRSWithBrighterAndDarker` 3, `ImplementAQueryHandler` 1. `Policies`: `DarkerBasicConfiguration` 2 install + 1 prose; every other hit is the **namespace**, which survives at 5.0.0 (§ Defect ledger row 3) — `using Paramore.Darker.Policies;` or its `.Attributes` sub-namespace — so 6 of the 7 pages name it legitimately. The 6 `using` lines for the two gone namespaces sit in blocks with no baseline row (`CQRSWithBrighterAndDarker` 4, 5, 11; `ImplementAQueryHandler` 6, 14; `QueryHandlerDependencies` 3): FAILED debt the pin did not turn red |
| Pages naming `SimpleInjector` or `LightInject` | `grep -rlE 'SimpleInjector\|LightInject' contents/ \| wc -l` | Python `re.search` over `contents/*.md` | **0** — the two watchlist rows task 2.13 adds for them have no corpus hit to repair |
| **AC3 baseline** — lines the AC3 grep returns | `grep -rnE 'dotnet add package Paramore\.Darker\.(AspNetCore\|Policies\|QueryLogging)\|Install-Package Paramore\.Darker\.(AspNetCore\|Policies\|QueryLogging)\|using Paramore\.Darker\.AspNetCore' contents/ \| wc -l` | the three alternatives counted separately and summed | **9** = 3 `dotnet add package` + 3 `Install-Package` (all `DarkerBasicConfiguration.md` 37–39, 46–48) + 3 `using Paramore.Darker.AspNetCore` (`CQRSWithBrighterAndDarker`, `ImplementAQueryHandler`, `QueryHandlerDependencies`). None is inside a ❌ block. The task Note's 30: § Defect ledger row 28 |

The line positions the Phase 2 tasks cite, re-measured (obligation 15): `DarkerBasicConfiguration.md` install lines 36–39 and 45–48 (inside task 2.7's 24–50), § *Darker Configuration Troubleshooting* 403–435 (task 2.7's 403–436), `MissingHandlerException` at 409 — all unmoved; `QueryPipeline.md`'s `MissingHandlerDecoratorException` at **723**, not task 2.8's 718; `RequestValidation.md` "planned but not yet shipped" at 518 (task 2.11's 517–518).

### Phase 2 prediction

Deltas against the values measured at `a898bb1` (§ *Phase 2 opening*; obligation 16). Predicted 2026-12-20, branch `spec/020-phase-2-darker-audit`. The *Measured* column is task 2.16's.

| Gate | At opening | Predicted after Phase 2 | Mechanism | Measured |
|---|---|---|---|---|
| linkcheck | 174 files / 0 faults | **unchanged**: 174 / 0 | no page added under `contents/`; probe files go under `spec/020-darker_v5_bump/probe/`, outside its walk; the one new link (task 2.11) targets `QueryObjectValidation.md`, which exists | **174 files / 0 faults** — met |
| pagelint | 0 errors / 89 warnings / 164 pages | **0 errors** · warnings **≤ 89** · pages **164** | no page added; every block added or edited in 2.7–2.10 carries its `using` directives, which `--changed origin/master` enforces as errors; `QueryObjectValidation.md`'s new opening sentence gets its `description:` from `--fix` (task 2.10) | **0 errors / 88 warnings (88 blocks across 28 pages) / 164 pages**, 1 block marked `attr-mismatch-intended`; `--changed origin/master` the same — met: −1, task 2.9's rewrite removed `QueryPipelinePolicies.md`'s naming-convention `// ...` fragment |
| `--plant` | 9 of 9 | **9 of 9** | no rule or vocabulary edit in this phase | **9 of 9** — met (task 2.15's `tools/pagelint.py` edit is rule 8's header comment, not the rule) |
| blockcheck `--report` | 1005 blocks: 893 BUILT, 83 FAILED, 29 SKIPPED; 0 findings; baseline 893; 97 scaffold units, 0 violations | **1005 + n blocks**, **893 + b BUILT**, FAILED **≤ 83**, SKIPPED 29, **0 findings**, baseline **893 + b**; scaffold 0 violations — n and b stated per task as 2.7–2.12 land, as `design.md` § 10 leaves them | the rewrites (2.8–2.10, and 2.12 if a run shows a section false) add, replace or remove C# blocks; each new or edited block is BUILT and baselined by the tool, never by hand; a rewrite may repair a FAILED block on its page (FAILED falls) and must not turn a BUILT one red; ❌ blocks that keep `[RetryableQuery]` still compile at 5.0.0 because the attribute is `[Obsolete]`, not removed (§ Defect ledger row 5). 2.7's install pair is `bash`, not C#, and adds no block | **1013 blocks: 902 BUILT, 82 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE; 0 findings; baseline 902; 97 scaffold units, 0 violations** — met, with **n = +8** (2.9 +5, 2.10 +3; 2.7, 2.8, 2.12, 2.12a 0) and **b = +9** (2.9 +5, 2.10 +3, 2.12a +1). FAILED fell 83 → 82 (≤ 83): task 2.12a's `using` repair made `QueryHandlerDependencies.md` #3 build; no BUILT block turned red |
| symbolcheck | 25 entries / 14 silenced / 163 pages; `--verify-list` all 25 dead | **29 entries** / 14 silenced / 163 pages, 0 findings; `--verify-list` `All 29 entries still dead` | task 2.13 adds four `darker` rows (`MissingHandlerException`, `MissingHandlerDecoratorException`, `SimpleInjectorHandlers`, `LightInjectHandlers`) after 2.7 and 2.8 remove the two corpus hits; `SimpleInjector`/`LightInject` have 0 corpus hits (§ *Phase 2 counts*); no opt-out added. `design.md` § 10's "28 (+3 or +4)" is the three-row variant; the tasks fix four | **29 entries / 14 silenced / 163 pages, 0 findings**; `--verify-list` `All 29 entries still dead at both refs of their product, and every named replacement still live.` — met (task 2.13) |
| versioncheck | 0 stale of 18 | **unchanged — "none"** | it scans `TUTORIAL_PAGES` for `Paramore.Brighter*` only; no Darker page is in its scope, and no Brighter pin is edited | **0 stale of 18, across 5 pages** — met |
| optioncheck | 0 mismatches / 59 tables / 538 rows | **unchanged — "none"** | no options table is edited; `DarkerConfigurationReference.md` is untouched until Phase 3 | **0 mismatches / 59 tables / 538 rows** — figure met; the mechanism's second clause did not hold: task 2.12a edited `DarkerConfigurationReference.md`'s lifetime prose and a code comment (ledger rows 34, 39), and no table row (§ *Task 2.16*, the diff read), so nothing optioncheck reads moved |
| urlmap `--verify` | 163 predicted, 163 published, 163 agree | **unchanged**: 163 agree | no page added and no `SUMMARY.md` entry changed | **predicted 163, published 163, 163 agree** — met |
| `--check-shape` / `--check-redirects` | 0 failures (163 pages, deepest 4 of 4, widest 12 of 20) / 0 failures (77 entries, 7858 bytes) | **unchanged** | nothing nests and no URL moves | **0 failures — 163 pages, 12 sections, deepest 4 of 4, widest 12 of 20 / 0 failures — 77 entries, 7858 bytes** — met |

**Reconciliation** (task 2.16, measured 2026-12-22 at `3068a44`; § *Task 2.16* holds the commands). Every gate met its prediction and none moved unpredicted. Three figures moved, each as predicted: `pagelint` warnings 89 → 88 (task 2.9), `blockcheck` 1005 → 1013 blocks and 893 → 902 BUILT and baseline (n = +8, b = +9, per-task in the row above), FAILED 83 → 82, and `symbolcheck` 25 → 29 entries (task 2.13, which moved `tools/README.md` row 8 in its own commit, `753c932`). The one difference is a mechanism, not a figure: `optioncheck`'s "untouched until Phase 3" was false of `DarkerConfigurationReference.md`, whose prose task 2.12a rewrote, but no options-table row changed, so 0 / 59 / 538 holds. `git diff --name-only 94e1117 HEAD -- SUMMARY.md .gitbook.yaml` → none, which is why the three `urlmap` gates did not move. Task 2.16's Note, "`161 agree`", is the count before the pages added at `327d023`; the opening measured 163, and 163 is what was predicted and measured. `tools/README.md` rows 1–9 each equal the measurement, so no row moves here.

### Phase 2 read

Task 2.2, read 2026-12-20 at `fbbdccc`. Each page was read top to bottom; each claim was checked against the 5.0.0 tag (`git -C ../Darker show 5.0.0:<path>`, the tag's `README.md` and ADRs), and the three that are behavioural or compiler claims were run against the released packages with a control (`spec/020-darker_v5_bump/probe/p19-read-audit.md`). A claim that names a page outside these 19 is reported in its ledger row with every site, so the row's owner sees the whole defect.

| # | Page | Banner | Result |
|---|---|---|---|
| 1 | `AggregationQueryPatterns.md` | Darker V5 | read (180 lines); nothing V4-specific — three `QueryHandlerAsync` handlers, no attribute, no processor call |
| 2 | `BasicConcepts.md` | Brighter V10 and Darker V5 | read (194 lines); nothing V4-specific — *Query*, *Query Handler*, *Query Processor*, *Result* and *Pipeline* hold at 5.0.0 |
| 3 | `CQRSWithBrighterAndDarker.md` | Brighter V10 and Darker V5 | claim at line 227 (in *What Darker Provides*, 216–240): Darker provides "no … validation", and the list names none of 5.0.0's additions → § Defect ledger row 35. Lines 250, 393, 395, 880: `using Paramore.Darker.QueryLogging` / `.AspNetCore`, namespaces gone at 5.0.0 → row 33. Lines 291–292, 895–896: sync `[QueryLogging]`/`[RetryableQuery]` on `ExecuteAsync` → row 30; the `[RetryableQuery]` of blocks 4 and 11 → row 29 (tasks 2.8, 2.9). Lines 417–418: `QueryProcessorLifetime = Scoped` to "match DbContext lifetime for EF Core" → row 34. Line 476: `_queryProcessor.ExecuteAsync(query, cancellationToken)` → row 32. Lines 421–422 (`AddJsonQueryLogging()`, `AddDefaultPolicies()`) are live at 5.0.0 |
| 4 | `CQRSUseCasesAndPatterns.md` | Brighter V10 and Darker V5 | read (282 lines); nothing V4-specific — 262–263 `ExecuteAsync(new GetOrderForApprovalQuery(orderId))` passes no token, so the new `queryContext` parameter does not catch it |
| 5 | `DarkerAndBrighterPipelines.md` | Darker V5 | claim at lines 31–32: `[QueryLogging(1)]`, `[RetryableQuery(2)]` on `ExecuteAsync` (block 1, `blockcheck: skip`) → row 30, and row 29 for `RetryableQuery`. Line 56: Darker's decorators are "QueryLogging, RetryableQuery, FallbackPolicy" → row 36 |
| 6 | `Glossary.md` | Brighter V10 and Darker V5 | claim at line 73: "Common decorators include `QueryLogging`, `RetryableQuery`, and `FallbackPolicy`" → row 36. Lines 40, 48–49, 55, 61, 67, 97, 113 hold at 5.0.0 |
| 7 | `ParameterizedQueryPatterns.md` | Darker V5 | read (290 lines); nothing V4-specific |
| 8 | `PaginationQueryPatterns.md` | Darker V5 | read (251 lines); nothing V4-specific |
| 9 | `ProjectionQueryPatterns.md` | Darker V5 | read (196 lines); nothing V4-specific |
| 10 | `QueriesAndQueryObjects.md` | Darker V5 | read (632 lines); nothing V4-specific — the `IQuery`/`IQuery<out TResult>` definition at 30–43 matches `git show 5.0.0:src/Paramore.Darker/IQuery.cs` |
| 11 | `QueryHandlerDependencies.md` | Darker V5 | claim at lines 52–54 and 93–104: configure a Scoped `QueryProcessor` so a handler gets the request's `DbContext` → task 2.12, and row 34 for the other sites. Line 97: `using Paramore.Darker.AspNetCore;` → row 33 |
| 12 | `QueryObjectValidation.md` | Darker V5 | claim at lines 12, 47–72 and 90–94: query validation is the constructor, the handler or ASP.NET's model binding; Darker has no validation of its own → task 2.10 (`[ValidateQuery]`, `UseDataAnnotations()`, `UseFluentValidation()`) |
| 13 | `QueryResultTypes.md` | Darker V5 | claim at line 102: "`IEnumerable` (for streaming scenarios)" → row 37 |
| 14 | `WhyBrighter.md` | Brighter V10 and Darker V5 | read (75 lines); nothing V4-specific — 42 holds; 72–74's factory abstraction over DI packages is what ADR 0006 made true of Darker too |
| 15 | `DispatchingARequest.md` | Brighter V10 | read (351 lines); nothing V4-specific — its one Darker line, 251, holds |
| 16 | `FAQ.md` | Brighter V10 | read (827 lines); nothing V4-specific — its Darker lines are 12 and 59–66, and both hold |
| 17 | `GetStarted.md` | Brighter V10 | read (104 lines); nothing V4-specific — 72 and 94–96 only link |
| 18 | `ReturningResultsFromAHandler.md` | Brighter V10 | read (61 lines); nothing V4-specific — 13 and 53 hold |
| 19 | `RequestValidation.md` | Brighter V10 | claim at lines 517–519: Darker query validation is "planned but not yet shipped" → task 2.11 (whose Input cites 517–518; the blockquote ends at 519) |

**Nineteen pages, 7 with a claim, 12 read clean** (``grep -cE '^\| [0-9]+ \| `[A-Za-z]+\.md` \|' spec/020-darker_v5_bump/tasks.md`` → 19; ``grep -cE '^\| [0-9]+ \| `[A-Za-z]+\.md` \| [^|]+ \| read \(' spec/020-darker_v5_bump/tasks.md`` → 12 read clean, so 7 with a claim: rows 3, 5, 6, 11, 12, 13, 19). Every claim maps to task 2.10, 2.11 or 2.12, to existing row 29, or to new rows 30–37.

**`CQRSWithBrighterAndDarker.md:476` confirmed wrong at 5.0.0.** The 5.0.0 signature is `Task<TResult> ExecuteAsync<TResult>(IQuery<TResult> query, IQueryContext queryContext = null, CancellationToken cancellationToken = default)` (`git -C ../Darker show 5.0.0:src/Paramore.Darker/IQueryProcessor.cs`), so a positional token binds to `queryContext`: probe p19 (b) gives `CS1503` for the page's call and a clean build for `cancellationToken:` by name. **It is not one of the 43 because its block was never `BUILT`.** The call is in block 6 (lines 436–484), which has no `baseline.tsv` row at `327d023`, `94e1117` or `HEAD` (`git show <ref>:tools/blockcheck/baseline.tsv | grep CQRSWithBrighterAndDarker` → ordinals 7, 8, 10 at all three), and the 43 are by construction `BUILT` → `FAILED` transitions. `python3 tools/blockcheck.py --explain CQRSWithBrighterAndDarker_6` gives three `CS0246`, on `PlaceOrderRequest`, `PlaceOrderCommand` and `GetOrderDetailsQuery`, which the block uses and does not declare and which no scaffold unit supplies; with the query type unresolved, `TResult` cannot be inferred, so overload resolution never reaches argument 2 and `CS1503` is not reported at all. The page's only Phase 1 change was its banner (`git diff --stat 327d023 HEAD -- contents/CQRSWithBrighterAndDarker.md` → 1 line).

### Task 2.6a

Measured 2026-12-21 at `20df5d9` plus this task's edits, `PATH=/usr/local/share/dotnet:$PATH`. Closes § Defect ledger rows 30 and 31.

**The count, by two methods.** The instruments are scratch scripts (not committed; obligation 17 — no recurrence check is added). *Method 1:* a Python read of every page's fences through `pagelint.Page`, C# info strings only: an attribute line naming one of the seven Darker handler attributes (`QueryLogging`, `RetryableQuery`, `FallbackPolicy`, `CacheableQuery`, `QueryDbSpan`, `UseResiliencePipeline`, `ValidateQuery`), followed — skipping blank, comment and further attribute lines — by an `Execute`/`ExecuteAsync` declaration; sync form when the name does not end `AttributeAsync`. *Method 2:* an `awk` over `contents/*.md` with the same shape, read line by line. A third, wider `awk` (any `[Name(` above `ExecuteAsync`) adds nothing beyond `QueryLogging`, `RetryableQuery` and `FallbackPolicy`.

| | Method 1 (`pagelint.Page`) | Method 2 (`awk`) |
|---|---|---|
| **Before** — sync attribute on `ExecuteAsync` | **43**: `QueryPipeline` 31 · `CQRSWithBrighterAndDarker` 4 · `DarkerAndBrighterPipelines` 2 · `ImplementAQueryHandler` 2 · `QueryPatterns` 2 · `ShowMeTheCode` 2 | **43**, the same 43 `file:line` pairs (`diff` of the two sorted lists → silent) |
| **After** — sync attribute on `ExecuteAsync` | **0** | **0** |
| **After** — `<Name>AttributeAsync` on `ExecuteAsync` | **43**, same pages and counts | **43** |
| Attribute on a sync `Execute` (unchanged, correct) | 1: `ImplementAQueryHandler.md:280` `[QueryLogging(1)]` | — |

`grep -rnE '\[(CacheableQuery|FallbackPolicy|QueryDbSpan|QueryLogging|RetryableQuery|UseResiliencePipeline|ValidateQuery)AttributeAsync\(' contents/ | wc -l` → **43** (row 30 recorded 0). **Exempt ❌ blocks: none.** No block exists to show a sync attribute on `ExecuteAsync`; the ❌ blocks among the 24 (`QueryPipeline` C# 16, 20, 22) are wrong for ordering, policy name and a missing `FallbackAsync`, and were repaired like the rest so that each still fails only for the reason its label gives.

**The repair** is a rename on each of the 43 lines — `[QueryLogging(` → `[QueryLoggingAttributeAsync(`, `[RetryableQuery(` → `[RetryableQueryAttributeAsync(`, `[FallbackPolicy(` → `[FallbackPolicyAttributeAsync(` — with arguments unchanged and trailing comments realigned; the async classes live in the sync forms' namespaces (`git -C ../Darker grep -n '^namespace' 5.0.0 -- 'src/*AttributeAsync.cs'`), so no `using` moved. `[RetryableQuery]` became its obsolete async twin, not `[UseResiliencePipelineAttributeAsync]`: moving a block to pipelines changes what it teaches, which is tasks 2.8 and 2.9's. Every policy registry on the six pages is async (`AddDefaultPolicies()`, or `QueryPipeline.md` C# 21's `WaitAndRetryAsync`/`CircuitBreakerAsync`; `ShowMeTheCode.md` names `Retry.EXPONENTIAL_RETRYPOLICYASYNC`), so the async attribute keeps each block's semantics (probe p9 A1, D3). 24 blocks: `QueryPipeline` C# 1, 3, 5, 7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 20, 21, 22, 23 · `CQRSWithBrighterAndDarker` 4, 11 · `DarkerAndBrighterPipelines` 1 · `ImplementAQueryHandler` 6 · `QueryPatterns` 5 · `ShowMeTheCode` 3. `git diff --stat -- contents` → `6 files changed, 43 insertions(+), 43 deletions(-)`.

**Control** (obligation 10; scratch `t26a/ctl/`, `net9.0`, `Paramore.Darker` and `.Extensions.DependencyInjection` 5.0.0, `Microsoft.Extensions.Hosting` 9.0.0). `QueryPipeline.md` C# 7 (lines 288–325, `[QueryLoggingAttributeAsync(1)]`, `[FallbackPolicyAttributeAsync(2)]`, `[RetryableQueryAttributeAsync(3)]`) is compiled verbatim, extracted through `pagelint.Page`; the unrepaired variant is the same block from `git show HEAD:contents/QueryPipeline.md`. Registration is the page's: `AddDarker().AddHandlersFromAssemblies(typeof(Program).Assembly).AddJsonQueryLogging().AddDefaultPolicies()`; the repository throws `TimeoutException` on its first *n* calls.

| Variant | *n* = 0 | *n* = 2 | *n* = 99 |
|---|---|---|---|
| repaired | `RESULT: Alice — attempts: 1` | `RESULT: Alice — attempts: 3` | `RESULT: Unknown — attempts: 4` (the fallback) |
| unrepaired (known-present) | `ConfigurationException: Async handler has sync attribute(s) on ExecuteAsync. …` — attempts: 0 | the same | the same |

Both variants build, each with one `CS0618` on the retry attribute. `design.md`'s corrected names were compiled in a second scratch project (`t26a/names/`, adding `Paramore.Darker.Caching` 5.0.0): `[CacheableQueryAttributeAsync(step: 1, expirationSeconds: 300)]`, `[QueryDbSpanAttributeAsync(…)]` and `[UseResiliencePipelineAttributeAsync(step: 3, policy: "…")]` on one `ExecuteAsync` → `Build succeeded.`

**`design.md`:** § 5.1's map row for `[RetryableQuery(step)]` now separates `Execute` from `ExecuteAsync` and states the `<Name>AttributeAsync` rule; § 8.1's opening sentence and Step 3 name `CacheableQueryAttributeAsync`; § 8.3's Step 4 names `QueryDbSpanAttributeAsync`; § 5's items 2.1 and 2.9 name `UseResiliencePipelineAttributeAsync`. § 8.2's `[StreamQueryLogging]` and `[UseResiliencePipelineStream]` resolve (`StreamQueryLoggingAttribute`, `UseResiliencePipelineStreamAttribute` at the tag) and were not changed.

**Prose left for tasks 2.8 and 2.9** (obligation 12): `QueryPipeline.md` 94 prints `[RetryableQuery(1)]`, `[QueryLogging(2)]` as attributes to put on the method; 126, 209, 286, 327, 723 and 807 name `[QueryLogging]`, `[RetryableQuery]` or `[FallbackPolicy]` beside an `ExecuteAsync` block. `ImplementAQueryHandler.md` 375 names `[FallbackPolicy]` generically and holds.

**Gates.** `blockcheck --report` → exit 0, `1005 blocks: 893 BUILT, 83 FAILED, 29 SKIPPED`, `baseline: 893`, `scaffold rule: 97 units checked, 0 violations`, `0 findings`; second method: the BUILT `(page, ordinal)` set of its verdicts file equals the Phase 2 opening's (`diff` → silent), so `baseline.tsv` is unchanged and no verdict moved. Three repaired blocks are FAILED before and after for row 33's namespaces (`CQRSWithBrighterAndDarker` 4, 11; `ImplementAQueryHandler` 6) and `DarkerAndBrighterPipelines` 1 is `SKIPPED`, so blockcheck compiles 20 of the 24; the control above is what shows the shape runs. `pagelint` → `0 errors, 89 warnings`; `--changed origin/master` → the same; `linkcheck` → 174 / 0; `symbolcheck` → `25 entries, 163 pages checked, 14 silenced`, no findings.

### Task 2.7

Measured 2026-12-21 at `c69a03f` plus this task's edits. Closes `DarkerBasicConfiguration.md`'s half of § Defect ledger row 6 (`QueryPipeline.md`'s half stays with 2.8; the watchlist row with 2.13).

**Line positions re-measured** (obligation 15): install lines 36–39 and 45–48, `MissingHandlerException` at 409 — unmoved since § *Phase 2 counts*.

**V4 install lines, by two methods.** *Method 1:* `grep -cE '<Output pattern>'` on the page; for "outside ❌", an `awk` that marks a fence as ❌ when a line starting `❌` precedes it with no `✅` between. *Method 2:* a Python read that, for each matching line, finds its enclosing fence and the last non-blank line before that fence's opening.

| | Method 1 | Method 2 |
|---|---|---|
| **Before** (`git show HEAD:…`) — all lines | **6** (3 `dotnet add package`, 3 `Install-Package`), all outside any ❌ block | **6** |
| **After** — all lines | **3**, all `dotnet add package` | **3** |
| **After** — outside a ❌ block | **0** | **0** (inside ❌: 3) |

The AC3 grep over `contents/` (with the `using Paramore.Darker.AspNetCore` alternative) moves **9 → 6**: the 3 `using` lines of row 33, and the 3 V4 lines now inside this page's ❌ block.

**The rewrite.** The package list names the two V5 packages: `Paramore.Darker` (core, with the logging and policy decorators ADR 0011 folds in) and `Paramore.Darker.Extensions.DependencyInjection` (`AddDarker`, `AddJsonQueryLogging`, `AddDefaultPolicies`, `AddPolicies` — `git -C ../Darker grep -nE 'static .* (AddDarker|AddJsonQueryLogging|AddDefaultPolicies|AddPolicies)\(' 5.0.0 -- 'src/*.cs'` → all four in `src/Paramore.Darker.Extensions.DependencyInjection/`). The V4 `dotnet add package` list is kept as a `bash` block labelled ❌ **V4 — superseded**, followed by ✅ **V5 — current** `bash` and the `powershell` Package Manager pair, both installing exactly `Paramore.Darker` and `Paramore.Darker.Extensions.DependencyInjection`. No versions are shown, as before. "Those three packages have no V5 release": NuGet's flat container lists `4.1.1` as the last version of `paramore.darker.aspnetcore`, `.policies` and `.querylogging`, and `5.0.0` for `paramore.darker.extensions.dependencyinjection`. No C# block added (the pair is `bash`/`powershell`, as § *Phase 2 prediction* says).

**Troubleshooting.** `MissingHandlerException`, *"No handler registered for query"* becomes `ConfigurationException` with the two messages probe p6 (a) observed against the 5.0.0 packages, with a control (`probe/p6-missing-handler.md` § (a), § *What tasks 2.7 and 2.8 print*), and the p6 finding that `ValidatePipelines()` does not report an unregistered query. The four remedy bullets are unchanged. `grep -c MissingHandler contents/DarkerBasicConfiguration.md` → 0; `grep -rn MissingHandler contents/` → 1 (`QueryPipeline.md:723`, task 2.8).

**Left for task 2.12a** (obligation 12): lines 369/418's Scoped `QueryProcessor` claim (row 34); none of the page's `using` lines lie inside 24–50 or 403–436.

**Gates.** `pagelint contents/DarkerBasicConfiguration.md` → `0 errors, 0 warnings`; `pagelint --changed origin/master` → `0 errors, 89 warnings` across 164 pages; `linkcheck` → `No broken internal links (174 files checked)`; `symbolcheck` → `No watchlisted symbols found (25 entries, 163 pages checked, 14 silenced)`; `blockcheck --report` → exit 0, `1005 blocks: 893 BUILT, 83 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `baseline: 893`, `scaffold rule: 97 units checked, 0 violations`, `0 findings`; the page's 11 C# blocks all `BUILT`. Unmoved, as predicted: the edit adds `bash`/`powershell` fences only, so `baseline.tsv` is unchanged.

### Task 2.8

Measured 2026-12-21 at `9bdf3cf` plus this task's edits, `PATH=/usr/local/share/dotnet:$PATH`. Closes `QueryPipeline.md`'s half of § Defect ledger row 6 (the watchlist row stays with 2.13) and row 38; `QueryPipeline.md`'s 11 of row 36's 14 prose lines.

**Line positions re-measured** (obligation 15): `MissingHandlerDecoratorException` at **723**, not the task's 718 (§ *Phase 2 counts*); the page is **896** lines before and **912** after (`wc -l`; a Python `len(lines)` agrees). The 2.6a prose sites 94, 126, 209, 286, 327, 723, 807 are unmoved at `9bdf3cf`.

**Decided per block** (C# ordinals, `blockcheck --list`). *Teach new work* — how to add retry, fallback or ordering to a handler — and now use `[UseResiliencePipelineAttributeAsync(step: n, policy: Constants.RetryPipelineName)]`: C# 1, 5, 7, 9, 10, 12, 16, 17; their registrations C# 4 and 6 call `AddDefaultResiliencePipelines()`, and C# 19 (pitfall 2's ✅) calls it beside `AddDefaultPolicies()`, each commented with the attribute it serves (probe p9 C3: the two coexist). *Illustrate the legacy path* — a circuit breaker or policy named in a Polly `PolicyRegistry`, defined on `QueryPipelinePolicies.md` (task 2.9's): C# 8, 11, 14, 20, 21 keep `[RetryableQueryAttributeAsync]`, each attribute line commented `// Obsolete: warns CS0618, removed in V6`, and the prose above each block says it is the obsolete path. **❌/✅ where both forms show**: the *Policy Decorators (Resilience)* introduction names both as a ❌ **Obsolete** / ✅ **Current** pair, citing the `[Obsolete]` message verbatim from probe p9; no ❌ code block was added, so no ordinal moved. The H4 `RetryableQuery Decorator` becomes `Resilience Pipeline Decorator` (no inbound anchor: `grep -rn 'retryablequery-decorator'` over the repo → nothing). The `text` diagram names the resilience pipeline decorator.

**Prose**: 94, 126, 286, 327, 807 name the async attribute forms (`[QueryLoggingAttributeAsync]`, `[FallbackPolicyAttributeAsync]`, `[UseResiliencePipelineAttributeAsync(step: 1, …)]`); 209 and 241–246 describe `UseResiliencePipelineAttributeAsync`'s `(step, policy)` and its two default names, with p9's `CS0246`/`CS1503` spelling hazards; 723 (pitfall 2) prints probe p6's `ConfigurationException` (*"Decorator could not be created for type: …UseResiliencePipelineHandlerAsync…. Ensure it is registered in the decorator registry."*, and the same naming `RetryableQueryDecoratorAsync` for the obsolete attribute, p6 (b)) and the `PipelineValidationException` `[DecoratorResolvable]` at host start (p6 (c), p9 B3); pitfall 3 adds p9 B2's *"Resilience pipeline does not exist in the registry: …"* and that `ValidatePipelines()` does not check names. 266 is row 38's repair.

| Figure | Method 1 | Method 2 | Before | After |
|---|---|---|---|---|
| `MissingHandlerDecoratorException` | `grep -c` | Python `re.findall(r'MissingHandler\w*')` | 1 | **0** |
| Sync Darker attribute on `ExecuteAsync`, corpus | § *Task 2.6a*'s `pagelint.Page` read | its `awk` | 0 | **0** (async forms 43 → 43, `QueryPipeline` 31) |
| Lines naming `RetryableQuery` on the page | `grep -c` | Python fence-aware split | 27 (11 prose + 16 fenced) | **14** (7 prose, every one labelling the obsolete path + 7 fenced) |
| C# blocks naming `RetryableQuery` | `pagelint.Page` read | `blockcheck --stage`, `grep -l` | 13 | **6**: 8, 11, 14, 19 (a comment), 20, 21 — the same both ways |
| C# blocks naming `UseResiliencePipeline` | the same | the same | 0 | **9**: 1, 5, 7, 9, 10, 12, 16, 17, 19 |

**Runs** (obligation 10; scratch `t28/`, `net9.0`, `Paramore.Darker` and `.Extensions.DependencyInjection` 5.0.0, `Microsoft.Extensions.Hosting` 9.0.0; the repository throws `TimeoutException` on its first *n* calls). *Blocks verbatim* (`t28/ctl/`, C# 5 and 7 extracted through `pagelint.Page`, registered as the page does — `AddJsonQueryLogging()` from C# 2, `AddDefaultResiliencePipelines()` from C# 4 and 6): C# 5 *n* = 0 → `attempts: 1`, *n* = 2 → `RESULT: Alice — attempts: 3`, *n* = 99 → `TimeoutException — attempts: 4`; C# 7 *n* = 2 → `attempts: 3`, *n* = 99 → `RESULT: Unknown — attempts: 4` (the fallback). **Controls:** the same blocks with no pipeline registration → `ConfigurationException: Decorator could not be created for type: …UseResiliencePipelineHandlerAsync`2[…]. Ensure it is registered in the decorator registry. — attempts: 0`; the same blocks with the name swapped to `"Orders.NotRegistered"` → `ConfigurationException: Resilience pipeline does not exist in the registry: Orders.NotRegistered — attempts: 0`. *The page's ordering claims, re-run on the pipeline* (`t28/run/`, captured `QueryLoggingDecoratorAsync` lines): logging 1, fallback 2, pipeline 3 — *n* = 2 one *Executing* and one *completed* line, `attempts: 3`; *n* = 99 `completed … (with fallback)`, `RESULT: Unknown — attempts: 4`. Logging 1, pipeline 2, *n* = 99 → only the *Executing* line, `TimeoutException — attempts: 4`. Pipeline 1, fallback 2, *n* = 99 → `RESULT: Unknown — attempts: 1` (nothing retried); fallback 1, pipeline 2, *n* = 99 → `attempts: 4`. Pipeline 1, logging 2, *n* = 2 → three *Executing* lines, one *completed*. Row 38's run is recorded in its row. One finding that is not a page claim: with `using Paramore.Darker.Logging;` beside `using Paramore.Darker.Policies;`, `Constants` is `CS0104` ambiguous; no block on the page imports the former (`grep -n 'using Paramore.Darker.Logging;' contents/QueryPipeline.md` → nothing), and blockcheck builds every block that names `Constants.RetryPipelineName`.

**Gates.** `pagelint contents/QueryPipeline.md` → `0 errors, 0 warnings`; `--changed origin/master` → `0 errors, 89 warnings … across 164 pages`; `linkcheck` → `No broken internal links (174 files checked)`; `symbolcheck` → `No watchlisted symbols found (25 entries, 163 pages checked, 14 silenced)`; `blockcheck --report` → exit 0, `1005 blocks: 893 BUILT, 83 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `baseline: 893`, `scaffold rule: 97 units checked, 0 violations, 0 compile errors`, `0 findings`; second method: the BUILT `(page, ordinal)` set of its verdicts file equals task 2.6a's (`diff` → silent), and all 25 of the page's C# blocks are `BUILT`, the 15 edited ones (1, 4–12, 14, 16, 17, 19, 21) among them. **`baseline.tsv` is unchanged, deliberately**: no block was added or removed, so every ordinal and its row stand, and the page's scaffold unit is untouched, so each row keeps its ref (`tools/README.md` § *What each gate actually checks*; the file's own header). No gate figure moved, so no `tools/README.md` row moves (obligation 13).

### Task 2.9

Measured 2026-12-21 at `7ffebc2` plus this task's edits, `PATH=/usr/local/share/dotnet:$PATH`. Closes § Defect ledger row 5 and `QueryPipelinePolicies.md`'s 3 of row 36's prose lines. Stop condition not met: probe p9 § *Can the two paths be registered together — yes* (C1–C3).

**The rewrite.** The page is **224** lines before and **479** after (`wc -l`; Python `len(lines)` agrees) — under the ~500 split threshold, so no split candidate. Opening sentence and `description:` rewritten together (by hand; no `--fix`). Sections, in order: `## Default Query Resilience Pipelines` (`AddDefaultResiliencePipelines()`, the two defaults read from `git -C ../Darker show 5.0.0:src/Paramore.Darker/Policies/QueryProcessorBuilderExtensions.cs` `DefaultResiliencePipelineRegistry()`, a handler with `[UseResiliencePipelineAttributeAsync(step: 1, policy: Constants.RetryPipelineName)]`, p9's `CS0246`/`CS1503` spelling hazards and the sync `[UseResiliencePipeline(1, …)]` of p9 D1) · `## Custom Query Resilience Pipeline Registry` (`ResiliencePipelineRegistry<string>` + `TryAddBuilder`, shaped on `SampleMinimalApi/DarkerSettings.cs` at 5.0.0; `AddResiliencePipelines(ResiliencePipelineRegistry<string>)` per `PolicyDIExtensions.cs` at the tag) · `## Query Retry and Circuit Breaker Together` · `## Type-Scoped Query Resilience Pipelines` (ADR 0015 § 4) · `## Query Resilience Pipeline Naming Convention` · `## Obsolete Query Policies (RetryableQuery and AddPolicies)`, labelled ❌ **Obsolete** / ✅ **Current** in task 2.8's wording, citing both `[Obsolete]` messages verbatim from p9, with a coexistence block (p9 C3) and p9 D2/D3's sync-handler facts, holding the old content as H3s: `### Default Query Pipeline Policies`, `### Custom Query Policy Registry`, `### Advanced Query Policy Configurations` (each opening ❌ **Obsolete**). **Anchors:** the one inbound anchor, `QueryPipeline.md:369` → `#advanced-query-policy-configurations`, is kept by the H3's unchanged text; the other inbound links are page-level. Removed anchors `#query-policy-naming-convention` and `#custom-query-policy-registry` (kept as H3) have no inbound link (`grep -rn 'QueryPipelinePolicies' contents/ SUMMARY.md README.md`). **Policy names** the legacy blocks on `QueryPipeline.md` name are registered in `### Custom Query Policy Registry` (`DatabaseCircuitBreaker`, `CustomerDatabaseCircuitBreaker`, `ExternalApiCircuitBreaker`, via a `QueryPolicies` class) and `### Advanced Query Policy Configurations` (`ExternalApiRetryAndBreak`); `MyCircuitBreaker` is defined on `QueryPipeline.md` itself. `CriticalCircuitBreaker`, named by no other page, is gone.

**Runs** (obligation 10; scratch `t29/`, `net9.0`, `Paramore.Darker` and `.Extensions.DependencyInjection` 5.0.0 — Polly and Polly.Core **8.7.0** restored with them — `Microsoft.Extensions.Hosting` 9.0.0; the page's registries copied verbatim; the handler counts attempts):

| Claim | Run | Control |
|---|---|---|
| Default retry skips `OperationCanceledException` | always OCE → `OperationCanceledException — attempts: 1` | `TimeoutException` ×2 → `succeeded on attempt 3`; always → `TimeoutException — attempts: 4` |
| Default breaker opens after two failures, for 500 ms | always failing: q1, q2 `TimeoutException` (attempts 1, 2), q3 `Polly.CircuitBreaker.BrokenCircuitException` (attempts 2), q4 after 600 ms reaches the handler (attempts 3) | failing once: q2 and q3 succeed (attempts 2, 3) |
| `ShouldHandle` limits retries; the registry needs no `Constants` names | `ExternalApiRetry`, `InvalidOperationException` → attempts 1 (registry holds neither default name, and resolves) | `HttpRequestException` → attempts 4; `AddPolicies` with neither name → `ConfigurationException: The policy registry is missing the Darker.RetryPolicy policy which is required` at registration |
| Retry + breaker: two attempts, then `BrokenCircuitException`; later queries fail the same way | q1 `BrokenCircuitException — attempts: 2`; q2 `BrokenCircuitException — attempts: 2` | retry-only pipeline → `TimeoutException — attempts: 4` |
| Type-scoped: per result type; non-generic names do not resolve | `useTypePipeline: true` + `AddDefaultResiliencePipelines()` → `ConfigurationException: Resilience pipeline does not exist in the registry: Darker.CircuitBreakerPipeline — attempts: 0` (and `…: Darker.RetryPipeline` for the default retry name); the page's typed registry → success; typed `InvoiceData` breaker opened, then an `OtherData` query → reaches its handler | the same two queries on a non-generic (shared) pipeline → the `OtherData` query `BrokenCircuitException — attempts: 0` |
| Legacy wrap (kept text) | `[RetryableQueryAttributeAsync(2, "ExternalApiRetryAndBreak")]` → `BrokenCircuitException — attempts: 2` | `[RetryableQueryAttributeAsync(2)]` same registry → `TimeoutException — attempts: 4` |
| Legacy registry resolves the names `QueryPipeline.md` uses, beside pipelines | `[RetryableQueryAttributeAsync(2, "CustomerDatabaseCircuitBreaker")]`, `AddPolicies(ConfigurePolicies()).AddDefaultResiliencePipelines()` → `succeeded on attempt 1` | — (p9 B2 / QueryPipeline pitfall 3 cover the unregistered name) |

| Figure | Method 1 | Method 2 | Before | After |
|---|---|---|---|---|
| Lines naming `RetryableQuery` on the page | `grep -c` | Python fence-aware split | 3 (3 prose, every one naming it as current) | **13** (11 prose, every one inside or pointing to the obsolete section + 2 fenced, both comments) |
| C# blocks naming `RetryableQuery`, corpus | `pagelint.Page` read of C# fences | an `awk` over every page's ` ```csharp ` fences | 12 (task 2.8's 6 on `QueryPipeline` + 6 elsewhere; this page 0) | **14** both ways (`QueryPipelinePolicies` 0 → 2: C# 6 and 7, registration comments) |
| Sync Darker attribute on `ExecuteAsync`, corpus | § *Task 2.6a*'s `pagelint.Page` read | its `awk` | 0 | **0** (async forms 43 → **46**: this page's C# 2, 4, 5) |

**Gates.** `pagelint contents/QueryPipelinePolicies.md` → `0 errors, 0 warnings`; whole repo and `--changed origin/master` → `0 errors, 88 warnings (using-directive debt: 88 blocks across 28 pages) across 164 pages` — **89 → 88**: the old naming-convention block (a `// ...` fragment with no `using`) is gone; `--plant` → `9 of 9`; `linkcheck` → `No broken internal links (174 files checked)`; `symbolcheck` → `No watchlisted symbols found (25 entries, 163 pages checked, 14 silenced)`. `blockcheck --report` (once) → exit 0 with **`1010 blocks: 898 BUILT, 83 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`**, `baseline: 893`, `scaffold rule: 97 units checked, 0 violations, 0 compile errors`, **`5 findings`** — all *builds and is not baselined*, `QueryPipelinePolicies.md` blocks 8–12; second method: `cut -f1` of its verdicts file → 898 / 83 / 29, and the BUILT `(page, ordinal)` set differs from the Phase 2 opening's by exactly those five. The page went from 7 C# blocks to **12, all BUILT**; no other verdict moved. **`baseline.tsv`**: rows for blocks 8–12 added at `7ffebc2` beside the page's existing rows, with a header note; rows 1–7 keep their ordinals, scaffold `-` and refs; the baseline's rows now equal the run's BUILT set (`diff` → silent), **898**. Phase 2 prediction for blockcheck: n = **+5**, b = **+5** for this task. `tools/README.md` row 9 still reads 1005 / 893 (obligation 13: the orchestrator moves it with this commit or at the phase close, as 019 did).

### Task 2.10

Measured 2026-12-21 at `3296f0f` plus this task's edits, `PATH=/usr/local/share/dotnet:$PATH`. Closes § *Phase 2 read* row 12 (the page's claim that query validation is the constructor, the handler or ASP.NET's model binding, and that Darker has none of its own). No new defect: every fact printed is probe p10's, or this task's run below.

**The rewrite.** The page is **144** lines before and **352** after (`wc -l`; Python `len(lines)` agrees) — under the ~500 split threshold. Banner unchanged (`How-to` · `Darker V5` · Prerequisites `QueriesAndQueryObjects.md`). Opening sentence and `description:` rewritten together, by hand (no `--fix`). Sections, in order: `## Query Validation Decorator` (p10 block 1; the `CS0246`/`CS7036` spellings; sync `[ValidateQuery(1)]` on `Execute`; opt-in) · `## Query Validation with DataAnnotations` (install line, p10 block 2 and its output) · `## Query Validation with FluentValidation` (install line, p10 block 3 and its output; validators registered by the application; the missing-validator `ConfigurationException` quoted from `FluentValidationQueryValidatorDecoratorAsync.cs:102` at the tag, with the attribute to remove spelled `[ValidateQueryAttributeAsync]`) · `## Handling a Query Validation Failure` (the `QueryValidationError` members, p10's DA/FV values) · the page's three earlier sections, kept: `## Query Object Constructor Validation`, `## Query Object Validation Attributes` (one paragraph added: `UseDataAnnotations()` reads the same attributes), `## Where to Validate a Query Object` (a *Pipeline validation* list added) · `## Query Validation Pitfalls` (one provider per application; attribute without `Use*`; sync attribute on `ExecuteAsync`; `ValidatePipelines()` does not find a missing validator — all p10). **Anchors:** the three earlier `##` headings keep their text; the page's inbound links (`QueryResultTypes.md:211`, `QueriesAndQueryObjects.md:626`, `SUMMARY.md:151`) are page-level.

**Run** (obligation 10; scratch `t210/`, `net9.0`, the single `PackageReference` `Paramore.Darker.Validation.DataAnnotations` 5.0.0, the page's `SearchProductsQuery` verbatim, the handler counts executions) — the claim that `UseDataAnnotations()` rejects that query:

| Case | With `[ValidateQueryAttributeAsync(step: 1)]` | Control: same registration, handler without it |
|---|---|---|
| `"ab"`, 50 (valid) | returned — ran 1 | returned — ran 1 |
| `"a"`, 0 | `QueryValidationException` *"…with 2 error(s)."* — `SearchTerm` (StringLength), `MaxResults` (Range); ran 0 | returned — ran 1 |
| 101 chars, 50 | 1 error, `SearchTerm`; ran 0 | returned — ran 1 |
| defaults (`""`, 50) | 1 error, `SearchTerm: The SearchTerm field is required.`; ran 0 | returned — ran 1 |

| Figure | Method 1 | Method 2 | Before | After |
|---|---|---|---|---|
| Lines naming `ValidateQuery` or `QueryValidationException` (task Output: ≥ 3) | `grep -nE 'ValidateQuery\|QueryValidationException' contents/QueryObjectValidation.md \| wc -l` | `pagelint.Page` read, fence lines + prose lines | 0 | **16** both ways (5 in fences + 11 in prose) |
| C# blocks on the page | `pagelint.Page` read, `csharp` info strings | blockcheck verdicts, `grep QueryObjectValidation` | 3 | **6**, all BUILT |
| `[ValidateQueryAttributeAsync(` / sync `[ValidateQuery(` inside C# fences on the page | `awk` over ` ```csharp ` fences | the `pagelint.Page` read | 0 / 0 | **3 / 0** — the sync form appears in prose only, on `Execute` and in the pitfall |

**Gates.** `pagelint contents/QueryObjectValidation.md` → `0 errors, 0 warnings across 1 pages.`; whole repo and `--changed origin/master` → `0 errors, 88 warnings (using-directive debt: 88 blocks across 28 pages) across 164 pages.` (unmoved; `tools/README.md` row 2 not touched); `linkcheck` → `No broken internal links (174 files checked).`; `symbolcheck` → `No watchlisted symbols found (25 entries, 163 pages checked, 14 silenced).` `blockcheck --report`, first run → exit 1, **`1013 blocks: 901 BUILT, 83 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`**, `baseline: 898`, `scaffold rule: 97 units checked, 0 violations, 0 compile errors`, **`3 findings`** — all *builds and is not baselined*, `QueryObjectValidation.md` blocks 4–6 (the moved earlier blocks; ordinals 1–3 now hold the new blocks, which their old rows matched). **`baseline.tsv`**: rows 1–3 re-pointed to the new blocks at `3296f0f`, rows 4–6 added for the earlier blocks with their ref `3462412`, header note added. Second run → exit 0, `1013 blocks: 901 BUILT, 83 FAILED, 29 SKIPPED`, `baseline: 901 blocks required to build`, scaffold 0 violations, **`0 findings, 29 skipped`**; second method: `cut -f1` of its verdicts file → 901 / 83 / 29, and the BUILT `(page, ordinal)` set equals the baseline's (`diff` → silent). Phase 2 prediction for blockcheck: n = **+3**, b = **+3** for this task (cumulative with 2.9: +8 / +8). `tools/README.md` row 9 moved to 1013 / 901 / baseline 901 in this change (obligation 13).

### Task 2.12

Measured 2026-12-21 at `bfe106b` plus this task's edits, `PATH=/usr/local/share/dotnet:$PATH`. Closes ledger row 34's two sites on these pages; no new defect. The run is `probe/p12-lifetimes.md`.

| Page | Verdict |
|---|---|
| `EFCoreQueryIntegration.md` | **rewritten: § *Scoped Handler Lifetime for EF Core*** (heading and anchor kept). It said a Scoped `QueryProcessor` "match[es] the DbContext lifetime"; it now says the default and a Scoped `QueryProcessor` both give the handler its own `DbContext`, disposed by Darker after the query (p12 R1–R3), that `HandlerLifetime = Scoped` with `AddDarkerRequestScope()` shares the request's (R5, R6) and that a Transient handler does not (R7), and that queries in one request then share one `DbContext`, so concurrent ones need `ScopeAffinity.AlwaysNew` (R5/R6 `/pair` against R9). Block C# 4 now shows `AddDarkerRequestScope()` and `HandlerLifetime = Scoped`; BUILT. 197 → 204 lines |
| `QueryHandlerDependencies.md` | **rewritten: § *Scoped Query Handler Dependencies (EF Core DbContext)*** — the two sentences at 54 and 93 and block C# 3's configuration lines (heading kept). The handler's own `DbContext` by default (R1), not shared by a Scoped `QueryProcessor` (R2, R3), shared with Scoped handlers and `AddDarkerRequestScope()` (R5); one link to the EF Core section above (exists). Line 97's `using Paramore.Darker.AspNetCore;` left for 2.12a (row 33): the block stays FAILED with no baseline row, as before; p12 compiles it with that line replaced by `using Paramore.Darker.Extensions.DependencyInjection;` → 0 errors (`AddDarkerRequestScope` lives in that namespace, though in the AspNetCore package). 151 → 155 lines |
| `TestingQueryHandlers.md` | **unchanged — read at 5.0.0, claim true because** probe p11 ran every Darker claim on it against the 5.0.0 packages (direct `ExecuteAsync` C1, resolved `IQueryProcessor` C3/C4 with known-absent C6, named `cancellationToken:` P1 against P2) and the page makes no lifetime or scope claim (`grep -niE 'lifetime\|scope\|AddDarker' contents/TestingQueryHandlers.md` → nothing); unedited since p11 read it (`git diff --stat bab35e5 HEAD -- contents/TestingQueryHandlers.md` → nothing). p11's two traps (`ExecuteStream` always empty; a bare `ServiceCollection` without logging) are noted for the maintainer in p12, not written (obligation 12) |

**Probe summary** (p12; `net9.0` web app, `Paramore.Darker`, `.Extensions.DependencyInjection`, `.Extensions.AspNetCore` 5.0.0, EF Core SQLite 9.0.15; endpoint's injected `DbContext` against the handler's, by reference, sync and async): ten configurations. Without `AddDarkerRequestScope()`, every processor/handler combination gives the handler a **different** `DbContext` — the control R3 is a Scoped handler under the pages' Scoped processor. With it and `HandlerLifetime = Scoped`, the **same** one (R5, R6), live after the query and disposed at the end of the request; with it and a Transient handler, or with `ScopeAffinity.AlwaysNew`, different again. A Singleton handler captures one `DbContext` for the app's life (R10; not a page claim).

**Row-34 sites left for 2.12a**, re-measured (`grep -n QueryProcessorLifetime contents/*.md` → 5 lines; the fifth, `EFCoreQueryIntegration.md:125`, is this task's prose naming the setting to say what it does not do): `CQRSWithBrighterAndDarker.md:418`, `DarkerBasicConfiguration.md:374` and `:423` (row 34 cites 369, 418, the positions before task 2.7), `DarkerConfigurationReference.md:40`. For 2.12a's QueryHandlerDependencies C# 3: its other `blockcheck` diagnostic is `CS0103` on `builder` — the page's scaffold unit `DarkerQueryPatternsContext.cs` declares none.

**Gates.** `pagelint` on the three pages → `0 errors, 0 warnings across 3 pages.`; `--changed origin/master` → `0 errors, 88 warnings (using-directive debt: 88 blocks across 28 pages) across 164 pages.` (unmoved); `linkcheck` → `No broken internal links (174 files checked).`; `symbolcheck` → `No watchlisted symbols found (25 entries, 163 pages checked, 14 silenced).` `blockcheck --report` (once) → exit 0, `1013 blocks: 901 BUILT, 83 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `baseline: 901 blocks required to build`, scaffold `97 units checked, 0 violations, 0 compile errors`, `0 findings, 29 skipped`; second method: `cut -f1` of its report → 901 / 83 / 29. No block added or removed, so every ordinal and baseline row stands: EFCoreQueryIntegration 1–6 BUILT, QueryHandlerDependencies 1, 2, 4 BUILT and 3 FAILED (unbaselined, as before), TestingQueryHandlers 1–3 BUILT. Phase 2 prediction for blockcheck: n = **0**, b = **0** for this task. No figure moved, so neither `baseline.tsv` nor `tools/README.md` changes (obligation 13).

### Task 2.12a

Measured 2026-12-21 at `07d431c` plus this task's edits, `PATH=/usr/local/share/dotnet:$PATH`. Closes ledger rows 32–36; records and closes row 39. Line numbers are after the edit; the sites were re-measured by grep first (rows 32–36 cite the positions before tasks 2.6a–2.12).

| Row | Site (after) | What changed |
|---|---|---|
| 32 | `CQRSWithBrighterAndDarker.md:480` (block C# 6) | `ExecuteAsync(query, cancellationToken)` → `ExecuteAsync(query, cancellationToken: cancellationToken)`. The block, extracted by `blockcheck --show` and compiled with stubs for `PlaceOrderRequest`, `PlaceOrderCommand`, `GetOrderDetailsQuery` (`<scratch>/t212a`, `Paramore.Darker` 5.0.0, `Paramore.Brighter` 10.8.2) → `0 Error(s)`; **control**, the positional form → `CS1503: cannot convert from 'System.Threading.CancellationToken' to 'Paramore.Darker.IQueryContext'`. In `blockcheck` it stays **FAILED** on those three `CS0246`: the page has no scaffold unit and the types are declared elsewhere on the page, which `tools/` owns |
| 33 | `CQRSWithBrighterAndDarker.md` 254–256, 398, 885–887; `ImplementAQueryHandler.md` 166–168, 442; `QueryHandlerDependencies.md` 98–103 | the 7 lines replaced by what `blockcheck --explain`'s second compile resolves, nothing more: `QueryLogging` → `Paramore.Darker.Logging.Attributes`, plus `Paramore.Darker.Policies.Attributes` for the `[RetryableQueryAttributeAsync]` the same blocks carry (CQRS 4, 11; ImplementAQueryHandler 6); `AspNetCore` → `Paramore.Darker.Extensions.DependencyInjection` (CQRS 5's duplicate `QueryLogging` line deleted; ImplementAQueryHandler 14; QueryHandlerDependencies 3). QueryHandlerDependencies 3 also gained `using Microsoft.AspNetCore.Builder;` and `var builder = WebApplication.CreateBuilder(args);` — its own context, as CQRS 5 and DarkerBasicConfiguration 9 carry it — because its scaffold unit declares no `builder` (`CS0103`, task 2.12's note); no scaffold changed. **Verdicts:** QueryHandlerDependencies 3 → **BUILT**, +1 baseline row at `07d431c`. CQRS 4, 5, 11 and ImplementAQueryHandler 6, 14 stay **FAILED**, now only on undeclared types (`CS0246` on `ApplicationDbContext`, `OrderItemDto`, `GetPeopleQuery`, `IPersonRepository`, …, and CQRS 4/11's dependent `CS1061`) — no namespace diagnostic left in any of them (`--explain`, second compile) |
| 34 | `CQRSWithBrighterAndDarker.md:421`; `DarkerBasicConfiguration.md:354, 370, 373, 382, 422–423`; `DarkerConfigurationReference.md:16, 27, 29, 38, 44` | each says what p12 observed: whatever the processor lifetime, each query's handler gets its own `DbContext`, disposed by Darker after the query (R1–R3); `DarkerBasicConfiguration.md:382` and `DarkerConfigurationReference.md:44` link [Scoped Handler Lifetime for EF Core](/contents/EFCoreQueryIntegration.md#scoped-handler-lifetime-for-ef-core) for sharing the request's (R5, R6) — the existing section, no request-scope page (obligation 11). The `QueryProcessorLifetime = Scoped` code lines stay (the option is legal; only the comments around them were wrong). The sentences beside them that made the converse claim are row 39 |
| 35 | `CQRSWithBrighterAndDarker.md:227, 232, 236–238` | 227: validating the query object is a decorator's job, linking `QueryObjectValidation.md`; 232: logging plus resilience pipelines for retry and circuit breakers, linking `QueryPipelinePolicies.md`; 236–238: a new *Also in Darker V5* bullet naming caching (`Paramore.Darker.Caching`), streaming (`IStreamQuery<TResult>`, `ExecuteStream`), OpenTelemetry tracing and metrics (`Paramore.Darker.Extensions.Diagnostics`) and `ValidatePipelines()`, **unlinked** — no Darker page covers them yet (`PipelineValidation.md` and `Telemetry.md` carry Brighter banners). Each name read at the tag: `git -C ../Darker grep -nE 'class (CacheableQuery\w*\|ValidateQuery\w*)\|interface IStreamQuery\|ExecuteStream' 5.0.0 -- 'src/*.cs'`, `git ls-tree 5.0.0 src/` (the `Caching`, `Validation`, `Extensions.Diagnostics` projects), the tag `README.md` § *Validating pipelines at startup*; each package is on `refs.csproj`'s 5.0.0 pin. Existence only — no behaviour asserted. Line 335 ("No business rules or validation in query handlers") unchanged — still true; row 35's second site, 954, has no such line now (`grep -ni validation contents/CQRSWithBrighterAndDarker.md` → 967 is about command handlers), so nothing else to leave alone |
| 36 | `Glossary.md:73`, `DarkerAndBrighterPipelines.md:56` | `RetryableQuery` → `UseResiliencePipeline`, with `RetryableQuery` named once as still retrying in V5 but obsolete (probe p9) |
| 39 | as row 34's `DarkerBasicConfiguration`/`DarkerConfigurationReference` sites | run in `<scratch>/p12dev` (p12's program, environment from `P12ENV`): Development with the default processor and with a Scoped one → `200`, DIFFERENT, disposed after the query, no exception; control, `HandlerLifetime = Singleton` in Development → `AggregateException` / `InvalidOperationException` *"Cannot consume scoped service 'AppDbContext' from singleton …"* at host build, and in Production one `DbContext` across every request. The troubleshooting bullet now names a Singleton handler |

**Counts, before → after** (two methods each). Gone-namespace `using` lines: `grep -nE 'using Paramore\.Darker\.(AspNetCore\|QueryLogging\|Attributes\|Decorators);' contents/*.md \| wc -l` **7 → 0**; a Python line read of every `contents/*.md` for the same pattern, inside fences or out, **7 → 0** — so none remain inside a ❌ block either. AC3 grep (`grep -rnE 'dotnet add package Paramore\.Darker\.(AspNetCore\|Policies\|QueryLogging)\|Install-Package …\|using Paramore\.Darker\.AspNetCore' contents/ \| wc -l`) **6 → 3**: the 3 `dotnet add package` lines at `DarkerBasicConfiguration.md:37–39`, inside task 2.7's ❌ V4 block. `grep -n QueryProcessorLifetime contents/*.md` → 4 lines (unchanged: 3 code lines kept, plus `EFCoreQueryIntegration.md:125`). `RetryableQuery` in prose on `Glossary.md` and `DarkerAndBrighterPipelines.md`: still 1 line each, now as obsolete.

**Gates.** `pagelint` on the 7 pages → `0 errors, 3 warnings (using-directive debt: 3 blocks across 2 pages) across 7 pages.` (pre-existing; none on an edited block); `--changed origin/master` → `0 errors, 88 warnings (using-directive debt: 88 blocks across 28 pages) across 164 pages.` (unmoved); `linkcheck` → `No broken internal links (174 files checked).`; `symbolcheck` → `No watchlisted symbols found (25 entries, 163 pages checked, 14 silenced).` `blockcheck --report`, first run → exit 1, `1013 blocks: 902 BUILT, 82 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `1 findings` — `QueryHandlerDependencies.md` block 3 BUILT, not in the baseline; with its row added, second run → exit 0, `1013 blocks: 902 BUILT, 82 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `baseline: 902 blocks required to build`, scaffold `97 units checked, 0 violations, 0 compile errors`, pin `4 pages on the v4 pin, 0 violations`, `0 findings, 29 skipped`; second method, `cut -f1 \| sort \| uniq -c` of its verdicts file → 902 / 82 / 29. No block added or removed, so no ordinal moved. `baseline.tsv` gains the row and a header note; `tools/README.md` row 9 moves to 902 / 82 / baseline 902 in the same change (obligation 13). Phase 2 blockcheck delta for this task: b = **+1**.

### Task 2.13

Measured 2026-12-22 at `b97958c` plus this task's edits. Closes § Defect ledger rows 6 and 9 (the watchlist half; tasks 2.7 and 2.8 removed the two corpus hits).

**Refs read** (`PRODUCT_REFS['darker']`, `tools/symbolcheck.py:105` → `('5.0.0', 'origin/master')`): `git -C ../Darker rev-parse 5.0.0^{commit} origin/master` → `1c259a2`, `9d51a02`; `git -C ../Darker rev-list --count 5.0.0..origin/master` → **42**, unmoved since design § 9 P3.

**Each name, two ways at both refs.** *Method 1:* `git -C ../Darker grep -lw <name> <ref> -- 'src/*.cs' | wc -l` (files). *Method 2:* every `src/**/*.cs` at the ref read through `git ls-tree -r --name-only <ref> -- src` and `git show <ref>:<path>`, lines counted by `grep -cE '(^|[^A-Za-z0-9_])<name>([^A-Za-z0-9_]|$)'` — no `git grep`, and the word boundary written out rather than taken from `-w`.

| Name | `5.0.0` m1 / m2 | `origin/master` m1 / m2 | Control: `4.1.1`, m2 (lines) |
|---|---|---|---|
| `MissingHandlerException` | 0 / 0 | 0 / 0 | 4 |
| `MissingHandlerDecoratorException` | 0 / 0 | 0 / 0 | 3 |
| `SimpleInjectorHandlers` | 0 / 0 | 0 / 0 | 1 |
| `LightInjectHandlers` | 0 / 0 | 0 / 0 | 1 |
| `ConfigurationException` (replacement) | 23 / 64 | 23 / 66 | — |
| `AddDarker` (live control) | 4 / 6 | 4 / 6 | — |

The `4.1.1` column is method 2's known-present case: the same instrument finds each name where it existed (method 1 at `4.1.1` names `Exceptions/MissingHandlerException.cs`, `Exceptions/MissingHandlerDecoratorException.cs`, `PipelineBuilder.cs`, and each container's `QueryProcessorBuilderExtensions.cs`). No name is live at either ref, so no row was stopped. `AddPolicies` is not a row (live at 5.0.0, task Notes).

**The rows.** `MissingHandlerException` and `MissingHandlerDecoratorException` → `ConfigurationException` (probe p6: both cases now throw it), resolvable, so `--verify-list` checks it **LIVE**; `SimpleInjectorHandlers` and `LightInjectHandlers` → a prose replacement citing Darker ADR 0006 (`git -C ../Darker ls-tree --name-only 5.0.0 docs/adr/` → `0006-remove-third-party-di-packages.md`; neither container project is under `src/` at the tag). `awk -F'\t' '$2=="darker"' tools/symbolwatch.tsv | wc -l` → **4**; `grep -cvE '^(#|$)' tools/symbolwatch.tsv` → 30, the header plus 29 rows.

**Corpus.** `grep -rnE 'MissingHandlerException|MissingHandlerDecoratorException|SimpleInjectorHandlers|LightInjectHandlers' contents/ | wc -l` → **0**.

**Red-proof.** § Red-proof record, row 2.13: known-present fails (exit 1), known-absent `AddDarker` passes (exit 0), and a `Brighter V10` page naming `MissingHandlerException` passes, because a `darker` row applies only to a page whose banner names Darker.

**Gates.** `python3 tools/symbolcheck.py` → exit 0, `No watchlisted symbols found (29 entries, 163 pages checked, 14 silenced).` (the 14 silenced unchanged: `DispatcherConfigurationReference.md`, `FAQ.md`, `S3LuggageStore.md`, `V10MigrationGuide.md`); `python3 tools/symbolcheck.py --verify-list` → controls `CommandProcessor LIVE 16 files at 10.8.2, 16 at origin/master`, `IAmAnIbox DEAD`, the four new rows each `darker DEAD 0 at 5.0.0, 0 at origin/master`, `All 29 entries still dead at both refs of their product, and every named replacement still live.`, exit 0. After the page was deleted: `linkcheck` → `No broken internal links (174 files checked).`; `pagelint` and `pagelint --changed origin/master` → `0 errors, 88 warnings (using-directive debt: 88 blocks across 28 pages) across 164 pages.` `tools/README.md` row 8 moves 25 → **29 entries** in the same change (obligation 13). Phase 2 prediction for symbolcheck — 29 / 14 / 163, all 29 dead — met.

### Task 2.14

Measured 2026-12-22 at `753c932`; the evidence is `probe/p13-post-release.md`. **42** commits after the tag on `master`, two ways: `git -C ../Darker log --oneline 5.0.0..origin/master | wc -l` → 42, `git -C ../Darker rev-list --count 5.0.0..origin/master` → 42 (`origin/master` = `9d51a02`). The **66** in `PROMPT.md` is `5.0.0..HEAD`, and `HEAD` is the local feature branch `feature/435-pin_test_logging` (`a0be430`), which holds all of `origin/master` plus 24 unmerged commits (`rev-list --count origin/master..HEAD` → 24, `HEAD..origin/master` → 0): 66 = 42 + 24, so it is not a measure of `master` (§ Defect ledger row 40). No release after 5.0.0 (`git -C ../Darker tag --list '5.*'` → `5.0.0`, `5.0.0-preview1`).

Triage: **(a) 14** behaviour or public-API changes + **(b) 28** with none (8 docs/ADR/bugfix records, 4 tests, 8 test-project nullable, 1 internal `src/` refactor, 7 clean merges) + **(c) 0** dependency bumps = 42. All 14 are forthcoming and **no page quotes any of them** (per-name greps over the 23 Darker pages, a Python read agreeing on every count; `CallerCancellationToken`, `AddCancellationToSpan`, `paramore.darker.cancelled`, `IAmADarkerTracer`, `StreamQueryLoggingDecorator`, `NullLoggerFactory` → 0 in the whole corpus). The `IQueryContext` caller-token commits are `7e2dcae`, `8424643`; the stream-cancellation commits `b224187`, `a16d39f`, `4fa9e3a`, `29e6058`, `264e26e`. The `DarkerStreamingQueries.md` `CancellationToken` grep is a Phase 3 check (the page does not exist yet). For the maintainer, not a ledger row: `80b8795` (#430) fixes the 5.0.0 bare-`ServiceCollection`-without-`AddLogging()` `TypeInitializationException` that probe p11 C3c observed; no page builds that shape (`QueryObjectValidation.md:70, 137` both call `AddLogging()`), so no page is wrong against the tag. No page under `contents/` changed.

### Phase 2 AC3

Measured 2026-12-22 at `1d44b3b` plus this task's edit to `tools/pagelint.py` (a comment; no page under `contents/` changed). AC3 and the AC6 residue have no instrument: the maintainer reads the two tables below at acceptance.

**AC3, the grep as `requirements.md` prints it** (the table's `\|` is the real regex's `|`):

```bash
grep -rnE 'dotnet add package Paramore\.Darker\.(AspNetCore|Policies|QueryLogging)|Install-Package Paramore\.Darker\.(AspNetCore|Policies|QueryLogging)|using Paramore\.Darker\.AspNetCore' contents/
```

```text
contents/DarkerBasicConfiguration.md:37:dotnet add package Paramore.Darker.AspNetCore
contents/DarkerBasicConfiguration.md:38:dotnet add package Paramore.Darker.QueryLogging
contents/DarkerBasicConfiguration.md:39:dotnet add package Paramore.Darker.Policies
```

**3 lines**, every one inside the ❌ block. *Method 1*, read by hand (`sed -n 20,60p contents/DarkerBasicConfiguration.md`): line 31 is the prose that names the three as V4 packages with no V5 release, 33 the label, 35 the fence opener, 36–39 the block, 40 the close, 42 the ✅ label. *Method 2*, `<scratch>/t215/ac3.py <ref>`: reads every `contents/*.md` at a git ref, tracks fences (≤ 3 spaces of indent, backtick or tilde), and for each AC3 match reports the enclosing fence opener and the nearest non-blank line above it.

| Line | Text | Fence | Label above it | Verdict (both methods) |
|---|---|---|---|---|
| `DarkerBasicConfiguration.md:37` | `dotnet add package Paramore.Darker.AspNetCore` | `bash`, 35–40 | L33 `❌ **V4 — superseded**` | inside ❌ |
| `DarkerBasicConfiguration.md:38` | `dotnet add package Paramore.Darker.QueryLogging` | `bash`, 35–40 | L33 `❌ **V4 — superseded**` | inside ❌ |
| `DarkerBasicConfiguration.md:39` | `dotnet add package Paramore.Darker.Policies` | `bash`, 35–40 | L33 `❌ **V4 — superseded**` | inside ❌ |

`ac3.py HEAD` → `TOTAL 3, not in a ❌ block 0`.

**Control: the instrument can fail.** `ac3.py 94e1117` (the Phase 1 close) → `TOTAL 9, not in a ❌ block 9`, agreeing line for line with `git grep -nE '<the AC3 regex>' 94e1117 -- contents` (9 lines): `DarkerBasicConfiguration.md` 37–39 under L33 *"Install the packages using the .NET CLI:"* and 46–48 under L42 *"Or using Package Manager Console:"*, and the three `using Paramore.Darker.AspNetCore;` lines in non-❌ C# blocks — `CQRSWithBrighterAndDarker.md:393` (fence 383, label L381 *"Configure both Brighter and Darker …"*), `ImplementAQueryHandler.md:441` (fence 439, L437 *"Use `AddHandlersFromAssemblies` …"*), `QueryHandlerDependencies.md:97` (fence 95, L93 *"**Important:** Ensure you've configured Darker …"*). Known-present: 9 non-❌; known-absent: 0 at `HEAD`. Task 2.7 moved the six install lines (9 → 6, the `Install-Package` trio removed and the `dotnet add` trio put under ❌), task 2.12a the three `using` lines (6 → 3).

**What the three alternatives do not catch.** The bare IDs, anywhere in `contents/`: `grep -rnE 'Paramore\.Darker\.(AspNetCore|Policies|QueryLogging)' contents/ | wc -l` → **62**; a Python `re.search` of the same pattern over `contents/*.md`, line by line → **62**. By what each hit is (`grep -rnoE '…[A-Za-z.;]*' | sort | uniq -c`):

| Hits | Lines | What it is | Verdict |
|---|---|---|---|
| `Paramore.Darker.AspNetCore` ×2 | `DarkerBasicConfiguration.md:31`, `:37` | 31: prose naming it as the V4 home of `AddDarker`, a package with no V5 release; 37: the ❌ block above | V4 named as V4 |
| `Paramore.Darker.QueryLogging` ×1 | `DarkerBasicConfiguration.md:38` | the ❌ block | V4 named as V4 |
| `Paramore.Darker.Policies` (package) ×1 | `DarkerBasicConfiguration.md:39` | the ❌ block | V4 named as V4 |
| `using Paramore.Darker.Policies;` ×32 | `QueryPipeline` 19, `DarkerBasicConfiguration` 4, `QueryPipelinePolicies` 3, `CQRSWithBrighterAndDarker` 3, `ShowMeTheCode`, `QueryPatterns`, `ImplementAQueryHandler` 1 each | the **namespace**, inside `Paramore.Darker` at 5.0.0 | current, valid |
| `using Paramore.Darker.Policies.Attributes;` ×24 | `QueryPipeline` 16, `QueryPipelinePolicies` 3, `CQRSWithBrighterAndDarker` 2, `ShowMeTheCode`, `QueryPatterns`, `ImplementAQueryHandler` 1 each | namespace, 5.0.0 | current, valid |
| `Paramore.Darker.Policies.Constants` ×2 | `QueryPipelinePolicies.md:33, 248` (prose) | a type, 5.0.0 | current, valid |

The namespaces read at the tag: `git -C ../Darker grep -hoE '^namespace Paramore\.Darker\.Policies[A-Za-z.]*' 5.0.0 -- 'src/*.cs' | sort | uniq -c` → `Paramore.Darker.Policies` 2, `.Attributes` 7, `.Handlers` 7; `Constants` is `src/Paramore.Darker/Policies/Constants.cs`. The package IDs are gone: `git -C ../Darker ls-tree --name-only 5.0.0 src/` lists no `Paramore.Darker.AspNetCore`, `.Policies` or `.QueryLogging` project. (`Paramore.Darker.Extensions.AspNetCore` is a 5.0.0 project with a different ID; the bare pattern does not match it, and no page names it.) No `<PackageReference>` or other install phrasing names a gone ID: every V4-package hit is on `DarkerBasicConfiguration.md` 31 or 37–39. **AC3 holds.**

**AC6, the vocabulary:** `bash -c "diff <(grep '^APPLIES_TO' tools/pagelint.py) <(grep '^APPLIES_TO = ' CLAUDE.md)"` → prints nothing, exit 0; both lines read `APPLIES_TO = ('Brighter V10 and Darker V5', 'Brighter V10', 'Darker V5')`.

**AC6, the residue:** `grep -nE '4\.1\.1' CLAUDE.md tools/pagelint.py tools/blockcheck/refs/refs.csproj tools/symbolcheck.py`, counted two ways (`| wc -l`, and a Python `'4.1.1' in line` read of the four files). `requirements.md`'s **10** is the count at `327d023` (`git grep … 327d023 -- <the four files> | wc -l` → 10: `CLAUDE.md` 208, 222; `refs.csproj` 156, 279–282; `pagelint.py` 167, 557; `symbolcheck.py` 105). Phase 1 took it to **2** (`94e1117` → 2); this task's edit takes it to **1**.

| Line (at `1d44b3b`) | Says | Read in context | Verdict |
|---|---|---|---|
| `tools/blockcheck/refs/refs.csproj:165` | "The V4 AspNetCore, Policies and QueryLogging packages stop at 4.1.1: policies and query logging moved into Paramore.Darker, and AddDarker into Paramore.Darker.Extensions.DependencyInjection." | the comment above the Darker pin (155–171), which says the pin is the nine-package 5.0.0 set | **survives** — a historic fact: the last release of the three IDs, given as the reason they are not pinned. Asserts nothing current about 4.1.1 |
| `tools/pagelint.py:557` | "PAIRED names Brighter attributes only, and Darker 4.1.1 has no async twins, so a Darker page cannot hit." | rule 8's header comment (545–565) | **stale** — states the 4.1.1 surface as the reason, and 5.0.0 has nine `…AttributeAsync` twins. § Defect ledger row 41; the comment now gives the reason that holds. Still **0** after the edit |

Count after: `grep -nE '4\.1\.1' <the four files> | wc -l` → **1**; the Python read → 1 (`refs.csproj` 165). `CLAUDE.md` and `tools/symbolcheck.py` carry none. **Gates after the edit** (a comment, so no figure moves and no `tools/README.md` row changes): `python3 tools/pagelint.py` → `0 errors, 88 warnings (using-directive debt: 88 blocks across 28 pages) across 164 pages.`; `--changed origin/master` → the same; `--plant` → `9 of 9 plants behave.`; `python3 tools/linkcheck.py` → `No broken internal links (174 files checked).`

### Task 2.16

Measured 2026-12-22 at `3068a44` (working tree clean), `PATH=/usr/local/share/dotnet:$PATH`, each command as `tools/README.md` rows 1–9 print it, whole output read, exit code taken from the command and never from a pipeline. Reconciled in § *Phase 2 prediction*.

| Gate | Command | Exit | Final line(s) |
|---|---|---:|---|
| 1 `linkcheck` | `python3 tools/linkcheck.py` | 0 | `No broken internal links (174 files checked).` |
| 2 `pagelint` | `python3 tools/pagelint.py` | 0 | `1 block(s) marked attr-mismatch-intended` (`PipelineValidation.md:275`); `0 errors, 88 warnings (using-directive debt: 88 blocks across 28 pages) across 164 pages.` |
| 2 `--changed` | `python3 tools/pagelint.py --changed origin/master` | 0 | the same two lines |
| 2 `--plant` | `python3 tools/pagelint.py --plant` | 0 | nine `OK` lines (rule 8 ×7 including `SYNC_ONLY`, rule 9 ×2); `9 of 9 plants behave.` |
| 3 shape | `python3 tools/urlmap.py --check-shape` | 0 | `0 shape failures — 163 pages, 12 sections, deepest 4 of 4 segments, widest 12 of 20 top-level entries` |
| 4 redirects | `python3 tools/urlmap.py --check-redirects` | 0 | `0 redirect failures — 77 entries, 7858 bytes, all printable ASCII` |
| 5 `versioncheck` | `python3 tools/versioncheck.py` | 0 | `0 stale pins of 18 examined across 5 page(s).` |
| 6 `optioncheck` | `dotnet run --project tools/optioncheck` | 0 | `0 mismatches across 59 tables and 538 rows.` |
| 7 `--verify` | `python3 tools/urlmap.py --verify` | 0 | `predicted 163, published 163, 163 agree` |
| 8 `symbolcheck` | `python3 tools/symbolcheck.py` | 0 | `No watchlisted symbols found (29 entries, 163 pages checked, 14 silenced).` (silenced: `DispatcherConfigurationReference.md`, `FAQ.md`, `S3LuggageStore.md`, `V10MigrationGuide.md`) |
| 8 `--verify-list` | `python3 tools/symbolcheck.py --verify-list` | 0 | the four `darker` rows each `DEAD 0 at 5.0.0, 0 at origin/master`; `All 29 entries still dead at both refs of their product, and every named replacement still live.` |
| 9 `blockcheck` | `python3 tools/blockcheck.py --report`, run once | 0 | `585 reference assemblies`; `27 analyzer assemblies, 7 source generators`; `985 blocks, 875 built, 110 failing, 93 scaffold unit(s)`; `586 reference assemblies (v4 pin)`; `29 analyzer assemblies, 7 source generators (v4 pin)`; `28 blocks, 28 built, 0 failing, 4 scaffold unit(s) (v4 pin)`; `1013 blocks: 902 BUILT, 82 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`; `baseline: 902 blocks required to build`; `scaffold rule: 97 units checked, 0 violations, 0 compile errors`; `pin rule: 4 pages on the v4 pin, 0 violations`; `0 findings, 29 skipped` |

**Second methods.** `blockcheck`: `cut -f1` of the report's verdict lines, `sort | uniq -c` → 902 BUILT / 82 FAILED / 29 SKIPPED (= 1013), and `grep -vc '^#' tools/blockcheck/baseline.tsv` → 902; the two pins' block counts sum, 985 + 28 = 1013. `pagelint`: `python3 tools/pagelint.py --per-page`, the warning column summed → 88 over 28 pages. `symbolcheck`: `grep -cvE '^(#|$)' tools/symbolwatch.tsv` → 30, the header plus 29 rows. `urlmap`: `git diff --name-only 94e1117 HEAD -- SUMMARY.md .gitbook.yaml` → none. `optioncheck`: `git diff 94e1117 HEAD -- contents/DarkerConfigurationReference.md` → 5 insertions, 6 deletions, all lifetime prose and one code comment (task 2.12a); changed lines beginning with a table pipe (`grep -E '^[+-]' | grep -c '^.|'`) → 0.

**`tools/README.md`.** Rows 1–9 each equal the measurement above, figure for figure, including row 9's five scope lines; no row moves in this task. Row 8's 25 → 29 moved in task 2.13's own commit, `753c932` (`git show --stat 753c932` lists `tools/README.md` beside `tools/symbolwatch.tsv`), as obligation 13 requires.

**Phase 2 close figures, for the PR body.** Tasks ticked before 2.16: `grep -c '^- \[x\] \*\*Task' spec/020-darker_v5_bump/tasks.md` → **38** (Phase 1's 21 + Phase 2's 17: 2.1–2.15 with 2.6a and 2.12a); **39** once 2.16 is ticked, 2.17 left. § Defect ledger rows 28–41: **closed** 28, 30, 31, 32, 33, 34, 35, 36, 38, 39, 40, 41 (row 34's status cell opens "open —" and records its close by task 2.12a); **open** 29 (the 19-block `RetryableQuery` count, the working list tasks 2.8 and 2.9 used) and 37 (`QueryResultTypes.md:102` streaming, owned by task 3.11). No defect found by this task; the next ledger row is 42.

### Phase 3 opening

**Base:** branch `spec/020-phase-3-caching-streaming` from `master` at the Phase 2 close `543abe6`, plus task 2.17's local commit `8e33778` (`spec/020-darker_v5_bump/tasks.md` only). **Last close:** `543abe6`.

`git diff --name-only 543abe6 HEAD -- contents` → **none changed**; `git diff --name-only 543abe6 HEAD` → `spec/020-darker_v5_bump/tasks.md` only. No non-programme PR merged since the close, so there is no block to read as the phase's own (obligation 7), and the opening gate counts equal the Phase 2 close's.

**The opening gate counts**, measured 2026-12-22 at `8e33778` (identical to `543abe6` under `contents/`, `tools/`, `SUMMARY.md` and `.gitbook.yaml`), working tree clean, `PATH=/usr/local/share/dotnet:$PATH`, every command exit 0. Each equals § *Phase 2 prediction*'s *Measured* column and `tools/README.md` rows 1–9; no difference, so no ledger row. Predictions below are deltas on these (obligation 16):

- `python3 tools/linkcheck.py` → `No broken internal links (174 files checked).`
- `python3 tools/pagelint.py` → `0 errors, 88 warnings (using-directive debt: 88 blocks across 28 pages) across 164 pages.`; `--changed origin/master` → the same; `--plant` → `9 of 9 plants behave.`
- `python3 tools/blockcheck.py --report` (run once) → exit 0, `1013 blocks: 902 BUILT, 82 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `baseline: 902 blocks required to build`, `scaffold rule: 97 units checked, 0 violations, 0 compile errors`, `pin rule: 4 pages on the v4 pin, 0 violations`, `0 findings, 29 skipped`; `585 reference assemblies`, `27 analyzer assemblies, 7 source generators`, `985 blocks, 875 built, 110 failing, 93 scaffold unit(s)`; v4 pin `586`, `29, 7`, `28 blocks, 28 built, 0 failing, 4 scaffold unit(s)`. Second method: `cut -f1` of the verdict lines, `sort | uniq -c` → 902 BUILT / 82 FAILED / 29 SKIPPED; `grep -vc '^#' tools/blockcheck/baseline.tsv` → 902
- `python3 tools/symbolcheck.py` → `No watchlisted symbols found (29 entries, 163 pages checked, 14 silenced).`; `--verify-list` → `All 29 entries still dead at both refs of their product, and every named replacement still live.`
- `python3 tools/versioncheck.py` → `0 stale pins of 18 examined across 5 page(s).`
- `dotnet run --project tools/optioncheck` → `0 mismatches across 59 tables and 538 rows.`
- `python3 tools/urlmap.py --verify` → `predicted 163, published 163, 163 agree`; `--check-shape` → `0 shape failures — 163 pages, 12 sections, deepest 4 of 4 segments, widest 12 of 20 top-level entries`; `--check-redirects` → `0 redirect failures — 77 entries, 7858 bytes, all printable ASCII`

### Phase 3 counts

Measured at `8e33778`; every figure by two methods that agree. Commands run from the repo root.

| Figure | Method 1 | Method 2 | Value |
|---|---|---|---|
| Pages Phase 3 creates | the Phase 3 tasks read in full (§ 5): only 3.7 and 3.8 write a page | `sed -n 303,372p spec/020-darker_v5_bump/tasks.md \| grep -oE 'contents/[A-Za-z]+\.md' \| sort \| uniq -c`, against `design.md` § 6's `+` lines for Phase 3 (§ 3 assigns the other three to Phase 4) | **2**: `contents/DarkerCaching.md` (3.7) and `contents/DarkerStreamingQueries.md` (3.8) |
| …existing today | `ls contents/DarkerCaching.md contents/DarkerStreamingQueries.md` → `No such file or directory` ×2 | `git ls-files 'contents/*Cach*' 'contents/*Stream*'` → `contents/TutorialStreamingWithKafka.md` only | **0** — neither exists; nor do Phase 4's three (`ls` → 3 × `No such file`) |
| Existing pages Phase 3 edits | the same task read | the same `grep -oE` | **5**, plus `SUMMARY.md` (3.10): `DarkerConfigurationReference.md` (3.9, a `## Darker Caching Options` section), `QueryPipeline.md` and `QueriesAndQueryObjects.md` (3.11, one Further Reading line each), `QueryResultTypes.md` (3.11, line 102), `Glossary.md` (3.12, only if the terms are undefined). `DarkerBasicConfiguration.md` is named only as a banner prerequisite link, not edited |
| Further Reading on the pages that gain links | `grep -nE '^## (Further Reading\|Related Documentation\|See Also\|Next Steps\|References)$'` | reading each page's tail | `QueryPipeline.md:902`, `QueriesAndQueryObjects.md:623`, `QueryResultTypes.md:208` — each `## Further Reading`. Task 3.11's Output adds links to the first two; `QueryResultTypes.md`'s change is line 102 |
| `QueryResultTypes.md:102` (ledger row 37) | `sed -n 100,104p` → `// IEnumerable (for streaming scenarios)` | the fence lines (`grep -n '^```'`): block 3 spans 88–117 | **a C# comment inside block 3**, not prose. Block 3 is `BUILT` with a baseline row (`QueryResultTypesContext.cs`, `3462412`); the page has 6 C# blocks, 6 baseline rows, 0 pagelint warnings (`--per-page`). Task 3.11's edit is therefore a block edit: the block must stay `BUILT`, and `--changed origin/master` will read its `using`s (it has them). Adding a block above blocks 4–6 would move their ordinals and their rows |
| `SUMMARY.md` § *Darker* | `grep -n` → `## Darker` at 145, last entry `EFCoreQueryIntegration` at 163 | `git show 0860a3c:SUMMARY.md \| grep -n` → 143 and 161; `git log --oneline 0860a3c..HEAD -- SUMMARY.md` → `def1db0` (#229), which added two lines above | lines **145–163** — `design.md` § 6's `sed -n 143,162p` and task 3.10's `SUMMARY.md:143–162` are positions at `0860a3c`. **5** top-level entries, **14** nested. Both new entries nest at indent 1, under *Queries and Query Objects* (149) and *Query Pipeline and Decorators* (155) |
| Top-level width | `urlmap --check-shape` → widest **12 of 20** (`MAX_TOP_LEVEL_ENTRIES = 20`, `tools/urlmap.py:58`) | a Python read of `SUMMARY.md` counting indent-0 `* [` per `##` → 12 sections, widest 12 (*Transports*), *Darker* 5 | **12 of 20**, unchanged by Phase 3: sub-topic nesting adds no top-level entry (`design.md` § 6) |
| Depth | `urlmap --check-shape` → deepest **4 of 4** (`MAX_URL_SEGMENTS = 4`, `tools/urlmap.py:77`); `python3 tools/urlmap.py \| grep -iE 'quer\|darker'` → the two parents at 2 segments (`darker/queriesandqueryobjects`, `darker/querypipeline`) | the Python read: deepest indent 2 in `SUMMARY.md` (section + 3 = 4 segments) | **4 of 4**, unchanged; the new paths `darker/queriesandqueryobjects/darkerstreamingqueries` and `darker/querypipeline/darkercaching` are **3** |
| `.gitbook.yaml` redirects | `urlmap --check-redirects` → 77 entries, 7858 bytes | a Python count of `key: value` lines below `redirects:` → 77; `wc -c .gitbook.yaml` → 7858 | **77 / 7858**; Phase 3 adds none (new pages move no URL) |
| `linkcheck` files | `python3 tools/linkcheck.py` → 174 | `find` over the repo pruning its `SKIP_DIRS` (`.git .github .claude .repomix spec node_modules`, `tools/linkcheck.py:52`) and `SKIP_FILES` (`CLAUDE.md`, `PROMPT.md`) → 174 | **174**. `spec` is in `SKIP_DIRS`, so Phase 3's probe files are outside the walk; only the two pages move it |
| `pagelint` pages | `python3 tools/pagelint.py` → 164 | `ls contents/*.md \| wc -l` → 163 and `git ls-files 'contents/*.md' \| wc -l` → 163, + `README.md` | **164** |
| `symbolcheck` / `urlmap` pages | the gates → 163 | the same `ls` → 163 | **163** |
| Blocks on the pages Phase 3 edits | `blockcheck --report` verdict lines per page | `grep -c '^contents/<page>.md	' tools/blockcheck/baseline.tsv` | `DarkerConfigurationReference` 4 (all BUILT, 4 rows; `##` at 14 and 46, `## Further Reading` at 96, 100 lines) · `QueryResultTypes` 6 / 6 · `QueryPipeline` 25 / 25 · `QueriesAndQueryObjects` 18 / 18 |
| Blocks the new pages will carry (estimate) | `design.md` § 8.1's six step rows, each with a code source; § 8.2's five steps, each a code shape | § 8.6: one options section, which may carry one C# block | **n ≈ 11** (caching ≤ 6, streaming 5, Reference 0–1; the package installs are `bash`, not C#), **b = n**: every new block `BUILT` and given its row by the tool. The figure is fixed by tasks 3.7–3.9 as they land, stated per task as Phase 2's were |
| Glossary terms task 3.12 names | `grep -c -iE 'hybrid\|stream query\|cache hit' contents/Glossary.md` → 0 | Python `re.findall(r'hybrid\|stream query\|cache hit', …, re.I)` → 0 | **0** — none defined, so task 3.12 adds *Hybrid cache* and *Stream query* (no code, no block) |
| `CachingOptions` members (task 3.9's table size, if a table) | `git -C ../Darker show 5.0.0:src/Paramore.Darker.Caching/CachingOptions.cs \| grep -n 'public '` | reading the file | **1** property, `KeyGenerator` (`ICacheKeyGenerator?`). § 8.6's `expirationSeconds` and the tag key are attribute/`Bag` values, not options |

### Phase 3 prediction

Deltas against the values measured at `8e33778` (§ *Phase 3 opening*; obligation 16). Predicted 2026-12-22, branch `spec/020-phase-3-caching-streaming`. `design.md` § 10's "After Phase 3" absolutes are stated at `0860a3c` (linkcheck 172, pagelint 164 pages, urlmap 163, symbolcheck 28); their **deltas** (+2 files, +2 pages, +2 paths) agree with the figures below, and the symbolcheck 28 is the three-row variant reconciled in § *Phase 2 prediction*. The *Measured* column is task 3.13's.

| Gate | At opening | Predicted after Phase 3 | Mechanism | Measured |
|---|---|---|---|---|
| linkcheck | 174 files / 0 faults | **176 files / 0 faults** (+2) | the two new pages enter its walk; probe files are under `spec/`, which it skips; every new link targets a page that exists at merge — Further Reading on the new pages names no Phase 4 page (obligation 11), and 3.11's two links target the new pages, which land in the same PR | **176 files / 0 faults** — met (+2: 3.7 → 175, 3.8 → 176) |
| pagelint | 0 errors / 88 warnings / 164 pages | **0 errors** · warnings **88** (≤ 88) · pages **166** (+2) | two pages added, each with banner, `## Step N:` headings, `## Further Reading`, a rule-7 opening sentence and matching `description:`; every new C# block carries its `using`s (`--changed origin/master` errors otherwise), and 3.11's edit to `QueryResultTypes.md` block 3 keeps that block's `using`s. The `description:` route for 3.7 is § Defect ledger row 42 | **0 errors / 88 warnings (88 blocks across 28 pages) / 166 pages**, 1 block marked `attr-mismatch-intended`; `--changed origin/master` the same — met: +2 pages (3.7, 3.8), warnings unmoved (both pages 0 warnings; 3.9, 3.11 and 3.12 moved none); `--fix` wrote both pages' `description:` once row 42 closed |
| `--plant` | 9 of 9 | **9 of 9** | no rule or vocabulary edit | **9 of 9** — met (`git diff --name-only origin/master..HEAD -- tools/pagelint.py` → none) |
| blockcheck `--report` | 1013 blocks: 902 BUILT, 82 FAILED, 29 SKIPPED; 0 findings; baseline 902; 97 scaffold units, 0 violations | **1013 + n blocks**, **902 + n BUILT**, FAILED **82**, SKIPPED **29**, **0 findings**, baseline **902 + n**; scaffold 0 violations — n ≈ 11 (§ *Phase 3 counts*), fixed per task as 3.7–3.9 land | each new block on `DarkerCaching.md`, `DarkerStreamingQueries.md` and the § 8.6 section is `BUILT` and gets its baseline row from the tool, `tools/README.md` row 9 moving in the same commit (obligation 13, as `3296f0f` and `7da921f` did); 3.11 edits `QueryResultTypes.md` block 3 in place (no count moves; it stays `BUILT`); a block inserted above an existing one on `DarkerConfigurationReference.md` moves that row's ordinal, re-derived by the tool; no FAILED or SKIPPED block is touched | **1025 blocks: 914 BUILT, 82 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE; 0 findings; baseline 914; 97 scaffold units, 0 violations** — the formula met with **n = b = +12** (3.7 +7, 3.8 +5; 3.9, 3.11 and 3.12 0), every new block `BUILT`, FAILED and SKIPPED unmoved, `QueryResultTypes.md` block 3 still `BUILT`. **n differs from the estimate's ≈ 11 by +1**: the estimate allowed caching ≤ 6, one block per step, and `DarkerCaching.md`'s Step 4 (*Choose the Cache Key*) carries two (`grep -nE '^## \|^```' contents/DarkerCaching.md`: fences at 100 and 114 under the one heading); the Reference section's 0–1 landed at 0 (task 3.9), so 7 + 5 + 0 = 12 (§ *Phase 3 counts* fixed n per task, as it said it would) |
| symbolcheck | 29 entries / 14 silenced / 163 pages; `--verify-list` all 29 dead | **29 entries / 14 silenced / 165 pages** (+2), 0 findings; `--verify-list` all 29 dead | no watchlist row added; the new pages are written against 5.0.0 and name no watchlisted symbol | **29 entries / 14 silenced / 165 pages, 0 findings**; `--verify-list` `All 29 entries still dead at both refs of their product, and every named replacement still live.` — met (+2 pages) |
| versioncheck | 0 stale of 18, 5 pages | **unchanged — "none"** | it reads only `TUTORIAL_PAGES` (`tools/versioncheck.py:80`); both new pages are How-to and are not added to it | **0 stale of 18, across 5 pages** — met |
| optioncheck | 0 mismatches / 59 tables / 538 rows | **conditional on probe p5 (task 3.2):** if the decision is *lists*, **unchanged — 0 / 59 / 538**; if *tables* and a Darker table binds, **0 / 60 / 538 + r**, r the rows of task 3.9's table (r = 1 if it lists `CachingOptions`' one property) | its authority is the Brighter 10.8.2 packages (`tools/optioncheck/optioncheck.csproj`); `DarkerConfigurationReference.md` has 0 table rows today (§ Defect ledger row 13), and 3.9 is the only Phase 3 options section | **0 mismatches / 59 tables / 538 rows** (`scope: 59 tables, 538 rows, 59 types, on 33 pages of 165 files scanned.`) — met, the *lists* branch: probe p5 decided prose lists (task 3.2) and task 3.9 wrote no table and no marker (its diff has 0 lines opening with a table pipe) |
| urlmap `--verify` | 163 predicted, 163 published, 163 agree | **predicted 165, published 163, 163 agree** — exit 1 until GitBook publishes the merge, then **165 agree** | two `SUMMARY.md` entries add two predicted paths (`darker/querypipeline/darkercaching`, `darker/queriesandqueryobjects/darkerstreamingqueries`); `--verify` compares the live site and is not in CI (`.github/workflows/docs.yml` runs only `--check-shape` and `--check-redirects`) | **predicted 165, published 163, 163 agree**, exit 1, `PREDICTED BUT NOT PUBLISHED` for exactly `darker/queriesandqueryobjects/darkerstreamingqueries` and `darker/querypipeline/darkercaching` — met: they disagree by exactly the 2 new paths until GitBook publishes the merge (recorded, not a failure); `python3 tools/urlmap.py \| wc -l` → 165, +2 paths over the opening's 163 |
| `--check-shape` / `--check-redirects` | 0 failures (163 pages, 12 sections, deepest 4 of 4, widest 12 of 20) / 0 failures (77 entries, 7858 bytes) | **0 failures — 165 pages, 12 sections, deepest 4 of 4, widest 12 of 20** / **unchanged — 77 entries, 7858 bytes** | sub-topic nesting at 3 segments adds no top-level entry and no depth; no existing URL moves, so `.gitbook.yaml` and `urlmap --redirects` stay empty of new entries | **0 failures — 165 pages, 12 sections, deepest 4 of 4, widest 12 of 20 / 0 failures — 77 entries, 7858 bytes** — met (`git diff --name-only origin/master..HEAD -- .gitbook.yaml` → none) |

**Reconciliation** (task 3.13, measured 2026-12-24 at `dd86a88`; § *Task 3.13* holds the commands). Every gate met its prediction and none moved unpredicted. The page-count gates moved by exactly the two new pages, as predicted: `linkcheck` 174 → 176 files, `pagelint` 164 → 166 pages, `symbolcheck` and `--check-shape` 163 → 165 pages, `urlmap` 163 → 165 predicted paths. `blockcheck` moved 1013 → 1025 blocks and 902 → 914 BUILT and baseline, **n = b = +12**, each new block `BUILT` and baselined by the tool in its page's own commit (3.7 `fbfe8fb`, 3.8 `2878546`, each moving `tools/README.md` row 9 beside `baseline.tsv`); FAILED 82 and SKIPPED 29 unmoved. The one difference is the estimate inside the blockcheck prediction, not its formula: n ≈ 11 assumed one caching block per step, and `DarkerCaching.md`'s Step 4 carries two, so n = 12. `optioncheck` held at 0 / 59 / 538 on the *lists* branch probe p5 chose; `--plant` 9 of 9 and `versioncheck` 0 of 18 did not move, as predicted "none". `urlmap --verify` exits 1 with `predicted 165, published 163, 163 agree` — the two new paths, exactly, until GitBook publishes the merge; it is not in CI. `tools/README.md` rows 1–9 each equal the measurement, so no row moves here. No defect found by this task; no ledger row added.

### Task 3.2

Measured 2026-12-22 at `4e01c77`, `PATH=/usr/local/share/dotnet:$PATH`; the evidence, scratch pages and outputs verbatim, is `probe/p5-optioncheck.md`. **Decision: Reference sections use prose lists.**

- **(a) known-present binds.** `CommandProcessorConfigurationReference.md:475–480`'s `BrighterPipelineValidationOptions` table, copied to a scratch page outside the repo → `scope: 1 table, 2 rows`, `0 mismatches across 1 table and 2 rows.`, exit 0. Control (`ThrowOnError` default written `false`) → `WRONG DEFAULT — ThrowOnError is true on a constructed instance`, exit 1.
- **(b) a Darker table does not bind.** Marked tables for `Paramore.Darker.Caching.CachingOptions` (`KeyGenerator`, the one property at the tag) and `Paramore.Darker.Extensions.DependencyInjection.DarkerPipelineValidationOptions` (`ThrowOnError`) → counted (`scope: 2 tables, 2 rows`) and each reported `THE TYPE IS GONE — … in none of the 62 pinned packages at 10.8.2`, exit 1; the wrong-row control (`NoSuchOption`) prints the identical finding, so the instrument cannot tell a right Darker table from a wrong one. Unmarked, the same table is skipped silently (`scope: NOTHING`, `0 mismatches across 0 tables and 0 rows.`). `--describe Paramore.Darker.Caching.CachingOptions` → `THE TYPE IS GONE`, exit 1. Cause: `Reflect.Resolve` reads only `tools/optioncheck/optioncheck.csproj`'s Brighter 10.8.2 pin, which holds no Darker package (`grep -in darker tools/optioncheck/*.cs tools/optioncheck/optioncheck.csproj` → nothing); the nine Darker 5.0.0 packages are in `blockcheck`'s pin only.
- **Consequence.** Tasks 3.9 and 4.9 write list items (name, type, default, meaning), no `<!-- optioncheck: -->` marker and no four-column options table. § *Phase 3 prediction*'s `optioncheck` row takes its *lists* branch: **unchanged — 0 mismatches / 59 tables / 538 rows**; Phase 4's the same. The prediction cell is left as written (obligation 6). § Defect ledger row 13 closed. Tables would need Darker packages in `optioncheck.csproj` — a pin change reserved to the maintainer and not needed by this decision, so no pause.
- **Checks.** Whole repo `dotnet run --project tools/optioncheck` → `0 mismatches across 59 tables and 538 rows.`; `git status --porcelain -- contents tools` → empty; `python3 tools/linkcheck.py` → `No broken internal links (174 files checked).`

### Task 3.3

Measured 2026-12-22 at `0ddfed4` against `Paramore.Darker` and `Paramore.Darker.Extensions.DependencyInjection` 5.0.0 (`PackageReference` only), SDK 9.0.100; evidence verbatim in `probe/p8-stream-registration.md`. **Decision for `DarkerStreamingQueries.md` Step 3: register the assembly with `AddHandlersFromAssemblies`, like any other handler; `AddStreamHandlers(r => r.Register<TQuery, TResult, THandler>())` is the explicit form.**

- **Found.** One `AddHandlersFromAssemblies` call registered a `StreamQueryHandler<,>` subclass (3 of 3 items enumerated), a bare `IStreamQueryHandler<,>` implementation (2 of 2), and the `QueryHandlerAsync<,>` beside them (`42.0`). Source: `AddHandlersFromAssemblies` calls `_registryStream.RegisterFromAssemblies`, which matches `IStreamQueryHandler<,>` on public, concrete classes. Each is registered under its concrete type only, at `HandlerLifetime` (`Transient`).
- **Control.** A plain non-handler class and a look-alike with the right `ExecuteAsync` but no interface get no descriptor (`GetService` → `null`); internal, abstract and not-scanned-assembly handlers are not registered, and their queries throw `ConfigurationException: No stream handler registered for query: <full name>`. The not-scanned handler enumerates once its assembly is scanned or it is registered with `AddStreamHandlers` (two-way).
- **Gotcha for Step 3/4.** The exception arrives at the first `MoveNextAsync`, not at the `ExecuteStream` call; `ValidatePipelines()` with four handler-less stream queries in the scan reports 0 errors / 0 warnings and the host starts.
- **The task's grep does not answer its question.** `git grep -n 'IStreamQueryHandler' 5.0.0 -- 'src/Paramore.Darker.Extensions.DependencyInjection'` prints only the three `AddStreamHandlers` lines; the scan is `StreamQueryHandlerRegistry.RegisterFromAssemblies` in `src/Paramore.Darker`, reached from `ServiceCollectionDarkerHandlerBuilder.AddHandlersFromAssemblies`. `design.md` § 8.2 poses Step 3 as a question and asserts nothing, so no defect row. Stream attributes are `StreamQueryLoggingAttribute(int step)` and `UseResiliencePipelineStreamAttribute(int step, string policy)` — no `…AttributeAsync` twin; task 3.6 runs them.

### Task 3.4 — samples (Q6), asked 2026-12-22

Put to the maintainer per page, with the `design.md` § 7 survey attached: `../Darker` has two samples at 5.0.0, `SampleMinimalApi` and `SampleMauiTestApp`; neither uses caching or streaming (`grep -nE 'Cacheable|AddCaching|Stream' SampleMinimalApi/Program.cs` → none), so reuse is impossible.

| Page | Answer | Consequence |
|---|---|---|
| `DarkerCaching.md` | **Inline code, no sample** | Blocks compiled against the released 5.0.0 packages and run with controls (probe p14); no Darker PR; Further Reading links no sample |
| `DarkerStreamingQueries.md` | **Inline code, no sample** | Blocks compiled and run with controls (probes p8, p15); no Darker PR |

No page waited. No sample PR is opened in Phase 3; the per-PR ask stands for any later one.

### Task 3.5

Measured 2026-12-22 at `9414adc` against `Paramore.Darker`, `…Extensions.DependencyInjection` and `…Caching` 5.0.0 (`PackageReference` only), Microsoft's `HybridCache` (L1 only), SDK 9.0.100, real time; evidence verbatim in `probe/p14-caching.md`.

- **(a) hit/miss.** A repeat `GetProduct(42)` returns the first run's value with the handler run 0 times; **control:** the first call runs it (1), `GetProduct(43)` misses (2). A decorator with a higher step than the cache is skipped on a hit, one with a lower step runs every time (two-way). The sync `[CacheableQuery]` on `Execute` behaves the same.
- **(b) expiry.** `expirationSeconds: 2`: hits at 0.5 s and 1.5 s (**control**), miss at 2.7 s; reads do not extend the window.
- **(c) tag eviction.** `Bag[CacheableQueryAttribute.CacheTag] = "product-catalogue"` then `HybridCache.RemoveByTagAsync("product-catalogue")` evicts that entry; **control:** an untagged entry and one whose `Bag` value was an `int` survive, and a wrong tag evicts nothing. The tag binds only on the call that populates — an entry re-populated without it survives the next eviction.
- **(d) default key.** `{Type.FullName}|{compact JSON of public readable properties, ordinal order, nulls written}`; with `IAmCacheable`, the `CacheKey` verbatim (no type name — two types can share it). **Public fields are not in the key**: a field-only query keys as `{}` and `Id=2` was served `Id=1`'s answer.
- **(e)** `CachingOptions.KeyGenerator` takes effect (control: default resolves `DefaultCacheKeyGenerator`); an `ICacheKeyGenerator` registered before `AddCaching` wins (`TryAddSingleton`). `ValidatePipelines()` catches a missing `AddCaching()` (`[DecoratorResolvable]`) and sync `[CacheableQuery]` on `ExecuteAsync` (`[DecoratorAttributeKind]`); it **does not** catch a missing `AddHybridCache()` or `expirationSeconds: 0` — the host starts and the first query throws `ConfigurationException`.
- **(f)** A handler exception propagates unwrapped and is not cached (the next call runs the handler); a `null` result is cached (control: a different key misses).
- **Blocks** for task 3.7 built and ran with one package, `Paramore.Darker.Caching 5.0.0` (it brings `AddDarker` and `AddHybridCache`); a bare `ServiceCollection` needs `AddLogging()` (p11 C3c). Defect rows **43** (`CacheTagHelper` is internal) and **44** (Step 6's `CacheOutcome` reaches no reader).

### Task 3.6

Measured 2026-12-22 at `1ddd540` against `Paramore.Darker` and `Paramore.Darker.Extensions.DependencyInjection` 5.0.0 (`PackageReference` only), SDK 9.0.100; evidence verbatim in `probe/p15-streaming.md`.

- **(a) exceptions.** A throw after 2 items: items `1,2` delivered, `MoveNextAsync #3` throws the handler's own exception, unwrapped, handler frame on top. **Control:** a throw before item 1 arrives at `MoveNextAsync #1`; the `ExecuteStream` call alone runs the handler 0 times — so does a handler that throws before returning its stream.
- **(b) cancellation.** Cancel after 2 items, by `cancellationToken:` or `.WithCancellation(…)`: `MoveNextAsync #3` throws `TaskCanceledException` and the handler's `[EnumeratorCancellation]` token is cancelled. **Control:** an uncancelled token enumerates all 6. `ExecuteStream` does not check the token between items: a handler that ignores its token runs to the end after cancellation. At the tag a cancelled stream is logged as an Information exception and, under `[StreamQueryLogging]`, as "completed" — changes after 5.0.0, not described.
- **(c) attributes.** Both apply only once their decorator is registered — `RegisterDecorator(typeof(StreamQueryLoggingDecorator<,>))`, `RegisterDecorator(typeof(UseResiliencePipelineStreamHandler<,>))`; no package call does it, and without it the first `MoveNextAsync` throws `ConfigurationException` ("Stream decorator could not be created …"). Logging: start and completed lines (control: no attribute → none). Resilience: a failure before item 1 on 2 attempts → 3 attempts, items once (control: no attribute → 1 attempt, throws); a failure after item 1 → not retried; an unknown pipeline name → `ConfigurationException` (control).
- **(d)** Wrong-kind attributes on a stream `ExecuteAsync` (sync, `…AttributeAsync`, `FallbackPolicyAttributeAsync`) and a stream attribute on an async handler throw `ConfigurationException` at first use; `ValidatePipelines()` reports them as `DecoratorAttributeKind`, and an unregistered stream decorator as `DecoratorResolvable` (control: 0 findings when registered); it does not catch an unknown pipeline name.
- **(e, f)** Blocks for task 3.8 built and ran with `Paramore.Darker.Extensions.DependencyInjection 5.0.0` alone; positional `ExecuteStream(query, ct)` → `CS1503` (control). `IQuery<IEnumerable<int>>` runs through `ExecuteAsync` (row 37 confirmed; control: an `IStreamQuery` through `ExecuteAsync` → `ConfigurationException`). Defect row **45**.

### Task 3.7

Measured 2026-12-23 at `618359c` plus this task's edits, `PATH=/usr/local/share/dotnet:$PATH`. Closes § Defect ledger rows 43 and 44.

- **The page.** `contents/DarkerCaching.md`, banner `> **How-to** · Applies to **Darker V5** · Prerequisites: [Darker Basic Configuration](/contents/DarkerBasicConfiguration.md)`, H1 `# Darker Caching`, six `## Step N:` headings as `design.md` § 8.1 names them, then `## Further Reading`. **209 lines** (`wc -l`; ~190 asked, the extra is the front matter and the pitfalls kept inside their Steps). Opening sentence the design's, **147 characters rendered** (Python `len` of the sentence with its backticks removed; `pagelint` rule 7 passes, so ≤ 200 and unique — `grep -c "Darker caches a query's result" contents/*.md` → this page only). `description:` written by `python3 tools/pagelint.py --fix`; `git status --porcelain` after it → only the new page (untracked), no other file touched.
- **Blocks, two methods.** *Method 1*, a Python read of the page's fences through `pagelint.Page`: **8 fences, 7 `csharp`** (one `bash` install line). *Method 2*, `python3 tools/blockcheck.py --stage <dir>` then `grep -c DarkerCaching <dir>/index.tsv` → **7** (shapes: 1–2 `statements` naming `Program`, 3–4 `types`, 5 `toplevel`, 6–7 `types`). **n = 7, b = 7**: every block `BUILT` with no scaffold unit, each carrying its `using`s (`pagelint contents/DarkerCaching.md` → 0 errors, 0 warnings).
- **Compiled as printed, and run.** Each block alone in its own scratch project (`t37/p1`–`p7`, `net9.0`, SDK 9.0.100, one `PackageReference`: `Paramore.Darker.Caching 5.0.0`) → `Build succeeded`, `NU1903` only. A run project (`t37/run/`, blocks 6 and 7 verbatim plus a cacheable handler for `GetProductSummary`) → block 7's log line once for `GetProduct(42)` ×2 and again for `GetProduct(43)` (control); `DefaultCacheKeyGenerator` on `Shop.GetProduct(42)` → `Shop.GetProduct|{"ProductId":42}` (the page's example); block 6's `ProductCatalogue`: populate → hit → `CatalogueChangedAsync()` → miss, and an untagged `GetProductSummary(2)` stored beside it survives the eviction (control). Every other behaviour on the page is probe p14's: (a)–(a4) hit, order, per-container, sync; (b) expiry; (c) tag binding, `int` tag, `RemoveAsync`; (d)–(d3) key, fields, `IAmCacheable`, blank key; (e1)–(e3) key generator precedence and what `ValidatePipelines()` catches; (f) exception and `null`; (g) the span attribute.
- **Rows 43 and 44, as written.** Step 5 teaches `Bag[CacheableQueryAttribute.CacheTag]` and `HybridCache.RemoveByTagAsync`, says the tag applies only on the call that fills the entry, and does not name `CacheTagHelper`. Step 6 confirms a hit by a log line in the handler, and names the span attribute `paramore.darker.cache.outcome` (`hit`/`miss`), present only when an `IAmADarkerTracer` is registered; it does not name `CacheOutcome`, the counters or a Telemetry page (obligation 11). No sample link (task 3.4). Further Reading: `QueryPipeline.md`, `DarkerConfigurationReference.md` (no anchor; task 3.9 adds the section), `DarkerBasicConfiguration.md`, and `Darker/docs/adr/0021-caching-decorator-architecture.md` as a source path (`git -C ../Darker ls-tree -r 5.0.0 --name-only | grep -i adr`).
- **`design.md`.** § 5.4's Caching row no longer lists `CacheTagHelper` and `CacheOutcome` as names a reader uses; it names `DefaultCacheKeyGenerator` and `HybridCache.RemoveByTagAsync` / `RemoveAsync`, and says the two are `internal` / returned by no API. § 8.1: Step 3 names the named-argument form, the `CS0246` spelling and the sync `[CacheableQuery]`; Step 5 is `CacheTag` in the `Bag` then `RemoveByTagAsync`, the tag applying on the filling call; Step 6 is the handler's log line and the span attribute, no `CacheOutcome`, the counters left to Phase 4.
- **`SUMMARY.md`.** `* [Darker Caching](/contents/DarkerCaching.md)` at indent 0 after *Query Patterns*' last child, flat for now; task 3.10 re-nests and retitles it. *Darker* goes from 5 top-level entries to 6; the widest section stays *Transports* at 12.
- **Gates.** `linkcheck` → `No broken internal links (175 files checked).` (+1) · `pagelint` → `0 errors, 88 warnings (using-directive debt: 88 blocks across 28 pages) across 165 pages.` (+1 page, warnings unmoved); `--changed origin/master` → the same; `--plant` → `9 of 9 plants behave.` · `blockcheck --report`, cold, before the rows → exit 1, `1020 blocks: 909 BUILT, 82 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `7 findings` (each `DarkerCaching.md` block "BUILT, not in the baseline"); seven rows added (`-` scaffold, ref `618359c`, with a header note); warm → exit 0, the same counts, `baseline: 909 blocks required to build`, `scaffold rule: 97 units checked, 0 violations, 0 compile errors`, `pin rule: 4 pages on the v4 pin, 0 violations`, `0 findings, 29 skipped`; second method: `cut -f1` of the verdicts → 909 / 82 / 29, `grep -vc '^#' tools/blockcheck/baseline.tsv` → 909, and every other page's verdict unchanged between the two runs (`diff` → silent) · `symbolcheck` → `29 entries, 164 pages checked, 14 silenced`, no findings; `--verify-list` all 29 dead · `versioncheck` → `0 stale pins of 18 examined across 5 page(s).` · `optioncheck` → `0 mismatches across 59 tables and 538 rows.` · `urlmap --check-shape` → `0 shape failures — 164 pages, 12 sections, deepest 4 of 4 segments, widest 12 of 20 top-level entries`; `--check-redirects` → `77 entries, 7858 bytes`; `--verify` → `predicted 164, published 163, 163 agree` (GitBook publishes on merge; not a failure).
- **`tools/README.md`** (obligation 13): row 1 → 175 files; row 2 → 165 pages, 88 warnings; row 3 → 164 pages; row 8 → 164 pages; row 9 → 1020 blocks, 909 BUILT, baseline 909. Row 7 (`--verify`) cites the **published** count and is left at 163 = 163 until the merge publishes.

### Task 3.8

Measured 2026-12-23 at `fbfe8fb` plus this task's edits, `PATH=/usr/local/share/dotnet:$PATH`. Closes § Defect ledger row 45.

- **The page.** `contents/DarkerStreamingQueries.md`, banner `> **How-to** · Applies to **Darker V5** · Prerequisites: [Queries and Query Objects](/contents/QueriesAndQueryObjects.md)` (`design.md` § 8.2's), H1 `# Darker Streaming Queries`, five `## Step N:` headings as § 8.2 names them (`grep -n '^## '` → Steps 1–5, then `## Further Reading`). **191 lines** (`wc -l`; ~170 asked, the extra is the front matter, the install line and the pitfalls kept inside their Steps). Opening sentence the design's, **160 characters rendered** (Python `len` with its backticks removed; `pagelint` rule 7 passes, and `grep -l "Darker streams a query's results" contents/*.md` → this page only). `description:` written by `python3 tools/pagelint.py --fix`; `git status --porcelain` after it → only the new page (untracked), no other file touched.
- **The forbidden grep.** `grep -nE 'caller.*cancel|IQueryContext.*Cancellation' contents/DarkerStreamingQueries.md | wc -l` → **0**. The first draft printed **1** (Step 4's "`IQueryContext`, so `ExecuteStream(query, cancellationToken)` … `.WithCancellation(…)`" on one line); reworded to "the query context, not the token" with `.WithCancellation` in its own paragraph. No forthcoming behaviour is described: no span or log recording of a cancelled stream, no `IQueryContext` token (§ 5.4 *Forthcoming*).
- **Blocks, two methods.** *Method 1*, a Python read of the page's fences through `pagelint.Page`: **6 fences, 5 `csharp`** (one `bash` install line). *Method 2*, `python3 tools/blockcheck.py --stage <dir>` then `grep -c DarkerStreamingQueries <dir>/index.tsv` → **5** (shapes: 1–2 `types`, 3 `statements` naming `Program`, 4 `types`, 5 `toplevel`). **n = 5, b = 5**: every block `BUILT` with no scaffold unit, each carrying its `using`s (`pagelint contents/DarkerStreamingQueries.md` → 0 errors, 0 warnings).
- **Compiled as printed, and run.** Each block alone in its own scratch project (`t38/p1`–`p5`, `net9.0`, SDK 9.0.100, one `PackageReference`: `Paramore.Darker.Extensions.DependencyInjection 5.0.0`) → `Build succeeded`. A run project (`t38/run/`, block 2 verbatim and block 4's `OrderLinePrinter` verbatim, registered by scan) → uncancelled: `1: SKU-1` … `3: SKU-3` (control); token cancelled after 15 ms: `1: SKU-1` then `TaskCanceledException`; already cancelled: `TaskCanceledException`, 0 items; `.WithCancellation`: the same as by name; a handler that ignores its token, cancelled after item 1 → all 5 items (control); a handler throwing at item 3 → `1 2` then its own `InvalidOperationException`, no inner, and at item 1 → no items, the `ExecuteStream` call returning first both times; an unhandled stream query → the call returns, the first read throws `ConfigurationException: No stream handler registered for query: Unhandled`; without `AddLogging()` → `TypeInitializationException` (``PipelineBuilder`1``, inner `ArgumentNullException … 'factory'`), the page's Step 3 sentence. Block 5 (`t38/run5/`, verbatim plus execution lines after its registrations) → `C7-SHP-1`, `C7-SHP-2`, and with `.ValidatePipelines(throwOnError: false)` `ValidateAll` valid; control (`t38/run5noreg/`, the two `RegisterDecorator` lines removed) → ``ConfigurationException: Stream decorator could not be created for type: …UseResiliencePipelineStreamHandler`2[…]. Ensure it is registered in the decorator registry.`` at the first read, and `ValidateAll` invalid, naming both decorators (only once `ValidatePipelines()` is called: without it `ValidateAll` reports valid, so the page says `ValidatePipelines()` reports it). Every other behaviour on the page is probe p8's (scan by base class and bare interface; internal, abstract and look-alike skipped; `AddStreamHandlers`; `ValidatePipelines()` silent on a missing handler) or p15's: (a) exceptions; (b2)–(b6) cancellation, `break`; (c1.1), (c1.3) logging; (c2.0b), (c2.1)–(c2.5) resilience scope, retries, unknown name; (d1)–(d8) wrong kinds and what validation catches; the positional-token control of *The page blocks* (`CS1503`); (f) `IQuery<IEnumerable<T>>` and an `IStreamQuery` through `ExecuteAsync`. Decorator ordering is not claimed (p15 *Not run*).
- **Row 45, as written.** Step 5 registers `StreamQueryLoggingDecorator<,>` and `UseResiliencePipelineStreamHandler<,>` with `RegisterDecorator` on a `darker` variable (it returns `IQueryProcessorExtensionBuilder`), says the resilience pipeline covers opening the stream and the first item — a failure before it is retried, one after it is not — and that `ValidatePipelines()` catches wrong-kind and unregistered decorators but not an unknown pipeline name. Step 2's handler passes its `[EnumeratorCancellation]` token to `Task.Delay`, and the page says a handler that ignores its token delivers every item. Step 1 says an `IQuery<IEnumerable<T>>` is not a stream, linking `[Query Result Types]` (that page is task 3.11's; not edited). No sample link (task 3.4), no Telemetry link (obligation 11). Further Reading: `QueryPipeline.md`, `QueryPipelinePolicies.md`, `QueryResultTypes.md`, `DarkerConfigurationReference.md`, and `Darker/docs/adr/0019-streaming-query-pipeline.md` as a source path (`git -C ../Darker ls-tree -r 5.0.0 --name-only | grep -i adr`).
- **`design.md`.** § 5.4's Streaming row names the two attributes with their signatures and namespaces, their decorator types, "no `…AttributeAsync` twins", and that no package call registers either decorator (`RegisterDecorator(Type)` → `IQueryProcessorExtensionBuilder`). § 8.2: Step 1 adds the `IEnumerable<T>` and `ExecuteAsync` cases; Step 2 the `[EnumeratorCancellation]` token passed on; Step 3 is p8's answer in place of the open question; Step 4 adds `.WithCancellation`, deferred execution, unwrapped exceptions and the cancelled read; Step 5 is `RegisterDecorator` for each decorator, the establishment-and-first-item scope, and what `ValidatePipelines()` catches; the *Run* line says cancellation stops enumeration when the handler passes the token on, with the ignoring handler as its control. Step titles unchanged.
- **`SUMMARY.md`.** `* [Darker Streaming Queries](/contents/DarkerStreamingQueries.md)` at indent 0 after `* [Darker Caching]`, flat for now; task 3.10 nests both. *Darker* goes from 6 top-level entries to 7; the widest section stays *Transports* at 12.
- **Gates.** `linkcheck` → `No broken internal links (176 files checked).` (+1) · `pagelint` → `0 errors, 88 warnings (using-directive debt: 88 blocks across 28 pages) across 166 pages.` (+1 page, warnings unmoved); `--changed origin/master` → the same; `--plant` → `9 of 9 plants behave.` · `blockcheck --report`, cold, before the rows → exit 1, `1025 blocks: 914 BUILT, 82 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `5 findings` (each `DarkerStreamingQueries.md` block "BUILT, not in the baseline"); five rows added (`-` scaffold, ref `fbfe8fb`, with a header note); warm → exit 0, the same counts, `baseline: 914 blocks required to build`, `scaffold rule: 97 units checked, 0 violations, 0 compile errors`, `pin rule: 4 pages on the v4 pin, 0 violations`, `0 findings, 29 skipped`; second method: `cut -f1` of the verdicts → 914 / 82 / 29, `grep -vc '^#' tools/blockcheck/baseline.tsv` → 914, and every other page's verdict unchanged between the two runs and against task 3.7's warm run (`diff` → silent) · `symbolcheck` → `29 entries, 165 pages checked, 14 silenced`, no findings; `--verify-list` all 29 dead · `versioncheck` → `0 stale pins of 18 examined across 5 page(s).` · `optioncheck` → `0 mismatches across 59 tables and 538 rows.` · `urlmap --check-shape` → `0 shape failures — 165 pages, 12 sections, deepest 4 of 4 segments, widest 12 of 20 top-level entries`; `--check-redirects` → `77 entries, 7858 bytes`; `--verify` → `predicted 165, published 163, 163 agree` (GitBook publishes on merge; not a failure).
- **`tools/README.md`** (obligation 13): row 1 → 176 files; row 2 → 166 pages, 88 warnings; row 3 → 165 pages; row 8 → 165 pages; row 9 → 1025 blocks, 914 BUILT, baseline 914. Row 7 (`--verify`) cites the **published** count and is left at 163 = 163 until the merge publishes.

### Task 3.9

Measured 2026-12-24 at `2878546` plus this task's edits, `PATH=/usr/local/share/dotnet:$PATH`. Darker read only at the tag (`git -C ../Darker show 5.0.0:src/Paramore.Darker.Caching/<file>`).

- **The section.** `## Darker Caching Options`, `contents/DarkerConfigurationReference.md:96–115`, before `## Further Reading`: **20 lines** of section, plus **1** Further Reading line (`[Darker Caching](/contents/DarkerCaching.md)`) — `git diff --stat` → `22 insertions(+)`, this page only. Prose list per probe p5 (task 3.2): `-` items under bold labels, the page's existing style (its two sections use bold labels, prose and code; no tables); **no `<!-- optioncheck: -->` marker and no table**. **No C# block**: the how-to's Step 1 and Step 4 show the code, so the fence count stays 8 (`grep -c '^```'`) and no blockcheck ordinal moves (the section sits below every existing block). `grep -rn '^## Darker Caching Options' contents/` → this page only. Opening sentence and `description:` unchanged: rule 7 passes.
- **What each item cites.** `AddCaching()` / `AddCaching(Action<CachingOptions>)` on `IDarkerHandlerBuilder`, both decorators, no `HybridCache` — `CachingDarkerBuilderExtensions.cs:47–48, 65–81`; `AddHandlersFromAssemblies` returning `IDarkerHandlerBuilder` — `Extensions.DependencyInjection/IDarkerHandlerBuilder.cs:11`. `KeyGenerator` type, sole property, default `null` → `DefaultCacheKeyGenerator` — `CachingOptions.cs:30–38`, `CachingDarkerBuilderExtensions.cs:75–78`; precedence of an earlier registration — `TryAddSingleton` at the same lines and p14 (e1). Attribute signatures, both arguments required — `CacheableQueryAttributeAsync.cs:85, 98`, `CacheableQueryAttribute.cs:85, 106`, and p14 *Attribute spelling* (`CS7036`); sync on `Execute` — p14 (a4). `step` and a higher step skipped on a hit — p14 (a3). `expirationSeconds` lifetime not extended by reads — p14 (b); `> 0` — `CacheableQueryDecoratorAsync.cs:84`; `0` passes `ValidatePipelines()` and throws at the first query — p14 (e2), (e3). `CacheTag` value and its one home — `CacheableQueryAttribute.cs:93`; non-blank `string` tags, other values untagged — `CacheTagHelper.cs:45–52` and p14 (c); `RemoveByTagAsync` — p14 (c). `IAmCacheable.CacheKey` — `IAmCacheable.cs:31–34`; verbatim, blank throws — p14 (d), (d3). Default key shape, fields excluded — `DefaultCacheKeyGenerator.cs:62, 72–74` and p14 (d), (d2). No streaming content (§ 8.6).
- **Gates.** `pagelint contents/DarkerConfigurationReference.md` → `0 errors, 0 warnings across 1 pages.`; whole repo and `--changed origin/master` → `0 errors, 88 warnings (using-directive debt: 88 blocks across 28 pages) across 166 pages.` (unmoved) · `linkcheck` → `No broken internal links (176 files checked).` (unmoved) · `symbolcheck` → `29 entries, 165 pages checked, 14 silenced`, no findings · `optioncheck` → `0 mismatches across 59 tables and 538 rows.` — the *lists* branch of § *Phase 3 prediction* · `blockcheck --report` **not run**: no block added or changed, so no verdict, baseline row or `tools/README.md` row 9 can move. § *Phase 3 counts*' Reference estimate (0–1 blocks) lands at **0**, so Phase 3's n = 12 (7 + 5).

### Task 3.10 — pages nested in `SUMMARY.md`

Done by the orchestrator (two lines). `SUMMARY.md` Darker section: `* [Streaming Queries](/contents/DarkerStreamingQueries.md)` is nested under *Queries and Query Objects*, and `* [Caching Query Results](/contents/DarkerCaching.md)` under *Query Pipeline and Decorators*; the two flat entries tasks 3.7 and 3.8 added are removed.

| Check | Command | Result |
|---|---|---|
| Both pages at 3 segments | `python3 tools/urlmap.py \| grep -iE 'darkercaching\|darkerstreamingqueries'` | `darker/queriesandqueryobjects/darkerstreamingqueries`, `darker/querypipeline/darkercaching` |
| No redirect needed | `python3 tools/urlmap.py --redirects <origin/master SUMMARY.md>` | `no published path changed; no redirects needed` |
| `.gitbook.yaml` untouched | `git diff -U0 .gitbook.yaml \| wc -l` | 0 |
| Shape | `--check-shape` | 0 failures — 165 pages, 12 sections, deepest 4 of 4, widest 12 of 20 |
| Redirect block | `--check-redirects` | 0 failures — 77 entries, 7858 bytes |
| Links | `linkcheck` | 176 files, 0 broken |
| Verify | `--verify` | predicted 165, published 163, 163 agree (the two disagree by exactly the two new pages until GitBook publishes) |

### Task 3.11 — new pages linked from the pages that elaborate them

Done by the orchestrator (four lines). Further Reading only, plus the one recorded exception to obligation 12:

| Page | Edit |
|---|---|
| `QueryPipeline.md` | + `[Caching Query Results](/contents/DarkerCaching.md)` |
| `QueriesAndQueryObjects.md` | + `[Streaming Queries](/contents/DarkerStreamingQueries.md)` |
| `QueryResultTypes.md` | + `[Streaming Queries](/contents/DarkerStreamingQueries.md)` in Further Reading; and the **one-sentence exception** (ledger row 37): the code comment `// IEnumerable (for streaming scenarios)` becomes `// IEnumerable (still returned whole; to stream items use IStreamQuery and ExecuteStream)` |

`git diff --stat`: 3 files, 4 insertions, 1 deletion. linkcheck 176 files / 0; pagelint 0 errors, 88 warnings, 166 pages; symbolcheck 29 entries, no findings; blockcheck `--report` after the comment edit: 1025 blocks, 914 BUILT / 82 FAILED / 29 SKIPPED, 0 findings, baseline 914, `QueryResultTypes` block 3 still BUILT — no baseline change.

### Task 3.12 — glossary check

`grep -n -iE 'hybrid|stream query|cache hit' contents/Glossary.md` → **no match** before the edit, so nothing was already defined. Two entries added after *Query Decorator* (edits nothing existing): **Stream Query** and **Hybrid Cache**, each with a *See:* link to the page that teaches it. *Cache hit* is not a glossary entry: `DarkerCaching.md` defines it inline at first use, as design § 8.1 said. First mentions link the entries: `DarkerCaching.md` opening sentence links `HybridCache` to `Glossary.md#hybrid-cache`; `DarkerStreamingQueries.md` links `IStreamQuery<TResult>` to `Glossary.md#stream-query` (link text unchanged, so each page's opening sentence and `description:` are identical when stripped). linkcheck 176 files / 0; pagelint 0 errors on the three pages and 88 warnings repo-wide; symbolcheck clean. `Request scope` is Phase 4's.

### Task 3.13

Measured 2026-12-24 at `dd86a88` (working tree clean), `PATH=/usr/local/share/dotnet:$PATH`, each command as `tools/README.md` rows 1–9 print it, whole output read, exit code taken from the command and never from a pipeline. Reconciled in § *Phase 3 prediction*.

| Gate | Command | Exit | Final line(s) |
|---|---|---:|---|
| 1 `linkcheck` | `python3 tools/linkcheck.py` | 0 | `No broken internal links (176 files checked).` |
| 2 `pagelint` | `python3 tools/pagelint.py` | 0 | `1 block(s) marked attr-mismatch-intended` (`PipelineValidation.md:275`); `0 errors, 88 warnings (using-directive debt: 88 blocks across 28 pages) across 166 pages.` |
| 2 `--changed` | `python3 tools/pagelint.py --changed origin/master` | 0 | the same two lines |
| 2 `--plant` | `python3 tools/pagelint.py --plant` | 0 | nine `OK` lines (rule 8 ×7 including `SYNC_ONLY`, rule 9 ×2); `9 of 9 plants behave.` |
| 3 shape | `python3 tools/urlmap.py --check-shape` | 0 | `0 shape failures — 165 pages, 12 sections, deepest 4 of 4 segments, widest 12 of 20 top-level entries` |
| 4 redirects | `python3 tools/urlmap.py --check-redirects` | 0 | `0 redirect failures — 77 entries, 7858 bytes, all printable ASCII` |
| 5 `versioncheck` | `python3 tools/versioncheck.py` | 0 | `0 stale pins of 18 examined across 5 page(s).` |
| 6 `optioncheck` | `dotnet run --project tools/optioncheck` | 0 | `scope: 59 tables, 538 rows, 59 types, on 33 pages of 165 files scanned.`; `0 mismatches across 59 tables and 538 rows.` |
| 7 `--verify` | `python3 tools/urlmap.py --verify` | **1** | `PREDICTED BUT NOT PUBLISHED: darker/queriesandqueryobjects/darkerstreamingqueries`; `PREDICTED BUT NOT PUBLISHED: darker/querypipeline/darkercaching`; `predicted 165, published 163, 163 agree` — the predicted disagreement of exactly 2 until GitBook publishes the merge; not in CI |
| 8 `symbolcheck` | `python3 tools/symbolcheck.py` | 0 | `No watchlisted symbols found (29 entries, 165 pages checked, 14 silenced).` (silenced: `DispatcherConfigurationReference.md`, `FAQ.md`, `S3LuggageStore.md`, `V10MigrationGuide.md`) |
| 8 `--verify-list` | `python3 tools/symbolcheck.py --verify-list` | 0 | the four `darker` rows each `DEAD 0 at 5.0.0, 0 at origin/master`; `All 29 entries still dead at both refs of their product, and every named replacement still live.` |
| 9 `blockcheck` | `python3 tools/blockcheck.py --report`, run once, cold | 0 | `585 reference assemblies`; `27 analyzer assemblies, 7 source generators`; `997 blocks, 887 built, 110 failing, 93 scaffold unit(s)`; `586 reference assemblies (v4 pin)`; `29 analyzer assemblies, 7 source generators (v4 pin)`; `28 blocks, 28 built, 0 failing, 4 scaffold unit(s) (v4 pin)`; `1025 blocks: 914 BUILT, 82 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`; `baseline: 914 blocks required to build`; `scaffold rule: 97 units checked, 0 violations, 0 compile errors`; `pin rule: 4 pages on the v4 pin, 0 violations`; `0 findings, 29 skipped` |

**Second methods.** `blockcheck`: `cut -f1` of the report's verdict lines, `sort | uniq -c` → 914 BUILT / 82 FAILED / 29 SKIPPED (= 1025); `grep -vc '^#' tools/blockcheck/baseline.tsv` → 914; the two pins' block counts sum, 997 + 28 = 1025, and the main pin's 985 → 997 is the +12; `git diff origin/master..HEAD -- tools/blockcheck/baseline.tsv` → 12 `+contents/` rows, 0 `-contents/` rows. `pagelint`: `python3 tools/pagelint.py --per-page`, the warning column summed → 88 over 28 pages, `of 166 checked`. Pages: `ls contents/*.md | wc -l` → 165 and `git ls-files 'contents/*.md' | wc -l` → 165 (+ `README.md` = pagelint's 166). `urlmap`: `python3 tools/urlmap.py | wc -l` → 165 predicted paths; `git diff --name-only origin/master..HEAD -- .gitbook.yaml` → none. `symbolcheck`: `grep -cvE '^(#|$)' tools/symbolwatch.tsv` → 30, the header plus 29 rows. `optioncheck`: `git diff origin/master..HEAD -- contents/DarkerConfigurationReference.md | grep -E '^[+-]' | grep -c '^.|'` → 0.

**The new pages' blocks, two methods.** *Method 1*, a Python read of each page's fences through `pagelint.Page` (its `info` key): `DarkerCaching.md` **7 `csharp`** + 1 `bash`; `DarkerStreamingQueries.md` **5 `csharp`** + 1 `bash`. *Method 2*, this run's verdict lines per page (`grep -E $'\tcontents/<page>.md\t'`, `cut -f1 | uniq -c`) → 7 BUILT and 5 BUILT, and `grep -c '^contents/<page>.md	' tools/blockcheck/baseline.tsv` → 7 and 5. **n = b = 12.**

**`tools/README.md`.** Rows 1–9 each equal the measurement above, figure for figure, including row 9's scope lines; no row moves in this task. Rows 1, 2, 3, 8 and 9 moved in tasks 3.7 (`fbfe8fb`) and 3.8 (`2878546`), each beside its gate change (`git log origin/master..HEAD -- tools/README.md` and `-- tools/blockcheck/baseline.tsv` → the same two commits), as obligation 13 requires; rows 4, 5 and 6 are unchanged on the branch (`git diff origin/master..HEAD -- tools/README.md` touches only rows 1, 2, 3, 8, 9). Row 7 cites the **published** count, `163 predicted = 163 published` at `327d023`, and stays until the merge publishes the two paths.

**Phase 3 close figures, for the PR body.** Tasks ticked before 3.13: `grep -c '^- \[x\] \*\*Task' spec/020-darker_v5_bump/tasks.md` → **52** (Phase 1's 21 + Phase 2's 19 + Phase 3's 12); **53** once 3.13 is ticked. § Defect ledger: no row 46 — no defect found by this task. Phase 3's rows: **42–45 opened and closed** in the phase (42 by the maintainer's permission change, `.claude/settings.json`; 43 and 44 by task 3.7; 45 by task 3.8); **37** closed by task 3.11 and **13** by task 3.2. Probe files added in Phase 3 (not on `origin/master`): `probe/p5-optioncheck.md`, `probe/p8-stream-registration.md`, `probe/p14-caching.md`, `probe/p15-streaming.md`. New pages: `contents/DarkerCaching.md` **209 lines**, 7 C# blocks; `contents/DarkerStreamingQueries.md` **191 lines**, 5 C# blocks (`wc -l`; blocks by the two methods above). `git diff --stat origin/master..HEAD | tail -1` → `17 files changed, 1765 insertions(+), 33 deletions(-)` before this task's edit. `contents/` files changed (`git diff --name-only origin/master..HEAD -- contents`): `DarkerCaching.md`, `DarkerConfigurationReference.md`, `DarkerStreamingQueries.md`, `Glossary.md`, `QueriesAndQueryObjects.md`, `QueryPipeline.md`, `QueryResultTypes.md`; outside `contents/`: `.claude/settings.json`, `SUMMARY.md`, `spec/020-darker_v5_bump/{design.md,tasks.md}`, the four probes, `tools/README.md`, `tools/blockcheck/baseline.tsv`.

### Phase 3 close

**Phase 3 closed.** PR #232 (`spec/020-phase-3-caching-streaming`) merged 2026-12-25 on the maintainer's sign-off, with the head ref deleted at the same time (`git ls-remote --heads origin 'spec/020-phase-3*'` → 0). All eight checks passed on both the push and the pull_request runs. `git log -1 --format=%h master` → **`7618bd9`**, the Phase 3 close and the base of Phase 4. Phase 4's branch is `spec/020-phase-4-telemetry-request-scope`.

### Phase 4 opening

**Base:** branch `spec/020-phase-4-telemetry-request-scope` from `master` at the Phase 3 close `7618bd9`, plus the local commit `04cce2c` (`spec/020-darker_v5_bump/tasks.md` only). **Last close:** `7618bd9`. § 6's **Branch:** line named `spec/020-phase-4-darker-remaining`, a branch that was never cut (§ Defect ledger row 46); it now names the real one.

`git diff --name-only 7618bd9 HEAD -- contents` → **none changed**; `git diff --name-only 7618bd9 HEAD` → `spec/020-darker_v5_bump/tasks.md` only; `git log --oneline 7618bd9..origin/master` → nothing after `git fetch`. No non-programme PR merged since the close, so there is no block to read as the phase's own (obligation 7).

**The opening gate counts**, measured 2026-12-25 at `04cce2c` (identical to `7618bd9` under `contents/`, `tools/`, `SUMMARY.md` and `.gitbook.yaml`), working tree clean, `PATH=/usr/local/share/dotnet:$PATH`, each exit code taken from the command, not a pipeline. All exit 0. Each equals § *Phase 3 prediction*'s *Measured* column and `tools/README.md` rows 1–6, 8 and 9, **except `--verify`**: GitBook has published the Phase 3 merge, so it now agrees at 165 and `tools/README.md` row 7 (`163 predicted = 163 published`) was stale (§ Defect ledger row 47; the row moves in this task's commit, obligation 13). Predictions below are deltas on these (obligation 16):

- `python3 tools/linkcheck.py` → `No broken internal links (176 files checked).`
- `python3 tools/pagelint.py` → `1 block(s) marked attr-mismatch-intended`; `0 errors, 88 warnings (using-directive debt: 88 blocks across 28 pages) across 166 pages.`; `--changed origin/master` → the same; `--plant` → `9 of 9 plants behave.`
- `python3 tools/blockcheck.py --report` (run once; 16 s, warm) → exit 0, `1025 blocks: 914 BUILT, 82 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `baseline: 914 blocks required to build`, `scaffold rule: 97 units checked, 0 violations, 0 compile errors`, `pin rule: 4 pages on the v4 pin, 0 violations`, `0 findings, 29 skipped`; `585 reference assemblies`, `27 analyzer assemblies, 7 source generators`, `997 blocks, 887 built, 110 failing, 93 scaffold unit(s)`; v4 pin `586`, `29, 7`, `28 blocks, 28 built, 0 failing, 4 scaffold unit(s)`. Second method: `cut -f1` of the verdict lines, `sort | uniq -c` → 914 BUILT / 82 FAILED / 29 SKIPPED; `grep -vc '^#' tools/blockcheck/baseline.tsv` → 914
- `python3 tools/symbolcheck.py` → `No watchlisted symbols found (29 entries, 165 pages checked, 14 silenced).`; `--verify-list` → `All 29 entries still dead at both refs of their product, and every named replacement still live.`
- `python3 tools/versioncheck.py` → `0 stale pins of 18 examined across 5 page(s).`
- `dotnet run --project tools/optioncheck` → `scope: 59 tables, 538 rows, 59 types, on 33 pages of 165 files scanned.`; `0 mismatches across 59 tables and 538 rows.`
- `python3 tools/urlmap.py --verify` → **`predicted 165, published 165, 165 agree`**, exit 0 — the two Phase 3 paths are live; `--check-shape` → `0 shape failures — 165 pages, 12 sections, deepest 4 of 4 segments, widest 12 of 20 top-level entries`; `--check-redirects` → `0 redirect failures — 77 entries, 7858 bytes, all printable ASCII`

### Phase 4 counts

Measured at `04cce2c`; every figure by two methods that agree. Commands run from the repo root.

| Figure | Method 1 | Method 2 | Value |
|---|---|---|---|
| Pages Phase 4 creates | the Phase 4 tasks read in full (§ 6): only 4.6, 4.7 and 4.8 write a page; 4.12 adds a section to an existing page and asks the maintainer rather than create a sixth | `design.md` § 6's `+` lines less the two Phase 3 entries already in `SUMMARY.md`; § 8.3–8.5 | **3**: `contents/DarkerTelemetry.md` (4.6), `contents/DarkerRequestScope.md` (4.7), `contents/DarkerStartupPipelineValidation.md` (4.8) |
| …existing today | `ls` of the three → `No such file or directory` ×3 | `git ls-files 'contents/*Telemetry*' 'contents/*Scope*' 'contents/*Validation*'` → `ConfiguringOpenTelemetry.md`, `PipelineValidation.md`, `QueryObjectValidation.md`, `RequestValidation.md`, `Telemetry.md` — none of the three | **0** |
| Existing pages Phase 4 edits | the same task read | the same, against design § 3 Phase 4 | **9**, plus `SUMMARY.md` (4.10): `DarkerConfigurationReference.md` (4.9, three sections); `EFCoreQueryIntegration.md`, `QueryHandlerDependencies.md` (4.11, one link each); `DarkerAndBrighterPipelines.md` (4.12's default, a `##` section on `IQueryContext.Bag`); `PolicyRetryAndCircuitBreaker.md`, `PolicyFallback.md`, `Telemetry.md`, `UsingTheContextBag.md` (4.13, one navigation link each); `Glossary.md` (4.14, only if undefined). `FeatureSwitches.md` is named to stay untouched; `QueryPipeline.md`, `ImplementAQueryHandler.md`, `DarkerBasicConfiguration.md` and `PipelineValidation.md` are named only as banner or Further Reading link targets. No Phase 4 task edits `DarkerCaching.md`, so its Further Reading gains no Telemetry link (design § 8.1 made that link conditional; nothing schedules it) |
| Navigation heading on each page that gains a link | `grep -nE '^## (Further Reading\|Related Documentation\|See Also\|Next Steps\|References)$'` | reading each page's tail | `## Further Reading` at `EFCoreQueryIntegration.md:198`, `QueryHandlerDependencies.md:154`, `DarkerAndBrighterPipelines.md:66`, `PolicyRetryAndCircuitBreaker.md:587`, `PolicyFallback.md:402`, `Telemetry.md:808`; **`UsingTheContextBag.md` has `## Related Documentation` (524) and no *Further Reading*** — task 4.13's "only *Further Reading* hunks" means that heading there (§ Defect ledger row 50). `FeatureSwitches.md` has none of the five |
| Banners on 4.13's four pages | `grep -m1 '^> \*\*'` of each | the same through `pagelint.Page` (rule 2 passes on each) | each `Applies to **Brighter V10**` — the banner 4.13 must leave unchanged |
| `DarkerConfigurationReference.md` `##` headings | `grep -n '^## '` → 14 *Query Processor Lifetime*, 46 *Handler Registration Strategies*, 96 *Caching Options*, 117 *Further Reading* | Python `re.findall(r'(?m)^## ', …)` → 4 | **3 qualified + *Further Reading*** today (122 lines). Task 4.9 adds three, so **6 qualified + *Further Reading*** (`grep -c '^## '` → 7) — not the "five" task 4.9's Output states (§ Defect ledger row 49) |
| `SUMMARY.md` § *Darker* | `grep -n` → `## Darker` at 145; parents *Darker Basic Configuration* 147, *How to Implement a Query Handler* 152, *Query Pipeline and Decorators* 155 | `python3 tools/urlmap.py \| grep '^darker/'` → `darker/darkerbasicconfiguration`, `darker/implementaqueryhandler`, `darker/querypipeline` at 2 segments | **5** top-level entries, **14** nested (an `awk` over the section counting indent-1 `* [` → 14; the `urlmap` list → 19 paths less 5 top-level = 14), **17** after Phase 4. (§ Defect ledger row 51 for the Phase 3 figure). The three new entries nest at indent 1 (design § 6), giving `darker/darkerbasicconfiguration/darkerstartuppipelinevalidation`, `darker/implementaqueryhandler/darkerrequestscope`, `darker/querypipeline/darkertelemetry` — **3** segments each |
| Top-level width | `urlmap --check-shape` → widest **12 of 20** (`MAX_TOP_LEVEL_ENTRIES = 20`, `tools/urlmap.py:58`) | a Python read of `SUMMARY.md` counting indent-0 `* [` per `##` → 12 sections, widest 12 (*Transports*), *Darker* 5 | **12 of 20**, unchanged by Phase 4: sub-topic nesting adds no top-level entry |
| Depth | `urlmap --check-shape` → deepest **4 of 4** (`MAX_URL_SEGMENTS = 4`, `tools/urlmap.py:77`) | the Python read: deepest indent 2 (section + 3 = 4 segments) | **4 of 4**, unchanged; the new paths are 3 |
| `.gitbook.yaml` redirects | `urlmap --check-redirects` → 77 entries, 7858 bytes | an `awk` count of `key: value` lines below `redirects:`, comments excluded → 77; `wc -c .gitbook.yaml` → 7858 | **77 / 7858**; Phase 4 adds none (new pages move no URL) |
| `linkcheck` files | `python3 tools/linkcheck.py` → 176 | `find` over the repo pruning its `SKIP_DIRS` (`tools/linkcheck.py:52`) and `SKIP_FILES` → 176 | **176**; the probes p16–p18 are under `spec/`, outside the walk |
| `pagelint` pages | `python3 tools/pagelint.py` → 166 | `ls contents/*.md \| wc -l` → 165 and `git ls-files 'contents/*.md' \| wc -l` → 165, + `README.md` | **166** |
| `symbolcheck` / `urlmap` pages | the gates → 165; `python3 tools/urlmap.py \| wc -l` → 165 | the same `ls` → 165 | **165** |
| Blocks on the pages Phase 4 edits | `blockcheck --report` verdict lines per page (`grep -E $'\tcontents/<page>.md\t'`, `cut -f1 \| sort \| uniq -c`) | `grep -c '^contents/<page>.md	' tools/blockcheck/baseline.tsv` | `DarkerConfigurationReference` 4 BUILT / 4 · `EFCoreQueryIntegration` 6 / 6 · `QueryHandlerDependencies` 4 / 4 · **`DarkerAndBrighterPipelines` 1 SKIPPED / 0** · `PolicyRetryAndCircuitBreaker` 18 BUILT + 1 FAILED / 18 · `PolicyFallback` 9 BUILT + 1 SKIPPED / 9 · `Telemetry` 10 / 10 · `UsingTheContextBag` 18 / 18 · `Glossary` 0 / 0. A 4.12 block placed **above** the SKIPPED block on `DarkerAndBrighterPipelines.md` moves its ordinal; it has no baseline row, so only the report moves |
| Blocks the new work will carry (estimate) | design § 8.3's five steps, § 8.4's five, § 8.5's four, each with a code shape; package installs are `bash`, span and exception dumps `text` | § 8.6 (prose lists, probe p5 — task 3.9 landed 0 blocks); task 4.12 (a decorator that writes the bag and a handler that reads it) | **n ≈ 13**: telemetry ≈ 5 (Steps 1–4, plus a span-reading listener in Step 5), request scope ≈ 4 (Steps 3–5, plus the endpoint comparison), startup validation ≈ 3 (Steps 1, 3, 4; Step 2's exception is `text`), Reference 0, the bag section ≈ 1. **b = n**: every new block `BUILT` and given its row by the tool. Phase 3's estimate was one under (a step carried two blocks), so the figure is fixed per task as 4.6–4.12 land |
| Glossary terms task 4.14 names | `grep -c -iE 'request scope\|scope affinity\|pipeline validation' contents/Glossary.md` → 2 | `grep -c -iE '^### (Request Scope\|Scope Affinity\|Pipeline Validation)' contents/Glossary.md` → 0; reading the two hits | **0 entries**: both hits are *pipeline validation* in prose under another entry (`Glossary.md:187–188`, which links Brighter's `PipelineValidation.md`). Task 4.14 adds *Request scope* and *Scope affinity* (no code, no block) |

### Phase 4 prediction

Deltas against the values measured at `04cce2c` (§ *Phase 4 opening*; obligation 16). Predicted 2026-12-25, branch `spec/020-phase-4-telemetry-request-scope`. `design.md` § 10's "After Phase 4" absolutes are stated at `0860a3c` (linkcheck 175, pagelint 167 pages, urlmap 166); their **deltas over "After Phase 3"** (+3 files, +3 pages, +3 paths) agree with the figures below. Its "disagrees by 5 until published", and tasks 4.15 and 4.16's "(5)" and "plus 5", assumed the Phase 3 paths unpublished when Phase 4 merges; they are published, so the disagreement is **3** (§ Defect ledger row 48). The *Measured* column is task 4.15's.

| Gate | At opening | Predicted after Phase 4 | Mechanism | Measured |
|---|---|---|---|---|
| linkcheck | 176 files / 0 faults | **179 files / 0 faults** (+3) | the three new pages enter its walk; probe files are under `spec/`, which it skips; every new link targets a page that exists at merge — the new pages link each other, the Phase 3 pages and Brighter's `Telemetry.md` / `PipelineValidation.md`, all present or landing in the same PR (obligation 11) | |
| pagelint | 0 errors / 88 warnings / 166 pages | **0 errors** · warnings **88** (≤ 88) · pages **169** (+3) | three How-to pages, each with banner, `## Step N:` headings, `## Further Reading`, a rule-7 opening sentence and `description:` from `--fix`; every new C# block carries its `using`s (`--changed origin/master` errors otherwise). 4.9's three `##` headings are qualified and unique (rule 3); 4.11 and 4.13 add navigation lines only; 4.12's section is qualified and its block carries `using`s | |
| `--plant` | 9 of 9 | **9 of 9** | no rule or vocabulary edit | |
| blockcheck `--report` | 1025 blocks: 914 BUILT, 82 FAILED, 29 SKIPPED; 0 findings; baseline 914; 97 scaffold units, 0 violations | **1025 + n blocks**, **914 + n BUILT**, FAILED **82**, SKIPPED **29**, **0 findings**, baseline **914 + n**; main pin **997 + n**, v4 pin 28 unmoved; scaffold 0 violations — n ≈ 13 (§ *Phase 4 counts*), fixed per task | each new block on the three pages and the 4.12 section is `BUILT` and gets its baseline row from the tool, `tools/README.md` row 9 moving in the same commit (obligation 13); 4.9 writes prose lists (probe p5), no block; 4.11 and 4.13 touch no block; no FAILED or SKIPPED block is edited (the SKIPPED block on `DarkerAndBrighterPipelines.md` may change ordinal, not verdict) | |
| symbolcheck | 29 entries / 14 silenced / 165 pages; `--verify-list` all 29 dead | **29 entries / 14 silenced / 168 pages** (+3), 0 findings; `--verify-list` all 29 dead | no watchlist row added. `DarkerStartupPipelineValidation.md` replaces the V4 `MissingHandlerDecoratorException` advice (task 4.8) and carries a Darker V5 banner, so it must **not name** that dead `darker` row's symbol — naming it is a finding, exit 1 | |
| versioncheck | 0 stale of 18, 5 pages | **unchanged — "none"** | it reads only `TUTORIAL_PAGES` (`tools/versioncheck.py:80`); the three pages are How-to and are not added to it | |
| optioncheck | 0 mismatches / 59 tables / 538 rows; 165 files scanned | **0 / 59 / 538**, unchanged; files scanned **168** (+3) | probe p5 (§ Defect ledger row 13): task 4.9 writes its three sections as prose lists with no `optioncheck` marker, as 3.9 did, so no table is counted; a marked Darker table would fail `THE TYPE IS GONE` | |
| urlmap `--verify` | predicted 165, published 165, 165 agree | **predicted 168, published 165, 165 agree** — exit 1 until GitBook publishes the merge, then **168 agree** (task 4.16) | three `SUMMARY.md` entries add three predicted paths (§ *Phase 4 counts*, `SUMMARY.md` row); `--verify` compares the live site and is not in CI | |
| `--check-shape` / `--check-redirects` | 0 failures (165 pages, 12 sections, deepest 4 of 4, widest 12 of 20) / 0 failures (77 entries, 7858 bytes) | **0 failures — 168 pages, 12 sections, deepest 4 of 4, widest 12 of 20** / **unchanged — 77 entries, 7858 bytes** | sub-topic nesting at 3 segments adds no top-level entry and no depth; no existing URL moves, so `.gitbook.yaml` and `urlmap --redirects` gain nothing | |

### Task 4.2 — samples (Q6), asked 2026-12-25

Put to the maintainer for `DarkerTelemetry.md` alone (task 4.2's Notes: the request-scope and startup-validation pages link `SampleMinimalApi` as it is), with the `design.md` § 7 survey re-run at the tag: `git -C ../Darker ls-tree -d --name-only 5.0.0 samples/` → `SampleMauiTestApp`, `SampleMinimalApi`; `git -C ../Darker grep -nlE 'AddDarkerInstrumentation|OpenTelemetry|QueryDbSpan' 5.0.0 -- samples` → no match (exit 1). Neither sample has telemetry, so reuse is impossible; `SampleMinimalApi` already carries the pipeline (`[QueryLoggingAttributeAsync(1)]`, `[UseResiliencePipelineAttributeAsync(2, …)]` on `GetPeopleQueryHandler`) that a database-span step would extend.

| Page | Answer | Consequence |
|---|---|---|
| `DarkerTelemetry.md` | **Extend `SampleMinimalApi`**, by a PR to Darker | [Darker#437](https://github.com/BrighterCommand/Darker/pull/437), branch `sample/minimal-api-telemetry`, head `3406f97`, **OPEN, not merged** (`gh pr view 437 --json state,mergedAt` → `OPEN`, `null`) |

**What #437 adds**, and nothing outside `samples/SampleMinimalApi/` and `test/Paramore.Darker.SampleMinimalApi.Tests/` (`gh pr diff 437`):

- `Program.cs`: `AddOpenTelemetry().ConfigureResource(…).WithMetrics(m => m.AddDarkerInstrumentation().AddConsoleExporter()).WithTracing(t => t.AddAspNetCoreInstrumentation().AddDarkerInstrumentation().AddConsoleExporter())` — tracing and metrics to the console, `AddDarkerInstrumentation()` on **both** builders, `WithMetrics` **before** `WithTracing` (the tracing call adds the metrics-from-spans processor only if the meter registrations are already in the collection; `DarkerTracerBuilderExtensions.cs` at 5.0.0 tests `services.Any(… IAmADarkerQueryMeter …)` inside `ConfigureServices`).
- `AddAspNetCoreInstrumentation()` (`OpenTelemetry.Instrumentation.AspNetCore`) is **required**, not decoration: without it ASP.NET Core's request activity is unrecorded and the default parent-based sampler drops every Darker span beneath it.
- `GetPeopleQueryHandler` gains `[QueryDbSpanAttributeAsync(3, DbSystem.Other, "people", "person", "select")]` as the innermost step, which needs `darker.RegisterDecorator(typeof(QueryDbSpanDecoratorAsync<,>))` — no `Add…()` call registers it, and without it `ValidatePipelines()` fails at startup with `[DecoratorResolvable]`. `RegisterDecorator` returns `IQueryProcessorExtensionBuilder`, so the chain is broken into a `darker` local with `ValidatePipelines()` last (the p15 shape).
- `SampleMinimalApi.csproj`: a `ProjectReference` to `Paramore.Darker.Extensions.Diagnostics`, `OpenTelemetry.Extensions.Hosting` at its central version, and `OpenTelemetry.Exporter.Console` and `OpenTelemetry.Instrumentation.AspNetCore` by `VersionOverride="1.20.1"`; `Directory.Packages.props` untouched.
- Two tests, a case and its control: `GET /people` records a `GetPeopleQuery query` span with one Client child `select people person`; `GET /people/1` (no database-span step) records a query span with no database child.

Each of those claims is the PR author's, made against a local build of `src/` past 5.0.0 (the sample uses `ProjectReference`); task 4.3 re-measures every one that the page will make against the released packages (`probe/p16-telemetry.md`).

**Consequence for the page — an open dependency, not a defect.** Until #437 merges, the sample path exists on no branch a reader can clone. `DarkerTelemetry.md` therefore teaches from inline blocks built against the released 5.0.0 packages, and may name the sample only as *"`samples/SampleMinimalApi` at [Darker#437](https://github.com/BrighterCommand/Darker/pull/437), until merged"* — it must not say the sample is released or link a `master` path that does not yet hold the code (obligations 9 and 11). Task 4.6 states the dependency in its record; the page's link to the merged sample waits for the merge, and whichever task lands after it (4.6 if #437 has merged by then, otherwise a later edit) changes the wording. No defect-ledger row: nothing written said otherwise — `design.md` § 7's "Telemetry: no" is still true at the tag, and "no page waits" still holds, since the page ships on its inline blocks.

### Task 4.3

Measured 2026-12-25 at `f69fa52` against `Paramore.Darker`, `…Extensions.DependencyInjection`, `…Extensions.Diagnostics` and `…Caching` 5.0.0 with `OpenTelemetry.Extensions.Hosting`, `…Exporter.InMemory` and `…Instrumentation.AspNetCore` 1.20.1 (`PackageReference` only), SDK 9.0.100, each run twice with identical results; evidence verbatim in `probe/p16-telemetry.md`.

- **As emitted.** Source and meter `paramore.darker`. Query span `"<Type.Name> query"`, `Internal`; tags `paramore.darker.queryid` (only on `Query<TResult>`), `paramore.darker.querytype` (full name), `paramore.darker.operation` = `query`, `paramore.darker.query_body` (on by default), `spancontext.*` from the `Bag`, `error.type` on failure; one event per step named by CLR type (`` QueryDbSpanDecoratorAsync`2 ``) with `paramore.darker.handlername`/`handlertype`/`is_sink`, plus `exception`. Db span `"select shop orders"`, `Client`, child of the query span; `db.system`, `db.name`, `db.operation`, `db.sql.table`. Metrics `paramore.darker.query.duration` and `db.client.operation.duration` (histograms, `s`, default bounds `[0, 5, … 10000]`, so all 8 points fell in `(0, 5]`), `paramore.darker.cache.requests` (counter, `miss`/`hit`).
- **(a)** No `AddDarkerInstrumentation()` → 0 spans, 0 metrics; `AddSource("paramore.darker")` alone → 0 (no `IAmADarkerTracer`). **Control:** with it → 6 spans, 2 metric streams.
- **(b)** `WithTracing` before `WithMetrics` → 6 spans, **0 metrics**, no warning; **control:** `WithMetrics` first → both. Metrics need the call on both builders.
- **(c)** ASP.NET Core without `AddAspNetCoreInstrumentation()` (default logging) → the request activity is unrecorded, 0 spans, 0 metrics; **control:** with it → server → query → db, 3 spans. `AlwaysOnSampler` restores the Darker spans (parent unexported); no logging providers → no request activity, spans as roots. Reproduced in a console with a `new Activity` at `ActivityTraceFlags.None` (0 spans) against `Recorded` (2).
- **(d)** Decorator not registered: `ValidatePipelines()` stops the host with `PipelineValidationException` (two `[DecoratorResolvable]`); without validation every decorated call throws `ConfigurationException`, recorded on the query span. **Control:** registered → starts, both spans.
- **(f)** ADR 0018's `Sdk.Create…Builder()` wiring beside `services.AddDarker()` → 0 spans, 0 metrics. ADR 0018's DB tag names (`db.namespace`, `db.operation.name`) are not what is emitted — upstream text, recorded in the probe, no ledger row.

### Task 4.4

Measured 2026-12-25 at `4e1aafb` against `Paramore.Darker`, `…Extensions.DependencyInjection` and `…Extensions.AspNetCore` 5.0.0 (`PackageReference` only), SDK 9.0.100, a `WebApplication` on Kestrel `127.0.0.1:0` per scenario, 19 scenarios each run twice with identical verdicts; evidence verbatim in `probe/p17-request-scope.md`. A Scoped `RequestCorrelation` (`Guid`) stands in for the `DbContext`, and a Scoped guard that throws on overlapping use stands in for its concurrency check (p12 measured a real `DbContext`).

- **Case:** `AddDarkerRequestScope()` + `HandlerLifetime = Scoped` → the handler's instance is the endpoint's, `ExecuteAsync` and `Execute` alike (SAME ×3, Production and Development). **Control:** without `AddDarkerRequestScope()` → DIFFERENT ×3. With the default `HandlerLifetime` (**`Transient`**, not Singleton as the brief had it; `DarkerOptions.cs`) → DIFFERENT and one `AdoptionDiagnostics` Warning.
- **Order.** `AddDarkerRequestScope()` after `AddDarker` still shares at runtime, with or without `ValidatePipelines()` on the chain. It matters to validation only (the snapshot): Transient + reverse + validation starts with *"found no problems"* and silently does not share, where the right order stops the host with `[InertScopeAffinity]`; with `DefaultScopeAffinity = JoinAmbient` the reverse order reports the existing provider missing. The page's "before the chain, so `ValidatePipelines()` sees it" is the measured reason; it must not say the order changes runtime behaviour.
- **Concurrency.** `JoinAmbient`: two queries under `Task.WhenAll` share the Scoped instance and one handler instance; the stand-in throws on 1 of 2. `AddDarkerRequestScope(ScopeAffinity.AlwaysNew)` → SEPARATE, no exception, validates clean. `ScopeAffinity` (`Paramore.Darker`; `AlwaysNew`, `JoinAmbient` — names as the task text) is set only at registration (`AddDarkerRequestScope(affinity)`, `AddDarkerScopeProvider<T>(affinity)`, `DarkerOptions.DefaultScopeAffinity`), read once when the processor is built: **no per-query affinity**, so `AlwaysNew` also stops a single query sharing with the endpoint.
- **Singleton handler** (set explicitly): Production → one captured instance for the app's life plus one Warning; Development → host build fails, *"Cannot consume scoped service 'RequestCorrelation' from singleton …"*; with `ValidatePipelines()` → `[InertScopeAffinity]` error plus one `[CaptiveDependency]` warning per Scoped parameter. `PipelineValidationException`'s first line counts errors only (*"failed with 1 error(s)"*) but lists warnings too (5 lines).
- No § *Defect ledger* row: no written artefact states a fact the run contradicts; the brief's default-lifetime slip is corrected in the probe.

### Task 4.5

Measured 2026-12-25 at `4bfea3c` against `Paramore.Darker` and `…Extensions.DependencyInjection` 5.0.0 with `Microsoft.Extensions.Hosting` 9.0.0 (`PackageReference` only; p6's set), SDK 9.0.100, a `Host.CreateApplicationBuilder()` console host per scenario, 14 scenarios each run twice (identical but for two elapsed times); evidence verbatim in `probe/p18-validate-pipelines.md`, wording shared with p6.

- **Where.** `ValidatePipelines(this IDarkerHandlerBuilder, bool throwOnError = true)` returns the builder; neither the call nor `Build()` throws. `PipelineValidationException` (`Paramore.Darker.PipelineValidation`) comes out of `host.StartAsync()`, from `PipelineValidationResult.ThrowIfInvalid()`, before any query.
- **(i)** `[QueryLoggingAttributeAsync(1)]` without `AddJsonQueryLogging()` → `Pipeline validation failed with 1 error(s):` / `[DecoratorResolvable] Handler 'GetOrderHandler': … uses 'QueryLoggingDecoratorAsync<,>', which is not registered. Register it with the container.` With `throwOnError: false` → the same finding logged at `Error`, category `…Extensions.DependencyInjection.DarkerValidationHostedService`, template `Pipeline validation [{RuleId}] {Source}: {Message}`; the host starts and the first query throws p6's runtime `ConfigurationException`. **(ii) Control:** `AddJsonQueryLogging()` → starts, `Pipeline validation found no problems` at `Debug`, the query runs through the decorator.
- **(iii)** An `internal` handler registered explicitly runs (`7`); with `ValidatePipelines()` → `[HandlerPublic] … is not public. Make it public, because a handler is the public facade of a module.`; with `false` → logged, runs. **Control:** the same handler `public` → clean, runs. A `public` handler nested in an `internal` class fails too (`IsVisible`); an internal handler under `AddHandlersFromAssemblies` is never registered, so no rule sees it and the query throws *"No async handler registered …"*.
- **(iv)** One exception lists every finding (`2 error(s)`, two lines); the count is errors only, warnings are listed after them (p17). `provider.ValidateAll()` returns the same findings without throwing.
- **(v)** Every failure is `PipelineValidationException` at start or `ConfigurationException` at first query; the V4 decorator exception is not among the 5.0.0 assemblies' exception types (reflection: `AmbientScopeSourceException`, `ConfigurationException`, `RoutingException`, `PipelineValidationException`). `symbolcheck` reads `contents/` only (`PAGES_DIR`; a `spec/` path exits 2, *"not a page under contents/"*); p18 does not name the identifier anyway.
- No § *Defect ledger* row: no written artefact states a fact the run contradicts.

### Task 4.6

`contents/DarkerTelemetry.md` written (189 lines against the ~150 estimate, the surplus tables and prose; five `## Step N:` headings, `## Further Reading`). **4 C# blocks, all BUILT, +4 baseline rows** (ordinals 1–4; the two `bash` install blocks are not C#). Every block compiled alone against the released 5.0.0 packages (`OpenTelemetry` 1.20.1) in a scratch project, blocks 5–6 of the page (handler and `RegisterDecorator`) also run with an in-memory exporter. Every span, tag and metric name is probe p16's as-emitted, not ADR 0018's (`db.name`/`db.operation`, not `db.namespace`/`db.operation.name`); `WithMetrics` precedes `WithTracing` in the wiring blocks against design §8.3's step order, as p16 control (b) requires. The page claims nothing about `InstrumentationOptions`, `query_body` suppression, histogram buckets beyond the measured fact, or console-exporter output. **The sample is not linked as released:** Darker#437 appears only in Further Reading, as unmerged. **`blockcheck` needed `OpenTelemetry.Exporter.Console` 1.19.1 in `refs.csproj` and `refs-v4.csproj`** (both, the drift check requires the mirror); the pin is the Brighter 10.8.2 line already used there, so the page's install block names 1.20.1, which the scratch build used, and the gate compiles at 1.19.1; the API is the same. Baseline `ref` column = `7e0b099`, the commit the blocks were measured on top of. `SUMMARY.md`: `darker/querypipeline/darkertelemetry`, 3 segments (task 4.10's entry, landed with the page so it is never an orphan).

### Task 4.7

`contents/DarkerRequestScope.md` written (123 lines against ~150; five `## Step N:` headings, `## Further Reading` linking `Darker/samples/SampleMinimalApi/`, which exists at 5.0.0). H1 *Sharing the Request Scope with Darker*, the link text task 4.11 uses. **2 C# blocks, both BUILT, +2 baseline rows** (the install block is `bash`). Each compiled alone against 5.0.0; block 1 also run with a control (ids match with `AddDarkerRequestScope()`, differ without). Corrects the brief: the default `HandlerLifetime` is **Transient**, not Singleton (probe p17). The page says registration order matters only to the snapshot `ValidatePipelines()` reads, never that it changes runtime sharing. Left out because unmeasured: EF Core's concurrency exception type, any advice beyond "a `DbContext` is not thread-safe", and anything about `AddBrighterRequestScope()` beyond the README's "independent" wording (Step 5 is prose, no block). `SUMMARY.md`: `darker/implementaqueryhandler/darkerrequestscope`, 3 segments.

## Friction ledger

*(Rows from 112. Filled by task 5.5. Split candidates recorded during the phases: `QueryPipeline.md`, 889 lines when task 2.8 was written, **912** after it (`wc -l`; Python `len(lines)` agrees) — not split in Phase 2, per task 2.8's Notes.)*

## Acceptance walk and backwards check

*(Filled by tasks 5.1–5.3.)*

---

## Defect ledger — each seeded from `design.md` § 1

Each row is a fact — *said A; measured B* — recorded before the text it concerns was changed. The *Found by*
column separates what an instrument reported from what re-derivation found.

| # | Said | Measured | Found by | State |
|---|---|---|---|---|
| 1 | Re-pin `refs.csproj` alone | `refs-v4.csproj` must mirror the Darker lines or `blockcheck --report` exits "nothing was checked" | the instrument (drift check) | open — task 1.7 |
| 2 | Phase 1 is tooling and banners only | the pin breaks 43 blocks on 9 pages (BUILT → FAILED, none elsewhere) | the instrument (`--report` diff) | open — tasks 1.10–1.19 |
| 3 | Only `using Paramore.Darker.AspNetCore` is plainly wrong | four V4 namespaces gone: `AspNetCore` 24 usings, `QueryLogging` 19, `Attributes` 9, `Decorators` 0 | the instrument (first-compile diagnostics) | open — tasks 1.10–1.18 |
| 4 | Issue #222's list of V5 changes | `IQueryProcessor.ExecuteAsync(query, queryContext = null, ct)`: positional token is `CS1503` (8 diagnostics) | the instrument | open — tasks 1.10–1.18 |
| 5 | Q3 conditional on ADR 0015 and the sample | met: `[RetryableQuery]` is `[Obsolete]` at 5.0.0; the sample uses `AddResiliencePipelines` | re-derivation (source read) | **closed by task 2.9**: `QueryPipelinePolicies.md` teaches `[UseResiliencePipelineAttributeAsync]` with `AddDefaultResiliencePipelines()`/`AddResiliencePipelines(registry)` first, and the `[RetryableQuery]`/`AddPolicies` path under a ❌ obsolete section citing both `[Obsolete]` messages (§ Phase notes `### Task 2.9`) |
| 6 | No dead exception names mentioned | `MissingHandlerException`, `MissingHandlerDecoratorException` dead at 5.0.0 and `origin/master`, once each in `DarkerBasicConfiguration.md:409`, `QueryPipeline.md:718` | the instrument (`--verify-list` probe) | **closed by tasks 2.7, 2.8, 2.13**: both pages repaired; both names are `darker` rows of `tools/symbolwatch.tsv`, `DEAD 0 at 5.0.0, 0 at origin/master` (§ Phase notes `### Task 2.13`) |
| 7 | Q8 open | nine packages restore with 0 warnings; control `Paramore.Darker.Policies 5.0.0` fails NU1102 | re-derivation (probe P2) | closed — task 1.6 |
| 8 | Q7 open | no false positives; `origin/master` equals local `master` equals `9d51a02` | re-derivation (probe P3) | closed — task 1.8 |
| 9 | Phase 1 adds watchlist rows | the corpus holds two of the dead names, so the gate fails until the pages are repaired | re-derivation | **closed by task 2.13**: the rows landed after 2.7 and 2.8 removed the two hits; the gate reads `No watchlisted symbols found (29 entries, …)` |
| 10 | Five new pages nest under *Darker Basic Configuration* | that page has 1 child; the pages each feature elaborates have 2–5 | re-derivation | closed — `design.md` § 6; tasks 3.10, 4.10 |
| 11 | Issue #222: Newtonsoft and `JsonSerializerSettings` are a docs repair | no Darker page mentions either (hits are `QuartzScheduler`, `Routing`, `ImplementingExternalBus`) | re-derivation (`grep -rlE`) | closed — no repair needed |
| 12 | "Brighter's 67 packages" | 79 `Paramore.Brighter*` references | re-derivation (`grep -c`) | closed — requirements corrected |
| 13 | `optioncheck` rises with Reference sections | `DarkerConfigurationReference.md` has 0 table rows and `optioncheck` is pinned to Brighter's packages | re-derivation | **closed by task 3.2** (probe p5): it does not rise — a marked Darker table is counted and fails `THE TYPE IS GONE` whatever its rows say (no Darker package in `optioncheck.csproj`), an unmarked one is skipped, so tasks 3.9 and 4.9 use prose lists and `optioncheck` stays 0 / 59 / 538 (§ Phase notes `### Task 3.2`) |
| 14 | `PROMPT.md`: "`refs-v4` becomes a V5 pin?" | `refs-v4` is the AWS V4 twin; Darker has one pin | re-derivation | closed — task 1.7 mirrors |
| 15 | Design § 4: `QueryPipeline.md` is Explanation, `ShowMeTheCode.md` Tutorial/How-to | both banners say **How-to** | re-derivation (`grep -m1` of each banner) | closed — `design.md` corrected |
| 16 | Design § 12: "~45 `SCAFFOLD RULE` lines" | 57 in the V5 scratch report, 0 in the unmodified report | re-derivation | closed — `design.md` corrected |
| 17 | AC9 (approved text, left standing): `git diff -U0 tools/blockcheck/baseline.tsv \| grep '^[+-]' \| grep -vi darker \| wc -l` is 0 | with one changed row it prints 4, because the `---`/`+++` headers match and the baseline's rows carry the page path (`contents/QueryPipeline.md`), so 19 of the 23 Darker pages have no `darker` in the row | the review (ran the instrument with a planted row) | closed — task 1.19 uses a corrected instrument, red-proofed two-way: 0 for a changed Darker-page row, 2 for a changed non-Darker row |
| 18 | `design.md` § 4: `ShowMeTheCode.md` has 2 C# blocks (`grep -c '^```csharp'`) | 6: four fences are written with a space (` ``` csharp`), which `blockcheck` and `pagelint` read and the strict grep does not; 25 pages use that form (`grep -lE '^``` +csharp' contents/*.md \| wc -l`) | re-derivation (`blockcheck --report` row count of the page, two methods) | open — a count by `grep -c '^```csharp'` undercounts; counts of blocks in this spec use `blockcheck` ordinals |
| 19 | `CLAUDE.md` § *Page banner*: "**Applies to** is required — `Brighter V10`, `Darker V10`, or `Brighter and Darker V10`", and the worked example `CQRSWithBrighterAndDarker.md` → `Applies to **Brighter and Darker V10**` | the closed vocabulary (`grep '^APPLIES_TO' tools/pagelint.py`) holds neither `Darker V10` nor `Brighter and Darker V10`; the page's banner reads `Brighter V10 and Darker V4` (`grep -m1 '^> \*\*' contents/CQRSWithBrighterAndDarker.md`), V5 after task 1.9 | re-derivation (reading the section for task 1.5) | closed — task 1.5 |
| 20 | `tools/blockcheck/refs/refs.csproj` comment (and `design.md` § 3, task 1.3 of its table): the Darker pin is "what 42 pages of Darker documentation is written against", restoring "alongside Brighter's 67" | **28** pages name Darker (`grep -liE darker contents/*.md \| wc -l` → 28; a Python `re.search('darker', …, re.I)` over `contents/*.md` → 28; `git grep -liE darker 0860a3c -- 'contents/*.md' \| wc -l` → 28 at the last close too); **79** `Paramore.Brighter` references (`grep -cE 'PackageReference Include="Paramore\.Brighter' tools/blockcheck/refs/refs.csproj` → 79, as row 12) | re-derivation (task 1.6) | closed — task 1.6 rewrote the comment |
| 21 | Task 1.8 Output (approved text, left standing): with the ref list at `4.1.1`, `--verify-list` reports `MissingHandlerException` **`LIVE`** | **`WITHDRAWN`** — `2 at 4.1.1, 0 at origin/master`. `LIVE` needs the name at both refs, and `origin/master` lacks it (`git -C ../Darker grep -lwF MissingHandlerException origin/master -- 'src/*.cs' \| wc -l` → 0; `verdict()` in `tools/symbolcheck.py`). Either non-`DEAD` verdict is the known-absent case: the row fails the gate | the instrument (task 1.8 red-proof) | closed — task 1.8 records `WITHDRAWN` |
| 22 | Task 1.4 Output: after the `APPLIES_TO` bump no `Darker V4` remains in `tools/` | `tools/pagelint.py:783`, a comment naming the vocabulary (`` `Darker V4`, `Brighter V10 and Darker V4` ``), was missed: `grep -rnE 'Darker V4' tools/` printed 1 | the instrument (task 1.4) | closed — task 1.9 rewrote the comment to V5 |
| 23 | Task 1.19 Output (approved text, left standing): `blockcheck --report` ends `997 blocks: 893 BUILT, 75 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE` | **`1005 blocks: 893 BUILT, 83 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`**, `0 findings`: non-programme PR #229 added 8 blocks that fail and carry no row (`OutboxMaxAge.md` 3, `OutboxNotifications.md` 4, `AzureBlobArchiveProvider.md` 1), measured at the base `327d023` by task 1.2 and again at `c36500a` (`--report`; `cut -f1` of its verdicts file) | the instrument (`--report`) | closed — task 1.19 states its Output against 1005 / 83 (obligation 16) |
| 24 | `design.md` § 3 (row 1.8) and `requirements.md`: `verdicts.tsv` is re-derived with the tool, beside `baseline.tsv` | `tools/blockcheck/verdicts.tsv` is spec 016 phase 2's committed corpus run — 985 rows, 68 BUILT, 917 FAILED, at `e766dd5` and never rewritten (`git log --oneline e766dd5..HEAD -- tools/blockcheck/verdicts.tsv \| wc -l` → 0) — and nothing reads it (`grep -rln 'verdicts\.tsv' tools/ .github/ CLAUDE.md` → nothing). Re-derived, it would move rows on non-Darker pages and fail task 1.19's own Output instrument | re-derivation (task 1.19) | closed — left as the historical record it is; only `baseline.tsv` is the gate's |
| 25 | Task 1.20 Notes (approved text, left standing): `urlmap --verify` is expected `161 agree` | **`predicted 163, published 163, 163 agree`** (`python3 tools/urlmap.py --verify` at `ff8b0f8`); 163 at the base `327d023` too (§ *Phase 1 opening*), the two pages #229 added. The Note carries `design.md` § 10's figure at `0860a3c`, not the phase-opening count obligation 16 makes the base | the instrument (`urlmap --verify`) | closed — the § *Phase 1 prediction* row was already stated against 163; task 1.20 measures 163 |
| 26 | Task 1.20 Output (approved text, left standing): a block with `using Paramore.Darker.AspNetCore;` on a temporary page "makes `blockcheck --report` report a finding" | **`0 findings`**, exit 0: the block is `FAILED` (`CS0234` on `'AspNetCore'`) and has no baseline row, and a failing block with no row is debt, not a finding (`tools/README.md` § *What each gate actually checks*). The finding is the known-absent case's: the V5 `using` builds, and a BUILT block with no row is `1 findings`, exit 1 | the instrument (task 1.20 red-proof) | closed — task 1.20 records the verdict and diagnostic both ways |
| 27 | `tools/README.md` gate rows 1, 2, 3, 7, 8: `170 files`, `162 pages`, `161 pages`, `161 predicted = 161 published`, `161 pages` | **174** files, **164** pages, **163** pages, **163 = 163**, **163** pages (each gate at `ff8b0f8`; equal at the base `327d023`, § *Phase 1 opening*): non-programme PR #229 added pages and did not move the rows. Phase 1 moved none of these gates | re-derivation (task 1.20) | closed — the maintainer assigned it to the Phase 1 PR (2026-12-20); the five rows now read 174 files / 164 pages / 163 / 163 = 163 / 163 pages, each re-run at the fixing commit |
| 28 | Task 2.1 Notes (approved text, left standing): "the unfixed `dotnet add package` lines are the AC3 baseline (30 lines today)" | **9** lines at `a898bb1` (`grep -rnE` of AC3's pattern over `contents/` \| `wc -l` → 9; the three alternatives counted apart → 3 + 3 + 3). 30 is the count at `327d023` (`git grep -nE '<AC3 pattern>' 327d023 -- contents \| wc -l` → 30): 24 `using Paramore.Darker.AspNetCore` + 6 install lines. Phase 1's repairs removed 21 of the 24 `using` lines; the 3 left sit in blocks with no baseline row. Only 3 of the 9 are `dotnet add package` lines | re-derivation (task 2.1) | closed — § *Phase 2 counts* states the AC3 baseline as 9; task 2.15 reads against it |
| 29 | `design.md` § 1 D5 and § 3 item 2.9: "16 blocks name `RetryableQuery`" (`grep -c RetryableQuery` of the scratch report) | **19** C# blocks, at `a898bb1` and at `327d023` alike (a `pagelint.Page` read of C# fences; `blockcheck --stage` and `grep -l RetryableQuery` of the staged `.cs` files — the same 19 ordinals both ways), on 6 pages: `QueryPipeline` 13, `CQRSWithBrighterAndDarker` 2, `DarkerAndBrighterPipelines` 1, `ImplementAQueryHandler` 1, `QueryPatterns` 1, `ShowMeTheCode` 1; plus one `text` fence on `QueryPipeline.md` | re-derivation (task 2.1) | closed — tasks 2.8 and 2.9 worked from the 19 listed in § *Phase 2 counts* (see `### Task 2.8` and `### Task 2.9` for the before/after counts) |
| 30 | The corpus, `design.md` § 5.1 (`[RetryableQuery(step)]` → `[UseResiliencePipeline(step, "name")]`) and tasks 2.8–2.9 ("use `[UseResiliencePipeline]`"): a sync Darker attribute decorates `ExecuteAsync` | at 5.0.0 the attribute hierarchies are split (ADR 0008) and an async handler carrying a sync attribute throws `ConfigurationException` "Async handler has sync attribute(s) on ExecuteAsync" on its first execution; the async control `[QueryLoggingAttributeAsync(1)]` runs (probe p19 (a)). It compiles, so `blockcheck` calls it `BUILT`, and `pagelint` rule 8 reads only `HandleAsync` against Brighter's `PAIRED`. **43** attribute lines sit on `ExecuteAsync` (a fence read of C# blocks; an `awk` over every page, attribute lines followed by the method line — both 43; 1 more is on a sync `Execute`, correctly): `QueryPipeline` 31, `CQRSWithBrighterAndDarker` 4, `DarkerAndBrighterPipelines` 2, `ImplementAQueryHandler` 2, `QueryPatterns` 2, `ShowMeTheCode` 2. No page uses a Darker async form (`grep -rnE '\[(CacheableQuery\|FallbackPolicy\|QueryDbSpan\|QueryLogging\|RetryableQuery\|UseResiliencePipeline\|ValidateQuery)AttributeAsync\(' contents/ \| wc -l` → 0). The async forms are spelled `[<Name>AttributeAsync]` | re-derivation (task 2.2 reading; run with a control) | **closed by task 2.6a**: all 43 lines are `<Name>AttributeAsync` (0 sync on `ExecuteAsync` by both methods, none exempt); a repaired block runs and its unrepaired form throws (§ Phase notes `### Task 2.6a`). 2.8 and 2.9 edit prose around already-async attributes |
| 31 | `design.md` § 8.1 (opening sentence and Step 3) and § 8.3 (Step 4): `[CacheableQueryAsync]`, `[QueryDbSpanAsync]` | `CS0246` for both: the classes are `CacheableQueryAttributeAsync` and `QueryDbSpanAttributeAsync`, and C# looks up only `X` and `XAttribute`; `[CacheableQueryAttributeAsync(1, 300)]` builds (probe p19 (c)). All seven async handler attributes at 5.0.0 follow `<Name>AttributeAsync` | re-derivation (task 2.2; run with a control) | **closed by task 2.6a**: `design.md` §§ 8.1 and 8.3 name `CacheableQueryAttributeAsync` and `QueryDbSpanAttributeAsync`, § 5.1 `UseResiliencePipelineAttributeAsync`, each compiled against 5.0.0 (§ Phase notes `### Task 2.6a`); tasks 3.7 and 4.6 inherit the right names |
| 32 | `CQRSWithBrighterAndDarker.md:476`: `_queryProcessor.ExecuteAsync(query, cancellationToken)` | `CS1503` at 5.0.0, argument 2 binds to `IQueryContext queryContext`; `cancellationToken:` by name builds (probe p19 (b)). Not among the 43: block 6 has never had a baseline row (`327d023`, `94e1117`, `HEAD`), and `--explain` stops at three `CS0246` on undeclared types before overload resolution (§ *Phase 2 read*) | re-derivation (task 2.2; compiled with a control) | **closed by task 2.12a**: `CQRSWithBrighterAndDarker.md:480` passes `cancellationToken:` by name; block 6 compiled with stubs for its three undeclared types → 0 errors, the positional control → `CS1503` on `IQueryContext`. In `blockcheck` it stays FAILED on those three `CS0246` (the page has no scaffold unit) (§ Phase notes `### Task 2.12a`) |
| 33 | § *Phase 2 counts*: the `using` lines for the two gone namespaces are "FAILED debt the pin did not turn red"; tasks 2.3–2.12 name no owner | **7** lines in 6 blocks with no baseline row: `using Paramore.Darker.AspNetCore;` at `CQRSWithBrighterAndDarker.md:393`, `ImplementAQueryHandler.md:441`, `QueryHandlerDependencies.md:97` (the 3 AC3 `using` lines) and `using Paramore.Darker.QueryLogging;` at `CQRSWithBrighterAndDarker.md:250, 395, 880`, `ImplementAQueryHandler.md:167` (`grep -nE 'using Paramore\.Darker\.(AspNetCore\|QueryLogging\|Attributes\|Decorators);' contents/*.md` → 7; § *Phase 2 counts*' Python read → 3 + 4). Blocks: `CQRSWithBrighterAndDarker` 4, 5, 11; `ImplementAQueryHandler` 6, 14; `QueryHandlerDependencies` 3 | re-derivation (task 2.2) | **closed by task 2.12a**: all 7 lines replaced by the namespace the compiler resolves (`Logging.Attributes`, `Policies.Attributes`, `Extensions.DependencyInjection`); 0 left anywhere (`grep -nE` → 0; a Python line read → 0). `QueryHandlerDependencies` 3 now BUILT (+1 baseline row); the other 5 blocks stay FAILED on undeclared types only (§ Phase notes `### Task 2.12a`) |
| 34 | `CQRSWithBrighterAndDarker.md:417–418` ("Match DbContext lifetime for EF Core"), `QueryHandlerDependencies.md:52–54, 93–104`: a Scoped `QueryProcessor` gives a handler the request's `DbContext` | the 5.0.0 `README.md`: "A Scoped `QueryProcessor` gets a sibling scope, so it does **not** share the request's `DbContext`"; to share it, Scoped handlers and `AddDarkerRequestScope()`. At 4.1.1 the handler factory resolved from the provider that built the processor (`git show 4.1.1:src/Paramore.Darker.AspNetCore/ServiceProviderHandlerFactory.cs`); at 5.0.0 each query gets a child scope (ADR 0014). The setting stands at 6 sites (`grep -n QueryProcessorLifetime contents/*.md`): the two above, `DarkerBasicConfiguration.md:369, 418`, `DarkerConfigurationReference.md:40`, `EFCoreQueryIntegration.md:133` | re-derivation (task 2.2; source and tag README read — behavioural, so run by task 2.12's probe p12 with its control) | closed — **task 2.12 closed** `QueryHandlerDependencies.md` (52–54, 93–104) and `EFCoreQueryIntegration.md` (121–138), run in `probe/p12-lifetimes.md` with the control (§ Phase notes `### Task 2.12`); `CQRSWithBrighterAndDarker.md:418`, `DarkerBasicConfiguration.md:374, 423` (369, 418 before task 2.7) and `DarkerConfigurationReference.md:40` remain, owned by **task 2.12a**, using p12. **Closed by task 2.12a**: each says the handler gets its own `DbContext` whatever the processor lifetime and links the EF Core section (row 39 for the converse claim; § Phase notes `### Task 2.12a`) |
| 35 | `CQRSWithBrighterAndDarker.md:216–240`, *What Darker Provides*: "No business logic or validation (queries should be dumb)" (227); resilience is "logging, retry, and circuit breakers … Polly" | 5.0.0 ships query validation (`Paramore.Darker.Validation`, `[ValidateQuery]`, ADR 0020), resilience pipelines (ADR 0015), caching, streaming, telemetry and startup pipeline validation (`design.md` § 5.4); the list names none of them. Lines 330 and 954 ("no validation in query handlers") stay true — 5.0.0 validates in a decorator, not the handler | re-derivation (task 2.2) | **closed by task 2.12a**: line 227 sends validation to a decorator and links `QueryObjectValidation.md`; the resilience bullet names resilience pipelines and links `QueryPipelinePolicies.md`; a new *Also in Darker V5* bullet names caching, streaming, telemetry and `ValidatePipelines()` without links (no Darker page for them yet; obligation 11) |
| 36 | `Glossary.md:73` ("Common decorators include `QueryLogging`, `RetryableQuery`, and `FallbackPolicy`"), `DarkerAndBrighterPipelines.md:56` ("QueryLogging, RetryableQuery, FallbackPolicy") | `RetryableQueryAttribute` is `[Obsolete("Use UseResiliencePipelineAttribute instead. RetryableQueryAttribute will be removed in V6.")]` at 5.0.0. These are 2 of the 16 prose lines in § *Phase 2 counts*; the 14 others are on `QueryPipeline.md` and `QueryPipelinePolicies.md` (tasks 2.8, 2.9) | re-derivation (task 2.2) | **closed by task 2.12a** for its 2 lines: both name `UseResiliencePipeline` and say `RetryableQuery` still retries in V5 but is obsolete (probe p9) (the 14 other lines by 2.8 and 2.9: `QueryPipeline.md`'s 11 closed by 2.8, `QueryPipelinePolicies.md`'s 3 by 2.9) |
| 37 | `QueryResultTypes.md:102`: "`IEnumerable` (for streaming scenarios)" | 5.0.0 streams through `IStreamQuery<TResult>`, `StreamQueryHandler<TQuery,TResult>` and `IQueryProcessor.ExecuteStream`, returning `IAsyncEnumerable<TResult>` (ADR 0019; `git show 5.0.0:src/Paramore.Darker/IQueryProcessor.cs`); an `IQuery<IEnumerable<T>>` goes through `ExecuteAsync` like any other result | re-derivation (task 2.2) | closed 2026-12-24 — task 3.11 corrected the `QueryResultTypes.md` comment (the `IEnumerable` line now says it is still returned whole and points at `IStreamQuery` and `ExecuteStream`) and linked the streaming page from Further Reading; probe p15 (f) confirms `IQuery<IEnumerable<T>>` goes through `ExecuteAsync` |
| 38 | `QueryPipeline.md:266` ("The FallbackPolicy decorator is available when you add policies to Darker") and block C# 6's `.AddDefaultPolicies();  // Includes fallback support` | `AddDarker()` registers `FallbackPolicyDecorator<,>` and `FallbackPolicyDecoratorAsync<,>` itself (`RegisterDefaultDecorators()`, `git -C ../Darker show 5.0.0:src/Paramore.Darker.Extensions.DependencyInjection/ServiceCollectionDecoratorRegistry.cs`, called from `ServiceCollectionExtensions.cs:27`); `AddPolicies`/`AddDefaultPolicies` register only the two retry decorators (`QueryProcessorBuilderExtensions.cs`). Run against the 5.0.0 packages: `[FallbackPolicyAttributeAsync(1)]` with `AddDarker().AddHandlersFromAssemblies(…).AddJsonQueryLogging()` and **no** policy or pipeline registration, the handler always throwing → `RESULT: Unknown — attempts: 1` (the fallback); **control**, the same registration and handler without the attribute → `THREW System.TimeoutException — attempts: 1`. The same default registration stands at 4.1.1 (`src/Paramore.Darker.AspNetCore/ServiceCollectionDecoratorRegistry.cs:26`), so the claim was never true | re-derivation (task 2.8, source read; run with a control) | **closed by task 2.8**: the sentence says `AddDarker()` registers the fallback decorator, and block C# 6 registers the resilience pipelines block C# 7's retry names (§ Phase notes `### Task 2.8`) |
| 39 | `DarkerBasicConfiguration.md:354, 382, 422–423` and `DarkerConfigurationReference.md:16, 27, 29, 45`: without a Scoped `QueryProcessor` the singleton processor resolves handlers "from the root provider", so in Development the first query throws `InvalidOperationException` (*"Cannot resolve … from root provider because it requires scoped service"*) and elsewhere every query shares one `DbContext`; a Scoped processor is "Required for EF Core" | false at 5.0.0. Run against the released packages (p12's program, environment switched by `P12ENV`, `<scratch>/p12dev/run-dev.txt`): **Development**, Singleton processor, Transient handler → `200`, handler's `DbContext` DIFFERENT from the endpoint's, disposed after the query, `/pair` SEPARATE — no exception, no sharing; Scoped processor the same. **Control**, Development, `HandlerLifetime = Singleton` → host fails to build, `AggregateException` wrapping `InvalidOperationException` *"Cannot consume scoped service 'AppDbContext' from singleton 'WhichDbContextSyncHandler'"*; Production, Singleton handler → one `DbContext` for all four requests (p12 R10). The symptoms belong to a Singleton **handler**, not to the processor lifetime | re-derivation (task 2.12a, reading row 34's sites; run with a control) | **closed by task 2.12a**: the four sentences say each query's handler gets its own `DbContext` whatever the processor lifetime, and the troubleshooting bullet names `HandlerLifetime = Singleton` as the cause (§ Phase notes `### Task 2.12a`) |
| 40 | Obligation 9: "`master` of `../Darker` is 42 commits past the release (`git -C ../Darker rev-list --count 5.0.0..HEAD`)"; `PROMPT.md` (sessions after probes 2.3–2.6): "`../Darker` is now 66 commits past 5.0.0, not 42 — task 2.14 must re-derive" | the command prints **66**, because the local `HEAD` is `feature/435-pin_test_logging` (`a0be430`), 24 commits past `origin/master` (`rev-list --count origin/master..HEAD` → 24, `HEAD..origin/master` → 0). `master` is **42** past the tag: `git -C ../Darker rev-list --count 5.0.0..origin/master` → 42, `git -C ../Darker log --oneline 5.0.0..origin/master \| wc -l` → 42; `origin/master` = `9d51a02`, which is also what `symbolcheck` reads (`PRODUCT_REFS['darker']`). The 42 was right; the command beside it, and the 66 derived from it, measure the checkout, not `master` | re-derivation (task 2.14, two methods) | closed — obligation 9, `README.md` and `requirements.md` now read `5.0.0..origin/master` (the three places that carried `..HEAD`); task 2.14 uses `origin/master` throughout (`probe/p13-post-release.md`) |
| 41 | `tools/pagelint.py:557` (rule 8's header): "PAIRED names Brighter attributes only, and Darker 4.1.1 has no async twins, so a Darker page cannot hit" | Darker 5.0.0 has nine twins: `git -C ../Darker grep -hE 'class [A-Za-z]+Attribute' 5.0.0 -- src` → `CacheableQuery`, `FallbackPolicy`, `QueryDbSpan`, `QueryHandler`, `QueryLogging`, `RetryableQuery`, `UseResiliencePipeline`, `ValidateQuery` each with an `…AttributeAsync` class (4.1.1: four classes, no twin). The conclusion holds for another reason: `scan()` decides kind only from `Handle(` / `HandleAsync`, and a Darker handler's methods are `Execute` / `ExecuteAsync`; and `<Name>AttributeAsync(` never matches `<Name>(Async)?\(`. Run: `scan()` on `[UseResiliencePipeline(1, "x")]` + `[FallbackPolicy(2)]` above `ExecuteAsync` → `[]`; on `[UseResiliencePipelineAttributeAsync(…)]` + `[FallbackPolicyAttributeAsync(2)]` above `Execute(` → `[]`; control, `[UseResiliencePipeline(1, "x")]` above `HandleAsync` → `[(1, 'UseResiliencePipeline', 'async')]`. So `PAIRED` also names two Darker attributes (`FallbackPolicy`, `UseResiliencePipeline`), and rule 8 does not see row 30's Darker mismatch | re-derivation (task 2.15, AC6 residue read) | closed — the comment now gives the reason that holds (comment only; `pagelint` 0 errors / 88 warnings, `--plant` 9 of 9, unmoved) |
| 42 | Task 3.7 Output (approved text, left standing): "`description:` front matter from `python3 tools/pagelint.py --fix`" | the project permission file refuses it: `.claude/settings.json:20–21` `deny` holds `Bash(python3 tools/pagelint.py --fix*)` and `Bash(python3 tools/pagelint.py --changed * --fix*)`, and a `deny` outranks the `allow` entries for the same commands in `.claude/settings.local.json:122–123`. `design.md` § 9 P4 records the refusal; task 2.10 (`7da921f`) wrote its page's front matter by hand, which rule 7 (`DESCRIPTION MISMATCH`) then checked. Obligation 4: a refused command is asked for, never worked around | re-derivation (task 3.1, reading the inputs of the tasks the prediction rests on) | closed 2026-12-22 — the maintainer lifted the two `deny` rules in `.claude/settings.json` and added `allow` rules for the same two command forms (`--fix*`, `--changed * --fix*`), so tasks 3.7 and 3.8 run `pagelint --fix` as written |
| 43 | `design.md` § 5.4 (Caching row) lists `CacheTagHelper` among the names "resolved (all **live**)", and § 8.1 Step 5 (`## Step 5: Evict a Cache Entry by Tag`) gives its content as "`CacheableQueryAttribute.CacheTag` in the context `Bag`; `CacheTagHelper`" | `git -C ../Darker show 5.0.0:src/Paramore.Darker.Caching/CacheTagHelper.cs` → `internal static class CacheTagHelper` — it exists, and no reader can name it; it only reads `Bag[CacheTag]` inside the decorator. The eviction call a reader makes is `HybridCache.RemoveByTagAsync(string)` (namespace `Microsoft.Extensions.Caching.Hybrid`, from `Microsoft.Extensions.Caching.Hybrid 10.11.0`, which `Paramore.Darker.Caching` brings) — named in the package README § *Tag-based eviction* and absent from § 8.1. Run (probe p14 (c)): the tagged entry is evicted, an untagged entry and an `int`-tagged entry survive (control), a wrong tag evicts nothing; and the tag binds only on the populating call | re-derivation (task 3.5; run with a control) | closed — corrected in design.md by task 3.7; page Steps 5 and 6 say what p14 ran |
| 44 | `design.md` § 8.1 Step 6 (`## Step 6: Confirm a Cache Hit`): "hit/miss counters; `CacheOutcome`" (source "ADR 0021/0018") | `CacheOutcome` is a public enum that no API returns: the decorator converts it to the span attribute `paramore.darker.cache.outcome` = `"hit"`/`"miss"` on `Context.Span` (`CacheableQueryDecoratorAsync.cs`, ADR 0021 Implementation Approach step 4), and a span exists only when an `IAmADarkerTracer` is registered. Run (probe p14 (g)): with `new DarkerTracer()` registered and an `ActivityListener` on `"paramore.darker"` → `miss` then `hit`; control, no tracer → no spans, no outcome. The counters are `paramore.darker.cache.requests` from `Paramore.Darker.Extensions.Diagnostics`' `AddDarkerInstrumentation` — Phase 4's page, which a Phase 3 page may not link (obligation 11) | re-derivation (task 3.5; run with a control) | closed — corrected in design.md by task 3.7; page Steps 5 and 6 say what p14 ran |
| 45 | `design.md` § 8.2 Step 5 (`## Step 5: Decorate a Stream`): "`[StreamQueryLogging]`, `[UseResiliencePipelineStream]`; the pipeline lives until enumeration ends", and its *Run, with controls* line "cancellation stops enumeration" | three things the run contradicts or the outline omits (probe p15). **Registration:** no package call registers either stream decorator (`git -C ../Darker grep -n 'StreamQueryLoggingDecorator\|UseResiliencePipelineStreamHandler' 5.0.0 -- src` → only their own and their attributes' files; `AddDefaultResiliencePipelines()` registers the sync and async resilience decorators only). With the attributes alone the first `MoveNextAsync` throws ``ConfigurationException: Stream decorator could not be created for type: …StreamQueryLoggingDecorator`2[…]. Ensure it is registered in the decorator registry.`` (c1.0, c2.0); with `RegisterDecorator(typeof(StreamQueryLoggingDecorator<,>))` / `RegisterDecorator(typeof(UseResiliencePipelineStreamHandler<,>))` they apply (c1.1, c2.1); `ValidatePipelines()` reports the omission as `DecoratorResolvable` (d6, d7; control d8 → 0). **Resilience scope:** the resilience pipeline does not live until enumeration ends — it covers establishment and the first item: a failure before item 1 is retried (3 attempts, c2.1), a failure after item 1 is not (1 attempt, c2.4); the decorator chain is what lives until enumeration ends. **Cancellation:** it stops enumeration only because the handler passes its token on — `ExecuteStream` does not check it between items, and a handler that ignores its token delivered all 6 items after the token was cancelled at item 2 (b4; control b2 → `TaskCanceledException` at `MoveNextAsync #3`) | re-derivation (task 3.6; run with controls) | closed — corrected in design.md by task 3.8 (§ 5.4 Streaming row, § 8.2 outline and *Run* line); page Step 5 teaches `RegisterDecorator` for each stream decorator and "a failure before the first item is retried", Step 2 has the handler pass its token on, as p15 ran |
| 46 | § 6 **Branch:** line (approved text): Phase 4's branch is `spec/020-phase-4-darker-remaining` | the branch cut from `7618bd9` is `spec/020-phase-4-telemetry-request-scope` (`git branch --show-current`; § *Phase 3 close* names it too); `git ls-remote --heads origin 'spec/020-phase-4*'` and `git branch --list 'spec/020-phase-4*'` show no `…-darker-remaining` | re-derivation (task 4.1) | closed by task 4.1 — the **Branch:** line names the real branch |
| 47 | `tools/README.md` row 7: `--verify` reads **163 predicted = 163 published** | **`predicted 165, published 165, 165 agree`**, exit 0, at `04cce2c` (`python3 tools/urlmap.py --verify`; `python3 tools/urlmap.py \| wc -l` → 165 predicted): GitBook published the Phase 3 merge `7618bd9`, and § *Task 3.13* had left the row for that moment | the instrument (`urlmap --verify`, task 4.1) | closed by task 4.1 — row 7 reads `165 predicted = 165 published` at `7618bd9`, in the same commit |
| 48 | `design.md` § 10 (After Phase 4): `--verify` "disagrees by 5 until published"; task 4.15 Output (approved text, left standing): "disagreeing by exactly the pages added in Phases 3 and 4 (5)"; task 4.16 Output: "`agree` at task 4.1's recorded count plus 5" | the two Phase 3 paths are published at the opening (row 47), so Phase 4's merge disagrees by **3**, and after publish agrees at **168** = 165 + 3; "165 + 5" would be 170, a number no tree produces | re-derivation (task 4.1) | closed — § *Phase 4 prediction* states `--verify` against the opening's 165: predicted 168, disagreeing by 3 until publish, then 168 agree; tasks 4.15 and 4.16 read against it |
| 49 | Task 4.9 Output (approved text, left standing): after its three sections `DarkerConfigurationReference.md` "has five unique qualified `##` headings plus *Further Reading*"; `design.md` § 3, Phase 4: "two Reference sections" | **3** qualified `##` today (`grep -n '^## '` → *Query Processor Lifetime*, *Handler Registration Strategies*, *Caching Options*, then *Further Reading*; Python `re.findall` → 4 `##` lines), so three more make **6** qualified plus *Further Reading* (`grep -c '^## '` → 7). § 8.6 and task 4.9 both name three Phase 4 sections; § 3's "two" (and its Phase 3 "two", where task 3.9 wrote one) predate the split | re-derivation (task 4.1) | closed — § *Phase 4 counts* states the target as 6 + *Further Reading*; task 4.9 reads against it |
| 50 | Task 4.13 Output (approved text, left standing): the four Brighter pages' diff "shows only *Further Reading* hunks" | `UsingTheContextBag.md` has no *Further Reading*: its navigation heading is `## Related Documentation` (line 524; `grep -nE '^## (Further Reading\|Related Documentation\|See Also\|Next Steps\|References)$'`, and its tail read). The other three have `## Further Reading` (587, 402, 808) | re-derivation (task 4.1) | closed — § *Phase 4 counts* records it; task 4.13's hunk on that page is under *Related Documentation*, which stays unrenamed (obligation 12) |
| 51 | § *Phase 3 counts*, `SUMMARY.md` § *Darker* row: at `8e33778`, "**5** top-level entries, **14** nested" | **12** nested at `8e33778` (`git show 8e33778:SUMMARY.md`, an `awk` over the section counting indent-1 `* [` → 12; the 14 at `04cce2c` less the 2 Phase 3 entries → 12); **14** is the count after Phase 3 (the same `awk` at `04cce2c` → 14; `python3 tools/urlmap.py \| grep -c '^darker/'` → 19, less 5 top-level). The prediction did not rest on it: Phase 3 asserted width and depth, which were right | re-derivation (task 4.1, two methods) | closed — § *Phase 4 counts* states 14 at the opening and 17 after |
