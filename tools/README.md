# The gates

Nine commands check this repository. This file is what they are, what each one checks, and the
number each prints when nothing is wrong — so that a command, a pull request or a person can
**cite** the expected figure instead of pasting a copy of it that starts going stale the day it
is written.

That is the whole reason this file is committed. `optioncheck` exists because a number pasted
into a page drifts from the type it describes; a number pasted into nine command files drifts the
same way, and nothing would be checking it.

> **Every number below carries the ref it was measured at. A number without a ref is not a fact.**

## Scope — what lives here, and what stays in `PROMPT.md`

Only what a command cites moved here. The board, the branch tips, the CI flake census and the
open-question log stay in `PROMPT.md`, which stays untracked. If you find yourself reaching into
`PROMPT.md` from a command file, the thing you reached for either belongs in this file or should
not be in a command.

## The nine gates at `412fd34`

`412fd34` is `master` as of 2026-09-13 — spec 014 phase 4, PR #161. Re-derive these before
quoting them; the command is in the row so that you can.

**`linkcheck`'s file count moves whenever a file lands anywhere it walks, not only under
`contents/`.** It read 164 at `fc77c42`; this file made it 165, because `tools/` is inside the
walk; and `bugfixes/0001-unmapped-type-guidance/bugfix.md` made it 166 at `94ad0ed`. Each number is
true at its ref, which is what the refs are for.

**Two rows carry a second ref, `3be2a78` — spec 015 phase 4, the triage repairs.** `symbolcheck`
went from 5 watchlist entries to **22** when the triage's seventeen confirmed-dead names were
listed, and from 1 silenced site to **3** when two of them were kept on purpose behind visible
opt-outs. `pagelint`'s warning count **fell**, 757 → **744**, because thirteen repaired C# blocks
gained the `using` directives rule 6 asks for; two more declared their omission with `// ...`,
which is honest and still counted. The other six rows are unmoved at both refs.

**Row 9 is spec 016's and carries its own ref, `1e1944d`**, because it did not exist at the other
two. **Rows 2 and 9 moved again at `b941837`, spec 016 phase 4, the claim repairs:** splitting four
two-snippet fences made **4 more blocks** and **4 more skips**, the repairs brought **9 blocks** into
the baseline, and `pagelint` fell 744 → **743** — a net figure, of blocks created by the splits
and blocks the repairs gave `using` directives, not one block's fix. It is the only gate that compiles C#, and the only one whose expected figure is **set by a
committed file** rather than by the corpus alone: `tools/blockcheck/baseline.tsv` lists the blocks
required to build, and the figure moves when that file does.

**Row 9's scope widened at `23aa74f`, spec 017 phase 1, and its figure did not move.** The pin in
`tools/blockcheck/refs/refs.csproj` grew from 71 packages to **95** — **538 reference assemblies** —
so that the scheduler, Entity Framework, validation and test pages can be judged at all, and
`--report` began enforcing the scaffold's unit rule. Neither changed a verdict: the same 101 blocks
build. What a wider pin changes is *why* a block fails, which `--classify` reads (below).

**Rows 2 and 9 moved at `2223fcb`, spec 017 phase 3, the second tranche of page repairs.**
Sixty blocks were brought into the baseline by `using` directives, scaffold units and repairs,
across the *Transports*, *Outbox and Inbox*, *Scheduler* and *Darker* pages; one of them is a block
added to show a workaround, so the corpus is **983 blocks** and the baseline **189**, compiled with
**30 scaffold units**. `pagelint` fell 706 → **658**: 42 on the repaired pages, and 6 on pages
whose blocks were touched by the same defects' recurrences. Phase 2 had moved them at `5407298`:
the baseline 101 → 129, `pagelint` 743 → 706.

**Rows 2 and 9 moved again at `ca6a0b2`, spec 017 phase 4**, the *Outbox and Inbox* pages with
one hard block each. The baseline went 189 → **234**, compiled with **35 scaffold units**. The pin
grew by three packages to **98** — the Npgsql EF Core provider and two TickerQ packages — so it
resolves **542 reference assemblies**. `pagelint` fell 658 → **616**: 36 on the repaired pages, and
6 on two pages outside the tranche: `BrighterBasicConfiguration.md`, by a defect's recurrence, and
`SweeperCircuitBreaking.md`, by the maintainer's ruling.

**Rows 2 and 9 moved again at `5981b12`, spec 017 phase 5**, the remaining pages with one hard block
each, and the recorded falsehoods (`ITimerProvider`, the unshown `Order`, the attribute mismatches).
The baseline went 234 → **295**, compiled with **45 scaffold units**; the corpus is **990 blocks**:
five blocks added where a page needed them, three fences split into seven, and two removed with the
content they illustrated. The pin grew by two packages to **100** —
`Microsoft.Extensions.TimeProvider.Testing` and `Confluent.SchemaRegistry.Serdes.Avro` — so it
resolves **545 reference assemblies**; neither moved a verdict. `pagelint` fell 616 → **537**: 35 on
the repaired pages, 19 on six pages the falsehoods were on, and 25 on 13 pages outside both, by
defects' recurrences and the maintainer's rulings.

