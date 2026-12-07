# Spec 019: Tooling Friction — Design

**Created:** 2026-12-01
**Status:** **APPROVED 2026-12-07** — `.design-approved`

> Every figure carries the command that produced it, measured 2026-12-01 against Docs `master`
> `2735b4d` (which contains bugfix 0004), Brighter `10.8.2`, Darker `4.1.1`. Gate figures are
> **cited from `tools/README.md` and re-run**, not inherited from the requirements, which were
> written against 10.8.1.

## Subject

**Process**, as declared in `requirements.md`. The deliverable is changes to `tools/pagelint.py`,
`tools/blockcheck.py`, `tools/blockcheck/Program.cs`, `CLAUDE.md`, `tools/README.md` and
`.claude/commands/spec/`, plus one sentence on `contents/ReactorAndProactor.md`. **It creates no page.**

| Section | Status |
|---|---|
| The outline, file by file: page type, banner, opening sentence, qualified headings | **N/A.** No page is created. The one edited page keeps its banner, opening sentence and headings (§ *Deliverables*) |
| **SUMMARY.md changes**, and the nesting kind and redirect it owes | **N/A.** No page is added, moved or retitled, so no URL moves and `.gitbook.yaml` is untouched |
| Verify the API the design will print | **Applies to the tools, not to pages.** § *API the design depends on* |

## What changed since the requirements

Re-derived at `2735b4d`. Each row is *said → measured*, with the command.