**Rows 2 and 9 moved again at `bd95ee0`, spec 017 phase 6**, whose acceptance walk found behavioural
claims in repaired blocks that had never been run. Run, the false ones were repaired, and the
repairs made **4** MongoDB blocks build: the baseline went 295 → **299**, with no unit and no
package added. `pagelint` fell 537 → **524**, on blocks the repairs gave their `using` directives.

**Rows 1, 6 and 9 moved at bugfix 0002, Brighter 10.8.0** (`bugfixes/0002-brighter-10.8.0/bugfix.md`).
The pins moved to the new release, and each pin now resolves 551 assemblies. One block,
`CausationTrackingStores.md` #1, builds because the release shipped what it names. One block was
removed from `V10MigrationGuide.md` with the section it illustrated. `optioncheck` gained ten rows
for options the release added.

**Row 9 moved again at spec 018 phase 2**, the instruments, with no page changed. The baseline went
299 → **303**: four `statements` blocks that name `Program` build once staged as the top-level files
they are. A second pin, `tools/blockcheck/refs-v4/refs-v4.csproj`, compiles the **30 blocks** on the
four pages a `v4` cell in `scaffold/pages.tsv` puts on it. It is the main pin with the AWS packages
swapped for their V4 family, since one project restores one AWS SDK. Three baselined blocks on those
pages were re-admitted under the new scaffold name. Both pins gained `Shouldly`, three assemblies
each, so row 9's assembly count is per pin. `--report` now also counts a scaffold unit that does not compile, and a
page whose `v4` cell disagrees with its own imports, as findings.

**Rows 2, 8 and 9 moved at spec 018 phase 3**, the Scheduler pages. Their repairs brought **126**
blocks into the baseline, 304 → **430**, with **52** scaffold units. Three JSON fences were retagged and
four two-snippet fences split, so the corpus is **993**; the V4 pin's 30 blocks are **28**. Both pins
gained `Quartz.Serialization.Json` (design D12), **552** assemblies each. `pagelint` fell 512 → **410**,
on the blocks the repairs gave their `using`s. Row 8's two new entries are design D5 and D10, and
`--verify-list` now reads a file with its comments and strings stripped (D11).

**Rows 2 and 9 moved at spec 018 phase 4**, Commands, Handlers and Pipelines and Get Started. Their
repairs brought **106** blocks into the baseline, 430 → **536**, with **60** scaffold units. One fence
was split, so the corpus is **994**. Both pins gained `Polly.RateLimiting` (design D13), **553**
assemblies each. `pagelint` fell 410 → **346**, on the blocks the repairs gave their `using`s.

**Rows 2 and 9 moved at spec 018 phase 5**, Darker and Understanding Brighter. Their repairs brought
**106** blocks into the baseline, 536 → **642**, with **67** scaffold units. Three fences were split and
five lists of query names retagged `text`, so the corpus is **992**. **27** blocks are skipped, ten of
them new: six quote lines of Brighter's message pump (design D21), four are signatures or fragments
shown whole elsewhere. `pagelint` fell 346 → **271**.

**Rows 1, 6 and 9 moved at bugfix 0003, Brighter 10.8.1** (`bugfixes/0003-brighter-10.8.1/bugfix.md`).
The pins moved to the new release and still resolve **553** assemblies each; against them the report
was byte-identical to 10.8.0's. `HealthChecks.md` gained two blocks, the obsolete Dispatcher check and
its replacement, and both build: the corpus is **994** and the baseline **644**. `optioncheck` gained
four rows for options the release added.

**Rows 6 and 9 moved at bugfix 0004, Brighter 10.8.2** (`bugfixes/0004-brighter-10.8.2/bugfix.md`).
The pins moved to the new release. The main pin still resolves **579** assemblies; the v4 pin resolves
**580**, one more than at 10.8.1. The report was otherwise
unchanged, with the stale message monitor block's skip removed, so it builds and joins the baseline:
**892**. `optioncheck` gained five rows for options the release added, one of them a default
(`MaximumTripDuration`) the page had to state.

**Rows 2 and 9 moved at spec 018 phase 6**, Using an External Bus and Transports. Their repairs brought
**114** blocks into the baseline, 644 → **758**, with **80** scaffold units. No fence was split or
retagged, so the corpus stays **994**. **29** blocks are skipped, two of them new: `MessageMappers.md` #3
and #5, constructor signatures shown for comparison. The pins are unmoved at **553** assemblies: the one
block that named Serilog was rewritten to `Microsoft.Extensions.Logging` rather than the pin growing.
`pagelint` fell 271 → **184**.

**Rows 2, 8 and 9 moved at spec 018 phase 7**, Brighter Configuration, V10 Migration, Outbox and Inbox, Reference
and Health Checks and Observability. Their repairs brought **125** blocks into the baseline, and the phase's pins
**6** more on two tranche pages, 758 → **889**, with **97** scaffold units. No fence was split or retagged, so the
corpus stays **994**, and no block was newly skipped. Both pins gained NSubstitute, BenchmarkDotNet, the
OpenTelemetry packages and `Npgsql.OpenTelemetry` (design D22, D23, D25), **579** assemblies each; `Polly.Extensions`
(D24) was pinned and then reverted. The V4 pin's 28 blocks all build. `pagelint` fell 184 → **89**. Row 8's new entry
is `ExternalBusConfiguration`, V9's bus configuration type.

**Row 1 moved at spec 019 phase 1**, the tooling-friction repairs. Bugfix 0004 added its record,
`bugfixes/0004-brighter-10.8.2/bugfix.md`, which is a file `linkcheck` walks, and moved rows 6 and 9 but
not row 1, so the row stated **169** while the gate read **170**. No other row moved: `pagelint`'s rule 9
and its four new plants left row 2 at **0 errors, 89 warnings, 162 pages**.

**Row 9 moved at spec 019 phase 2**, which runs the pins' source generators. A reader's project runs
every generator its packages ship, so a `[LoggerMessage]` partial gets its implementation and a
`[JsonSerializable]` context its code. `blockcheck` used to run none, so `Logging.md` #5 failed with
`CS8795` where a reader's build succeeds. Now `tools/blockcheck.py` writes each pin's analyzer list from
its `obj/project.assets.json`, as `analyzers.txt`, and the compiler runs the generators on each block's own
compilation. The list holds **27** analyzer assemblies on the main pin and **29** on the v4 pin, and each
list loads **7** source generators. A generator only adds code, so the one block that moved is `Logging.md`
#5, FAILED → BUILT, and the baseline went 892 → **893**. **One generator is opt-in, and it stays out.**
`Microsoft.Extensions.Configuration.Binder`'s targets remove its generator unless the project sets
`EnableConfigurationBindingGenerator`, so a reader's project does not run it and `OPT_IN_GENERATORS`
drops it. Run anyway, it fails three blocks that build in a reader's project with `CS9137`. A package
whose folder is missing, or a listed assembly that cannot be loaded, ends the run with exit 2, *nothing
was checked*, never a run without generators.

**Row 9 moved at spec 020 phase 1**, the Darker 5.0.0 pin. The main pin's four Darker 4.1.1 packages
became the nine of the 5.0.0 package set (`spec/020-darker_v5_bump/design.md` § 5.3), since
`Paramore.Darker.AspNetCore`, `.Policies` and `.QueryLogging` have no 5.0.0 release. It resolves **585**
assemblies, 579 before: nine Darker assemblies in place of four, and `Microsoft.Extensions.Caching.Hybrid`,
which `Paramore.Darker.Caching` brings. The v4 pin carries the same nine lines, since the drift check
refuses any difference but the seven `.V4` swaps, and resolves **586**, 580 before.

**Row 9 moved again at spec 020 task 4.6**: `DarkerTelemetry.md`'s console exporter put `OpenTelemetry.Exporter.Console` 1.19.1 (the OpenTelemetry line the other exporters use) in both pins, one assembly each: **586** on the main pin and **587** on the v4 pin.