| # | Requirements said | Measured | Effect on the design |
|---|---|---|---|
| D1 | The Brighter pin is 10.8.1; gate figures are 10.8.1's | Bugfix 0004 (#221, `9c23145`) moved it. `python3 tools/blockcheck.py --report` → **997 / 892 / 76 / 29, 0 findings**; `optioncheck` **0 / 59 / 538** | Every figure below is 10.8.2's. AC3's *before* is **892**, not 891 |
| D2 | `linkcheck` reads 169 (README row 1) | `python3 tools/linkcheck.py` → **170 files**. Bugfix 0004's record, `bugfixes/0004-brighter-10.8.2/bugfix.md`, is inside its walk and row 1 was not moved | A defect bugfix 0004 left. Phase 1 repairs the row; it is the first thing P0-5 catches |
| D3 | *"Running every pinned analyzer"* (open question 2, recommended) | Measured (§ *Experiment A*): it **moves one block, as hoped, and adds three scaffold findings**, because the Configuration Binder generator emits interceptors that a reader's project does not run by default | The recommendation is **narrowed**: all generators *except* the one the package itself gates behind an opt-in property |
| D4 | The README says indented fences are invisible | Measured at requirements time: all 24 sit at three spaces and are seen. Re-run: `grep -rnE '^ {4,}(```\|~~~)' contents/ \| wc -l` → **0**; tabs, `grep -rnP '^\t+(```\|~~~)' contents/ \| wc -l` → **0** | Unchanged: P0-3 is prospective, an error rather than a parser change |
| D5 | `SYNC_ONLY` is `('TimeoutPolicy',)` (the issue's count at 10.8.1) | Re-derived at **10.8.2** (§ *Experiment B*): still exactly `TimeoutPolicy` | Unchanged |
| D6 | Ledger 92: *"will cause runtime errors"* is vague | Run (§ *Experiment D*): every mix throws `ConfigurationException`, **at first dispatch**, not at startup | P1-6 becomes a one-sentence rewording with a measured subject |
| D7 | P0-2 removes `Logging.md` #5 from 018's *Blocks that stay FAILED* | That list is in `spec/018-compile_residual/tasks.md`, a **closed** spec | Not edited. Recorded here and in 019's ledger as *said FAILED; measured BUILT*. **Needs a ruling** (§ *Questions for the design review*) |
| D8 | AC1: *"`--plant` prints one more OK line than the 5"* | The design adds **two** plants for #211 (the case and its control) and **two** for fences: 5 → **9** | AC1's words are satisfied, strictly exceeded. **Needs a ruling** |
| D9 | Open question 6: literal or derived plant count | `tools/README.md:248` is a command line with a trailing comment, not machine-readable (`sed -n 248p tools/README.md`) | A literal `EXPECTED_PLANTS`, beside the table. § *Phase 1* |
| D10 | P1-7 and AC10: `--explain` prints the second compile | `--explain` exists (`tools/blockcheck.py:48`) and prints only the first compile's errors | `--explain` is extended; no new flag. Phase 3 cites `--explain` |

## Experiments

The design rests on four numbers the requirements did not have. Each was measured before this
document was written; the probes are in `spec/019-tooling_friction/probe/`.

### Experiment A — what the pinned analyzers move (#212)

**Question.** How many of the 997 blocks change verdict if `blockcheck` runs the source generators in
the pinned packages, and what else changes?

**Method.** A scratch copy of the repository, `tools/blockcheck/Program.cs` patched
(`probe/analyzers/blockcheck-generators.patch`) to load generator assemblies from a list and run
`CSharpGeneratorDriver.RunGeneratorsAndUpdateCompilation` on **each block's own compilation**,
preserving the one-compilation-per-block rule in that file's header. The list
(`probe/analyzers/select.py`) is built from `refs/obj/project.assets.json`: per package, the highest
`roslynX.Y/cs` folder not above the compiler (Roslyn 4.11), else `dotnet/cs`. Two full-corpus runs.

**What the pin carries.** `python3` over `project.assets.json`: **348 packages, 18 ship `analyzers/`**.
Six are source generators the tool loads: `Microsoft.Extensions.Logging`, `.Options`,
`.Configuration.Binder`, `System.Text.Json`, `System.ClientModel` and `TickerQ`.

**Where a generator can matter in the corpus.**

```bash
grep -rnE '^\s*\[(LoggerMessage|JsonSerializable|OptionsValidator|GeneratedRegex)' contents   # 1 line: Logging.md:127
```

Only **one** block asserts generator-made code, so at most one can move. The runs check that.

**Results.**

| Run | `--report` | Verdicts that moved against the control | Findings |
|---|---|---|---|
| Control: no analyzers | 997 / **892** BUILT / 76 FAILED / 29 SKIPPED | — | 0 |
| All six generators | 997 / **893** / 75 / 29 | `Logging.md` #5 FAILED → BUILT | **4**: the block not in the baseline, and **three** `scaffold unit does not compile` (`CS9137`, in `CommandProcessorConfigurationReferenceContext.cs`, `PipelineValidationContext.cs`, `SwitchingSchedulersContext.cs`) |
| Five generators, Binder omitted | 997 / **893** / 75 / 29 | the same one | **1**: the block not in the baseline |

`diff <(grep -E '^(BUILT|FAILED|SKIPPED)\s' ctl.out) <(… gen2.out)` prints one changed row:
`FAILED contents/Logging.md 5 Logging_5 1 CS8795` → `BUILT … 0`.

**Why the Binder generator is left out, and it is not a guess.** The package's own targets,
`microsoft.extensions.configuration.binder/10.0.12/buildTransitive/netstandard2.0/*.targets`, remove its
analyzer unless `$(EnableConfigurationBindingGenerator) == 'true'`. A reader's project therefore does
not run it. Running it in `blockcheck` would add a verdict no reader sees, and the three `CS9137`
findings are exactly that. The other five packages' targets only choose a Roslyn-version folder
(`Analyzer Remove … IndexOf('roslyn4')`), which `select.py`'s per-package folder rule reproduces.

**Controls.** Known present: `Logging.md` #5 moves. Known absent: the 995 other blocks keep their
verdicts, which is the diff above. The Binder case is a second positive control for the instrument's
reach: it *does* change findings when a generator that should not run is run.

**Consequence.** Open question 2 is answered: **every pinned generator except the opt-in one**, with
the opt-in list written down and a recipe to re-derive it. The size of the effect, one block, is small
enough that the fallback in the requirements (*"if it moves more than a handful, fall back to the one
generator"*) is not needed.

### Experiment B — the sync-only attributes at 10.8.2 (#211)

**Method.** The recipe in `tools/pagelint.py:178–181`, then a handler-attribute filter:

```bash
T=10.8.2
git -C ../Brighter grep -hE 'class [A-Za-z]+Attribute[[:space:]]*:[[:space:]]*RequestHandlerAttribute' $T -- src \
  | sed -E 's/.*class ([A-Za-z]+)Attribute.*/\1/' | sort -u        # 23 handler attributes
# of which no `…Async` twin:           TimeoutPolicy
# `…Async` with no sync twin:          none
git -C ../Brighter grep -hoE 'class [A-Za-z]+Attribute' $T -- src | …   # 52 attribute classes; the 13 pairs equal PAIRED
```

**Result.** `SYNC_ONLY = ('TimeoutPolicy',)`; the 13 pairs equal `PAIRED` exactly. `TimeoutPolicyAttribute`
is `[Obsolete]` (`src/Paramore.Brighter/Policies/Attributes/TimeoutPolicyAttribute.cs:36`).
**The recipe's limit, which the comment will state:** it reads classes that derive *directly* from
`RequestHandlerAttribute`. `BulkDepositCallSite` and `DepositCallSite` derive through another base, so
the filter does not list them; they are in `PAIRED` already, and a sync-only attribute with an indirect
base would be missed. At 10.8.2 there is none.

**Corpus scan, what the rule will report.** Rule 8 with `TimeoutPolicy` added reads the four blocks
that carry the attribute (`FAQ.md:578`, `MigratingToPollyV8.md:77` and `:278`, `V10MigrationGuide.md:287`):
**all four decorate a synchronous `Handle`**, so the repo-wide run stays at **0 errors**. That is
spec 018's repair holding, and it is the *control*; the positive case is the plant.

### Experiment C — fences the parser cannot see (P0-3)

`FENCE_RE` is `^ {0,3}(…)` (`tools/pagelint.py:212`). Re-run:

```bash
grep -rnE '^ {4,}(```|~~~)' contents/ | wc -l          # 0
grep -rnP '^\t+(```|~~~)' contents/ | wc -l            # 0
python3 -c "…indent histogram…"                         # Counter({3: 24}), all parsed
```

No false positive is possible in the corpus today, so the rule is free to be strict. It reads **prose
lines only** (`page.prose`, the lines outside any open fence), so a four-space line inside a
legitimate fence is content, never a finding. The risk the rule accepts: a four-space line outside a
fence that begins an indented code block *showing* a fence. It would be reported, and the author
unindents or restructures. There is none today.

### Experiment D — what mixing sync and async does (ledger 92)

**Method.** `probe/pipeline-mix`, Brighter 10.8.2 from NuGet, `AddBrighter().AutoFromAssemblies()`,
eight request types, each case dispatched through its own handler.

| # | Case | Result |
|---|---|---|
| 1 | control — `Send`, sync handler | ok |
| 2 | control — `SendAsync`, async handler | ok |
| 3 | `Send`, only an async handler | `ConfigurationException: Error when building pipeline` ← `InvalidCastException … to type 'IHandleRequests'` |
| 4 | `SendAsync`, only a sync handler | `ConfigurationException` ← `InvalidCastException … to type 'IHandleRequestsAsync'` |
| 5 | async handler + `[TimeoutPolicy]` (sync attribute) | `ConfigurationException: All handlers in an async pipeline must derive from IHandleRequestsAsync` |
| 6 | sync handler + `[RequestLoggingAsync]` | `ConfigurationException: All handlers in a pipeline must derive from IHandleRequests` |
| 7 | control — async handler + `[RequestLoggingAsync]` | ok |
| 8 | control — sync handler + `[RequestLogging]` | ok |

**Result.** The four mixes throw `ConfigurationException` and the four matched controls do not. The
host **started** with all eight types registered, so the failure is at the first dispatch of the
affected request, not at startup. That is the sentence the page gains.

## API the design depends on

Three states: live, forthcoming, dead.

| Name | Command | State |
|---|---|---|
| `TimeoutPolicyAttribute : RequestHandlerAttribute` | `git -C ../Brighter grep -n 'class TimeoutPolicyAttribute' 10.8.2 -- src` → `Policies/Attributes/TimeoutPolicyAttribute.cs:37` | **live**, `[Obsolete]` |
| `CSharpGeneratorDriver.Create`, `.RunGeneratorsAndUpdateCompilation` | built in the probe against `Microsoft.CodeAnalysis.CSharp` **4.11.0** (`tools/blockcheck/blockcheck.csproj`) | **live** |
| `AnalyzerFileReference`, `IAnalyzerAssemblyLoader` | the same build | **live** |
| `EnableConfigurationBindingGenerator` | `…/microsoft.extensions.configuration.binder/10.0.12/buildTransitive/netstandard2.0/*.targets` | **live**, the opt-in |
| `ConfigurationException`, `RequestHandler<T>`, `RequestHandlerAsync<T>`, `IAmACommandProcessor.Send/SendAsync` | `probe/pipeline-mix` compiled and ran | **live** |
| `Page.prose`, `Page.blocks`, `FENCE_RE`, `PAIRED`, `scan` | `sed -n` on `tools/pagelint.py:212,182,273–322,553–566` | **live** |

`python3 tools/symbolcheck.py` is not asked about any of these: none is a documentation claim.

## Deliverables

No page is created, so no page type is declared. Each phase is one pull request.

### Phase 1 — `pagelint`: #211, the fence rule, the plant count

| File | Change |
|---|---|
| `tools/pagelint.py` | **`SYNC_ONLY`** beside `PAIRED`, with the Experiment-B recipe in its comment, including its limit. `ATTR_KIND_RE` and `scan()` take both tuples; for a `SYNC_ONLY` name the only wrong position is above `HandleAsync`, and the message says *"`[TimeoutPolicy]` has no async form; use `[UseResiliencePipelineAsync]`"* rather than *"use `[TimeoutPolicyAsync]`"*, which does not exist. **Rule 9, `INDENTED FENCE`**: an error for a prose line matching `^( {4,}\|\t)(`{3,}\|~{3,})`. **`PLANTS`** becomes a module-level tuple with **`EXPECTED_PLANTS`** beside it; `plant()` returns 1, printing both numbers, when they differ |
| `CLAUDE.md` | § *Handler attributes match their handler*: names `SYNC_ONLY`. § *Heading qualification* is untouched. The § *The ledger* table gains the two rows below and *Fenced blocks* text gains the sentence that a fence needs at most three spaces of indent. Cited, not restated, by `tools/README.md` |
| `tools/README.md` | Row 1 → **170** (D2). Line 248's *"five in-memory plants"* → the real count, and *"rule 8's"* → *"rules 8's and 9's"*. A paragraph in the same form as the existing *"Rows … moved at …"* ones |

The two new ledger rows:

| Convention | Rule | Repo-wide | `--changed` |
|---|---|---|---|
| A sync-only handler attribute is not on `HandleAsync` | 8 (`ATTRIBUTE KIND`, via `SYNC_ONLY`) | error, unless marked `attr-mismatch-intended` | the same |
| A fence is indented at most three spaces | 9 (`INDENTED FENCE`) | error | error |

**Plants.** Five exist. The new ones, each with its control (the requirements' two-way rule):

| Plant | Expects |
|---|---|
| `[TimeoutPolicy(milliseconds: 5000, step: 1)]` above `HandleAsync` | `ATTRIBUTE KIND` × 1 |
| `[TimeoutPolicy(milliseconds: 5000, step: 1)]` above `Handle` (control) | `ATTRIBUTE KIND` × 0 |
| a ```` ```csharp ```` fence at **four** spaces | `INDENTED FENCE` × 1 |
| the same fence at **three** spaces (control) | `INDENTED FENCE` × 0 |

`EXPECTED_PLANTS = 9`.

**Gates this phase moves.**

| Gate | Prediction | Cause |
|---|---|---|
| `linkcheck` | **170**, unchanged | the number is already 170; row 1 is what moves, because it said 169 |
| `pagelint` | **0 errors / 89 warnings / 162 pages**, unchanged | no page is edited; Experiments B and C found no hit in the corpus |
| `pagelint --plant` | 5 of 5 → **9 of 9** | four plants added |
| `blockcheck`, `symbolcheck`, `versioncheck`, `optioncheck`, shape, redirects, `--verify` | **none** | no page, no pin, no `SUMMARY.md` change |

### Phase 2 — `blockcheck`: #212, and `--explain`'s second compile

| File | Change |
|---|---|
| `tools/blockcheck.py` | `analyzer_list(pin)` builds the list from that pin's `obj/project.assets.json` with `select.py`'s rule (highest `roslynX.Y` not above 4.11, else `dotnet/cs`), drops names in **`OPT_IN_GENERATORS = ('Microsoft.Extensions.Configuration.Binder',)`**, and writes `analyzers.txt` into the pin's staged directory. The recipe that re-derives the opt-in list goes in the comment. If a package's folder is missing the run is *nothing was checked*, exit 2, not a silent no-generator run. `--explain <id>…` prints, after the first compile's errors, the second compile's rows (the `using`s supplied) for the ids named: `id<TAB>code<TAB>line:col<TAB>message` |
| `tools/blockcheck/Program.cs` | Reads `<blocksDir>/analyzers.txt` when present; loads each generator once; runs `CSharpGeneratorDriver` **on each block's own compilation**; verdicts and `--explain` read the post-generator compilation. A generator that throws is printed and the block's verdict stands. The header's one-compilation-per-block rule is kept and cited |
| `tools/blockcheck/baseline.tsv` | `contents/Logging.md	5	LoggingContext.cs	<commit>` |
| `tools/README.md` | Row 9 → 997 / **893** / 75 / 29; a paragraph on what the analyzers do and the opt-in |
| `CLAUDE.md` | § *Compiling an example, and against what*: one sentence that the build runs the generators a reader's project would |

**Gates this phase moves.**

| Gate | Prediction | Cause |
|---|---|---|
| `blockcheck --report` | 997 / 892 / 76 / 29 → **997 / 893 / 75 / 29, 0 findings**; baseline **892 → 893** | `Logging.md` #5, and nothing else (Experiment A) |
| `pagelint` | **0 / 89**, `--plant` 9 of 9 | no page edited |
| `linkcheck` | **170** | no file added under its walk |
| the other seven | **none** | |

**Red-proof for the tool** (AC3): a scratch page with a `[LoggerMessage]` partial is BUILT; the same
page with the analyzer list emptied is FAILED `CS8795`; a scratch page carrying a deliberate `CS0103`
alongside it is still FAILED, so the generator cannot rescue an unrelated error.

### Phase 3 — the readings

| File | Change |
|---|---|
| `contents/ReactorAndProactor.md` | One sentence in the `**Critical:**` paragraph at line 73: mixing throws `ConfigurationException` when Brighter builds the pipeline, at the first dispatch of that request, not at startup. Nothing else on the page changes; its banner, opening sentence and `##` headings are untouched |
| `.claude/commands/spec/tasks.md` | Two standing-obligation bullets from the ledger's *What the next spec should do*: **86** a phase opens by reading `git diff --name-only <last close> <phase base> -- contents` and every block a non-programme PR changed; **94** a recurrence check is a shape check over blocks through `pagelint.Page`, committed, and red-proven three ways (reads the defect at *Before*, 0 at *After*, a planted recurrence in the repaired shape) |
| `.claude/commands/spec/implement.md`, `ralph-implement.md` | The same two, at the step that opens a phase |

Verify the placement against `grep -n -i 'obligation' .claude/commands/spec/tasks.md` (`:40`) and
`implement.md:15`. `CLAUDE.md` is **not** edited in this phase, so the *citation rule runs one way*
check is *no change to look for*; Phase 1 and 2 edit it, and each greps `.claude/` for what it changed
(`grep -rn 'ATTRIBUTE KIND\|plant\|--explain' .claude/`).

**Gates this phase moves.** `pagelint` **0 / 89** (the edited page keeps every banner and heading rule;
the opening sentence is not touched); `linkcheck` **170**; `blockcheck` **997 / 893 / 75 / 29**
(the edit is prose in a page with C# blocks, whose block count and verdicts do not change); the rest
**none**.

### Phase 4 — acceptance

Walks AC1–AC10 in the order the requirements fix (the no-instrument ones first: **2, 6 wording, 9**),
re-runs all nine gates, writes the friction and defect ledgers, and records D7 and D8 as *said / measured*.

## Phases and pull requests

```text
Phase 1  pagelint                     closes #211            1 PR   moves: plant count, README row 1 and line 248
Phase 2  blockcheck                   closes #212            1 PR   moves: baseline 892 → 893, row 9
Phase 3  readings + one sentence      ledger 86, 92, 94      1 PR   moves: none
Phase 4  acceptance                                          1 PR   moves: none
```

Phases 1 and 2 are independent and can be written in either order. Phase 3 follows phase 2, because it
cites `--explain`.

## Questions for the design review

1. **D7 — the closed spec.** Should `spec/018-compile_residual/tasks.md`'s *Blocks that stay FAILED*
   keep listing `Logging.md` #5 as history? *Recommend yes*; a closed spec is evidence, and 019's
   ledger records *said FAILED; measured BUILT*. P0-2 reads *"…is removed"*, which only a ruling can narrow.
2. **D8 — AC1's wording.** *"One more OK line"* is exceeded by four plants. *Recommend* ruling that
   AC1 means *at least one more*, because dropping the control would break the requirements' own
   two-way rule.
3. **Where does the opt-in list live?** A tuple in `blockcheck.py` (the design), or read from each
   package's `.targets`. *Recommend the tuple*: parsing MSBuild conditions is a second tool, and the
   one entry is re-derived by one `grep` at a pin bump.
4. **Should the message for `[TimeoutPolicy]` on `HandleAsync` name the replacement?** *Recommend yes*:
   `UseResiliencePipelineAsync`, as `FAQ.md` and `V10MigrationGuide.md` do. Depends on nothing.
5. **Open question 1 of the requirements** (one spec or two) stays **one spec**: the four phases are
   independent PRs, and nothing in the experiments argued for a split.

Requirements questions 4, 5 and 7 are closed as written; 2 and 6 are answered above (D3, D9) and the rulings below.

## Quality checklist

- [x] Self-contained; the subject, the four experiments and the deltas are explained from nothing
- [x] Every API named is resolved, with the command or the probe that did
- [x] Every number carries a command, or says it is cited from `tools/README.md` and re-run
- [x] Gate movement predicted per phase, including *none*
- [x] A re-verification table of *said → measured*, with the effect on the design
- [x] Controls are two-way: a present case and an absent one for Experiments A, B, C and D
- [ ] **Not measured:** the exact wording of the second-compile section of `--explain` beyond reusing
  `second.py`'s four columns; AC10 compares it to that script's output at implementation