| # | Gate | Command | Expected at `412fd34` |
|---:|---|---|---|
| 1 | `linkcheck` | `python3 tools/linkcheck.py` | **179 files, 0 broken** — at spec 020 task 4.8, the last of the three Phase 4 pages (`DarkerTelemetry.md` 4.6, `DarkerRequestScope.md` 4.7, `DarkerStartupPipelineValidation.md` 4.8; **178** and **177** between); it read **176** at spec 020 task 3.8, which added `DarkerStreamingQueries.md`, **175** at spec 020 task 3.7, which added `DarkerCaching.md`, **174** at `327d023`, the base of spec 020, after the merges since spec 019 phase 1, **170** at spec 019 phase 1, which moved it for bugfix 0004, whose record is a file it walks, **169** at bugfix 0003, **168** at bugfix 0002, **166** at `94ad0ed` and **165** at `bd95ee0` |
| 2 | `pagelint` | `python3 tools/pagelint.py` | **0 errors, 88 warnings, 169 pages**, with **1 block marked `attr-mismatch-intended`** — at spec 020 task 4.8, which finished the three Phase 4 pages with no warning (**166 pages** before them); at spec 020 task 3.8, which added `DarkerStreamingQueries.md` with no warning; **165 pages** at spec 020 task 3.7, which added `DarkerCaching.md` with no warning; **88 warnings, 164 pages** at spec 020 task 2.9, which dropped the old naming-convention `// ...` fragment from `QueryPipelinePolicies.md`; it read **89** at `327d023`, which has two more pages than spec 018 phase 7 (**162 pages**, the same 89 warnings), and **184** at spec 018 phase 6, **271** at spec 018 phase 5, **346** at spec 018 phase 4, **410** at spec 018 phase 3, **512** at `94ad0ed` plus spec 018 phase 1, which moved no warning, **524** at `bd95ee0`, **537** at `5981b12`, **616** at `ca6a0b2`, **658** at `2223fcb`, **706** at `5407298`, **743** at `b941837`, **744** at `3be2a78` and **757** at `412fd34` |
| 3 | shape | `python3 tools/urlmap.py --check-shape` | **168 pages, 12 sections, widest 12 of 20, deepest 4 of 4** — at spec 020 task 4.8, which nested the three Phase 4 pages in *Darker* at 3 segments; it read **165 pages** at spec 020 task 3.8, which added `DarkerStreamingQueries.md`, **164 pages** at spec 020 task 3.7, which added `DarkerCaching.md`, **163 pages** at `327d023` and **161 pages** before the pages added since |
| 4 | redirects | `python3 tools/urlmap.py --check-redirects` | **77 entries, 7858 bytes** |
| 5 | `versioncheck` | `python3 tools/versioncheck.py` | **0 stale pins of 18, across 5 pages** |
| 6 | `optioncheck` | `dotnet run --project tools/optioncheck` | **0 mismatches across 59 tables, 538 rows** — at bugfix 0004, pinned to Brighter 10.8.2; it read **533 rows** against 10.8.1, **529** against 10.8.0 and **519** against 10.7.0 |
| 7 | `--verify` | `python3 tools/urlmap.py --verify` | **168 predicted = 168 published** — at spec 020 task 5.2, once GitBook published `DarkerTelemetry.md`, `DarkerRequestScope.md` and `DarkerStartupPipelineValidation.md` after the Phase 4 merge (`37f2ac1`); it read **165 = 165** at `7618bd9`, the spec 020 Phase 3 merge, once GitBook published `DarkerCaching.md` and `DarkerStreamingQueries.md`; it read **163 = 163** at `327d023` and **161 = 161** before the pages added since |
| 8 | `symbolcheck` | `python3 tools/symbolcheck.py` | **0 findings — 29 entries, 168 pages, 14 silenced** — at spec 020 task 4.8, which added the three Phase 4 pages; **165 pages** at spec 020 task 3.8, which added `DarkerStreamingQueries.md`; **164 pages** at spec 020 task 3.7, which added `DarkerCaching.md`; **163 pages** at spec 020 task 2.13, which listed the first four `darker` rows (`MissingHandlerException`, `MissingHandlerDecoratorException`, `SimpleInjectorHandlers`, `LightInjectHandlers`), each dead at `5.0.0` and `origin/master`; it read **25 entries** at `327d023`, which has two more pages than spec 018 phase 7 (**161 pages**), which listed `ExternalBusConfiguration`; it read **24 entries, 14 silenced** at spec 018 phase 3, which listed `AddServiceActivator` and `UseExternalBus` with opt-outs on `FAQ.md` and `V10MigrationGuide.md`, **22 entries, 3 silenced** at `3be2a78` and **5 entries, 1 silenced** at `412fd34` |
| 9 | `blockcheck` | `python3 tools/blockcheck.py --report` | **1036 blocks: 925 BUILT, 82 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE — 0 findings, 29 skipped**, exit 0, **baseline 925** at spec 020 task 4.12, whose new section in `DarkerAndBrighterPipelines.md` is that page's second C# block, BUILT (it read **1035 blocks: 924 BUILT, baseline 924** at spec 020 task 4.8, the last of three pages (`DarkerTelemetry.md` 4 blocks, `DarkerRequestScope.md` 2, `DarkerStartupPipelineValidation.md` 4, all BUILT; 4.6 also added `OpenTelemetry.Exporter.Console` to both reference pins, taking them to **586** and **587** reference assemblies); it read **1025 blocks: 914 BUILT, baseline 914** at spec 020 task 3.8, whose new `DarkerStreamingQueries.md` has five blocks, all BUILT, **1020 blocks: 909 BUILT, baseline 909** at spec 020 task 3.7, whose new `DarkerCaching.md` has seven blocks, all BUILT, **1013 blocks: 902 BUILT, baseline 902** at spec 020 task 2.12a, whose repair of `QueryHandlerDependencies.md` #3's gone `using` made it build, **1013 blocks: 901 BUILT, 83 FAILED, baseline 901** at spec 020 task 2.10, whose rewrite of `QueryObjectValidation.md` took the page from 3 blocks to 6, all BUILT, **1010 blocks: 898 BUILT, baseline 898** at spec 020 task 2.9, whose rewrite of `QueryPipelinePolicies.md` took that page from 7 blocks to 12, and **1005 blocks: 893 BUILT, baseline 893** before it), with both pins on **Brighter 10.8.2 and Darker 5.0.0** from spec 020 phase 1, **586 reference assemblies** on the main pin and **587** on the v4 pin, with **27 analyzer assemblies, 7 source generators** on the main pin and **29, 7** on the v4 pin, **28 blocks on the v4 pin, 28 built**, with **97 scaffold units checked, 0 violations, 0 compile errors** and **4 pages on the v4 pin, 0 violations** — the 43 Darker blocks the 5.0.0 pin broke are repaired on their pages, and the 83 FAILED hold the 8 unbaselined blocks #229 added (`OutboxMaxAge.md` 3, `OutboxNotifications.md` 4, `AzureBlobArchiveProvider.md` 1); with the pin moved and those 43 unrepaired it read **850 BUILT, 126 FAILED — 100 findings**, **57 scaffold violations**; the last full run, against Darker 4.1.1, read **997 blocks: 893 BUILT, 75 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE — 0 findings, 29 skipped**, against **579 reference assemblies** on the main pin and **580** on the v4 pin, with **27 analyzer assemblies, 7 source generators** on the main pin and **29, 7** on the v4 pin, **28 blocks on the v4 pin, 28 built**, with **97 scaffold units checked, 0 violations, 0 compile errors** and **4 pages on the v4 pin, 0 violations** — at spec 019 phase 2, which runs the pins' source generators, so `Logging.md` #5's `[LoggerMessage]` partial builds; it read **997 blocks, 892 BUILT, 76 FAILED** at bugfix 0004, against Brighter 10.8.2 and Darker 4.1.1, once the stale message monitor block's skip came out and it built; it read **997 blocks, 891 BUILT, 30 SKIPPED** after #205's sweeper remedy checks, whose two new `HealthChecks.md` blocks both build, against Brighter 10.8.1; it read **995 blocks, 889 BUILT** after #207's stale message monitor section, whose one C# block is skipped as available from Brighter 10.8.2, and **994 blocks, 889 BUILT, 29 SKIPPED** at spec 018 phase 7, and **994 blocks, 758 BUILT, 207 FAILED, 29 SKIPPED** against 553 with 80 units at spec 018 phase 6, **994 blocks, 644 BUILT, 323 FAILED, 27 SKIPPED** with 67 units at bugfix 0003, **992 blocks, 642 BUILT** at spec 018 phase 5, against 10.8.0, **994 blocks, 536 BUILT, 441 FAILED, 17 SKIPPED** with 60 units at spec 018 phase 4, **993 blocks, 430 BUILT, 546 FAILED** against 552 with 52 units at spec 018 phase 3, **992 blocks, 304 BUILT, 671 FAILED** against 551 with 45 units at bugfix 0002, **993 blocks, 303 BUILT, 673 FAILED** against 548 at spec 018 phase 2, merged with #199, whose three `Telemetry.md` blocks are FAILED, and **990 blocks, 299 BUILT, 674 FAILED** against 545 with 45 units at `bd95ee0`, **295 BUILT** at `5981b12`, **983 blocks, 234 BUILT** against 542 with 35 units at `ca6a0b2`, **189 BUILT** against 538 with 30 units at `2223fcb`, **982 blocks, 129 BUILT** with 22 units at `5407298`, **989 blocks, 101 BUILT, 872 FAILED** at `b941837`, unmoved at `23aa74f` with 14 units, and **985 blocks, 92 BUILT, 12 SKIPPED** at `1e1944d` |

**Four of the nine are not in the `check` job of `.github/workflows/docs.yml`, and each absence
is a decision rather than an oversight:**

- **7, `--verify`, is deliberately not in CI at all.** It fetches the live sitemap, and a check
  whose failure mode is *"the site was slow"* teaches people to ignore red builds. Run it by hand
  after a `SUMMARY.md` change.
- **5 and 8's `--verify-list` run in the `versions` job**, which also runs on a daily
  `schedule:`. What invalidates a pinned version — or a watchlist row — is a release in *another*
  repository, so a push-only trigger would leave it stale until somebody happened to touch the
  docs.
- **6 runs in its own `options` job** and has no schedule, because it reflects over a *pinned*
  package: nothing outside this repository can change its verdict.
- **9 runs in its own `blocks` job** and has no schedule, for 6's reason: it compiles against the
  packages pinned in `tools/blockcheck/refs/refs.csproj` and, for the pages on the V4 pin,
  `tools/blockcheck/refs-v4/refs-v4.csproj`. It needs three builds first, and **without them it
  exits 2 rather than failing every block**:

  ```bash
  dotnet build tools/blockcheck/refs/refs.csproj -c Release
  dotnet build tools/blockcheck/refs-v4/refs-v4.csproj -c Release
  dotnet build tools/blockcheck/blockcheck.csproj -c Release
  ```

  `--report` also exits 2 when the two pins' package lists differ by anything but the AWS V4 swaps,
  so a package added to one pin and not the other is never a silent difference.

### Reading a number before you trust it

Five of these gates print their **scope** before their verdict, and that line is the one to read:
`0 stale pins` out of 0 is not the same claim as `0` out of 18, and `0 findings` is not the same
claim as `0 findings, 1 silenced`, and `blockcheck`'s `0 findings` is only as wide as its
baseline — it prints the count of blocks it requires to build beside it. A gate that has silently degraded to checking nothing passes
every corpus ever written.

**`blockcheck` prints five scope lines, and each can shrink without failing anything:**
`N reference assemblies` (the pin it compiled against), `N analyzer assemblies, N source generators`,
`baseline: N blocks required to build`, `scaffold rule: N units checked, 0 violations, 0 compile
errors`, and `pin rule: N pages on the v4 pin, 0 violations` — row 9 above carries each figure. A
smaller first figure is a pin that did not restore; a smaller second is a generator a reader's build
runs and this one does not; a smaller fourth is a unit the rule never looked at; a smaller fifth is a
page that left the V4 pin. The compiler's own lines (`N reference assemblies`, `N analyzer assemblies, N source generators`,
`N blocks, N built, N failing`) print
once per pin, and the V4 pin's carry a `(v4 pin)` suffix, so its assembly count is never read as
the main pin's.

**The scaffold rule's `compile errors` are errors in a unit's own file**, reported once each under
*scaffold unit does not compile*, however many blocks the unit rode with. They are kept out of every
block's verdict, because they are not the page's fault, and they are a finding because a unit that
does not compile can fail its page's blocks for a reason no reader could act on.

**Two commands that read a `blockcheck` number are easy to write wrongly, and both were**, in spec
016's acceptance criteria. Each ran, printed a plausible figure, and measured less than it said:

| To count | Old form — wrong | Corrected form | Why the old form fails |
|---|---|---|---|
| the gate's projects | `ls tools/blockcheck/*.csproj \| wc -l` → **1** | `find tools/blockcheck -name '*.csproj' -not -path '*/obj/*' \| wc -l` → **2** | the glob is one level deep, so it misses `refs/refs.csproj` — the project that carries every pin |
| a figure's copies outside `spec/` | `grep -vc '^./spec/'` | `grep -vcE '^(\./)?spec/'` | macOS's BSD `grep -rn … .` prints `spec/…` with no leading `./`, so the old pattern excludes **nothing**: over the nine lines naming the BUILT figure at `23aa74f` it counts **9**, the corrected one **1** |

The second is the check that a number lives only here: run over `grep -rn '<figure>' --include='*.md'
--include='*.yml' --include='*.py' .`, the corrected pattern should count **1**, this file's row.

**`pagelint`'s second figure is a warning count, not an error count** — the using-directive debt,
visible on purpose so it is not forgotten and not blocking so it does not tax unrelated work. The
number that gates is `0 errors`. The debt figure itself is **row 2 above, with its ref**; it moves
down when a block earns its `using` lines and up when a page adds a C# block that lacks them, so
treat a *rise* as something to explain, not as a failure.

> **This paragraph opened `pagelint`'s 757 is… until 2026-09-19**, when spec 015's acceptance walk
> read it against row 2 and found the two disagreeing: phase 4 had taken the count to 744, updated
> the row and the paragraph above it, and left this one asserting the old figure in the present
> tense. **The file that owns a number is the file where a stale copy of it is hardest to see.**
> Naming the row instead of repeating the figure is what stops it happening a third time.

## Exit codes — one contract, all of them

| Code | Means |
|---:|---|
| **0** | clean |
| **1** | something is wrong in the corpus |
| **2** | **nothing was checked** — bad arguments, an unusable watchlist, an unreachable authority |

**2 is not a pass, and no invocation may swallow it.** No `|| true`, and no burying the code in a
shell pipeline. An unreachable NuGet is an *unchecked* pin; a watchlist that failed to load is an
*unchecked* corpus. Both report exit 2 rather than exit 1, because a tool with nothing to say
about the corpus must not say the corpus is red either.

## The other modes

Each gate command above is the whole-repo form. These are the rest:

```bash
python3 tools/linkcheck.py contents/Glossary.md      # specific files; skips the orphan check
python3 tools/pagelint.py contents/Glossary.md       # specific pages
python3 tools/pagelint.py --changed origin/master    # strict on code blocks overlapping the diff
python3 tools/pagelint.py --fix                      # repair banners, fences, descriptions
python3 tools/pagelint.py --plant                    # rules 8's and 9's nine in-memory plants; exit 0 only if all behave
python3 tools/pagelint.py --per-page                 # page<TAB>warnings, sorted; diff two runs for a debt delta
python3 tools/symbolcheck.py contents/Glossary.md    # specific pages
python3 tools/symbolcheck.py --census                # open-world report, never a gate, always exit 0
python3 tools/symbolcheck.py --verify-list           # is every watchlist row still dead?
python3 tools/urlmap.py                              # print the predicted tree
python3 tools/urlmap.py --redirects OLD_SUMMARY      # the .gitbook.yaml block for moved pages
python3 tools/versioncheck.py --release-notes ../Brighter/release_notes.md
dotnet run --project tools/optioncheck -- <paths>    # just these files or directories
python3 tools/blockcheck.py --list                   # every C# block, page, ordinal and wrapper shape
python3 tools/blockcheck.py --show <page> <n>        # one block, verbatim
python3 tools/blockcheck.py --list-scaffold          # every identifier supplied from outside a page
python3 tools/blockcheck.py --verify-extraction      # is every block staged byte-identical?
python3 tools/blockcheck.py --classify [page...]     # what stands between each FAILED block and BUILT
python3 tools/blockcheck.py --list-skips [page...]   # every opt-out, with its reason
python3 tools/blockcheck.py --explain <id>...        # every diagnostic of those blocks, in full
```

**The last three are how a repair is planned rather than guessed.** Each is read-only, and each
exits **2** when there is nothing to report — a page with no C# block, or none in the state asked
about — so an empty listing is never mistaken for a clean one:

- **`--classify`** prints `page<TAB>ordinal<TAB>class<TAB>first<TAB>names` for every FAILED block,
  and a per-class count on stderr. It compiles each block twice. The second compile supplies the
  `using` directives the pin's type table resolves, then reads what is left. That gives `class`, the
  first of these that matches:
  - *parse*: the block does not parse as staged
  - *built-by-using*: it builds once given its `using`s
  - *defect*: after them, a binder error that is not a missing name
  - *same-page*: only names another block on the page declares
  - *values*: only lower-case missing names
  - *page-type*: a capitalised name no pin ships and the page never shows

  `first` is the class from the first compile alone, kept beside it as the lower bound. `names` is
  what decided the class: the namespaces supplied for *built-by-using*, the diagnostic codes for
  *defect*, and the missing names otherwise. A name is resolved only when the page does not declare
  it and the staged base does not supply it. Paramore, System and Microsoft namespaces are tried
  first, and a third-party namespace only when a block on the page already imports from its root.
  Each block is read against its own pin, so the counts move when either `refs` project does
- **`--list-skips`** prints `page<TAB>ordinal<TAB>reason`, one row per
  `<!-- blockcheck: skip <reason> -->`. It reads the scanner `--report` uses, so its line count is
  always `--report`'s SKIPPED
- **`--explain`** takes the ids in `--report`'s fourth column as separate arguments, and prints
  every diagnostic of those blocks, sorted, so two runs diff clean. An id matching no block is
  exit 2. After the first compile's rows come the second compile's, in the same four columns, for
  each named block that FAILED: what `--classify` leaves once it has supplied the `using`s it can.
  Stderr marks where that section starts and names the `using`s each block was given. Its line
  numbers are the rewritten file's, one lower per `using` supplied. A block that builds prints no
  second-compile row; one that does not parse is given nothing, so its rows repeat

Two of them need the sibling repositories checked out beside this one:
`--census` and `--verify-list` read `../Brighter` and `../Darker`, and **refuse rather than
guess** when they are absent. A shallow clone is not enough — rows resolve at a pinned tag *and*
at `origin/master`, so `fetch-depth: 0` is load-bearing.

**They do not read the same refs, and the difference is deliberate.** `--verify-list` follows
`origin/master`, because what invalidates a watchlist row is a removal in another repository and a
gate on a daily schedule exists to notice the world moving. `--census` reads a **recorded SHA**
(`CENSUS_PINS` in `tools/symbolcheck.py`), so that a figure it printed last week can be reproduced
this week; its header prints all four refs it resolved, with the SHA beside each. Refreshing the pin
is a deliberate commit with the new count beside it. A pin the checkout cannot resolve is **exit
2 — nothing was checked**, never a silent fall back to a branch.

**`pagelint --changed` needs `git add` first.** A new file is 100% added lines, but an *untracked*
one has no diff at all, so the strict pass sees nothing and reports a green it did not earn.

**`symbolcheck` has no `--watchlist <path>` flag, and must not get one.** A gate that can be
pointed at another list can be silenced by pointing it at an empty one. **`blockcheck` has no
`--baseline <path>` for the same reason, and no mode that writes `baseline.tsv`** — a change to
that file is a diff someone reads, not a command someone reruns until the build is green.

## What each gate actually checks

- **`linkcheck`** — every internal link resolves, in six fault classes: `MISSING FILE`,
  `MISSING ANCHOR`, `WRONG CASE` (macOS resolves these; GitBook does not), `LEGACY HTML`,
  `EMPTY TARGET`, and `ORPHAN` — a page under `contents/` that `SUMMARY.md` never links to.
  Orphans are reported only on a whole-repo run.
  **Its corpus is the repository, not the published tree**: it walks everything except `.git`,
  `.github`, `.claude`, `.repomix`, `spec/` and `node_modules`, which is why its file count (row 1)
  is higher than `pagelint`'s page count (162) and why *this file* is in it.
  It resolves a link to `CLAUDE.md` but has no index of its headings, so
  **an anchored link into `CLAUDE.md` reports `MISSING ANCHOR` even when the heading exists.**
  Cite `CLAUDE.md` sections as prose here, not as anchored links.
- **`pagelint`** — the authoring conventions, rule by rule, over `contents/` plus the root
  `README.md`. `CLAUDE.md` § *Enforcement* carries the ledger that maps every convention to its
  rule and back; do not restate it here. **Rule 8, `ATTRIBUTE KIND`**, is the one rule that reads
  what a block *means* rather than how it is formed: a handler attribute of the wrong kind for its
  method compiles and fails at pipeline build. Its one corpus hit is marked, so CI runs `--plant`
  beside the whole-repo step to show the rule still fires, and the same plants prove `SYNC_ONLY`
  and rule 9, `INDENTED FENCE`, each case beside its control — `CLAUDE.md` § *Handler attributes
  match their handler*.
- **`urlmap --check-shape`** — the navigation's shape: at least 2 pages per section, at most 20
  top-level entries, at most 4 URL segments, and no `SUMMARY.md` heading with leading whitespace.
- **`urlmap --check-redirects`** — every redirect in `.gitbook.yaml` resolves to a file that
  exists, every key is a path that no longer publishes, and every byte is printable ASCII. That
  last clause is not style: two zero-width spaces in the `structure:` key meant GitBook silently
  ignored that block for months.
- **`versioncheck`** — the package versions pinned in tutorial prose, against NuGet. A page listed
  but absent is skipped *and says so*; a page that exists and pins nothing is an error.
- **`optioncheck`** — every option table marked `<!-- optioncheck: -->` against the type it names,
  by reflection over the pinned packages in `tools/optioncheck/optioncheck.csproj`.
- **`urlmap --verify`** — the predicted URLs against the live sitemap.
- **`symbolcheck`** — no page names a symbol on `tools/symbolwatch.tsv`: a name dead in the
  product at both the pinned release and its `master`. Opt-outs are **per symbol**, written
  `<!-- symbolcheck: allow SymbolName -->`, and always print a count. `--verify-list` reads each
  file `git grep` names with comments and strings stripped, so a name a release mentions only in a
  `///` resolves **DEAD** (spec 018 D11).

- **`blockcheck`** — every C# block under `contents/` (and the root `README.md`), enumerated
  through `pagelint`'s parser rather than a grep, **compiled one block per compilation** against
  the pinned packages, each with the wrapper its shape needs and its page's declared scaffold. The
  gate is `tools/blockcheck/baseline.tsv`, which must **equal** the set of blocks that build: a
  listed block that stops building, a listed block that no longer exists, a block that builds and
  is not listed, and a listed block now compiled with a different scaffold are each a finding. A
  failing block with no row is debt, not a finding. A block opts out with
  `<!-- blockcheck: skip <reason> -->` on the line above it; **the reason is mandatory**, every skip
  prints with its reason, and a skip cannot excuse a baselined block. The scaffold's own rule is
  stated in `tools/blockcheck/scaffold/pages.tsv`, and `--report` enforces it: a unit that
  declares what no BUILT block on its page names, stands in for a type the page declares, or
  supplies a namespace prints `SCAFFOLD RULE: <unit>: <what>`, and each is a finding. The one
  clause it cannot decide — never a type the page tells the reader to write — is checked by
  reading `--list-scaffold`.

> **A green `blockcheck` means the listed blocks compile. It does not mean they are right.** A
> block that compiles can still assert behaviour that is false; `CLAUDE.md` § *Compiling an
> example, and against what* is why a block that claims behaviour is also run, with a control,
> in review. No gate here runs one.

> **A green `symbolcheck` does not mean a page is correct.** The watchlist's replacement column is
> a **name**, not a **type**: `IAmAMessageScheduler` is a marker interface with no members, so a
> repair that takes the replacement verbatim can name a live type, satisfy the gate, and still not
> compile. Which type a block should name is a judgement about the code around it.

## One phase is one pull request

A spec phase is a coherent unit that merges before the next branch starts — the contract specs
009, 010, 012, 013 and 014 all ran under. What that obliges:

1. **The phase's own gates are green before the PR opens**, and the ones expected to be *unmoved*
   are checked too. A prediction of "unmoved" is exactly where a vacuous pass hides.
2. **Predict gate movement before the work, including "none"** — then reconcile against what
   actually moved, and explain any difference rather than quietly adopting the new number.
3. **A gate and the corpus that satisfies it merge together, or the gate merges second.** This
   workflow triggers `on: push`, so a gate merged over a corpus that still violates it turns
   `master` red *and* reddens its own pull request.
4. **A check that has never failed has not been shown to work.** Every new gate gets a red-proof,
   recorded with its output in the spec's `tasks.md`; every control is two-way — a known-present
   case and a known-absent one.
5. **Anything that changes the published site needs a merge sign-off**, and the head-ref deletion
   is asked for by name in the same breath. This repository does not auto-delete branches.

A phase that touches no page under `contents/` changes no published URL, and so needs no sign-off
— but it still owes 1 and 2.
