# Spec 019: Tooling Friction — Tasks

**Status:** **Complete — 30 of 30; ready for acceptance.** `.accepted` pending the maintainer's approval of § *Acceptance walk*. `README.md` § *Status Checklist* names the residual gap the next spec starts from. Tasks **APPROVED 2026-12-07** — `.tasks-approved`.
**Requirements:** approved 2026-11-23 · **Design:** approved 2026-12-07

**Four phases, 30 tasks, one pull request per phase.** Phases merge under `tools/README.md`
§ *One phase is one pull request*, in order, each before the next branch starts. Phases 1, 2 and 4
change no published page. Phase 3 changes one (`contents/ReactorAndProactor.md`), so it needs the
maintainer's sign-off, with the head-ref deletion asked for by name.

The phases are shaped by the design's deliverables, not by Research → Core → Supporting → Polish:
the probes already exist (`probe/`), so there is no research phase, and each tool changes together
with the corpus it checks. Phases 1 and 2 are independent and may run in either order; phase 3 follows
phase 2 because it cites `--explain`.

---

## 1. Standing obligations — stated once, binding every task

They are not repeated per task. A task that seems to need one restated has forgotten this section.

**The programme's six:**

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
   its prose
5. **Cite `CLAUDE.md`, `tools/README.md` and `design.md`; never restate them**
6. **Predict gate movement before the work, including "none"**, with the mechanism, from the design's
   per-phase tables. Then reconcile, and explain any difference rather than adopting the new number

**This spec's subject adds five:**

7. **Move the figure with its row.** Every commit that changes a gate figure changes the
   `tools/README.md` row in the same commit
8. **Run `python3 tools/pagelint.py --plant` after any rule edit**, and record the count it prints
9. **Name a block by page and ordinal, and re-measure the ordinal** at the commit you cite
10. **A criterion that counts a string says which string**, and is re-run at close
11. **A behavioural claim is run, with a control, against the released package** — never `src/`.
    Do not edit `../Brighter` or `../Darker`; probes live in `spec/019-tooling_friction/probe/`

**Merge discipline:** branch before committing; green gates before the PR opens; for a phase that
changes the published site, ask for sign-off and the head-ref deletion by name in the same breath,
then `gh pr merge N --merge --admin --delete-branch` once CI is green.

**Inherited, by citation:** 016's obligations 8–12 (`spec/016-compile_gate/tasks.md` § 1), 017's
13, 14, 16 and 17 (`spec/017-compile_repairs/tasks.md` § 1) and 018's obligation list
(`spec/018-compile_residual/tasks.md` § 1).

---

## 2. Predicted gate movement

Cited from `design.md` § *Deliverables*; reconciled at each phase's last task.

| Phase | `linkcheck` | `pagelint` | `--plant` | `blockcheck --report` | the rest |
|---|---|---|---|---|---|
| 1 | 170 (row 1 moves, number does not) | 0 / 89 / 162 | 5 → **9** of 9 | none | none |
| 2 | 170 | 0 / 89 / 162 | 9 of 9 | 997 / 892 / 76 / 29 → **997 / 893 / 75 / 29**, baseline 892 → 893 | none |
| 3 | 170 | 0 / 89 / 162 | 9 of 9 | 997 / 893 / 75 / 29 | none |
| 4 | 170 | 0 / 89 / 162 | 9 of 9 | 997 / 893 / 75 / 29 | none |

---

## Phase 1 — `pagelint`: #211, the fence rule, the plant count *(8 tasks, one PR, no page changes)*

- [x] **Task 1.1:** Take the phase's baseline and re-derive the figures it rests on
  - Input: `design.md` § *Experiments* B and C, § *What changed since the requirements*;
    `tools/pagelint.py:178–184`
  - Output: § *Phase 1 as executed* holds, each with its command and a second method that agrees:
    `SYNC_ONLY` re-derived at 10.8.2 (the recipe's output and `git grep -c 'class TimeoutPolicyAttribute'`),
    the indented-fence counts (`grep -rnE '^ {4,}(```|~~~)' contents/ | wc -l` and the `Page`-based
    histogram), the four `[TimeoutPolicy]` sites by file and line, and `python3 tools/pagelint.py --plant`
    printing **5 of 5**
  - Notes: any figure that differs from the design is recorded in § *Defect ledger* as *said / measured*
    before anything is edited

- [x] **Task 1.2:** Add `SYNC_ONLY` and extend rule 8 to read it
  - Input: `tools/pagelint.py` (`PAIRED`, `ATTR_KIND_RE`, `scan()`); `design.md` § *Phase 1*
  - Output: `SYNC_ONLY = ('TimeoutPolicy',)` beside `PAIRED`, with the recipe and its stated limit
    (direct `RequestHandlerAttribute` subclasses only) in its comment; `grep -c 'SYNC_ONLY' tools/pagelint.py`
    ≥ 2; the message for `[TimeoutPolicy]` above `HandleAsync` names `UseResiliencePipelineAsync`
    and does not name `TimeoutPolicyAsync`
  - Notes: for a `SYNC_ONLY` name the only wrong position is above `HandleAsync`

- [x] **Task 1.3:** Add rule 9, `INDENTED FENCE`
  - Input: `tools/pagelint.py` (`FENCE_RE`, `Page.prose`, the rule table); `design.md` § *Experiment C*
  - Output: a rule reporting a **prose** line matching `^( {4,}|\t)(`{3,}|~{3,})` as an error named
    `INDENTED FENCE`; `python3 tools/pagelint.py` reports **0** of them on the corpus
  - Notes: reads `page.prose` only, so a four-space line inside a legitimate fence is never a finding

- [x] **Task 1.4:** Make the plant table a tuple with a declared count, and add the four plants
  - Input: `tools/pagelint.py` `plant()` and its table; `design.md` § *Phase 1* plant table
  - Output: `PLANTS` and `EXPECTED_PLANTS = 9` at module level; `plant()` returns 1 and prints both
    numbers when they differ; four new plants — `[TimeoutPolicy]` above `HandleAsync` (expects
    `ATTRIBUTE KIND` ×1), above `Handle` (×0), a fence at four spaces (`INDENTED FENCE` ×1), the same at
    three (×0)
  - Notes: depends on 1.2 and 1.3

- [x] **Task 1.5:** Red-prove all three checks, two ways each
  - Input: tasks 1.2–1.4; standing obligation 3; AC1, AC4, AC5
  - Output: § *Phase 1 as executed* records the output of: a scratch page with `[TimeoutPolicy]` above
    `HandleAsync` → `ATTRIBUTE KIND` ×1, and above `Handle` → 0; a scratch page with a four-space fence →
    `INDENTED FENCE` ×1, at three → 0; one plant deleted → `--plant; echo $?` **non-zero**, restored → **0**;
    `--plant` → **9 of 9**
  - Notes: the scratch pages live outside `contents/` and are deleted after the run

- [x] **Task 1.6:** Update `CLAUDE.md` in the same commit as the rules
  - Input: `CLAUDE.md` § *Handler attributes match their handler*, § *The ledger*, § *Complete code blocks*;
    `design.md` § *Phase 1*
  - Output: § *Handler attributes match their handler* names `SYNC_ONLY`; § *The ledger* gains the two rows in
    the design (rule 8 via `SYNC_ONLY`, rule 9 `INDENTED FENCE`); one sentence says a fence needs at most three
    spaces of indent; `grep -c 'SYNC_ONLY' CLAUDE.md` ≥ 1; § *Heading qualification* untouched
  - Notes: `grep -rn 'ATTRIBUTE KIND\|plant\|INDENTED' .claude/` is read for any command quoting a fact this
    task changed (the citation rule runs one way, the dependency both)

- [x] **Task 1.7:** Move `tools/README.md`'s figures and plant prose
  - Input: `tools/README.md` row 1 (line 145) and line 248; ledger entry D2 and D9
  - Output: row 1 reads **170** with a paragraph in the form of the existing *"Rows … moved at …"* ones;
    line 248 states **nine** plants and *rules 8's and 9's*; row 2's figures unchanged
  - Notes: depends on 1.4

- [x] **Task 1.8:** Reconcile, then open the phase's pull request
  - Input: § *Predicted gate movement*; `tools/README.md` § *One phase is one pull request*
  - Output: § *Phase 1 as executed* has the nine gates' output against the prediction row 1, every difference
    explained; the PR is open with `Closes #211`; the sign-off asked is for merge only (no page changed)
  - Notes: ends with `python3 tools/linkcheck.py`, `python3 tools/pagelint.py` and `--plant`

---

## Phase 2 — `blockcheck`: #212, and `--explain`'s second compile *(9 tasks, one PR, no page changes)*

- [x] **Task 2.1:** Take the phase's *before* and re-derive what the pin carries
  - Input: `design.md` § *Experiment A*; `probe/analyzers/select.py`; `tools/blockcheck.py --report`
  - Output: `before.txt` from `python3 tools/blockcheck.py --report` at the commit before the change (997 / 892
    / 76 / 29), kept under `spec/019-tooling_friction/probe/`; § *Phase 2 as executed* records, by two
    methods, the 348 packages and 18 that ship `analyzers/` (`project.assets.json` and a directory walk of the
    package cache), and `Logging.md` #5's ordinal re-measured with the command
  - Notes: standing obligation 9

- [x] **Task 2.2:** Build the analyzer list in `blockcheck.py`
  - Input: `tools/blockcheck.py` staging code; `probe/analyzers/select.py`; `design.md` § *Phase 2*
  - Output: `analyzer_list(pin)` and `OPT_IN_GENERATORS = ('Microsoft.Extensions.Configuration.Binder',)` with
    its re-derivation recipe in the comment; `analyzers.txt` written into each pin's staged directory; a
    package whose `roslyn`/`dotnet` folder is missing ends the run with **exit 2** and "nothing was checked"
  - Notes: the opt-in claim is re-derived from the package's `.targets`, with the command, not copied from the design

- [x] **Task 2.3:** Run the generators in `Program.cs`, one compilation per block
  - Input: `tools/blockcheck/Program.cs`; `probe/analyzers/blockcheck-generators.patch`
  - Output: `Program.cs` reads `<blocksDir>/analyzers.txt` when present, loads each generator once, runs
    `CSharpGeneratorDriver.RunGeneratorsAndUpdateCompilation` on each block's own compilation, and a generator
    that throws is printed while the block's verdict stands; the header's one-compilation-per-block rule is
    still cited and still true
  - Notes: depends on 2.2

- [x] **Task 2.4:** Make `--explain` print the second compile
  - Input: `tools/blockcheck.py` `--explain` (`:48`, `:1386`); `spec/018-compile_residual/probe/second.py`; D10
  - Output: `python3 tools/blockcheck.py --explain <id>…` prints, after the first compile's errors, the second
    compile's rows as `id<TAB>code<TAB>line:col<TAB>message`; usage text updated; no new flag
  - Notes: depends on 2.3

- [x] **Task 2.5:** Red-prove the analyzer input, three ways
  - Input: standing obligation 3; AC3; `design.md` § *Phase 2* red-proof
  - Output: § *Phase 2 as executed* records: a scratch page with a `[LoggerMessage]` partial is **BUILT**; the
    same page with `analyzers.txt` emptied is **FAILED `CS8795`**; a scratch page carrying that partial plus a
    deliberate `CS0103` is still **FAILED**; with the Binder generator added to `analyzers.txt` by hand, the three
    scaffold units named in `design.md` § *Experiment A* report `CS9137` (known present), and with it dropped
    by `OPT_IN_GENERATORS` they report none (known absent); and `analyzer_list` run against a pin whose package
    folder has been renamed exits **2** with "nothing was checked", while the intact pin exits 0
  - Notes: the scratch pages are staged outside `contents/` and deleted

- [x] **Task 2.6:** Run `--report` after, diff against *before*, and write the baseline row
  - Input: `before.txt`; `tools/blockcheck/baseline.tsv`; `design.md` § *Experiment A*
  - Output: `after.txt`; `diff <(grep -E '^(BUILT|FAILED|SKIPPED)\s' before.txt) <(… after.txt)` prints exactly
    **one** changed row, `Logging.md` #5 FAILED → BUILT, with **0 findings**; `baseline.tsv` gains
    one row for `contents/Logging.md` ordinal 5, its scaffold written as `Block.name` records it (not copied from the
    design) and its ref the commit and its count reads **893**; D7 is recorded in
    § *Defect ledger* as *said FAILED; measured BUILT*, with 018's closed `tasks.md` left unedited
  - Notes: any other moved block is a finding, listed here by page and ordinal before anything is changed

- [x] **Task 2.7:** Compare `--explain` to the 018 probe
  - Input: AC10; `spec/018-compile_residual/probe/second.py`; one block it names as mixed
  - Output: § *Phase 2 as executed* shows `--explain <id>` against `second.py` on the same block, and the rows
    agree on code, line and column; one block that builds is also run, and prints no second-compile rows
  - Notes: depends on 2.4. The control is the block that builds. Ruled (defect ledger row 5): compare on a
    planted mixed scratch page **and** on a real corpus FAILED block where both sections are equal, with
    `Logging_5` (builds) as the control

- [x] **Task 2.8:** Update `tools/README.md` and `CLAUDE.md` with the figures
  - Input: `tools/README.md` row 9; `CLAUDE.md` § *Compiling an example, and against what*
  - Output: row 9 reads **997 / 893 / 75 / 29** with a paragraph on what the analyzers do and the opt-in;
    `CLAUDE.md` gains one sentence that the build runs the generators a reader's project would; `grep -rn
    '--classify\|--explain\|blockcheck' .claude/` read for anything those edits falsify
  - Notes: standing obligation 7 — one commit with the number

- [x] **Task 2.9:** Reconcile, then open the phase's pull request
  - Input: § *Predicted gate movement*; `tools/README.md` § *One phase is one pull request*
  - Output: § *Phase 2 as executed* has the nine gates against prediction row 2, every difference explained;
    PR open with `Closes #212`; `python3 tools/pagelint.py --plant` still **9 of 9**
  - Notes: ends with the same three commands as 1.8

---

## Phase 3 — the readings and one sentence *(6 tasks, one PR, changes one page)*

- [x] **Task 3.1:** Re-run the mixed-pipeline probe against 10.8.2
  - Input: `design.md` § *Experiment D*; `probe/pipeline-mix`
  - Output: § *Phase 3 as executed* holds the probe's output for all eight cases: the four mixes throw
    `ConfigurationException`, the four controls do not, and the host starts with all eight registered
  - Notes: standing obligation 11; this re-runs after phase 2 so the recorded run is the one the sentence cites

- [x] **Task 3.2:** Reword the `**Critical:**` sentence in `contents/ReactorAndProactor.md`
  - Input: `contents/ReactorAndProactor.md:73`; task 3.1's output
  - Output: the sentence replacing *"will cause runtime errors"* says mixing throws `ConfigurationException`
    when Brighter builds the pipeline, at the first dispatch of that request, not at startup; the banner,
    opening sentence and every `##` heading are untouched (`git diff --stat` shows one line changed)
  - Notes: re-measure the line with `grep -n 'Mixing sync and async' contents/ReactorAndProactor.md`

- [x] **Task 3.3:** Add the two readings to `.claude/commands/spec/tasks.md`
  - Input: `.claude/commands/spec/tasks.md` (standing obligations at `:40`); `design.md` § *Phase 3*
  - Output: two bullets: a phase opens by reading `git diff --name-only <last close> <phase base> -- contents`
    and every block a non-programme PR changed (ledger 86); a recurrence check is a shape check over blocks
    through `pagelint.Page`, committed, and red-proven three ways (ledger 94)

- [x] **Task 3.4:** Add the same two to `implement.md` and `ralph-implement.md`
  - Input: `.claude/commands/spec/implement.md` (`:15`), `.claude/commands/spec/ralph-implement.md`
  - Output: each file carries both readings at the step that opens a phase; `grep -c 'git diff --name-only'
    .claude/commands/spec/{tasks,implement,ralph-implement}.md` is ≥ 1 in each
  - Notes: depends on 3.3; cites, does not restate, the wording

- [x] **Task 3.5:** Check prose and permission in both directions on the three command files
  - Input: standing obligation 4; the three files' frontmatter `allowed-tools`
  - Output: § *Phase 3 as executed* lists, per file, each tool its prose names against its grant, and each grant
    against the prose that reaches it, with the command used; none missing, none unreached
  - Notes: the check is a script or a grep, committed or quoted, not an impression

- [x] **Task 3.6:** Reconcile, then open the phase's pull request
  - Input: § *Predicted gate movement*; `tools/README.md` § *One phase is one pull request*
  - Output: § *Phase 3 as executed* has the nine gates against prediction row 3; PR open; **the sign-off asked
    for names the changed page and the head-ref deletion** in the same breath, since a published page changed
  - Notes: ends with `python3 tools/urlmap.py --verify` because a page changed, though no URL should move

---

## Phase 4 — Acceptance *(7 tasks, one PR, no page touched)*

- [x] **Task 4.1:** Walk the criteria with no instrument first: **2, 6 (wording) and 9**
  - Input: `requirements.md` § *Acceptance criteria*; the diffs of phases 1–3
  - Output: § *Acceptance walk* records, for each of the three, what was read, against what, and by whom; AC2 also
    shows `grep -c 'SYNC_ONLY' tools/pagelint.py CLAUDE.md`
  - Notes: the maintainer reads AC2's `CLAUDE.md` text against the `pagelint.py` diff, AC6's sentence and AC9's
    placement

- [x] **Task 4.2:** Walk the criteria that have an instrument: **1, 3, 4, 5 and 10**
  - Input: `requirements.md` § *Acceptance criteria*; the red-proof outputs of phases 1 and 2
  - Output: § *Acceptance walk* names, per criterion, the command and its output, re-run at close rather than
    quoted from the phase

- [x] **Task 4.3:** Walk AC7 and AC8: every gate against its README row, and both issues closed
  - Input: `tools/README.md` rows 1–9; AC7, AC8
  - Output: the nine gate commands, `python3 tools/urlmap.py` and `--verify`, each with output beside the
    README figure; `gh issue view 211 --json state,closedByPullRequestsReferences` and `212` showing CLOSED
    with the merged PR; `git log -p -- tools/README.md` shows each moved figure moved in its own commit
  - Notes: a gate reporting exit 2 is recorded as unchecked, never as clean

- [x] **Task 4.4:** Run the backwards check
  - Input: the ref the spec started from (`2735b4d`)
  - Output: `git diff --stat 2735b4d -- contents/` lists **only** `contents/ReactorAndProactor.md`; `git -C ../Brighter status --short`
    and `git -C ../Darker status --short` print nothing, and every other changed file in
    `git diff --stat 2735b4d` is one the design names
  - Notes: anything else is recorded in § *Defect ledger*, not tidied away

- [x] **Task 4.5:** Write the defect ledger
  - Input: every *said / measured* row recorded in phases 1–3, and design D1–D10
  - Output: § *Defect ledger* with a *found by* column distinguishing the instrument's wins from the
    re-derivation's; D7 (*said FAILED; measured BUILT*) and D8 (*AC1 said one more; measured four*) are rows

- [x] **Task 4.6:** Write the friction ledger
  - Input: the spec's own record of where the workflow got in the way
  - Output: § *Friction ledger*, numbered from **101**, continuing 018's 81–100, one row per cost with what it
    cost and what the next spec should do

- [x] **Task 4.7:** Close: README checklist and the residual gap
  - Input: `spec/019-tooling_friction/README.md`; § *Defect ledger*
  - Output: the README's status and checklist updated to the finished state; one sentence naming the residual
    gap, which is the line the next spec starts from; the totals line below matches `grep -c '^- \[.\] \*\*Task'`
  - Notes: `.accepted` is written only after the maintainer approves the walk

---

## Phase 1 as executed

Branch `spec/019-phase-1-pagelint`, from `a239daa`. Brighter tag `10.8.2`.

### Task 1.1 — baseline re-derived

| Figure | Method 1 | Method 2 | Agree |
|---|---|---|---|
| Sync-only handler attribute | `git -C ../Brighter grep -hE 'class [A-Za-z]+Attribute *: *RequestHandlerAttribute' 10.8.2 -- src`, 23 handler attributes, none `…Async` without a sync twin, one sync without an async twin: `TimeoutPolicy` | `git grep -c 'class TimeoutPolicyAttribute'` → 1, `'class TimeoutPolicyAsyncAttribute'` → 0 | yes |
| Attribute pairs | the `PAIRED` recipe over all 52 `…Attribute` classes → **13** | `len(pagelint.PAIRED)` → **13**; the direct-subclass filter lists 11, and the other two (`BulkDepositCallSite`, `DepositCallSite`) derive through another base | yes |
| Indented fences at 4+ spaces or a tab | `grep -rnE '^ {4,}(```\|~~~)' contents/ \| wc -l` → **0**; `grep -rnP '^\t+(```\|~~~)'` → **0** | indent histogram over every fence line → `Counter({3: 24})` | yes |
| `[TimeoutPolicy` attribute sites | `grep -rnE '^\s*\[TimeoutPolicy' contents/` → **4**: `MigratingToPollyV8.md:77` and `:278`, `FAQ.md:578`, `V10MigrationGuide.md:287` | `grep -rn 'TimeoutPolicy(' contents` → 5, the fifth being a comment, `PolicyRetryAndCircuitBreaker.md:169` | yes |
| Plants | `python3 tools/pagelint.py --plant` → **5 of 5** | — | design says 5 |

Nothing differs from `design.md`. The defect ledger gains no row from this task.

### Task 1.5 — red-proofs

`pagelint.py <path>` refuses a path outside `contents/`, so the scratch pages were run
two ways. **Method 1, module API:** four scratch pages in the session scratchpad (H1,
`Reference` banner, an opening sentence, then the case), read with
`pagelint.check_attribute_kind(pagelint.Page(path, rel, lines))` and
`pagelint.check_indented_fence(...)`. **Method 2, real CLI:** each page copied in turn to
`contents/ZzScratch019.md` (untracked, not in `SUMMARY.md`), run per-file and repo-wide,
then deleted. `--changed` was not exercised: an untracked file is in no diff.

| Case | Method 1 (API) | Method 2 (`pagelint.py contents/ZzScratch019.md`) | Repo-wide with the page present |
|---|---|---|---|
| `[TimeoutPolicy]` above `HandleAsync` | `ATTRIBUTE KIND` ×1 | `ATTRIBUTE KIND` ×1, exit **1** | 1 error, 163 pages, exit **1** |
| `[TimeoutPolicy]` above `Handle` (control) | ×0 | 0 errors, 0 warnings, exit **0** | — |
| ```` ```csharp ```` fence at four spaces | `INDENTED FENCE` ×1 | `INDENTED FENCE` ×1, exit **1** | 1 error, 163 pages, exit **1** |
| ```` ```csharp ```` fence at three spaces (control) | ×0 | 0 errors, exit **0** — one `USING DIRECTIVES` warning, the block having no `using` | — |

```text
contents/ZzScratch019.md:12: ATTRIBUTE KIND: [TimeoutPolicy] has no async form, and is on HandleAsync. Use [UseResiliencePipelineAsync], or mark the block <!-- pagelint: attr-mismatch-intended <reason> --> if the mismatch is the point
contents/ZzScratch019.md:9: INDENTED FENCE: a fence takes at most three spaces of indent; at four, or a tab, it is read as an indented code block and no gate sees the code in it
```

After deletion: `git status --porcelain` → empty; `python3 tools/pagelint.py` → exit 0,
`0 errors, 89 warnings (using-directive debt: 89 blocks across 29 pages) across 162 pages.`

**AC5.** The plant `a csharp fence at three spaces` deleted from `PLANTS` in the working
tree, then restored with `git checkout tools/pagelint.py`:

```text
$ python3 tools/pagelint.py --plant >out.txt; echo "exit $?"     # one plant deleted
exit 1
PLANTS has 8 entries, EXPECTED_PLANTS is 9: the table and the count must change together.

$ python3 tools/pagelint.py --plant >out.txt; echo "exit $?"     # restored
exit 0
9 of 9 plants behave.
```

`git diff --stat tools/pagelint.py` → empty afterwards.


### Task 1.8 — reconciliation against prediction row 1

| Gate | Predicted | Measured | Reconciled |
|---|---|---|---|
| `linkcheck` | 170, unchanged | 170 files, 0 broken (`find` over the walked roots → 170) | yes |
| `pagelint` | 0 / 89 / 162 | 0 errors, 89 warnings, 162 pages, 1 `attr-mismatch-intended` block | yes |
| `pagelint --plant` | 5 → 9 of 9 | 9 of 9 | yes |
| `blockcheck --report` | none | 997 blocks: 892 BUILT, 76 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE; 0 findings | yes |
| shape | none | 0 failures, 161 pages | yes |
| redirects | none | 0 failures, 77 entries | yes |
| `symbolcheck` | none | 25 entries, 161 pages, 14 silenced, none found | yes |
| `versioncheck` | none | 0 stale of 18 | yes |
| `optioncheck` | none | 0 mismatches, 59 tables, 538 rows | yes |
| `--verify` | none | 161 predicted = 161 published | yes |

Nothing moved that was not predicted. PR #223 is open with `Closes #211`.

## Phase 2 as executed

Branch `spec/019-phase-2-blockcheck`, from `f3cd3c7`. Brighter tag `10.8.2`.

### Task 2.1 — the *before*, and what the pin carries

`probe/before.txt` is `python3 tools/blockcheck.py --report` at `f3cd3c7`, the three builds first
(`tools/README.md` row 9's recipe), exit **0**.

| Figure | Method 1 | Method 2 | Agree |
|---|---|---|---|
| `--report` | summary line: `997 blocks: 892 BUILT, 76 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`; `0 findings, 29 skipped`; `baseline: 892 blocks required to build` | `grep -cE '^(BUILT\|FAILED\|SKIPPED\|NOT_COMPILABLE)\s' before.txt` → 997; per verdict `grep -cE '^<V>\s'` → 892 / 76 / 29 / 0; `grep -vcE '^\s*(#\|$)' tools/blockcheck/baseline.tsv` → 892 | yes |
| Packages in the main pin | `project.assets.json`, `libraries` of `type: package` → **348** | a directory walk of the pin's `packageFolders`, each library's `path` → **348** found: 335 in `~/.nuget/packages/`, 13 in `/usr/local/share/dotnet/sdk/NuGetFallbackFolder` | yes |
| …that ship `analyzers/` | `project.assets.json`, a `files` entry under `analyzers/` → **18** | the same walk, an `analyzers/` directory on disk → **18**, the same 18 names | yes |
| `Logging.md` #5's ordinal | `python3 tools/blockcheck.py --list \| grep Logging.md` → ordinal **5**, `types`; `--show contents/Logging.md 5` → lines 121–130, the `[LoggerMessage]` partial | `` grep -nE '^ {0,3}```' contents/Logging.md `` → the fifth ```` ```csharp ```` opens at line **121**; `grep -rnE '^\s*\[(LoggerMessage\|JsonSerializable\|OptionsValidator\|GeneratedRegex)' contents` → 1 line, `Logging.md:127`, inside it | yes |

`before.txt`'s row: `FAILED	contents/Logging.md	5	Logging_5	1	CS8795`.

The 18: seven `AWSSDK.*`, `BenchmarkDotNet.Annotations`, `Dapper.AOT`,
`Microsoft.CodeAnalysis.Analyzers`, `Microsoft.EntityFrameworkCore.Analyzers`,
`Microsoft.Extensions.Configuration.Binder`, `Microsoft.Extensions.Logging.Abstractions`,
`Microsoft.Extensions.Options`, `System.ClientModel`, `System.Text.Json`, `TickerQ`, `xunit.analyzers`.

The pin resolves from **two** package folders, not one. `select.py` reads `packageFolders[0]` only.
That is right at this pin, since all 18 analyzer packages are in the first folder and none of the 13
in the fallback folder ship `analyzers/`. It bears on task 2.2: `analyzer_list` should look in every
`packageFolders` entry. And the *missing folder → exit 2* rule should cover the packages that ship
`analyzers/`, because a lookup in the first folder alone misses 13 packages that are present.

A restore in a scratch copy under SDK 9.0.100 (CI's `9.0.x`) gives the same 348 / 18 and the same
library set as the repo's `obj/`, which was restored under SDK 11.0.100.

Nothing differs from `design.md`. The defect ledger gains no row from this task.

### Task 2.2 — the analyzer list

`tools/blockcheck.py` gains `ROSLYN = (4, 11)`, `OPT_IN_GENERATORS`, `AnalyzerError` and
`analyzer_list(pin)`. `stage_by_pin` writes each pin's `analyzers.txt` beside its `index.tsv`, and an
`AnalyzerError` is a staging failure, so `--report`, `--explain` and `--classify` exit **2** with
*nothing was checked*. The exit-2 inventory gains state **12**. `analyzer_list` searches every
`packageFolders` entry and joins each library's `path` field (defect ledger row 3). Per package it loads
the highest usable `roslynX.Y/cs` folder, else `dotnet/cs`, plus the language-agnostic assemblies directly
in `analyzers/dotnet/`, never a `vb` folder (row 4, ruled). Of the 18 analyzer-shipping packages on the
main pin (19 on v4), only `Dapper.AOT` 1.0.48 uses `analyzers/dotnet/` — two assemblies,
`Dapper.AOT.Analyzers.dll` and `Microsoft.SqlServer.TransactSql.ScriptDom.dll` — and none uses both it
and a `cs` folder, so nothing can be included twice.

| Figure | Method 1 | Method 2 | Agree |
|---|---|---|---|
| Opt-in generator packages, both pins | the recipe in `OPT_IN_GENERATORS`'s comment (the targets of every package that ships `analyzers/`, an `<Analyzer Remove` guarded by `'$(…)' != 'true'`) → **1** line per pin, `Microsoft.Extensions.Configuration.Binder.targets:'$(EnableConfigurationBindingGenerator)' != 'true'` | `python3` over the same targets, every `<Analyzer Remove` per package: only Binder, Logging.Abstractions, Options and System.Text.Json have one; `grep -oE "Condition=\"'\$\((Disable\|Enable)[A-Za-z]+\)' (==\|!=) 'true'\""` on their `netstandard2.0` targets → Logging, Options and STJ `Disable… == 'true'` (opt-out), Binder `Enable… != 'true'` (opt-in) | yes |
| Analyzer folder layouts, both pins | `python3` over each pin's `project.assets.json`, the `dirname` of every `analyzers/**.dll` per library → 18 packages main, 19 v4; folders seen: `dotnet/cs`, `dotnet/roslynX.Y/cs`, `dotnet/vb` (`Microsoft.CodeAnalysis.Analyzers` only) and bare `dotnet` (`Dapper.AOT` only) | `ls -R ~/.nuget/packages/dapper.aot/1.0.48/analyzers` → `dotnet/` holds the two assemblies and no subfolder; `ls …/microsoft.codeanalysis.analyzers/3.11.0/analyzers/dotnet` → `cs vb` | yes |
| `analyzers.txt`, main pin | `analyzer_list('main')` → **27** paths from **17** packages (the 18, less Binder; `Dapper.AOT` contributes 2) | a walk of the package folders on disk, not the assets `files` lists — per package `os.listdir` of `analyzers/dotnet/*.dll` plus the highest `roslynX.Y/cs` ≤ 4.11 else `cs` — sorted, then `diff` against `analyzer_list` sorted → no difference, 27 lines each | yes |
| `analyzers.txt`, v4 pin | `analyzer_list('v4')` → **29** paths from **18** packages (`AWSSDK.Core` 4.x ships analyzers too) | the same disk walk, `diff` → no difference, 29 lines each | yes |
| Written per pin | `stage_by_pin(enumerate_blocks(), <scratch>)` → `main/analyzers.txt` 27 lines, `v4/analyzers.txt` 29; `sort -u \| wc -l` → 27 and 29 | `grep -c dapper.aot` → 2 and 2; `grep -c /vb/` → 0 and 0; `grep -ci binder` → 0 and 0; `grep -c Logging.Generators` → 1 and 1 | yes |
| A missing language-agnostic assembly → `AnalyzerError` | a copy of the main pin's `project.assets.json` with `analyzers/dotnet/Missing.Generator.dll` added to `Dapper.AOT`'s files, `PINS['main']` pointed at it: `analyzer_list('main')` → *Dapper.AOT/1.0.48: …/analyzers/dotnet/Missing.Generator.dll is missing* | control, the repo's own assets file: 27 paths, no error | yes |
| Corpus use of `Dapper.AOT` | `grep -rn 'DapperAot\|Dapper.AOT' contents \| wc -l` → **0** | `grep -rln '\[DapperAot' contents` → no file; its interceptors run only under `[DapperAot]`, so no verdict is expected to move when task 2.3 loads the list | yes |
| Missing folder → exit 2 | a copy of the main pin's `project.assets.json` whose first package folder is renamed, `PINS['main']` pointed at it: `blockcheck.main(['--report', out])` → **exit 2**, *AWSSDK.DynamoDBv2/3.7.513.4: its package folder awssdk.dynamodbv2/3.7.513.4 is in none of the main pin's package folders (…): nothing was checked*, no report file | control, the same copy intact: `analyzer_list('main')` → 27 paths | yes |
| `--report` unchanged (`Program.cs` reads `analyzers.txt` from task 2.3) | after the row-4 ruling, `python3 tools/blockcheck.py --report after22.txt`, exit **0**: `997 blocks: 892 BUILT, 76 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `0 findings, 29 skipped`, `baseline: 892 blocks required to build` | `diff <(grep -E '^(BUILT\|FAILED\|SKIPPED\|NOT_COMPILABLE)\s' probe/before.txt) <(… after22.txt)` → no difference; per verdict `grep -cE '^<V>\s'` → 892 / 76 / 29 / 0 | yes |

`python3 tools/blockcheck.py --explain Logging_5` still prints `CS8795` at `10:32`; `pagelint` 0 errors /
89 warnings / 162 pages; `linkcheck` 170 files. Ledger rows 3 and 4 are from this task.

### Task 2.3 — the generators in `Program.cs`

`Program.cs` reads `<blocksDir>/analyzers.txt` when it is present and loads each generator once, before the
block loop. Each block gets a new `CSharpGeneratorDriver` (parse options `Parse`), and
`RunGeneratorsAndUpdateCompilation` runs on that block's own compilation. The verdict reads the compilation
that comes back. The header's one-compilation-per-block section is kept, and a paragraph now says why the
generators keep the rule. Three places go further than `probe/analyzers/blockcheck-generators.patch`:

- **A generator that throws** is reported by Roslyn as a warning (`CS8784`/`CS8785`), not raised, so the
  patch's error filter never saw it. The tool reads `GetRunResult().Results[].Exception` and prints
  `generator failed: <id>\t<generator>\t<exception>` to stderr. The verdict comes from the compilation.
- **Errors a generator reports** count in the verdict, as they would in a reader's build. Errors located in a
  generated tree count against the block, not the scaffold unit. At this pin neither changes a row (see the
  diff below).
- **A listed assembly that is missing or that Roslyn cannot load** ends the run with **exit 2** and *NOTHING
  WAS CHECKED*, the same as a missing reference. With no `analyzers.txt` the tool prints *no analyzers.txt: no
  source generators run*, so a run without generators never passes for one with them.

| Figure | Method 1 | Method 2 | Agree |
|---|---|---|---|
| `--report` after | `python3 tools/blockcheck.py --report after23.txt` (scratch), the three builds first, exit **1**: `997 blocks: 893 BUILT, 75 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`; `1 findings, 29 skipped`; `baseline: 892 blocks required to build` | per verdict `grep -cE '^<V>\s' after23.txt` → 893 / 75 / 29 / 0 | yes |
| Rows that moved | `diff <(grep -E '^(BUILT\|FAILED\|SKIPPED\|NOT_COMPILABLE)\s' probe/before.txt) <(… after23.txt)` → one changed row, `FAILED contents/Logging.md 5 Logging_5 1 CS8795` → `BUILT … 0`. Error counts and codes are part of the row, so no other block's codes moved either | the tool run directly on one staged main pin, with and without `analyzers.txt`: `969 blocks, 865 built` → `866 built`, and `diff` of the two row files → only `Logging_5` | yes |
| The one finding | `----- builds and is not baselined (1) -----`: `contents/Logging.md:121 block 5 -- BUILT, not in the baseline. Add: contents/Logging.md 5 LoggingContext.cs <ref>`. This is expected until task 2.6 writes the row | — | — |
| Generators loaded | stderr: `27 analyzer assemblies, 7 source generators` (main), `29 analyzer assemblies, 7 source generators` (v4 pin) | a scratch lister (Roslyn 4.11, the same loader) over `main/analyzers.txt` → 7: `Dapper.AOT`'s `DapperInterceptorGenerator` and `TypeAccessorInterceptorGenerator`, `LoggerMessageGenerator`, `OptionsValidatorGenerator`, `ModelReaderWriterContextGenerator`, `JsonSourceGenerator`, `TickerQIncrementalSourceGenerator`. That is design's six, less Binder (opt-in), plus `Dapper.AOT`'s two (ledger row 4) | yes |

**Sanity control, obligation 11** (the full red-proofs are task 2.5). `Logging_5` with `analyzers.txt`:
`--explain` → `0 diagnostics`. With the file moved aside: `CS8795 10:32 Partial method
'Log.BuildingSendPipelineForCommand(ILogger, Type, string)' must have an implementation part…`.

**The throw path, two-way.** A scratch `IIncrementalGenerator` that always throws, appended to a copy of
`main/analyzers.txt`: exit 0, `28 analyzer assemblies, 8 source generators`, and **969** `generator failed:`
lines, one per block, including `Logging_5`. The row file is **identical** to the run without it
(`866 built`, `Logging_5 BUILT`), because the verdict stands. Control, without it: **0** `generator failed:`
lines.

**The load path, two-way.** `analyzers.txt` plus `/nonexistent/Missing.Generator.dll` → exit **2**, `1
analyzer load failure(s) … missing`, *NOTHING WAS CHECKED*, no row file. Plus a text file named
`Bad.Generator.dll` → exit **2**, `UnableToLoadAnalyzer: PE image doesn't contain managed metadata`. The
control is the intact list: exit 0.

**The header's rule is still true.** `tools/blockcheck/plants` with no `analyzers.txt`, and a copy with
`main/analyzers.txt`, give the same seven rows. `Plant_Leak_B` is **FAILED `CS0246`** in both, so a type
declared in one block still cannot reach another. `python3 tools/blockcheck.py --explain Logging_5` → `0
diagnostics`; `--explain TutorialFirstCommand_2` → 3 × `CS0246`, unchanged; `--classify` exit 0.

### Task 2.4 — `--explain` prints the second compile

`mode_classify`'s staging, first compile and `using` rounds move into `second_compile(page_blocks,
blocks, staged)`. `--classify` and `--explain` both call it, so the second compile `--explain` prints
is the same one that decides a `--classify` row. The helper keeps the tool's own `--explain` lines
from the last round that rewrote each block, so the rows are the rewritten file's, as
`probe/second.py` explains the stage it keeps. `--explain` prints the first compile unchanged, then
for each named block that FAILED (and is not skipped) the second compile's rows on stdout in the same
four columns. The section start, the `using`s each block got and a diagnostics count go to stderr.
Usage text and docstring are updated, and so is the `--explain` bullet in `tools/README.md`. No flag
was added. `Program.cs` is not touched, so no rebuild.

| Check | Method 1 | Method 2 | Agree |
|---|---|---|---|
| `--classify` unchanged by the refactor | `python3 tools/blockcheck.py --classify`, exit 0, 75 rows; `git show HEAD:tools/blockcheck.py` run the same way → `diff` of stdout: no difference | `diff` of stderr, the `staged in <tmpdir>` line dropped: no difference. Both read `75 FAILED … 1 parse, 0 built-by-using, 4 defect, 38 same-page, 3 values, 29 page-type`, *settled after 0 round(s)* | yes |
| Mixed set, known present | a scratch page `contents/ZzScratchSecondCompile.md` (deleted after the run): one `types` block with `new Stopwatch()` and `int count = "text";`. `--explain ZzScratchSecondCompile_1` exit 0 → first: `CS0246 7:25 Stopwatch`, `CS0029 8:21`. Stderr `second compile: …: using System.Diagnostics`. Second: `CS0029 9:21` only | `spec/018-compile_residual/probe/second.py <scratch> contents/ZzScratchSecondCompile.md` → `ZzScratchSecondCompile_1 CS0029 9:21 Cannot implicitly convert type 'string' to 'int'`. `diff` against `--explain`'s second section: identical | yes |
| A block that builds, known absent | `--explain Logging_5` → first `0 diagnostics`. Stderr `second compile: 0 of 1 block(s) FAILED …`, `0 diagnostics`. No stdout row | `--explain Logging_5 ProjectionQueryPatterns_3` → second-compile rows only for `ProjectionQueryPatterns_3`, none for `Logging_5` | yes |
| A FAILED block nothing is supplied to | `--explain ParameterizedQueryPatterns_2` → stderr `no \`using\` resolves, nothing supplied`. Its 3 second rows (`CS0246 11:23`, `CS0246 21:9`, `CS0117 30:17`) repeat the first's | `ProjectionQueryPatterns_3` (`parse`) → stderr `does not parse, nothing supplied`, 3 rows repeated. That matches `second.py`, which explains every FAILED block on the kept stage | yes |
| No corpus block is mixed | `--explain` on all 75 FAILED ids (`awk -F'\t' '$1=="FAILED"{print $4}'` over the report) → exit 0, `75 blocks explained, 249 diagnostics`, then `second compile: 75 of 75 …, settled after 0 round(s)`, `249 diagnostics`. `grep -c 'nothing supplied'` → **75** | stdout 498 lines; the first 249 and the last 249, sorted, are equal. `--classify`: *settled after 0 round(s)*, `0 built-by-using` | yes |
| `--report` | `python3 tools/blockcheck.py --report` exit 1 → `997 blocks: 893 BUILT, 75 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `1 findings, 29 skipped`, the one finding is `Logging.md` block 5 not baselined (task 2.6) | `diff` against `probe/before.txt`'s verdict rows → only `Logging_5` FAILED → BUILT; per verdict `grep -cE` → 893 / 75 / 29 / 0 | yes |

Today **no corpus block** is given a `using`. `--classify` settles after 0 rounds and has 0
`built-by-using`. So on every corpus block, `--explain`'s second section repeats the first compile's
rows. Only a planted block shows the two sections differ. Task 2.7's comparison needs that scratch
block, or a block that a later change makes resolvable, because no "mixed" block exists in
`contents/` at this commit. `pagelint` 0 errors / 89 warnings / 162 pages; `linkcheck` 170 files;
`grep -rn -- '--explain' .claude/` → no hit, so nothing there is falsified.

### Task 2.5 — the analyzer input, red-proven

The three builds first (`tools/README.md` row 9's recipe), 0 errors each. Two scratch pages in the
session scratchpad, never under `contents/`: `ZzScratch025Logger.md` (H1, `Reference` banner, an
opening sentence, then one `types` block: `using System;`, `using Microsoft.Extensions.Logging;`, an
`internal static partial class OrderLog` with a `[LoggerMessage(LogLevel.Information, "Order placed:
{OrderId}")]` partial `OrderPlaced(ILogger, string)`) and `ZzScratch025Mixed.md` (the same block, plus a
method `Place(ILogger logger)` calling `OrderPlaced(logger, undeclaredOrderId)`, a deliberate `CS0103`).

**Method 1, staged outside `contents/`.** A driver builds each page with `pagelint.Page`, passes
`{rel: page}` to `blockcheck.enumerate_blocks`, and stages with `blockcheck.stage_by_pin` into the
scratchpad, so `analyzers.txt` is the one the tool writes (27 lines). The Roslyn tool then runs on that
directory directly (`dotnet tools/blockcheck/bin/Release/net9.0/blockcheck.dll <dir> <refs.txt>`). The
list is emptied in the **staged copy** with `: > stage/main/analyzers.txt`, never in a tracked file.
**Method 2, the real CLI.** Both pages copied to `contents/` (untracked, not in `SUMMARY.md`),
`blockcheck.py --explain` and `--report` run, then both deleted.

| Case | Method 1 (staged in the scratchpad) | Method 2 (`blockcheck.py`, page in `contents/` for the run) | Agree |
|---|---|---|---|
| `[LoggerMessage]` partial, generators loaded (known present) | `27 analyzer assemblies, 7 source generators`; `ZzScratch025Logger_1 BUILT 0`; `--explain` → no row | `--report` row `BUILT contents/ZzScratch025Logger.md 1 ZzScratch025Logger_1 0`; `--explain` → no first-compile row for it, `second compile: 1 of 2 block(s) FAILED` (the other page) | yes |
| The same page, `analyzers.txt` emptied (known absent) | `0 analyzer assemblies, 0 source generators`; `ZzScratch025Logger_1 FAILED 1 CS8795`; `--explain` → `CS8795 9:32 Partial method 'OrderLog.OrderPlaced(ILogger, string)' must have an implementation part because it has accessibility modifiers.` | — the CLI always writes the list; the emptied case is method 1's | — |
| Partial plus `CS0103`, generators loaded | `ZzScratch025Mixed_1 FAILED 1 CS0103`; `--explain` → `CS0103 13:29 The name 'undeclaredOrderId' does not exist in the current context`, and no `CS8795` | `--report` row `FAILED contents/ZzScratch025Mixed.md 1 ZzScratch025Mixed_1 1 CS0103`; `--explain` first and second sections both `CS0103 13:29`, stderr `no \`using\` resolves, nothing supplied` | yes |
| Partial plus `CS0103`, list emptied (control) | `ZzScratch025Mixed_1 FAILED 2 CS0103,CS8795` | — | — |

So the generator supplies the partial's implementation and nothing else: it cannot rescue the unrelated
`CS0103`, and the one error it does remove is `CS8795`. Method 2's `--report` with the two pages present
exited **1**: `999 blocks: 894 BUILT, 76 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `2 findings` (`Logging.md`
block 5 and `ZzScratch025Logger.md` block 1, each *BUILT, not in the baseline*). After deletion `ls contents |
grep -c ZzScratch` → **0** and `git status --porcelain` → empty.

**The opt-in, two-way.** The whole corpus staged with `stage_by_pin(enumerate_blocks(), <scratch>)` (969
blocks on the main pin, 28 on v4), and the Roslyn tool run on the main pin's directory twice.

| Run | Method 1 (stderr and rows) | Method 2 | Agree |
|---|---|---|---|
| `analyzers.txt` as `analyzer_list` writes it, Binder dropped by `OPT_IN_GENERATORS` (known absent) | `grep -ci binder analyzers.txt` → **0**; `27 analyzer assemblies, 7 source generators`; `969 blocks, 866 built, 103 failing, 93 scaffold unit(s)`; `scaffold error:` lines **0** | `grep -c CS9137` over rows and stderr → **0** | yes |
| Binder's `analyzers/dotnet/cs/Microsoft.Extensions.Configuration.Binder.SourceGeneration.dll` appended by hand to the staged copy (known present) | `28 analyzer assemblies, 8 source generators`; `969 blocks, 863 built, 106 failing`; `scaffold error:` lines **0**; `diff` of the row files → three rows, `CommandProcessorConfigurationReference_10`, `PipelineValidation_7`, `SwitchingSchedulers_7`, each `BUILT 0` → `FAILED 1 CS9137` | `grep -c CS9137` over the rows → **3**; `--explain` on the three → `CS9137` at `40:10`, `37:10`, `37:10`, *The 'interceptors' experimental feature is not enabled in this namespace…* | yes |

The three blocks are the ones on the pages of the three units `design.md` § *Experiment A* names
(`index.tsv` maps them to `unit_CommandProcessorConfigurationReferenceContext.cs`,
`unit_PipelineValidationContext.cs`, `unit_SwitchingSchedulersContext.cs`). The call each interceptor
rewrites is the block's own: `services.Configure<BrighterOptions>(configuration.GetSection("Brighter"))`
(block line 14), `builder.Configuration.GetValue<bool>("Brighter:ValidatePipelines")` (line 7) and
`configuration.GetValue<bool>("UseQuartz")` (line 17); `grep -nE 'Get<|\.Bind\(|Configure<|GetValue<|GetSection'`
over the three units → no call (one comment). `CS9137` now lands as a **block** verdict, not a scaffold
finding, because task 2.3's `OwnedByBlock` counts an error in a generated tree against the block; the
probe patch counted every non-block tree against the scaffold. Defect ledger row 6.

**A renamed package folder, two-way.** A scratch copy of the main pin (`refs.csproj` and
`obj/project.assets.json`), `PINS['main']` pointed at it, `blockcheck.main` called.

| Case | `analyzer_list('main')` | `blockcheck.main(['--explain', 'Logging_5'])` | `blockcheck.main(['--report', out])` |
|---|---|---|---|
| First `packageFolders` entry renamed, `~/.nuget/packages/` → `~/.nuget/packages-renamed-by-task-2.5/` | `AnalyzerError: AWSSDK.DynamoDBv2/3.7.513.4: its package folder awssdk.dynamodbv2/3.7.513.4 is in none of the main pin's package folders (…packages-renamed-by-task-2.5/, /usr/local/share/dotnet/sdk/NuGetFallbackFolder)` | exit **2**, the same message ending *: nothing was checked* | exit **2**, *nothing was checked*, no report file written |
| Intact copy (control) | 27 paths | exit **0**, `27 analyzer assemblies, 7 source generators`, `0 diagnostics`, second compile `0 of 1 block(s) FAILED` | — |

**`--report` at the end of the task**, exit **1**: `997 blocks: 893 BUILT, 75 FAILED, 29 SKIPPED, 0
NOT_COMPILABLE`; `1 findings, 29 skipped`, the finding `contents/Logging.md:121 block 5 -- BUILT, not in the
baseline` (task 2.6 writes the row); `baseline: 892 blocks required to build`. Per verdict `grep -cE '^<V>\s'`
→ 893 / 75 / 29 / 0; `diff` of the verdict rows against `probe/before.txt` → only `Logging_5` FAILED →
BUILT.

Ledger row 5 is ruled (below), and the ruling binds task 2.7: `--explain` is compared with `second.py` on a
planted mixed scratch page **and** on a real corpus FAILED block whose two sections are equal, with
`Logging_5` (builds) as the control.

### Task 2.6 — the *after*, and the baseline row

The three builds first (`tools/README.md` row 9's recipe), 0 errors each. `--report` was run once
with `baseline.tsv` untouched, and its verdict rows were diffed against `probe/before.txt` before
anything was changed. `diff <(grep -E '^(BUILT|FAILED|SKIPPED)\s' probe/before.txt) <(… <scratch>)`
gave one changed row, `FAILED contents/Logging.md 5 Logging_5 1 CS8795` → `BUILT … 0`. **No other
block moved**, so there is no finding to list. The run exited **1** with one finding, *BUILT, not in
the baseline. Add: `contents/Logging.md 5 LoggingContext.cs <ref>`*.

**The row.** `baseline.tsv` gains `contents/Logging.md	5	LoggingContext.cs	16ff3cb`, beside the page's
rows 1–4, and the header gains a paragraph for spec 019 phase 2 in the style of the paragraphs above it.

- **Ref `16ff3cb`, not this branch's HEAD.** The file's header defines `ref` as *the commit the block was
  measured BUILT at*. Its rows follow that rule: each carries the commit that made the block build, not
  the commit that added the row (`Telemetry.md` #9 is at `7564acc` and was added at `9b33e37`;
  `HealthChecks.md` #4–5 are at `96a6c72` and were added at `2feba25`). `Logging.md` #5 is FAILED at
  `f3cd3c7` (`probe/before.txt`), still FAILED at `0b8695b` (task 2.2's `after22.txt`, no row moved), and
  BUILT at `16ff3cb` (task 2.3), where `Program.cs` first runs the generators. `git diff --stat 16ff3cb
  HEAD -- contents/ tools/blockcheck/ SUMMARY.md` is empty, so no page, unit or Roslyn tool has changed
  since then. `git diff --stat 16ff3cb HEAD` names only `tasks.md`, `tools/README.md` (the `--explain`
  bullet) and `blockcheck.py` (task 2.4's `second_compile`). `--explain` does not affect a verdict, and the
  verdict rows above did not move.
- **Scaffold `LoggingContext.cs`, as `Block.name` records it.** `load_scaffold()['contents/Logging.md'].name`
  → `'LoggingContext.cs'` at HEAD **and** in a detached `git worktree` at `16ff3cb`. The finding's *Add:* line
  names the same string.

**Logging.md #5's ordinal, re-measured at `16ff3cb`** (obligation 9), in that worktree (removed after):

| Method 1 | Method 2 | Agree |
|---|---|---|
| `python3 tools/blockcheck.py --list \| grep Logging.md` → ordinals 1–5, the fifth `types` | `` grep -nE '^ {0,3}```' contents/Logging.md `` → the fifth ```` ```csharp ```` opens at line **121**, the line `--report`'s finding cites (`contents/Logging.md:121 block 5`) | yes |

**`probe/after.txt`** is `python3 tools/blockcheck.py --report probe/after.txt` with the row in, exit **0**:

| Figure | Method 1 | Method 2 | Agree |
|---|---|---|---|
| `--report` | summary: `997 blocks: 893 BUILT, 75 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`; `0 findings, 29 skipped`; `baseline: 893 blocks required to build`; `scaffold rule: 97 units checked, 0 violations, 0 compile errors`; `pin rule: 4 pages on the v4 pin, 0 violations`; 579 / 580 reference assemblies | `grep -cE '^(BUILT\|FAILED\|SKIPPED\|NOT_COMPILABLE)\s' after.txt` → 997; per verdict `grep -cE '^<V>\s'` → 893 / 75 / 29 / 0 | yes |
| Rows moved since *before* | `diff <(grep -E '^(BUILT\|FAILED\|SKIPPED)\s' probe/before.txt) <(… probe/after.txt)` → exactly one, `504c504`, `Logging_5` FAILED `CS8795` → BUILT | the same `diff` on the pre-row scratch report → the same one row, so writing the row moved no verdict | yes |
| Baseline 893 | `grep -vcE '^\s*(#\|$)' tools/blockcheck/baseline.tsv` → **893** | `diff` of the baseline's `page<TAB>ordinal` pairs, sorted, against `after.txt`'s BUILT rows' → no difference, so the list equals the built set in both directions | yes |

This matches prediction row 2 for `blockcheck` (`997 / 893 / 75 / 29`, baseline 892 → 893, 0 findings).
`pagelint` 0 errors / 89 warnings / 162 pages; `linkcheck` 170 files. Defect ledger row 7 is D7.
`spec/018-compile_residual/tasks.md` is not edited. Its § *Blocks that stay FAILED* still lists
`Logging.md` #5 at line 4491, as history.

`tools/README.md` row 9 still reads `892 BUILT, 76 FAILED`. Task 2.8 changes it (obligation 7).

### Task 2.7 — `--explain` against the 018 probe

The three builds first (`tools/README.md` row 9's recipe), 0 errors each. Ledger row 5's ruling sets the
cases: a planted mixed page, a real corpus FAILED block whose two sections are equal, and `Logging_5` as
the control. `S` is the session scratchpad. *`--explain`'s second section* means its stdout rows after
the first compile's, split at the count stderr gives (`N blocks explained, N diagnostics`). The
comparison is `diff` of `cut -f1-3` (id, code, `line:col`), then `diff` of the whole row as well.

**The planted page.** `contents/ZzScratch027Mixed.md` exists for the run only (untracked, not in
`SUMMARY.md`). It has an H1, a `Reference` banner, an opening sentence and one `types` block: `using
System;`, a class `Timing` whose `Run()` holds `var watch = new Stopwatch();` and `int count = "text";`.
`--list` → `contents/ZzScratch027Mixed.md 1 types`.

| Case | `python3 tools/blockcheck.py --explain <id>` | `python3 spec/018-compile_residual/probe/second.py $S/<dir> <page>` | Agree |
|---|---|---|---|
| Planted mixed block, `ZzScratch027Mixed_1` (known present) | exit 0. First: `CS0246 9:25` (`Stopwatch`), `CS0029 10:21`. Stderr `second compile: 1 of 1 block(s) FAILED …, settled after 1 round(s)`, `ZzScratch027Mixed_1: using System.Diagnostics`, `1 diagnostics`. Second: `ZzScratch027Mixed_1 CS0029 11:21 Cannot implicitly convert type 'string' to 'int'` | `second.py $S/stage contents/ZzScratch027Mixed.md` exit 0: `ZzScratch027Mixed_1 CS0029 11:21 Cannot implicitly convert type 'string' to 'int'`. Stderr: `1 defect`, `settled after 1 round(s)` | yes. `diff` of id/code/`line:col` and of the whole row: no difference |
| Corpus FAILED block, `ParameterizedQueryPatterns_2` (sections equal) | exit 0. First and second both `CS0246 11:23`, `CS0246 21:9`, `CS0117 30:17`. Stderr `settled after 0 round(s)`, `no \`using\` resolves, nothing supplied`, `3 diagnostics` | `second.py $S/stage2 contents/ParameterizedQueryPatterns.md` exit 0: 13 rows for the page's three FAILED blocks (`_2`, `_4`, `_6`, as in `probe/after.txt`). `awk -F'\t' '$1=="ParameterizedQueryPatterns_2"'` → 3 rows: `CS0246 11:23`, `CS0246 21:9`, `CS0117 30:17` | yes. `diff` of id/code/`line:col` and of the whole row: no difference |
| `Logging_5`, a block that builds (control, known absent) | exit 0. Stdout **0 bytes**. Stderr `1 blocks explained, 0 diagnostics`, `second compile: 0 of 1 block(s) FAILED …`, `second compile: 0 diagnostics` | `second.py $S/stage3 contents/Logging.md` → stdout **0 bytes**, exit 1, `5 blocks, none FAILED: nothing to classify`, `--classify exited 2`. `second.py` reads only FAILED blocks, and `grep -cE '^FAILED\s+contents/Logging.md' probe/after.txt` → **0** | yes, neither prints a row |

**Two-way, on the planted page.** Since `second.py` agrees with the second section, the second section
has to be shown to differ from the first. On `ZzScratch027Mixed_1`, `diff <(cut -f2,3 first) <(cut -f2,3
second)` exits **1**. The first has `CS0246 9:25` and `CS0029 10:21`, the second only `CS0029 11:21`. So
`System.Diagnostics` removes `CS0246`, and the remaining error moves down one line for the supplied
`using`. On `ParameterizedQueryPatterns_2` the same `diff` of the whole rows exits **0**. So the
comparison tells a block that was given a `using` (sections differ) from one that was not (sections
equal), and `second.py` matches `--explain` in both cases. `Logging_5` covers the third case: a block
that builds prints neither section's rows in either instrument.

After the run: `rm contents/ZzScratch027Mixed.md`, then `ls contents | grep -c ZzScratch` → **0** and
`git status --porcelain` → empty. `--report` exit **0**: `997 blocks: 893 BUILT, 75 FAILED, 29 SKIPPED, 0
NOT_COMPILABLE`, `0 findings, 29 skipped`, `baseline: 893 blocks required to build`. Per verdict
`grep -cE '^<V>\s'` → 893 / 75 / 29 / 0. `diff` of the verdict rows against `probe/after.txt` → no
difference. `pagelint` 0 errors / 89 warnings / 162 pages; `linkcheck` 170 files. Nothing differs from
`design.md`, and the defect ledger gains no row from this task.

### Task 2.8 — row 9, and one sentence in `CLAUDE.md`

The three builds first (`tools/README.md` row 9's recipe), 0 errors each. `tools/README.md` gains a
paragraph *Row 9 moved at spec 019 phase 2* after phase 1's, in the same form. Row 9 now reads 997 / 893 /
75 / 29, carries each pin's analyzer and generator count, and keeps 892 / 76 as its bugfix-0004 history.
§ *Reading a number before you trust it* now names five scope lines, not four, because the analyzer
line is a scope line row 9 carries and it can shrink without failing anything. `CLAUDE.md`
§ *Compiling an example, and against what* gains one sentence: `blockcheck` runs the source generators
the pinned packages turn on by default, and leaves out the configuration-binding generator, which a
project has to opt into.

| Figure | Method 1 | Method 2 | Agree |
|---|---|---|---|
| `--report` | `python3 tools/blockcheck.py --report <scratch>`, exit **0**: `997 blocks: 893 BUILT, 75 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`; `0 findings, 29 skipped`; `baseline: 893 blocks required to build`; `scaffold rule: 97 units checked, 0 violations, 0 compile errors`; `pin rule: 4 pages on the v4 pin, 0 violations`; `579 reference assemblies`, `580 … (v4 pin)`; `28 blocks, 28 built, 0 failing … (v4 pin)` | per verdict `grep -cE '^<V>\s'` → 893 / 75 / 29 / 0, total 997; `grep -vcE '^\s*(#\|$)' tools/blockcheck/baseline.tsv` → 893; `diff` of the verdict rows against `probe/after.txt` → no difference | yes |
| Analyzer assemblies | stderr: `27 analyzer assemblies, 7 source generators`, `29 analyzer assemblies, 7 source generators (v4 pin)` | `len(blockcheck.analyzer_list(p))` → 27 (main), 29 (v4), no duplicates | yes |
| Source generators | the same stderr lines → 7 and 7 | a scratch lister (Roslyn 4.11's `AnalyzerFileReference.GetGenerators(C#)`) over each `analyzer_list` → `27 assemblies, 7 generators`, `29 assemblies, 7 generators`: `DapperInterceptorGenerator`, `TypeAccessorInterceptorGenerator`, `LoggerMessageGenerator`, `OptionsValidatorGenerator`, `ModelReaderWriterContextGenerator`, `JsonSourceGenerator`, `TickerQIncrementalSourceGenerator` | yes |
| The Binder is opt-in | `grep -oE "Condition=\"'\$\((Disable\|Enable)[A-Za-z]+\)' (==\|!=) 'true'\""` over `microsoft.extensions.configuration.binder/10.0.12/buildTransitive/netstandard2.0/*.targets` (the main pin's version, from `project.assets.json`) → `'$(EnableConfigurationBindingGenerator)' != 'true'` on its `<Analyzer Remove` | `grep -ci binder` over both `analyzer_list`s → 0; the generator list above has no binding generator | yes |
| One `893 BUILT` in `tools/README.md` | `grep -c '893 BUILT' tools/README.md` → **1**, row 9 | `grep -n '892 BUILT\|76 FAILED' tools/README.md` → line 172 only, row 9's bugfix-0004 history | yes |

**`grep -rn -- '--classify\|--explain\|blockcheck' .claude/`** → 7 lines in 3 files.
`settings.json:16–18` grant the `refs` and `blockcheck` builds and `blockcheck.py`. `ralph-implement.md:143`
says to rebuild the pins and run `--report`. `review.md:2` grants the `refs/refs.csproj` build, the
`blockcheck.csproj` build and `blockcheck.py`, and `review.md:43` injects those two builds, then
`--report /dev/null 2>&1 | grep -v … | tail -20`. Neither edit falsifies any of them. The analyzer
lines are two more stderr lines, and the summary is still in the last 20. But `review.md:43` builds
no `refs-v4`, and its grants do not reach that path, so in a checkout without `refs-v4/bin` it exits **2**.
With `tools/blockcheck/refs-v4/bin` moved aside, `python3 tools/blockcheck.py --report /dev/null` →
exit **2**, *no reference list at …/refs-v4/bin/Release/net9.0/refs.txt … nothing was checked*. Restored
after: `git status --porcelain` → only the two edited files. `git log -1 -- .claude/commands/spec/review.md`
→ `e2d5915`, spec 016, before spec 018 phase 2 added the v4 pin. Defect ledger row 8. `review.md` is not
edited here.

`pagelint` 0 errors / 89 warnings / 162 pages; `--plant` 9 of 9; `linkcheck` 170 files, 0 broken.

### Task 2.9 — ledger row 8 fixed, and reconciliation against prediction row 2

**Row 8, ruled *fix in 2.9, same PR*.** `.claude/commands/spec/review.md:43` now builds
`tools/blockcheck/refs-v4/refs-v4.csproj` between the `refs` and `blockcheck` builds, the order of
`tools/README.md` row 9's recipe. `review.md:2` gains the matching grant
`Bash(dotnet build tools/blockcheck/refs-v4/refs-v4.csproj:*)`. So every tool the prose names is in
`allowed-tools`, and every grant is reached by the prose (obligation 4). `grep -rn blockcheck .claude/`
found two other places. `ralph-implement.md` grants `Bash(dotnet build:*)`, which already covers the
v4 build, and its prose says *rebuild the pins*. `settings.json:16–17` grant the `refs` and `blockcheck`
builds and not `refs-v4`. That file holds permission settings, so it was not changed here. A `refs-v4`
build outside a command will prompt for permission. It does not fail.

Red-proof, with `tools/blockcheck/refs-v4/bin` moved to the scratchpad. Each line was taken from the file
(`sed -n 43p`, with the `` !` `` and the closing backtick removed) and run with `bash -o pipefail`:

| Case | Output | Exit |
|---|---|---|
| Old line, `git show HEAD:.claude/commands/spec/review.md` (known absent) | `no reference list at …/refs-v4/bin/Release/net9.0/refs.txt: the reference project has not been restored and built, so nothing was checked` | **2** |
| New line (known present) | rebuilds `refs-v4/bin`, then `997 blocks: 893 BUILT, 75 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`, `baseline: 893 blocks required to build`, `0 findings, 29 skipped` | **0** |

The rebuilt `refs.txt` sorted equals the moved original. The original was put back, and after that
`git status --porcelain` lists only `review.md`.

**The nine gates**, run as `tools/README.md` lists them after the three builds (0 errors each). Each exits **0**.

| Gate | Predicted (row 2) | Measured | Reconciled |
|---|---|---|---|
| `linkcheck` | 170 | `No broken internal links (170 files checked).` | yes |
| `pagelint` | 0 / 89 / 162 | `0 errors, 89 warnings (using-directive debt: 89 blocks across 29 pages) across 162 pages.`, `1 block(s) marked attr-mismatch-intended` | yes |
| `pagelint --plant` | 9 of 9 | `9 of 9 plants behave.` | yes |
| `blockcheck --report` | 997 / 892 / 76 / 29 → **997 / 893 / 75 / 29**, baseline 892 → 893 | `997 blocks: 893 BUILT, 75 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`; `0 findings, 29 skipped`; `baseline: 893 blocks required to build`; `scaffold rule: 97 units checked, 0 violations, 0 compile errors`; `pin rule: 4 pages on the v4 pin, 0 violations` | yes |
| shape | none | `0 shape failures — 161 pages, 12 sections, deepest 4 of 4 segments, widest 12 of 20 top-level entries` | yes |
| redirects | none | `0 redirect failures — 77 entries, 7858 bytes, all printable ASCII` | yes |
| `versioncheck` | none | `0 stale pins of 18 examined across 5 page(s).` | yes |
| `optioncheck` | none | `0 mismatches across 59 tables and 538 rows.` | yes |
| `--verify` | none | `predicted 161, published 161, 161 agree` | yes |
| `symbolcheck` | none | `No watchlisted symbols found (25 entries, 161 pages checked, 14 silenced).` | yes |

The table has ten rows for nine gates because `urlmap` has two modes, shape and redirects, the same
split as task 1.8. No gate figure differs from the prediction. The differences are in what the
prediction did not cover:

- **Analyzer and generator counts were not predicted.** `--report` prints `27 analyzer assemblies, 7
  source generators` on the main pin and `29 analyzer assemblies, 7 source generators (v4 pin)`. Task 2.8
  recorded the same figures, and they are now in `tools/README.md` row 9. Prediction row 2 was written
  before #212 added these scope lines.
- **The verdict breakdown.** The main pin gives `969 blocks, 866 built, 103 failing, 93 scaffold unit(s)`
  and the v4 pin `28 blocks, 28 built, 0 failing, 4 scaffold unit(s)`. These were not predicted either.
  The single verdict that moved, `Logging_5` FAILED → BUILT, is on the main pin (task 2.6).
- **Ledger rows 3–8.** Each one changed how the work was done. None changed a gate figure:
  - **row 3** joins the `path` field (lowercase on disk);
  - **row 4** adds `analyzers/dotnet/`, which brings in `Dapper.AOT`'s two generators;
  - **row 5** says task 2.7 used a planted mixed page, because no corpus block is mixed;
  - **row 6** charges `CS9137` to the block, not the scaffold;
  - **row 7** says `Logging.md` #5 was said FAILED and measured BUILT;
  - **row 8** is the `review.md` fix above.
- **A build warning, not a gate.** `dotnet build tools/blockcheck/refs-v4/refs-v4.csproj` prints one
  warning, `System.IO.Hashing 11.0.0 doesn't support net9.0`, and 0 errors. `git diff --stat f3cd3c7 HEAD
  -- tools/blockcheck/refs-v4 tools/blockcheck/refs` is empty, so this phase did not change the pin that
  produces it.

No page changed. `git diff --stat f3cd3c7 HEAD -- contents SUMMARY.md` is empty, so the PR asks for
merge sign-off only.

## Phase 3 as executed

Branch `spec/019-phase-3-readings`, from `95b5063`. Brighter `10.8.2` from NuGet.

### Task 3.1 — the mixed-pipeline probe, re-run against 10.8.2

**What ran.** `probe/pipeline-mix`, copied to a scratch directory with a `global.json` pinning SDK
`9.0.100` (`dotnet --version` → `9.0.100`), then `dotnet run`, exit **0**. Nothing references
`../Brighter`.

| Figure | Method 1 | Method 2 | Agree |
|---|---|---|---|
| `Paramore.Brighter` resolved | `obj/project.assets.json`, `libraries` → `Paramore.Brighter/10.8.2`, `type: package`, path `paramore.brighter/10.8.2`; `Paramore.Brighter.Extensions.DependencyInjection/10.8.2` likewise; `project` libraries → none | `shasum -a 256` of `bin/Debug/net9.0/Paramore.Brighter.dll` equals `~/.nuget/packages/paramore.brighter/10.8.2/lib/net9.0/Paramore.Brighter.dll` (`3c3c02e0…af45a`); that package's `.nupkg.metadata` `source` is `https://api.nuget.org/v3/index.json` | yes |

**The probe changed in three ways before the recorded run**, all in `Program.cs` and none in a case
(see defect ledger row 9): the host is started with `app.StartAsync()` and stopped after case 8, a
`HOST STARTED` line prints the probe's registered handlers, and each control prints its handler count.

**The output**, `grep -E '^(HOST|[1-8] )'`:

```text
HOST STARTED: 8 probe handlers registered: AsyncAsyncAttrH, AsyncOnly2H, AsyncOnlyH, AsyncSyncAttrH, SyncAsyncAttrH, SyncOnly2H, SyncOnlyH, SyncSyncAttrH
1 control   Send, sync handler: ok, handled=1
2 control   SendAsync, async handler: ok, handled=1
3 mix       Send, only an async handler: ConfigurationException: Error when building pipeline, see inner Exception for details <- InvalidCastException: Unable to cast object of type 'AsyncOnly2H' to type 'Paramore.Brighter.IHandleRequests'.
4 mix       SendAsync, only a sync handler: ConfigurationException: Error when building pipeline, see inner Exception for details <- InvalidCastException: Unable to cast object of type 'SyncOnly2H' to type 'Paramore.Brighter.IHandleRequestsAsync'.
5 mix       SendAsync, async handler + sync attribute: ConfigurationException: All handlers in an async pipeline must derive from IHandleRequestsAsync. You cannot have a mixed pipeline by i
6 mix       Send, sync handler + async attribute: ConfigurationException: All handlers in a pipeline must derive from IHandleRequests. You cannot have a mixed pipeline by including han
7 control   SendAsync, async handler + async attribute: ok, handled=1
8 control   Send, sync handler + sync attribute: ok, handled=1
HOST STOPPED
```

The four mixes (3–6) throw `ConfigurationException` and the four controls (1, 2, 7, 8) do not, each
control's handler running once. This is `design.md` § *Experiment D*, case for case, with the same
exception and inner exception in each.

**When it throws: at the dispatch, not at startup.** Three observations, from the full log:

- `HOST STARTED` prints after `StartAsync` returns, with all eight handlers registered, and before
  any case. Startup threw nothing, with the four mixed handlers registered
- each mix's exception is printed immediately after Brighter's own log line for that request,
  `Building send pipeline for command: AsyncOnly2 …` (case 3) and `Building send async pipeline for
  command: …` (cases 4–6). The throw is inside the pipeline build that `Send`/`SendAsync` triggers
- cases 7 and 8 succeed after the four mixes have thrown, and the host stops cleanly. A mix fails only
  its own request's dispatch

Nothing differs from Experiment D's behaviour. Task 3.2's sentence may cite this run.

**Gates, unchanged.** `python3 tools/pagelint.py` → `0 errors, 89 warnings … across 162 pages`, exit 0;
`python3 tools/linkcheck.py` → `No broken internal links (170 files checked)`; `python3 tools/pagelint.py
--plant` → `9 of 9 plants behave`. `git status --short` → `probe/pipeline-mix/Program.cs` and this file.

### Task 3.2 — the `**Critical:**` sentence

**Measured.** `grep -n 'Mixing sync and async' contents/ReactorAndProactor.md` → line **73** (the
sentence) and line 236 (*"Mixing sync and async implementations causes runtime errors:"*, the
§ *What Happens If You Mix Them?* lead-in, outside this task).

**Old:** *"Mixing sync and async handlers or middleware will cause runtime errors; a mapper of the wrong
kind is skipped without an error, as [Proactor Message Mappers](#proactor-message-mappers) shows."*

**New:** *"Mixing sync and async handlers or middleware throws a `ConfigurationException` when Brighter
builds the pipeline, at the first dispatch of that request rather than when your application starts; a
mapper of the wrong kind is skipped without an error, as [Proactor Message Mappers](#proactor-message-mappers)
shows."*

Every claim in the new clause is in task 3.1's run: the exception type (cases 3–6), *when Brighter builds
the pipeline* (each throw follows Brighter's `Building send [async] pipeline` log line), *first dispatch …
not at startup* (`HOST STARTED` with all eight registered, before any case). It names no exception message
and links no `ValidatePipelines()` claim, since 3.1 did not run validation. The mapper clause and its anchor
are unchanged.

**Diff.** `git diff --stat` → `contents/ReactorAndProactor.md | 2 +-`, `1 file changed, 1 insertion(+),
1 deletion(-)`; banner, opening sentence and `##` headings untouched.

**Gates.** `python3 tools/pagelint.py contents/ReactorAndProactor.md` → `0 errors, 1 warnings`, exit 0;
`python3 tools/pagelint.py` → `0 errors, 89 warnings … across 162 pages`, exit 0; `python3 tools/linkcheck.py`
→ `No broken internal links (170 files checked)`, exit 0; `python3 tools/urlmap.py --verify` → `predicted 161,
published 161, 161 agree`, exit 0.

### Task 3.3 — the two readings in `/spec:tasks`

**Sources.** Both rows are 018's *friction* ledger, not its defect ledger (whose rows 86 and 94 are a
`JsonSerialisationOptions` listing and `services.AddResiliencePipeline`, lines 4600 and 4608):
`spec/018-compile_residual/tasks.md:4626` (**86**, *A bugfix PR between phases falls outside every
reading*) and `:4634` (**94**, *A recurrence grep written for the words finds the instance …*), each
read in its *What the next spec should do* column. `grep -n '^| \*\*86\*\*\|^| \*\*94\*\*'
spec/018-compile_residual/tasks.md` → those two lines. Both match `design.md` § *Phase 3*'s paraphrase;
the helpers they name exist (`spec/018-compile_residual/probe/readings.py`, `probe/mapper_members.py`).

**Where.** `.claude/commands/spec/tasks.md` § *The standing obligations*, as items **7** and **8** of the
numbered list, after *Predict gate movement* (6); *Whatever this spec's own subject adds* moves 7 → **9**.
Nothing in `.claude/` cites that list by number (`grep -rn 'obligation [0-9]' .claude/commands/` → two
hits in `ralph-implement.md`, 6 and 7, each a spec's own obligation list, not this one).

**Added:**

```markdown
7. **A phase opens by reading what merged since the last close.** Measure
   `git diff --name-only <last close> <phase base> -- contents` and read every block a
   non-programme PR changed as the phase's own. Why, and the helper that does it:
   `spec/018-compile_residual/tasks.md` § *Friction ledger*, row 86
8. **A recurrence check is a shape check over blocks, not a grep for the words** — fences read
   through `pagelint.Page`, committed, and red-proven three ways before its row is written: it
   reads the defect at *Before*, 0 at *After*, and a planted recurrence in the repaired shape. Why:
   the same ledger, row 94
```

**Permission, for task 3.5.** `tasks.md`'s `allowed-tools` grants no `git diff` and no `python3`. Item 7
names `git diff --name-only` as an obligation the *written spec* carries into its phases, which run under
`/spec:implement` and `/spec:ralph-implement` (both grant `Bash(git diff:*)`); `/spec:tasks` itself does
not run it. Whether that prose *reaches* the tool in `tasks.md` is task 3.5's ruling; `allowed-tools`
is unedited here.

### Task 3.4 — the two readings in `/spec:implement` and `/spec:ralph-implement`

**Where.** `implement.md` has no step headed *phase*; a phase opens at its first task, so the readings
join **step 3** of *Your Task* (`:15`, *Read the spec's standing obligations*), conditioned on the task
being its phase's first. `ralph-implement.md` opens a batch in **Step 0** (*This runs once, before any
task*), so it gains item **4** there, a pointer to `implement.md` step 3 plus the command string —
consistent with its *cites that one and does not restate it* (`:18`–`:22`). Both cite `/spec:tasks`
items 7 and 8 (and 018 friction rows 86, 94) rather than copying their wording.

**Added to `implement.md` step 3**, after *deliberately not restated per task*:

```markdown
. **If the task is the first of its phase**, open the phase
   with the two readings `/spec:tasks` § *The standing obligations* items 7 and 8 carry: run
   `git diff --name-only <last close> <phase base> -- contents` and read every block a
   non-programme PR changed as the phase's own (018 friction ledger row 86); and write any
   recurrence check the phase needs as a shape check over blocks, red-proven three ways (row 94)
```

**Added to `ralph-implement.md` Step 0**, as item 4 after the model-plan question:

```markdown
4. **If the batch opens a phase**, the orchestrator takes the two readings `implement.md` step 3
   cites from `/spec:tasks` items 7 and 8 — `git diff --name-only <last close> <phase base> -- contents`
   first — before Step 1, and passes what they find to the phase's first sub-agent.
```

**Count** (the string counted is `git diff --name-only`):

```text
$ grep -c 'git diff --name-only' .claude/commands/spec/{tasks,implement,ralph-implement}.md
.claude/commands/spec/tasks.md:1
.claude/commands/spec/ralph-implement.md:1
.claude/commands/spec/implement.md:1
```

**Permission, for task 3.5.** Both files' `allowed-tools` grant `Bash(git diff:*)`
(`grep -n 'allowed-tools' .claude/commands/spec/{implement,ralph-implement}.md`), which covers
`git diff --name-only`. Nothing added names another tool; `allowed-tools` is unedited.

### Task 3.5 — prose and permission, both directions, on the three command files

**The instrument.** `spec/019-tooling_friction/probe/permcheck.py`, committed. Its docstring says how
it reads a file. In short: it parses the frontmatter `allowed-tools` and lists every shell command
the prose names. That means each inline span, `` !` ``-injection and fenced line, split on `|`, `||`,
`&&`, `;`, `(`, and a bare repo-tool span such as `pagelint` counts as the command that runs it. It
also lists every capitalised Claude Code tool name. Each named command is matched against the grants
(`Bash(P:*)` = `P` or `P …`, `*` one word), and then each grant against the prose. Some reaches
cannot be read off the text, such as a file-exists check that names no binary. Those are `RULINGS`,
and each is pinned to a regex the prose must still match, so a ruling whose evidence is edited away
stops applying. `--raw` prints the mechanical findings without the rulings. Spec 014 phase 6 ran the
same check from a scratch file, so it was never committed. Nothing in `tools/` does it
(`grep -n -i 'grant\|allowed' tools/README.md` → 0).

**Mechanical findings at `e7c4257`** (`python3 spec/019-tooling_friction/probe/permcheck.py --raw
.claude/commands/spec/{tasks,implement,ralph-implement}.md`):

```text
tasks.md            MISSING   :63  'git diff --name-only <last close> <phase base> -- contents'
                    UNREACHED Bash(test:spec/*), Bash(wc:*), Edit
implement.md        UNREACHED Bash(test:spec/*), Glob, Grep
ralph-implement.md  MISSING   :9   'echo "No active spec"'
                    MISSING   :80  'git push'
                    UNREACHED Bash(test:*), Bash(dotnet build:*), Glob, Grep
TOTAL: 3 missing, 10 unreached across 3 files
```

**Rulings on the three MISSING:**

- **`tasks.md:63`, `git diff --name-only`**: defect ledger row 10. `/spec:tasks` never runs this
  command. Item 7 only describes what a written spec's phases run, and they run under
  `/spec:implement` and `/spec:ralph-implement`, which both grant `Bash(git diff:*)`. Granting it
  to `/spec:tasks` would give that command a permission it never uses. **Fixed in the prose**:
  item 7 now describes the measurement in words and says that `/spec:implement` step 3 carries the
  command and runs it. Afterwards, `grep -c 'git diff --name-only'` reads `tasks.md:0`,
  `implement.md:1`, `ralph-implement.md:1`. The `tasks.md:1` in task 3.4's count was true at
  `e7c4257`.
- **`ralph-implement.md:9`, `echo`**: defect ledger row 11. The Context injection is
  `` !`cat spec/.current-spec 2>/dev/null || echo "No active spec"` ``, the same line as `tasks.md:8`
  and `implement.md:9`, and both of those grant `Bash(echo:*)`. `ralph-implement.md` runs this line
  itself, so the fix is the grant. `.claude/settings.json` does not allow `echo` either
  (`grep -c echo .claude/settings.json` → 0). **Fixed in `allowed-tools`**: `Bash(echo:*)` added after
  `Bash(cat:*)`. It permits only the command the line already runs.
- **`ralph-implement.md:80`, `git push`**: the prose names it only to forbid it to the sub-agent
  (*"**Never** `git commit`, `git push`"*). No grant is wanted, so this is a ruling and not an edit.

**Before → after:**

| File | Before | After |
|---|---|---|
| `tasks.md` item 7 | *Measure `git diff --name-only <last close> <phase base> -- contents` and read every block …* | *List the paths under `contents` that changed between the last close and the phase base — `/spec:implement` step 3 carries the command and runs it — and read every block …* |
| `ralph-implement.md:2` | `allowed-tools: Bash(cat:*), Bash(test:*), …` | `allowed-tools: Bash(cat:*), Bash(echo:*), Bash(test:*), …` |

**Named → grant, after the fixes** (one row per distinct name; lines are the file's own):

| File | Named in prose | Line(s) | Granted by |
|---|---|---|---|
| `tasks.md` | `cat spec/.current-spec` | 8 | `Bash(cat:*)` |
| | `echo "No active spec"` | 8 | `Bash(echo:*)` |
| | `Write` | 14, 117 | `Write` |
| | `grep -c '^- \[.\] \*\*Task'` | 115 | `Bash(grep:*)` |
| `implement.md` | `cat …`, `echo …` | 9 | `Bash(cat:*)`, `Bash(echo:*)` |
| | `Read` | 14, 15, 101 | `Read` |
| | `git diff --name-only …`, `git diff --cached --stat` | 18, 83 | `Bash(git diff:*)` |
| | `git add`, `git add -A` | 78, 82 | `Bash(git add:*)` |
| | `grep -c …` ×2, `grep -rn …` ×2 | 24, 95, 96 | `Bash(grep:*)` |
| | `python3 tools/{pagelint,linkcheck,symbolcheck}.py` (spans and the fence) | 57, 60, 73, 84–86 | `Bash(python3 tools/*.py:*)` |
| | `dotnet run --project tools/optioncheck -- <paths>` | 87 | `Bash(dotnet run --project tools/optioncheck:*)` |
| `ralph-implement.md` | `cat …`, `echo …` | 9 | `Bash(cat:*)`, `Bash(echo:*)` (added) |
| | `AskUserQuestion` | 39 | `AskUserQuestion` |
| | `git diff --name-only …` | 59 | `Bash(git diff:*)` |
| | `git status --porcelain` | 66, 114 | `Bash(git status:*)` |
| | `Agent` | 70 | `Agent` |
| | `git commit` | 80 | `Bash(git commit:*)` |
| | `git push` | 80 | none, by ruling: forbidden by the prose |
| | `git add` | 118 | `Bash(git add:*)` |
| | `pagelint`, `linkcheck`, `symbolcheck`, `blockcheck`, `versioncheck` | 118, 119, 146, 147 | `Bash(python3 tools/*.py:*)` |
| | `optioncheck` | 119, 147 | `Bash(dotnet run --project tools/optioncheck:*)` |
| | `grep -c …` ×2 | 157 | `Bash(grep:*)` |

**Grant → prose, after the fixes.** *Command*, *named* and *verb* (lowercase `read`/`write`/`edit`,
for those three tools only) are mechanical. *Ruled* is a judgement, and its evidence is the line cited:

| File | Grant | Reached by |
|---|---|---|
| `tasks.md` | `Bash(cat:*)`, `Bash(echo:*)` | command, :8 |
| | `Bash(test:spec/*)` | ruled, :12 — *a `.design-approved` file in the spec directory*, a file-exists check that names no binary (014 phase 6's precedent) |
| | `Bash(grep:*)` | command, :115 |
| | `Bash(wc:*)` | ruled, :45 — obligation 1's *two methods that agree*. Following 014 phase 6, this weak reach is recorded rather than removed |
| | `Write` | named, :14, :117 |
| | `Edit` | ruled, :15 — a `tasks.md` revised after `/spec:review` is edited, not rewritten. Weak, and recorded rather than removed |
| | `Read` | verb, :60, 64, 67, 69, 77 |
| `implement.md` | `Bash(cat:*)`, `Bash(echo:*)` | command, :9 |
| | `Bash(test:spec/*)` | ruled, :13 — *a `.tasks-approved` file in the spec directory* |
| | `Bash(grep:*)` | command, :24, 95, 96 |
| | `Bash(git diff:*)` | command, :18, 83 |
| | `Bash(git add:*)` | command, :78, 82 |
| | `Bash(python3 tools/*.py:*)` | command, :57, 60, 73, 84–86 |
| | `Bash(dotnet run --project tools/optioncheck:*)` | command, :87 |
| | `Write`, `Edit` | verb, :19, 21 |
| | `Read` | named, :14, 15, 101 |
| | `Glob` | ruled, :13 — the same file-exists check, in a directory named only by pattern. This is the weakest reach in the file, recorded rather than removed |
| | `Grep` | ruled, :14 — step 2 finds the next `- [ ]` line, and the prose's own searches are `grep` |
| `ralph-implement.md` | `Bash(cat:*)`, `Bash(echo:*)` | command, :9 |
| | `Bash(test:*)` | ruled, :64 — *If `RALPH_STOP` exists*, and Step 0.1's `.tasks-approved` |
| | `Bash(grep:*)` | command, :157 |
| | `Bash(git status:*)` | command, :66, 114 |
| | `Bash(git diff:*)` | command, :59 |
| | `Bash(git add:*)` | command, :118 |
| | `Bash(git commit:*)` | command, :80 |
| | `Bash(python3 tools/*.py:*)` | command, :118, 119, 146, 147 |
| | `Bash(dotnet build:*)` | ruled, :146 — *rebuild the pins and `blockcheck`*, which `tools/README.md` row 9 does with `dotnet build` |
| | `Bash(dotnet run --project tools/optioncheck:*)` | command, :119, 147 |
| | `Read` / `Write` / `Edit` | verb, :74, 120 / :80 / :50 |
| | `Glob` | ruled, :31 — *Verify `spec/{current-spec}/.tasks-approved` exists*, a path given as a pattern. This is the weakest reach in the file, recorded rather than removed |
| | `Grep` | ruled, :65 — Step 1.2 selects the next unchecked task, and Step 5 counts them with `grep -c` |
| | `Agent`, `AskUserQuestion` | named, :70, :39 |

The final run: `python3 spec/019-tooling_friction/probe/permcheck.py
.claude/commands/spec/{tasks,implement,ralph-implement}.md` → `TOTAL: 0 missing, 0 unreached across 3
files`, exit **0**. With `--raw` it reports `1 missing, 10 unreached`: the `git push` ruling and the ten
ruled grants, and nothing else.

**Red-proof** (obligation 3). Copies were made in the scratchpad, each in its own directory so the
basename-keyed rulings still apply:

| Case | Plant | Output | Exit |
|---|---|---|---|
| A, grant removed | `implement.md` without `Bash(git diff:*)` | `MISSING :18 'git diff --name-only …'`, `MISSING :83 'git diff --cached --stat …'`, `2 missing, 0 unreached` | 1 |
| B, grant added | `implement.md` with `Bash(gh:*)` | `UNREACHED Bash(gh:*)`, `0 missing, 1 unreached` | 1 |
| C, ruling evidence removed | `ralph-implement.md` with *If `RALPH_STOP` exists at the repository root* reworded | `UNREACHED Bash(test:*)`, `0 missing, 1 unreached` | 1 |
| D, the before | the three files at `e7c4257` (`git show HEAD:…`) | `MISSING :63 'git diff --name-only …'` (`tasks.md`), `MISSING :9 'echo "No active spec"'` (`ralph-implement.md`), `2 missing, 0 unreached` | 1 |
| Control, the after | the three real files | `0 missing, 0 unreached` | 0 |

A, B and D are the known-present half, and the control is the known-absent one.

**What it does not check.** `.claude/settings.json` is not one of the three files, and it was not
edited. Its allow-list uses the space-wildcard form (`Bash(python3 tools/linkcheck.py *)`) and holds
no `echo`, no `git diff` and no `refs-v4` build (task 2.9 noted the last). Inside a command, the
frontmatter grants cover these. Outside one, they prompt for permission. Claude Code's matcher for
`Bash(test:spec/*)`, a pattern that does not end in `:*`, was not probed. The checker reads it the
way 014's did, as `test` with an argument matching `spec/*`.

**Gates.** `python3 tools/pagelint.py` → `0 errors, 89 warnings … across 162 pages`, exit 0;
`python3 tools/linkcheck.py` → `No broken internal links (170 files checked)`, exit 0.

### Task 3.6 — reconciliation against prediction row 3

**Rulings.** Defect ledger rows 9, 10 and 11 are ruled *accepted*, and task 3.5's ten ruled grants are
kept as recorded (the note under the ledger).

**The nine gates**, run as `tools/README.md` lists them, after the three builds in row 9's recipe
(`refs`, `refs-v4`, `blockcheck`, each `-c Release`, 0 errors). Each exits **0**.

| Gate | Predicted (row 3) | Measured | Reconciled |
|---|---|---|---|
| `linkcheck` | 170 | `No broken internal links (170 files checked).` | yes |
| `pagelint` | 0 / 89 / 162 | `0 errors, 89 warnings (using-directive debt: 89 blocks across 29 pages) across 162 pages.`, `1 block(s) marked attr-mismatch-intended` | yes |
| `pagelint --plant` | 9 of 9 | `9 of 9 plants behave.` | yes |
| `blockcheck --report` | 997 / 893 / 75 / 29 | `997 blocks: 893 BUILT, 75 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`; `0 findings, 29 skipped`; `baseline: 893 blocks required to build`; `scaffold rule: 97 units checked, 0 violations, 0 compile errors`; `pin rule: 4 pages on the v4 pin, 0 violations` | yes |
| shape | none | `0 shape failures — 161 pages, 12 sections, deepest 4 of 4 segments, widest 12 of 20 top-level entries` | yes |
| redirects | none | `0 redirect failures — 77 entries, 7858 bytes, all printable ASCII` | yes |
| `versioncheck` | none | `0 stale pins of 18 examined across 5 page(s).` | yes |
| `optioncheck` | none | `0 mismatches across 59 tables and 538 rows.` | yes |
| `--verify` | none | `predicted 161, published 161, 161 agree` | yes |
| `symbolcheck` | none | `No watchlisted symbols found (25 entries, 161 pages checked, 14 silenced).` | yes |

The table has ten rows for nine gates because `urlmap` has two modes, as in tasks 1.8 and 2.9. No gate
figure differs from the prediction. The scope lines the prediction does not cover are also unmoved from
task 2.9: `27 analyzer assemblies, 7 source generators` and `29 … (v4 pin)`; `969 blocks, 866 built, 103
failing, 93 scaffold unit(s)` and `28 blocks, 28 built, 0 failing, 4 scaffold unit(s) (v4 pin)`.

**The changed page moved no block, measured two ways.** `git diff -U0 95b5063 HEAD -- contents` has one
hunk, `@@ -73 +73 @@`, and `` head -72 contents/ReactorAndProactor.md | grep -c '^ \{0,3\}```' `` → **0**, so
line 73 is prose, outside every fence. The page's fence count is 28 at `95b5063` and 28 at `HEAD`. Then
the `--report` output file at this commit was diffed against phase 2's (written before `e53721c`) and
they are **identical**. `ReactorAndProactor.md` holds 14 rows there, 13 BUILT and 1 SKIPPED.

**Obligation 4, re-run.** `python3 spec/019-tooling_friction/probe/permcheck.py
.claude/commands/spec/{tasks,implement,ralph-implement}.md` → `TOTAL: 0 missing, 0 unreached across 3
files`, exit **0**, the same result as task 3.5's final run.

**`tools/README.md`: no figure moves.** Every row 1–9 figure equals its measurement above, so obligation 7
has no row to change and `tools/README.md` is not edited.

**The page.** `git diff --stat 95b5063 HEAD -- contents SUMMARY.md` → `contents/ReactorAndProactor.md | 2
+-`, `1 file changed, 1 insertion(+), 1 deletion(-)`. A published page changed, so the PR asks for merge
sign-off naming `contents/ReactorAndProactor.md` and the head-ref deletion in the same breath. No URL
moved: `--verify` → `161 agree`. Phase 3 closes no issue (`design.md:262` names ledger 86, 92, 94 and no
issue number).

## Acceptance walk

Branch `spec/019-phase-4-acceptance`, from `e975127`.

### Task 4.1 — the criteria with no instrument: AC2, AC6 (wording), AC9

These three are decided by the maintainer reading text against a diff. This section sets out
each reading: the criterion, what to read, what to read it against, and what the assistant found
when it read the same text. **The assistant prepared it. The maintainer has not yet read any of
it**, and none of the three is met until they have. Line numbers are taken at `e975127` with the
command shown beside them.

**Phase-opening readings** (`/spec:implement` step 3), taken by the orchestrator:
`git diff --name-only 2735b4d HEAD -- contents` → `contents/ReactorAndProactor.md` only, which
is this spec's own task 3.2. No non-programme PR changed a block.

#### AC2 — `CLAUDE.md` describes `SYNC_ONLY`

**Criterion** (`requirements.md:255`–`258`): *"`CLAUDE.md` § *Handler attributes match their
handler* and its ledger row describe `SYNC_ONLY`. **No instrument — checked by reading**, by the
maintainer at the design review, reading both against the `pagelint.py` diff. Partial mechanical
check: `grep -c 'SYNC_ONLY' tools/pagelint.py CLAUDE.md` is at least 1 in each."*

**When.** The criterion says *at the design review*, but at that point there was no `pagelint.py`
diff to read against. See defect ledger row 12. Task 4.1's Notes move the reading here.

**The partial mechanical check.** It counts the string `SYNC_ONLY`. `grep -c` counts **lines**,
not occurrences:

```text
$ grep -c 'SYNC_ONLY' tools/pagelint.py CLAUDE.md
tools/pagelint.py:5
CLAUDE.md:3
```

Second method, counting occurrences: `grep -o 'SYNC_ONLY' <file> | wc -l` → **5** and **3**. The
two agree, so each matching line holds the string once. Both counts are ≥ 1, so the mechanical
part passes. `grep -n 'SYNC_ONLY'` places them at `pagelint.py:200, 565, 576, 622, 740` and
`CLAUDE.md:389, 406, 581`.

**What to read.** `CLAUDE.md` § *Handler attributes match their handler*, which opens at `:378`
(`grep -n '^### Handler attributes match' CLAUDE.md`). The text added by phase 1 (`301f0f6`) is at
`:387`–`392` and `:406`–`407`. The ledger row is at `:581`. Each is quoted here:

> `:387`–`392` *"One handler attribute has no async twin: `TimeoutPolicy`, itself `[Obsolete]` in
> V10, held as `SYNC_ONLY` beside `PAIRED` with the command that re-derives it. For a sync-only
> attribute the only wrong position is above `HandleAsync`, and the fix is
> `[UseResiliencePipelineAsync]`, not a twin that does not exist. Edit both tuples there and nowhere else."*
>
> `:405`–`407` *"`python3 tools/pagelint.py --plant` proves the rule still fires, since the corpus's
> one hit is marked — and does the same for `SYNC_ONLY` and for rule 9, each case beside its control."*
>
> `:581` *"| A sync-only handler attribute is not on `HandleAsync` | 8 (`ATTRIBUTE KIND`, via
> `SYNC_ONLY`) | error, unless the block is marked `attr-mismatch-intended` with a reason | (the same) |"*

**What to read it against.** `git diff 2735b4d HEAD -- tools/pagelint.py`. Each claim above is
paired with the hunk that makes it true:

| `CLAUDE.md` claim | `pagelint.py` at `e975127` |
|---|---|
| `TimeoutPolicy` is `SYNC_ONLY`, beside `PAIRED` | `:200` `SYNC_ONLY = ('TimeoutPolicy',)`, directly under `PAIRED` (`:184`–`186`) |
| *itself `[Obsolete]` in V10* | the comment at `:191`. The evidence is in `design.md:163`, which ran `git -C ../Brighter grep … 10.8.2` → `TimeoutPolicyAttribute.cs:37`, **live**, `[Obsolete]` |
| *with the command that re-derives it* | the recipe at `:191`–`198`. That comment also gives its limit (direct `RequestHandlerAttribute` subclasses only), which `CLAUDE.md` does not restate |
| *the only wrong position is above `HandleAsync`* | `:565`, where `ATTR_KIND_RE` reads `PAIRED + SYNC_ONLY`. `:576` skips a `TimeoutPolicyAsync` form (*"no such twin to misplace"*). `:583` yields a sync-form attribute only when it sits above `HandleAsync` |
| *the fix is `[UseResiliencePipelineAsync]`* | `:622`–`624`: *"[{attr}] has no async form, and is on HandleAsync. Use [UseResiliencePipelineAsync]"* |
| *`--plant` does the same for `SYNC_ONLY` and for rule 9, each case beside its control* | `PLANTS` at `:707`. The `SYNC_ONLY` pair is at `:719` (expects ×1) and `:721` (control, ×0), followed by the four- and three-space fence pair. `EXPECTED_PLANTS = 9` is at `:732`. `python3 tools/pagelint.py --plant` → `9 of 9 plants behave.` |
| the ledger row: *error, unless marked* | there is no separate path. `check_attribute_kind` skips a block bound by a marker before it calls `scan`, so the opt-out applies to `SYNC_ONLY` in the same way it applies to `PAIRED` |

**What the assistant noticed while reading, for the maintainer to weigh.** None of these is
ruled.

- `pagelint.py`'s module docstring at `:19`–`21` still describes `ATTRIBUTE KIND` only as the
  paired case (*"a sync handler attribute on HandleAsync, or an `...Async` one on Handle"*). It is
  on the `pagelint.py` side, so it falls outside AC2's text. It is the tool's own list of rules,
  and it does not mention `SYNC_ONLY`.
- `CLAUDE.md:380`–`383` says that `ValidatePipelines()` reports a mismatch at startup. That
  paragraph was written for `[UsePolicy]`, and phase 1 did not change it. Nobody in this spec ran
  `ValidatePipelines()` against `[TimeoutPolicy]` on `HandleAsync`.

**Verdict:** prepared by the assistant; read by the maintainer on 2026-12-08 and accepted.

#### AC6 (wording) — `ReactorAndProactor.md:73`

**Criterion** (`requirements.md:269`–`271`): *"`ReactorAndProactor.md:73` states what Brighter
does, as run. **Instrument:** the probe program and its output are committed under `probe/`, with
the matched case as control. The *wording* has **no instrument — checked by reading**, by the
maintainer."* Only the wording is walked here. The instrument half belongs to task 4.2.

**What to read.** `grep -n 'Mixing sync and async' contents/ReactorAndProactor.md` → `:73` (the
sentence) and `:236`. The paragraph at `:73`, as it stands:

> **Critical:** Your choice of Reactor or Proactor determines which handler and mapper types you
> must use. Mixing sync and async handlers or middleware throws a `ConfigurationException` when
> Brighter builds the pipeline, at the first dispatch of that request rather than when your
> application starts; a mapper of the wrong kind is skipped without an error, as [Proactor Message
> Mappers](#proactor-message-mappers) shows.

The diff is `git diff 2735b4d HEAD -- contents/ReactorAndProactor.md`. It has one hunk,
`@@ -70,7 +70,7 @@`, and changes one line. The text it replaced was *"…will cause runtime errors;
a mapper of the wrong kind…"*.

**What to read it against.** § *Phase 3 as executed*, Task 3.1. That is the probe
`probe/pipeline-mix/Program.cs` run against `Paramore.Brighter` **10.8.2** from nuget.org, with the
DLL hash matching the package cache. Each clause is set beside the evidence for it:

| Clause at `:73` | Task 3.1's run |
|---|---|
| *throws a `ConfigurationException`* | cases 3–6, the four mixes, each print `ConfigurationException: …`. Cases 1, 2, 7 and 8, the controls, print `ok, handled=1` |
| *when Brighter builds the pipeline* | each mix's exception follows Brighter's own `Building send [async] pipeline for command: …` log line for that request |
| *at the first dispatch of that request* | each throw happens inside the `Send`/`SendAsync` for that request. Cases 7 and 8 still succeed after the four mixes have thrown |
| *rather than when your application starts* | `HOST STARTED: 8 probe handlers registered: …` prints after `StartAsync` returns and before any case. Startup threw nothing |
| the mapper clause and its anchor | not changed by this spec |

**What the assistant noticed while reading, for the maintainer to weigh.** None of these is
ruled.

- *"rather than when your application starts"* is true of the probe as it ran. The probe does not
  call `ValidatePipelines()`: `grep -c -i 'ValidatePipelines'
  spec/019-tooling_friction/probe/pipeline-mix/Program.cs` → **0**. `CLAUDE.md:380`–`383` says that
  `ValidatePipelines()` reports a mismatch at startup. An application that opts into it would
  therefore see the failure at startup. Task 3.2 chose not to make that claim, because 3.1 did not
  run validation. The sentence does not mention it either way.
- The probe dispatches through `Send`/`SendAsync` on the command processor. The paragraph's subject
  is the Reactor/Proactor message pump, which was not run.
- `:236`, *"Mixing sync and async implementations causes runtime errors:"*, and the table under it
  (`:238`–`243`, *"Reactor pump cannot dispatch to async handlers"*) keep the older, vaguer wording
  on the same page. Task 3.2 put them out of scope (§ *Phase 3 as executed*, Task 3.2, *Measured*).

**Verdict:** prepared by the assistant; read by the maintainer on 2026-12-08 and accepted.

#### AC9 — the readings for ledger 86 and 94, where the next spec looks

**Criterion** (`requirements.md:278`–`279`): *"The readings for ledger 86 and 94 exist where the
next spec looks. **No instrument — checked by reading**, by the maintainer. The place is open
question 4."* Open question 4 (`requirements.md:300`–`304`) recommends the command files, and
`design.md` closes it as written: *"Requirements questions 4, 5 and 7 are closed as written"*. The
place is therefore `.claude/commands/spec/`.

**The sources.** These are 018's **friction** ledger rows, each read in its *What the next spec
should do* column: `spec/018-compile_residual/tasks.md:4626` (**86**) and `:4634` (**94**), from
`grep -n '^| \*\*86\*\*\|^| \*\*94\*\*' spec/018-compile_residual/tasks.md`.

**Where each reading is.** Re-measured with `grep -n '^7\. \|^8\. ' .claude/commands/spec/tasks.md`,
`sed -n 13,20p .claude/commands/spec/implement.md` and
`grep -n 'opens a phase' .claude/commands/spec/ralph-implement.md`:

| File | Where | Carries |
|---|---|---|
| `.claude/commands/spec/tasks.md` | § *The standing obligations* (`:40`), item **7** at `:62`–`66` and item **8** at `:67`–`70` | the obligations a newly written spec inherits. Item 7 describes the measurement in words and points to `/spec:implement` step 3 for the command (defect ledger row 10). Each item cites its 018 row |
| `.claude/commands/spec/implement.md` | *Your Task* step **3**, `:15`–`20`, conditioned on *"If the task is the first of its phase"* | both readings, with the command `git diff --name-only <last close> <phase base> -- contents` at `:18`, and citations to `/spec:tasks` items 7 and 8 and 018 rows 86 and 94 |
| `.claude/commands/spec/ralph-implement.md` | **Step 0** (`:27`, *"This runs once, before any task"*), item **4** at `:58`–`60` | a pointer to `implement.md` step 3 plus the command string. The orchestrator takes the readings before Step 1 and passes what they find to the phase's first sub-agent |

The command string is counted with `grep -c 'git diff --name-only'
.claude/commands/spec/{tasks,implement,ralph-implement}.md` → `tasks.md:0`, `implement.md:1`,
`ralph-implement.md:1`. That is the end state that row 10 ruled intended. Permission was checked
in both directions by `python3 spec/019-tooling_friction/probe/permcheck.py
.claude/commands/spec/{tasks,implement,ralph-implement}.md` → `0 missing, 0 unreached` (task 3.6).

**What the assistant noticed while reading, for the maintainer to weigh.** None of these is
ruled.

- The readings bind wherever `/spec:tasks`, `/spec:implement` or `/spec:ralph-implement` runs.
  A spec whose `tasks.md` was written before `e7f85fb` (task 3.3) carries the old six obligations.
  It reaches the readings only through `implement.md` step 3, and that step fires only on the first
  task of a phase.
- Row 86's own *What the next spec should do* also says *"…against AC9 and AC10 as its own"* and
  names the helper `probe/readings.py`. `tasks.md` item 7 cites the row for both rather than
  restating them (obligation 5).

**Verdict:** prepared by the assistant; read by the maintainer on 2026-12-08 and accepted.

**Gates at this task.** `python3 tools/pagelint.py` → `0 errors, 89 warnings … across 162 pages`, exit 0;
`python3 tools/linkcheck.py` → `No broken internal links (170 files checked).`, exit 0;
`python3 tools/pagelint.py --plant` → `9 of 9 plants behave.`

### Task 4.2 — the criteria with an instrument: AC1, AC3, AC4, AC5, AC10

Every command below was re-run at `0d531c3`, not quoted from phases 1 and 2. The three builds
(`tools/README.md` row 9's recipe) ran first, under the default SDK (11.0.100), with 0 errors each.
`refs-v4` printed the one `System.IO.Hashing 11.0.0 doesn't support net9.0` warning that task 2.9
records. `S` is the session scratchpad.

**The scratch pages.** Five pages were written to `S`: `ZzScratch042TimeoutAsync`,
`…TimeoutSync`, `…Fence4`, `…Fence3` and `…Mixed`. Each has an H1, a `Reference` banner, an opening
sentence and one case. `pagelint.py <path>` refuses a path outside `contents/`, and so does
`blockcheck.py --explain <id>`. So each instrument ran two ways, as in tasks 1.5 and 2.7.
**Method 1** used the module API on the page in `S`. **Method 2** used the real CLI on a copy in
`contents/` (untracked, not in `SUMMARY.md`), and the copy was deleted straight after its run. At the
end, `ls contents | grep -c ZzScratch` → **0** and `git status --porcelain` → empty.

#### AC1 — `[TimeoutPolicy]` above `HandleAsync` is an error under rule 8

**Criterion** (`requirements.md:251`–`254`): *"`[TimeoutPolicy]` above `HandleAsync` is an error
under rule 8. **Instrument:** a scratch page carrying it under `python3 tools/pagelint.py <scratch>`
reports `ATTRIBUTE KIND` ×1, and a *control* with `[TimeoutPolicy]` above `Handle` reports 0. Mirror
it as a plant: `python3 tools/pagelint.py --plant` prints one more OK line than the **5** it prints
today."*

| Case | Method 1, `pagelint.check_attribute_kind(Page(…))` | Method 2, `python3 tools/pagelint.py contents/ZzScratch042<case>.md` |
|---|---|---|
| `[TimeoutPolicy]` above `HandleAsync` (known present) | `ATTRIBUTE KIND` ×**1** | ×1, exit **1**; repo-wide with the page present → `1 errors, 89 warnings … across 163 pages.`, exit **1** |
| `[TimeoutPolicy]` above `Handle` (control, known absent) | ×**0** | `0 errors, 0 warnings across 1 pages.`, exit **0** |

```text
contents/ZzScratch042TimeoutAsync.md:14: ATTRIBUTE KIND: [TimeoutPolicy] has no async form, and is on HandleAsync. Use [UseResiliencePipelineAsync], or mark the block <!-- pagelint: attr-mismatch-intended <reason> --> if the mismatch is the point
```

**The plant half.** The string counted is a line that opens `OK ` in `--plant`'s stdout (obligation 10).
*Today* in the criterion means the commit the spec started from, `2735b4d`. That commit's
`tools/pagelint.py` and `tools/linkcheck.py` were extracted with `git show` into `S/old/`, and
`--plant` was run from there.

| Commit | `grep -c '^OK ' <stdout>` | The summary line | Exit |
|---|---|---|---|
| `2735b4d` | **5** | `5 of 5 plants behave.` | 0 |
| `0d531c3` | **9** | `9 of 9 plants behave.` | 0 |

The `^FAIL` count is 0 at both commits. The two `SYNC_ONLY` plants print
`OK sync-only [TimeoutPolicy] on HandleAsync: ATTRIBUTE KIND x1, expected x1` and
`OK sync-only [TimeoutPolicy] on Handle: ATTRIBUTE KIND x0, expected x0`.

**Said one more; measured four.** This is design D8 (`design.md:36`, and § *Questions for the design
review* 2), which task 4.5 is to enter in the § *Defect ledger* as *"AC1 said one more; measured
four"*. It is not entered here. Two of the four new plants are AC1's: the case and its control. The
other two are AC4's fence pair. The design recommended reading AC1 as *at least one more*, and the
design was approved with that recommendation in it.

**Verdict: met.** The case gives ×1 and the control ×0 by both methods. `--plant` prints 9 `OK` lines
against 5, which is at least one more.

#### AC3 — `Logging.md` #5 builds

**Criterion** (`requirements.md:259`–`262`): *"`Logging.md` #5 builds. **Instrument:** `python3
tools/blockcheck.py --report` — FAILED falls by at least 1, BUILT rises by the same, and 0 findings.
Every other block whose status moved is **listed in `tasks.md`**; the join is a command, e.g.
`python3 tools/blockcheck.py --report > after.txt` diffed against a `before.txt` taken at the commit
before the change, on the 10.8.2 pin."*

`python3 tools/blockcheck.py --report S/report.txt`, exit **0**:

```text
27 analyzer assemblies, 7 source generators
969 blocks, 866 built, 103 failing, 93 scaffold unit(s)
29 analyzer assemblies, 7 source generators (v4 pin)
28 blocks, 28 built, 0 failing, 4 scaffold unit(s) (v4 pin)
997 blocks: 893 BUILT, 75 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE
baseline: 893 blocks required to build
scaffold rule: 97 units checked, 0 violations, 0 compile errors
pin rule: 4 pages on the v4 pin, 0 violations
0 findings, 29 skipped
```

| Figure | Method 1 | Method 2 | Agree |
|---|---|---|---|
| Verdicts, now against *before* | the summary line above: 893 / 75 / 29 / 0 | `grep -cE '^<V>\s'` per verdict over `S/report.txt` → 893 / 75 / 29 / 0; over `probe/before.txt` → 892 / 76 / 29 / 0. FAILED −1, BUILT +1 | yes |
| Rows that moved | `diff <(grep -E '^(BUILT\|FAILED\|SKIPPED\|NOT_COMPILABLE)\s' probe/before.txt) <(… S/report.txt)` → one hunk, `504c504`: `FAILED contents/Logging.md 5 Logging_5 1 CS8795` → `BUILT … 0` | the same `diff` against `probe/after.txt` → exit **0**, no difference, so nothing has moved since task 2.6 | yes |
| Baseline | `baseline: 893 blocks required to build` | `grep -vcE '^\s*(#\|$)' tools/blockcheck/baseline.tsv` → **893**; its row `contents/Logging.md 5 LoggingContext.cs 16ff3cb` | yes |
| `Logging.md` #5's ordinal (obligation 9) | `python3 tools/blockcheck.py --list \| grep Logging.md` → ordinals 1–5, the fifth `types` | `` grep -nE '^ {0,3}```' contents/Logging.md \| awk 'NR%2==1' \| sed -n 5p `` → `121:```csharp` | yes |

No other block moved, so no block needs listing. **Two-way, on the generators.** Logging.md's five
blocks were staged into `S/stage` with `blockcheck.stage_by_pin`, which wrote the tool's own
27-line `analyzers.txt`. The Roslyn tool (`dotnet tools/blockcheck/bin/Release/net9.0/blockcheck.dll
S/stage/main <refs.txt>`) then ran twice. The list was emptied in the staged copy only.

| `analyzers.txt` | stderr | `Logging_5` |
|---|---|---|
| as written (known present) | `27 analyzer assemblies, 7 source generators`; `5 blocks, 5 built, 0 failing` | `BUILT 0` |
| emptied with `: >` (known absent) | `0 analyzer assemblies, 0 source generators`; `5 blocks, 4 built, 1 failing` | `FAILED 1 CS8795` |

Through the CLI, `python3 tools/blockcheck.py --explain Logging_5` → exit 0, stdout **0 bytes**,
stderr `1 blocks explained, 0 diagnostics`, `second compile: 0 diagnostics`.

**Verdict: met.** FAILED falls by 1, BUILT rises by 1, there are 0 findings, and the only row that
moved is `Logging_5`.

#### AC4 — a fence at four spaces is an error

**Criterion** (`requirements.md:263`–`265`): *"A fence at four spaces is an error. **Instrument:** a
plant for it under `--plant`, plus `python3 tools/pagelint.py` reporting 0 `INDENTED FENCE` across the
corpus (the 24 three-space fences remain legal, so **a plant at three spaces expects 0 hits**)."*

The strings counted are `INDENTED FENCE` in `pagelint`'s output, and a line matching
`^( {4,}|\t)(`{3,}|~{3,})` (obligation 10).

| Figure | Method 1 | Method 2 | Agree |
|---|---|---|---|
| The plant pair | `--plant` → `OK a csharp fence at four spaces: INDENTED FENCE x1, expected x1` and `OK a csharp fence at three spaces: INDENTED FENCE x0, expected x0` | the scratch pages: `…Fence4` → `check_indented_fence` ×**1**, and the CLI reports `contents/ZzScratch042Fence4.md:7: INDENTED FENCE: …`, exit **1**, or repo-wide `1 errors … across 163 pages.`, exit **1**. `…Fence3` (control) → ×**0**, CLI `0 errors, 0 warnings`, exit **0** | yes |
| Corpus `INDENTED FENCE` | `python3 tools/pagelint.py` → exit 0, `0 errors, 89 warnings (using-directive debt: 89 blocks across 29 pages) across 162 pages.`; `grep -c 'INDENTED FENCE'` over its output → **0** | `grep -rnE '^( {4,}\|\t)(`{3,}\|~{3,})' contents/ README.md \| wc -l` → **0**; `check_indented_fence` summed over every `Page` → **0** | yes |
| The 24 three-space fences | `grep -rnE '^ {3}(`{3,}\|~{3,})' contents/ \| wc -l` → **24** lines (`CloudEventsSupport.md` 12, `CustomScheduler.md` 8, `PostgreSQLMessageBroker.md` 2, `Telemetry.md` 2) | `Page.blocks` opening-fence indent histogram → `{0: 1205, 3: 12}`: 12 blocks, each with an opening and a closing fence, so 24 lines | yes |

**Verdict: met.**

#### AC5 — `--plant` fails when a plant is removed

**Criterion** (`requirements.md:266`–`268`): *"`--plant` fails when a plant is removed.
**Instrument:** delete one plant locally, run `python3 tools/pagelint.py --plant; echo $?` → non-zero;
restore it → 0. This **is a red-proof** and its output goes in `tasks.md`."*

Task 1.5 deleted the three-space fence plant. This run deleted a different one, `sync-only
[TimeoutPolicy] on HandleAsync`. It removed the entry's two lines from `PLANTS` in the working tree,
then restored them with `git checkout tools/pagelint.py`:

```text
$ git diff --stat tools/pagelint.py                               # one plant deleted
 tools/pagelint.py | 2 --
$ python3 tools/pagelint.py --plant; echo "exit $?"
OK     sync attribute on HandleAsync: ATTRIBUTE KIND x1, expected x1
OK     ...Async attribute on Handle: ATTRIBUTE KIND x1, expected x1
OK     matched pair, sync on Handle: ATTRIBUTE KIND x0, expected x0
OK     mismatch under a marker with a reason: ATTRIBUTE KIND x0, expected x0
OK     a marker with no reason: ATTRIBUTE KIND MARKER x1, expected x1
OK     sync-only [TimeoutPolicy] on Handle: ATTRIBUTE KIND x0, expected x0
OK     a csharp fence at four spaces: INDENTED FENCE x1, expected x1
OK     a csharp fence at three spaces: INDENTED FENCE x0, expected x0

PLANTS has 8 entries, EXPECTED_PLANTS is 9: the table and the count must change together.
exit 1

$ git checkout tools/pagelint.py                                  # restored
$ python3 tools/pagelint.py --plant; echo "exit $?"
9 of 9 plants behave.
exit 0
```

Every remaining plant still prints `OK` when one is deleted. So the failure comes from the declared
count, which is what ledger 89 asks for, and not from a misbehaving plant. Afterwards
`git diff --stat tools/pagelint.py` → empty.

**Verdict: met.**

#### AC10 — `--explain` prints the second compile

**Criterion** (`requirements.md:280`–`281`): *"`--explain` prints the second compile.
**Instrument:** run it on a block 018 found mixed (`probe/second.py` names them) and compare to that
script's output."* No corpus block is mixed at this commit, so defect ledger row 5's ruling sets the
cases: a planted mixed page, a corpus FAILED block whose two sections are equal, and `Logging_5` as
the control. `--explain`'s second section is its stdout after the first compile's rows, split at the
count that stderr gives.

| Case | `python3 tools/blockcheck.py --explain <id>` | `python3 spec/018-compile_residual/probe/second.py S/<dir> <page>` | Agree |
|---|---|---|---|
| Planted `ZzScratch042Mixed_1`: `using System;`, then `new Stopwatch()` and `int count = "text";` (known present) | exit 0. First: `CS0246 9:25` (`Stopwatch`), `CS0029 10:21`. Stderr `1 blocks explained, 2 diagnostics`, `settled after 1 round(s)`, `ZzScratch042Mixed_1: using System.Diagnostics`, `1 diagnostics`. Second: `CS0029 11:21 Cannot implicitly convert type 'string' to 'int'` | exit 0: `ZzScratch042Mixed_1 CS0029 11:21 Cannot implicitly convert type 'string' to 'int'`; stderr `1 defect`, `settled after 1 round(s)` | yes. `diff` of `cut -f1-3` and of the whole row → exit 0 |
| Corpus `ParameterizedQueryPatterns_2` (sections equal) | exit 0. The first and second sections are both `CS0246 11:23`, `CS0246 21:9`, `CS0117 30:17`. Stderr `settled after 0 round(s)`, `no \`using\` resolves, nothing supplied`, `3 diagnostics` | exit 0, 13 rows for the page. `awk -F'\t' '$1=="ParameterizedQueryPatterns_2"'` → the same three | yes. `diff` of the whole rows → exit 0 |
| `Logging_5`, which builds (control, known absent) | exit 0, stdout **0 bytes**, `second compile: 0 of 1 block(s) FAILED`, `0 diagnostics` | stdout **0 bytes**, exit 1, `5 blocks, none FAILED: nothing to classify`, `--classify exited 2` | yes, neither prints a row |

**Two-way.** On the planted block, `diff` of the first section's code and `line:col` against the
second's exits **1**: `CS0246 9:25` and `CS0029 10:21` against `CS0029 11:21`. On
`ParameterizedQueryPatterns_2` the same `diff` exits **0**. So `--explain` shows two different
sections when it supplies a `using`, and equal ones when it does not. `second.py` agrees with it both
times.

**Verdict: met.**

#### Task 4.2 summary

| AC | Instrument, re-run at `0d531c3` | Red-proof or control, both directions | Verdict |
|---|---|---|---|
| 1 | scratch case ×1, control ×0; `--plant` 9 `OK` lines against 5 at `2735b4d` | case ×1 against control ×0, by API and by CLI | met. Said one more; measured four (design D8) |
| 3 | `--report` 997 / 893 / 75 / 29, 0 findings, one moved row | `Logging_5` BUILT with `analyzers.txt`, FAILED `CS8795` with it emptied | met |
| 4 | corpus 0 `INDENTED FENCE`, by two methods | four spaces ×1 against three ×0, as plant and as scratch page | met |
| 5 | `--plant` exit 1 with a plant deleted | exit 0 and `9 of 9` once restored | met |
| 10 | `--explain` agrees with `second.py` row for row | sections differ on the planted block and are equal on the corpus block; `Logging_5` prints nothing in either | met |

No criterion is unmet, and no mismatch appeared other than D8. The defect ledger gains no row from
this task.

**Gates at this task.** `python3 tools/pagelint.py` → `0 errors, 89 warnings … across 162 pages`, exit 0;
`python3 tools/linkcheck.py` → `No broken internal links (170 files checked).`, exit 0;
`python3 tools/pagelint.py --plant` → `9 of 9 plants behave.`, exit 0; `blockcheck --report` as in AC3, exit 0.

### Task 4.3 — AC7 and AC8: every gate against its README row, and both issues closed

Every command was re-run at `3482d00`, not quoted from a phase. The three builds in row 9's recipe ran
first under the default SDK (11.0.100): 0 errors each, and `refs-v4` printed its one
`System.IO.Hashing` warning. `S` is the session scratchpad.

#### AC7 — every gate figure at close matches `tools/README.md`

**Criterion** (`requirements.md:272`–`275`): *"Every gate figure at close matches `tools/README.md`.
**Instrument:** run the commands in § *Instruments and expected figures*, `python3 tools/urlmap.py` and
its `--verify`, and compare each to its row; `linkcheck` reports 0 orphans. Where a figure moved, the
README row moved with it **in the same commit** (`git log -p -- tools/README.md`)."*

**The figures.** Each command is the README row's own. Method 2 counts the same thing a different way.

| # | Command, exit | README figure | Measured (method 1: the gate) | Method 2 | Agrees |
|---|---|---|---|---|---|
| 1 | `python3 tools/linkcheck.py`, **0** | 170 files, 0 broken | `No broken internal links (170 files checked).`; `grep -c ORPHAN` → **0** | `find` over the tree, pruning `SKIP_DIRS` and `SKIP_FILES` (`tools/linkcheck.py:52`–`55`) → **170**; `git ls-files '*.md'` under the same filter → **170** | yes |
| 2 | `python3 tools/pagelint.py`, **0** | 0 errors, 89 warnings, 162 pages; 1 block marked | `0 errors, 89 warnings (using-directive debt: 89 blocks across 29 pages) across 162 pages.`; `1 block(s) marked attr-mismatch-intended` (`PipelineValidation.md:275`) | `ls contents/*.md \| wc -l` + `README.md` → **162**; `grep -c 'USING DIRECTIVES (warning)'` → **89**; finding lines without `(warning)` → **1**, the marker line only | yes |
| — | `python3 tools/pagelint.py --plant`, **0** | *nine in-memory plants* (the README's `--plant` line) | `9 of 9 plants behave.` | `grep -c '^OK '` → **9**, `grep -c '^FAIL'` → **0**; `EXPECTED_PLANTS = 9` | yes |
| 3 | `python3 tools/urlmap.py --check-shape`, **0** | 161 pages, 12 sections, widest 12 of 20, deepest 4 of 4 | `0 shape failures — 161 pages, 12 sections, deepest 4 of 4 segments, widest 12 of 20 top-level entries` | `grep -c 'contents/' SUMMARY.md` → **161**; `grep -c '^## ' SUMMARY.md` → **12** | yes |
| 4 | `python3 tools/urlmap.py --check-redirects`, **0** | 77 entries, 7858 bytes | `0 redirect failures — 77 entries, 7858 bytes, all printable ASCII` | non-comment lines under `redirects:` in `.gitbook.yaml` → **77**; `wc -c .gitbook.yaml` → **7858** | yes |
| 5 | `python3 tools/versioncheck.py`, **0** | 0 stale pins of 18, across 5 pages | `0 stale pins of 18 examined across 5 page(s).` | `--version X.Y.Z` and `Version="X.Y.Z"` on a `Paramore.Brighter*` package, counted over `TUTORIAL_PAGES` (`tools/versioncheck.py:80`) → 4 + 6 + 5 + 2 + 1 = **18** over **5** pages | yes |
| 6 | `dotnet run --project tools/optioncheck`, **0** | 0 mismatches across 59 tables, 538 rows | `0 mismatches across 59 tables and 538 rows.` | none taken: the figure is the gate's own walk of the marked tables, and no independent count was made | yes, by one method |
| 7 | `python3 tools/urlmap.py --verify`, **0** | 161 predicted = 161 published | `predicted 161, published 161, 161 agree` | `python3 tools/urlmap.py` (no flag), exit **0** → **161** tab-separated rows, which is the predicted side | yes |
| 8 | `python3 tools/symbolcheck.py`, **0** | 0 findings — 25 entries, 161 pages, 14 silenced | `No watchlisted symbols found (25 entries, 161 pages checked, 14 silenced).` | `grep -vcE '^\s*(#\|$)' tools/symbolwatch.tsv` → 26, less its header row → **25** | yes |
| 9 | `python3 tools/blockcheck.py --report S/report.txt`, **0** | 997 / 893 / 75 / 29 / 0, 0 findings, 29 skipped; 579 and 580 reference assemblies; 27, 7 and 29, 7; v4 28 of 28; 97 units, 0, 0; 4 pages, 0 | `997 blocks: 893 BUILT, 75 FAILED, 29 SKIPPED, 0 NOT_COMPILABLE`; `579` / `580 reference assemblies`; `27 analyzer assemblies, 7 source generators` / `29 …, 7 … (v4 pin)`; `28 blocks, 28 built`; `baseline: 893`; `scaffold rule: 97 units checked, 0 violations, 0 compile errors`; `pin rule: 4 pages on the v4 pin, 0 violations`; `0 findings, 29 skipped` | `grep -cE '^<V>\s'` per verdict over `S/report.txt` → 893 / 75 / 29 / 0; `.dll` lines in each pin's `refs.txt` → **579** and **580**; `len(blockcheck.analyzer_list(pin))` → **27** and **29**; baseline rows → **893**; 93 + 4 per-pin scaffold units → **97**. The generator count, 7, was taken by one method | yes |

No gate exited 2 under its README command. **One command in the criterion's own table does.**
`requirements.md:100` gives `optioncheck`'s re-run command as `python3 tools/optioncheck.py`, which
exits **2** (`can't open file … tools/optioncheck.py`). Under that command `optioncheck` is
**unchecked**, not clean. Row 6's command, `dotnet run --project tools/optioncheck`, is the one
recorded above. Defect ledger row 16.

**The figures agree.** All ten figures match their README entries, `linkcheck` reports 0 orphans, and
no gate exited 2 under its README command.

**The same-commit clause.** Obligation 7 (`tasks.md:42`) and the constraint at
`requirements.md:235`–`236` say *"Every commit that changes a gate figure changes the
`tools/README.md` row in the same commit"*. The wording names the commit, not the PR. Three commits
changed `tools/README.md` after `2735b4d`
(`git log --oneline 2735b4d..HEAD -- tools/README.md`): `823fca8`, `6a88fe8` and `21c1c6c`. Each
gate's output was measured at the commits on either side of the change. `blockcheck --report` ran in
detached worktrees under `S`, with its three builds done in each, and `--plant` ran from each commit's
`tools/pagelint.py` and `tools/linkcheck.py`, extracted with `git show` into `S`.

| Figure | Gate output before → after, at the commit that moved it | README figure moved at | Same commit? |
|---|---|---|---|
| Row 1, `linkcheck` files | 169 at `9b33e37~1` → **170** at `9b33e37` (bugfix 0004, before this spec), counted with `git ls-tree -r` under linkcheck's filter | `823fca8` (task 1.7): `**169 files` → `**170 files` | **no** — row 15 |
| `--plant` count | `5 of 5` at `2735b4d`, `184551b` and `1e95404` → **`9 of 9`** at `71e62f9` (task 1.4; `EXPECTED_PLANTS = 9` first appears there) | `823fca8` (task 1.7): *five in-memory plants* → *nine*. At `71e62f9` the README still said *five* | **no** — row 14 |
| Row 9, verdicts | `0b8695b` → `892 BUILT, 76 FAILED`, exit 0 → `16ff3cb` (task 2.3) → **`893 BUILT, 75 FAILED`**. The verdict `diff` between the two is one row: `FAILED … Logging_5 1 CS8795` → `BUILT … 0` | `21c1c6c` (task 2.8). At `16ff3cb` and `f921ffe` row 9 still reads `892 BUILT, 76 FAILED` | **no** — row 13 |
| Row 9, analyzer scope lines | absent at `0b8695b` → `27 analyzer assemblies, 7 source generators` and `29, 7 (v4 pin)` at `16ff3cb` | `21c1c6c` | **no** — row 13 |
| Row 9, baseline | `baseline: 892` at `16ff3cb` → **893** at `f921ffe` (task 2.6), with `1 findings`, exit **1** at `16ff3cb` (`Logging.md:121 block 5 -- BUILT, not in the baseline`) → `0 findings`, exit **0** at `f921ffe` | `21c1c6c`, in the *Row 9 moved* paragraph (*"the baseline went 892 → 893"*) | **no** — row 13 |
| `--explain` prose | not a figure. `6a88fe8` (task 2.4) changed the README's description of `--explain`'s output in the commit that changed `--explain` | `6a88fe8` | yes |

At `f921ffe` the report's verdict rows equal the close's (`diff` exit **0**). So nothing has moved
since then, and the README has agreed with the gate since `21c1c6c`.

**Where the split came from.** The approved task list schedules it. Task 1.4 moves the plant count and
task 1.7 moves its prose. Task 2.3 moves row 9's verdicts, task 2.6 its baseline, and task 2.8 the row
(`tasks.md` *Task 1.7*: *"Notes: depends on 1.4"*; *Task 2.8*: *"Update `tools/README.md` … with the
figures"*). Each split stayed inside one PR (#223 and #225). Row 1's figure moved before the spec
began, and this spec repaired the row.

**Verdict: the figures are met; the same-commit clause is not.** Every figure at close matches its row.
But three README figures, row 9's among them, moved in a later commit than the one that moved the gate.
The clause reads *commit*, not *PR*, so it is recorded in ledger rows 13–15 and left for the
maintainer's ruling.

#### AC8 — #211 and #212 are closed by merged PRs

**Criterion** (`requirements.md:276`–`277`): *"#211 and #212 are closed by merged PRs. **Instrument:**
`gh issue view 211 --json state,closedByPullRequestsReferences` and `212`."*

| Issue | `state` | `closedByPullRequestsReferences` | `closedAt` | `gh pr view N --json state,mergedAt,mergeCommit` |
|---|---|---|---|---|
| #211 | `CLOSED` | `[{number: 223, repository: BrighterCommand/Docs}]` | 2026-12-07T07:56:38Z | #223 `MERGED` 2026-12-07T07:56:37Z, `f3cd3c7`, *spec 019 phase 1: pagelint — SYNC_ONLY, INDENTED FENCE, plant count* |
| #212 | `CLOSED` | `[{number: 225, repository: BrighterCommand/Docs}]` | 2026-12-08T19:04:01Z | #225 `MERGED` 2026-12-08T19:04:00Z, `95b5063`, *spec 019 phase 2: blockcheck — source generators (#212), --explain's second compile* |

Each issue closed one second after its PR merged, so the merge closed it.

**Verdict: met.**

#### Task 4.3 summary

| AC | Instrument, re-run at `3482d00` | Verdict |
|---|---|---|
| 7 | nine rows, `--plant`, `urlmap.py` and `--verify`: every figure agrees with its README entry, 0 orphans, no exit 2 under a README command | figures **met**. Same-commit clause **not met** for row 9 and the `--plant` prose within their PRs, and for row 1 across bugfix 0004 (rows 13–15). Ruling needed |
| 8 | `gh issue view` 211 and 212 → `CLOSED` by #223 and #225, both `MERGED` | met |

After the run, `git worktree list` shows only the main tree and `git status --porcelain` is empty.

### Task 4.4 — the backwards check

Run at `198d08b` (`git rev-parse HEAD`), against `2735b4d`, *spec: 019 tooling friction — requirements
approved* (2026-11-30 22:56).

#### `contents/`

| Method | Command | Output |
|---|---|---|
| 1 | `git diff --stat 2735b4d -- contents/` | `contents/ReactorAndProactor.md \| 2 +-`, `1 file changed, 1 insertion(+), 1 deletion(-)` |
| 2 | `git diff --name-only 2735b4d -- contents \| wc -l` | **1** |
| 3 | `git log --name-only --format= 2735b4d..HEAD -- contents \| sort -u` | `contents/ReactorAndProactor.md` |

The three agree. The one file is design § *Phase 3*'s (`design.md:238`). **Met.**

#### The sibling repositories

| Command | Output | Note |
|---|---|---|
| `git -C ../Brighter status --short` | *(empty)* | Met. HEAD `05bfe90` on `docs/0040-requirements-amendment`. Its reflog shows eight commits from 2026-12-07 08:02 to 2026-12-08 19:12, all on Brighter's own spec 0040. None names spec 019, and none came from this programme |
| `git -C ../Darker status --short` | ` M Directory.Packages.props` and `?? Darker.sln` | **Not met.** HEAD `2f76cda` (2026-01-18) on `master`. Its reflog ends at 2026-01-18 15:35, and both files predate `2735b4d` (`stat`: `Directory.Packages.props` 2026-01-18 15:35, `Darker.sln` 2025-11-17). The diff moves ten package versions, for example `Polly` 8.5.2 → 8.6.5. The files were not touched. Ledger row 17 |

#### Every changed file, against the design

`git diff --stat 2735b4d` lists **31 files** (5051 insertions, 184 deletions). `git ls-files` tracks all
31, and `git status --porcelain` is empty.

| File | Commit(s) | Where `design.md` names it |
|---|---|---|
| `contents/ReactorAndProactor.md` | `e53721c` | `:15`, `:238` (§ *Phase 3*) |
| `CLAUDE.md` | `301f0f6`, `21c1c6c` | `:14`, `:181` (§ *Phase 1*), `:219` (§ *Phase 2*) |
| `tools/pagelint.py` | phase 1 | `:13`, `:180` |
| `tools/blockcheck.py` | phase 2 | `:14`, `:215` |
| `tools/blockcheck/Program.cs` | phase 2 | `:14`, `:216` |
| `tools/blockcheck/baseline.tsv` | `f921ffe` | `:217` (not in `:13`–`:15`'s list) |
| `tools/README.md` | `823fca8`, `6a88fe8`, `21c1c6c`, and `1d1c8de` (non-programme, below) | `:14`, `:182`, `:218` |
| `.claude/commands/spec/tasks.md` | phase 3 | `:15` (the directory), `:239` |
| `.claude/commands/spec/implement.md` | phase 3 | `:15`, `:240` |
| `.claude/commands/spec/ralph-implement.md` | phase 3 | `:15`, `:240` |
| `.claude/commands/spec/review.md` | `acc9a00` (task 2.9, ledger row 8) | `:15`, the directory only. No per-phase table names it; ledger row 8 is the record |
| `spec/019-tooling_friction/probe/analyzers/{analyzers-nobinder.txt.example,blockcheck-generators.patch,select.py}`, `probe/pipeline-mix/{Program.cs,mix.csproj}` | `9700e5a`, and `9679401` for `Program.cs` | `:43` (*"the probes are in `spec/019-tooling_friction/probe/`"*); `:51`, `:54`, `:139` name the patch, `select.py` and `pipeline-mix` |
| `spec/019-tooling_friction/probe/before.txt`, `after.txt`, `permcheck.py` | `bb1174a`, `f921ffe`, `75ac0de` | `:43`, the directory only. They were added after the design. Tasks 2.1, 2.6 and 3.5 name them |
| `spec/019-tooling_friction/.design-approved` | `2b34101` | `:4` |
| `spec/019-tooling_friction/design.md`, `tasks.md`, `.tasks-approved` | `9700e5a` and `2b34101`; `a2cb3ee` onward; `a239daa` | **not named.** These are the spec workflow's own artefacts. Ledger row 18 |
| `spec/002-error_handling/.accepted`, `spec/003-pipeline-validation-at-startup/.accepted` and `.tasks-approved`, `spec/004-asyncapi/.accepted`, `spec/005-database_migration/.accepted`, `spec/006-validation-attribute/.accepted`, `spec/007-distributed_lock/.accepted`, `spec/008-replay_on_seen/.accepted` | `af9b27e` (non-programme, below) | **not named.** Ledger row 19 |

`spec/019-tooling_friction/README.md` and `requirements.md` are unchanged since `2735b4d`.

#### Commits in the range that are not this programme's

`git log --format='%h %an %s' 2735b4d..HEAD` lists 44 commits (`git log --oneline 2735b4d..HEAD | wc -l`). Excluding the `docs: 019` and `spec: 019`
subjects and the merges of PRs #223, #225 and #226 leaves two non-merge commits and one merged PR:

| Commit | Author | Subject | Files |
|---|---|---|---|
| `1d1c8de` (PR #224, merged at `85625e8` with `641169a` merging `master` into it) | Ian Cooper | *tools: linkcheck row 1 reads 170 files at bugfix 0004* | `tools/README.md` row 1. The design names the file, so no row. The same figure is ledger rows 1 and 15 |
| `af9b27e` | iancooper | *spec: record acceptance for specs 002-008* | the eight marker files above. Ledger row 19 |

`git log HEAD..master` is empty, so `master` carries nothing this branch lacks.

**Verdict: `contents/` met; `../Brighter` met; `../Darker` not met (row 17); "every other changed file is one
the design names" not met for eleven files (rows 18 and 19).** Ruling needed.

## Defect ledger

Every *said / measured* mismatch of phases 1–4, once. Rows are numbered in the order they were recorded, and rows 1–19 keep the numbers other sections cite. **Row 20 is design D8**; design D7 is row 7, D2 is row 1 and D9 is row 2. The other six design deltas have no row: D1's figures were declared 10.8.1 figures until bugfix 0004 moved the pin (`requirements.md:7`–`10`, `:242`–`245`), so their movement was predicted; D3 is a recommendation narrowed by Experiment A, and its measured residue is row 6; D4 was recorded as *said / measured* in `requirements.md:13`–`17`, which rewrote P0-3 to match, before this ledger existed; D5 measured *unchanged*; D6's claim held and Experiment D made it precise; D10's measurement agrees with the requirements (`requirements.md:124`, ledger 95).

*Found by*: **instrument** where a tool or gate reported the mismatch, **re-derivation** where a count or claim was re-measured against what a spec, `tools/README.md` or a command file said.
`awk '/^## Defect ledger/,/^## Friction ledger/' spec/019-tooling_friction/tasks.md | grep '^| [0-9]'` → **21** rows (`wc -l`). Piped on to `grep -c '| instrument ('` → **5** (rows 5, 6, 7, 10, 11), and to `grep -c '| re-derivation ('` → **16**. The last column of each row, read with `awk -F' [|] '`, gives the same 5 and 16.

| # | Said | Measured | Ruling | Found by |
|---|---|---|---|---|
| 1 | `tools/README.md` row 1: **169 files** (design D2) | `python3 tools/linkcheck.py` → **170**; bugfix 0004's record is a file it walks | None needed: row 1 moved to **170** at `823fca8` (task 1.7) | re-derivation (task 1.1 gate run) |
| 2 | `tools/README.md:241`: the *five in-memory plants* prose (design D9, as first written) | the sentence is at line **248** | None needed: `design.md` D9 reads line **248** from `2b34101`, the design approval | re-derivation (design review) |
| 3 | `probe/analyzers/select.py`, which `design.md` § *Phase 2* names as the rule: a path is `packageFolders[0]` joined to the `libraries` key (`AWSSDK.DynamoDBv2/3.7.513.4/…`) | NuGet's folders on disk are lowercase: `ls ~/.nuget/packages \| grep -c '[A-Z]'` → **0** of 667, and **23** of `select.py`'s 25 paths name a package directory missing from `os.listdir` of that folder. They resolve only on a case-insensitive file system, and CI is `ubuntu-latest`. The library's `path` field (`awssdk.dynamodbv2/3.7.513.4`) is the on-disk name. | **Ruled: accepted as implemented** — `analyzer_list` joins the `path` field | re-derivation (task 2.2, `ls ~/.nuget/packages` against `select.py`'s rule) |
| 4 | `design.md` § *Experiment A*: *"Six are source generators the tool loads"*, and the consequence *"every pinned generator except the opt-in one"* | `select.py`'s `'/cs' in dirname` filter drops the language-agnostic `analyzers/dotnet/` folder. `Dapper.AOT` 1.0.48 ships its generator `analyzers/dotnet/Dapper.AOT.Analyzers.dll` there (interceptors, gated by `[DapperAot]`), and MSBuild loads that folder in a C# project, so a reader's project loads it and `blockcheck` does not. `grep -rn 'DapperAot\|Dapper.AOT' contents` → **0**, so no verdict depends on it at this pin. | **Ruled: include `analyzers/dotnet/`** — `analyzer_list` loads its assemblies beside the chosen `cs` folder, never the `vb` ones | re-derivation (task 2.2, the analyzer folders in each pin's `project.assets.json`) |
| 5 | Task 2.7's input: *"one block it [`second.py`] names as mixed"*, i.e. a corpus block whose second compile differs from its first. AC10 compares the two on such a block | At this commit **no** corpus block is given a `using`. `--classify` *settled after 0 round(s)*, `0 built-by-using`. `--explain` on all 75 FAILED ids → `nothing supplied` × **75**, and its second section equals its first (249 = 249 rows, sorted equal). A mixed block exists only planted: a scratch `Stopwatch` + `CS0029` page, where `--explain` and `second.py` agree (`CS0029 9:21`). | **Ruled:** task 2.7 compares `--explain` with `second.py` on a planted mixed scratch page **and** on a real corpus FAILED block where both sections are equal, with `Logging_5` (builds) as the control | instrument (`--explain` and `--classify`, task 2.4) |
| 6 | `design.md` § *Experiment A*, with Binder: *"**three** `scaffold unit does not compile` (`CS9137`, in `CommandProcessorConfigurationReferenceContext.cs`, `PipelineValidationContext.cs`, `SwitchingSchedulersContext.cs`)"*; task 2.5's Output: *"the three scaffold units … report `CS9137`"* | With Binder appended by hand to a staged `analyzers.txt`: `scaffold error:` lines **0**, and **three blocks** move `BUILT` → `FAILED 1 CS9137` — `CommandProcessorConfigurationReference_10`, `PipelineValidation_7`, `SwitchingSchedulers_7`, one on each of those units' pages (`866` → `863` built). The intercepted calls (`Configure<…>(…GetSection(…))`, `GetValue<bool>(…)`) are in the blocks; the units contain none. The error sits in a generated tree, which task 2.3's `OwnedByBlock` counts against the block; the probe patch counted every non-block tree against the scaffold. Without Binder: 0 `CS9137` either way. | **Ruled: block attribution accepted** — task 2.5's Output reads *the three blocks on those units' pages*; a reader's build reports the error against their code | instrument (`blockcheck` with Binder's generator loaded, task 2.5) |
| 7 | `spec/018-compile_residual/tasks.md` § *Blocks that stay FAILED* (line 4491): `Logging.md` #5 stays FAILED on `CS8795` `BuildingSendPipelineForCommand`, because `blockcheck` runs no source generator (design D7) | **Said FAILED; measured BUILT.** With the pin's generators running (`16ff3cb`), `probe/after.txt` row `BUILT contents/Logging.md 5 Logging_5 0`; `diff` against `probe/before.txt` → that row only; baselined at `16ff3cb`. | No ruling recorded beyond the design approval (`2b34101`), which carried § *Questions for the design review* 1's recommendation: 018's closed `tasks.md` is not edited and keeps the row as history, as task 2.6's Output states | instrument (#212, task 2.6) |
| 8 | `.claude/commands/spec/review.md:43`, the `/spec:review` gate injection: builds `refs/refs.csproj` and `blockcheck.csproj`, then runs `blockcheck.py --report`. Its `allowed-tools` (`:2`) grants the same two builds | `tools/README.md` row 9's recipe needs **three** builds since spec 018 phase 2 added the v4 pin. With `tools/blockcheck/refs-v4/bin` moved aside, `python3 tools/blockcheck.py --report /dev/null` → exit **2**, *nothing was checked*. `review.md` was last changed at `e2d5915` (spec 016). It works today only where `refs-v4` was built by something else. | **Ruled: fixed in task 2.9** — `review.md:43` builds `refs-v4/refs-v4.csproj` before `blockcheck.csproj`, and `:2` grants it. With `refs-v4/bin` moved aside, the new line exits 0 (`893 BUILT`, 0 findings) and the old line exits 2 | re-derivation (task 2.8's `.claude/` read) |
| 9 | `design.md` § *Experiment D*: *"The host **started** with all eight types registered"*, and the controls `ok` | `probe/pipeline-mix/Program.cs` at `95b5063` called `host.Build()` only, never `StartAsync`, and printed no registrations; each control printed ``handled=System.Collections.Generic.List`1[System.String]``, the list's type name, so it could not show its handler ran. | **Repaired in task 3.1**: the probe starts and stops the host, prints the eight registered handlers, and prints `handled=1` per control. The behaviour Experiment D records is unchanged on the repaired run, so `design.md` stands. **Ruled: accepted** — spot-checked at task 3.1, and the maintainer chose to continue | re-derivation (task 3.1, `probe/pipeline-mix/Program.cs` read against `design.md` § *Experiment D*) |
| 10 | `.claude/commands/spec/tasks.md:63`, item 7 of *The standing obligations* (added in task 3.3): *"Measure `git diff --name-only <last close> <phase base> -- contents`"* | `tasks.md:2` `allowed-tools` grants no `git diff`, so the prose names a tool its own command cannot run. `/spec:tasks` only writes the obligation down; `/spec:implement` and `/spec:ralph-implement` run it, and both grant `Bash(git diff:*)`. | **Fixed in task 3.5**: item 7 describes the measurement and points to `/spec:implement` step 3 for the command. No grant is added. **Ruled: accepted.** Task 3.4's count string, `grep -c 'git diff --name-only'`, now reads `tasks.md` **0**, `implement.md` **1**, `ralph-implement.md` **1**. That is the intended end state, not a failure of task 3.4 | instrument (`probe/permcheck.py`, task 3.5) |
| 11 | `.claude/commands/spec/ralph-implement.md:9`, the Context injection `` !`cat spec/.current-spec 2>/dev/null \|\| echo "No active spec"` `` | `ralph-implement.md:2` grants `Bash(cat:*)` and no `echo`. `tasks.md` and `implement.md` carry the same line and grant both, and `.claude/settings.json` allows no `echo`. The line was last changed at `0dd9bbb`, when the file was created. | **Fixed in task 3.5**: `Bash(echo:*)` added to `:2`. **Ruled: accepted** | instrument (`probe/permcheck.py`, task 3.5) |
| 12 | `requirements.md:256`–`257`, AC2: *"checked by reading, by the maintainer **at the design review**, reading both against the `pagelint.py` diff"* | The design was approved at `2b34101` (2026-12-07 00:26). `git diff --stat 2735b4d 2b34101 -- tools/pagelint.py CLAUDE.md` is empty. The first `pagelint.py` change is `184551b` (task 1.2, 07:44) and the `CLAUDE.md` text is `301f0f6` (task 1.6, 07:49), both later: `git merge-base --is-ancestor 2b34101 184551b` → true. When the design was reviewed there was no diff to read. Task 4.1's Notes move the reading to phase 4, and § *Acceptance walk*, Task 4.1, prepares it there. | **Ruled: the maintainer's reading at acceptance (2026-12-08) stands in for the design review**, since no diff existed at that review | re-derivation (task 4.1) |
| 13 | Obligation 7 (`tasks.md:42`), `requirements.md:235`–`236` and AC7 (`requirements.md:274`–`275`): *"Every commit that changes a gate figure changes the `tools/README.md` row in the same commit"*. Phase 2 kept row 9 in step this way | **Said same commit; measured three.** `blockcheck --report`, run in a worktree at each commit, reads `892 BUILT, 76 FAILED`, no analyzer line, exit 0 at `0b8695b`. At `16ff3cb` (task 2.3) it reads **`893 BUILT, 75 FAILED`**, `27 analyzer assemblies, 7 source generators` and `29, 7 (v4 pin)`, `baseline: 892`, `1 findings`, exit **1**. At `f921ffe` (task 2.6) it reads `baseline: 893`, `0 findings`, exit 0. Row 9 still read `892 BUILT, 76 FAILED` at both of those commits, and it moved only at `21c1c6c` (task 2.8). So the gate was red at `16ff3cb` and the row was stale across six commits, `16ff3cb` to `96ab70d`. All of them are inside PR #225, and the approved task list put the moves in separate tasks. | **Ruled 2026-12-08: accepted as a residual** — the figures agree; the task plan scheduled the split inside one PR; next spec schedules a gate change and its README row in one task | re-derivation (task 4.3) |
| 14 | The same obligation, for `--plant`'s count, which § *Instruments and expected figures* (`requirements.md:96`) lists beside `pagelint` | **Said same commit; measured two.** `--plant` from each commit's `tools/pagelint.py` prints `5 of 5` at `2735b4d`, `184551b` and `1e95404`, and **`9 of 9`** at `71e62f9` (task 1.4, `EXPECTED_PLANTS = 9`). `tools/README.md` at `71e62f9` still says *rule 8's five in-memory plants*, and it moved to *nine* at `823fca8` (task 1.7). Both commits are inside PR #223. The figure is in the README's command list, not in a numbered row. | **Ruled 2026-12-08: accepted as a residual** — the figures agree; the task plan scheduled the split inside one PR; next spec schedules a gate change and its README row in one task | re-derivation (task 4.3) |
| 15 | The same obligation, for row 1 | **Said same commit; measured two, across a merge.** The files `linkcheck` walks, counted with `git ls-tree -r` under its `SKIP_DIRS`/`SKIP_FILES`, number 169 at `9b33e37~1` and **170** at `9b33e37` (bugfix 0004, which added its record). Row 1 read `**169 files` from `9b33e37` until `823fca8` (task 1.7). The stale figure itself is row 1 of this ledger. This row records only that the gate and the README moved in different commits, one of them before the spec began. | **Ruled 2026-12-08: accepted as a residual** — the figures agree; the task plan scheduled the split inside one PR; next spec schedules a gate change and its README row in one task | re-derivation (task 4.3) |
| 16 | `requirements.md:100`, § *Instruments and expected figures*: `optioncheck`'s re-run command is `python3 tools/optioncheck.py` | `python3 tools/optioncheck.py` → exit **2**, `can't open file '…/tools/optioncheck.py'`. Under that command nothing is checked. `tools/README.md` row 6's command, `dotnet run --project tools/optioncheck`, exits 0 with `0 mismatches across 59 tables and 538 rows.`. Task 4.3 used row 6's command. | **Ruled 2026-12-08: accepted** — requirements typo, noted and left | re-derivation (task 4.3) |
| 17 | Task 4.4's Output: *"`git -C ../Darker status --short` … print[s] nothing"* | **Said empty; measured two lines:** ` M Directory.Packages.props` (ten package versions moved, e.g. `Polly` 8.5.2 → 8.6.5, `Microsoft.Extensions.*` 9.0.x → 10.0.1) and `?? Darker.sln`. Both predate the spec. `stat` gives 2026-01-18 15:35 and 2025-11-17, `2735b4d` is 2026-11-30, and `git -C ../Darker reflog` ends at 2026-01-18 15:35 (`2f76cda`, still HEAD). Nothing in this programme wrote to `../Darker`. Left untouched. | **Ruled 2026-12-08: accepted** — not this programme's; `../Darker` left untouched, and the check as worded cannot read clean while it is dirty | re-derivation (task 4.4) |
| 18 | Task 4.4's Output: *"every other changed file in `git diff --stat 2735b4d` is one the design names"* | **Said named; measured three not named:** `spec/019-tooling_friction/design.md`, `tasks.md` and `.tasks-approved`. `design.md` names `probe/` (`:43`) and `.design-approved` (`:4`), but neither itself nor the task list. They are the artefacts `/spec:design` and `/spec:tasks` write. | **Ruled 2026-12-08: accepted** — the spec's own files, written by `/spec:design` and `/spec:tasks` | re-derivation (task 4.4) |
| 19 | The same Output | **Said named; measured eight not named:** `af9b27e`, *spec: record acceptance for specs 002-008*, adds `.accepted` to `spec/002`–`spec/008` and `.tasks-approved` to `spec/003`. It is not a programme commit. It is in the range (2026-12-07 00:25, between `9700e5a` and `2b34101`) and is in every diff from `2735b4d`. | **Ruled 2026-12-08: accepted** — the acceptance record the maintainer asked for on 2026-12-07 | re-derivation (task 4.4) |
| 20 | `requirements.md:251`–`254`, AC1: *"`python3 tools/pagelint.py --plant` prints one more OK line than the **5** it prints today"* (design D8, `design.md:36`) | **Said one more; measured four.** `grep -c '^OK '` over `--plant`'s stdout → **5** at `2735b4d` and **9** at `0d531c3` (task 4.2). `EXPECTED_PLANTS = 9` first appears at `71e62f9` (task 1.4). Two of the four new plants are AC1's case and its control; the other two are AC4's fence pair (`design.md` § *Phase 1*, *Plants*) | No ruling recorded beyond the design approval (`2b34101`), which carried § *Questions for the design review* 2's recommendation: AC1 reads *at least one more*, because dropping the control would break the requirements' two-way rule. Task 4.2 judged AC1 met on that reading | re-derivation (design D8; re-measured at task 4.2) |
| 21 | Row 13: *"the row was stale across **four** commits"* | **Said four; measured six.** `git show <c>:tools/README.md \| grep -c '893 BUILT'` → **0** at each of `16ff3cb`, `6a88fe8`, `aea3a1f`, `4805530`, `f921ffe` and `96ab70d`, and **1** at `21c1c6c`; `git log --oneline 16ff3cb~1..21c1c6c~1 \| wc -l` → **6**. The gate read `893 BUILT` at each of the six: task 2.3's, 2.4's, 2.5's, 2.6's and 2.7's own `--report` runs record it, and `git diff --stat 16ff3cb 96ab70d -- contents SUMMARY.md tools/blockcheck/` names only `baseline.tsv`. Row 13's figure now reads six | **Ruled 2026-12-09: confirmed** — row 13's figure rewritten to six under obligation 2; its ruling stands | re-derivation (task 4.6) |

The ten grants that task 3.5 ruled *reached* (its § *Grant → prose* table, `ruled` rows) are kept as recorded. That is the maintainer's ruling at task 3.6, and none was removed.

## Friction ledger

The ledger stood at **100** when 019 opened (`spec/018-compile_residual/tasks.md` § *Friction ledger*, 81–100).
019 wrote none as it went. Every entry below is read from phases 1–4's *as executed* sections, the § *Defect
ledger*, `git log 2735b4d..HEAD`, `PROMPT.md`'s START HERE block and the session's own log, and each names where
it was met. An entry is here because it cost a task, a ruling, a re-run or a PAUSE, or because it let a defect
through. Frictions with one cause are merged. Written at `4fd8fcb`.

`awk '/^## Friction ledger/,0' spec/019-tooling_friction/tasks.md | grep -cE '^\| \*\*1[0-9]{2}\*\* \|'` → **11**
(101–111). `grep -cE '^\| \*\*(10[1-9]|11[01])\*\* \|' spec/019-tooling_friction/tasks.md` → **11**.

| # | What got in the way | Where it was met | What it cost | What the next spec should do |
|---:|---|---|---|---|
| **101** | **The design's probes had four defects, and each was found only when a task ran the probe.** `probe/analyzers/select.py` joined the `libraries` key, which resolves only on a case-insensitive file system (defect 3). It also dropped `analyzers/dotnet/` (4). `blockcheck-generators.patch` charged errors in a generated tree to the scaffold, so § *Experiment A* and task 2.5's Output named three scaffold units where three blocks moved (6). `probe/pipeline-mix` never started the host, and its controls printed a type name, not a count (9) | § *Phase 2 as executed*, tasks 2.2 and 2.5; § *Phase 3 as executed*, task 3.1; defect rows 3, 4, 6, 9; `0b8695b`, `aea3a1f`, `4805530`, `9679401` | **4** rulings. Task 2.2 took a follow-up commit (`0b8695b`), and task 2.5 took two commits either side of a PAUSE (`aea3a1f`, `4805530`). Task 3.1 changed `Program.cs` in three places before the run it records | Before the design review, red-prove each probe that an experiment cites, under CI's conditions: on a case-sensitive file system, two-way, with each claim in the experiment's prose traced to a line the probe prints. A claim with no printed line, such as Experiment D's *host started*, is not yet supported |
| **102** | **Four criteria or task inputs could not be met as worded.** AC10 and task 2.7 named a mixed corpus block, and none exists at this pin (defect 5). AC2 asked for a reading *at the design review*, before the diff it reads existed (12). `requirements.md:100` gives `optioncheck`'s command as `python3 tools/optioncheck.py`, which exits 2 (16). AC1 said *one more* `OK` line where the design added four plants (20, design D8) | § *Phase 2 as executed*, task 2.4; § *Acceptance walk*, tasks 4.1, 4.2, 4.3; defect rows 5, 12, 16, 20 | **3** rulings during the work (tasks 2.4, 4.1, 4.3), and a fourth reading carried by the design approval (D8). AC10's cases were replaced by a planted page, which tasks 2.7 and 4.2 each built | At the requirements review, run each criterion's instrument once at the base. Its command exits 0 or 1, never 2. The case it names is measured present. A count it predicts comes from the planned plant or row table. The moment it names, such as a review or a phase, comes after the artefact it reads |
| **103** | **The task plan split each gate change from its `tools/README.md` move.** Task 1.4 moved `--plant` and task 1.7 its prose. Task 2.3 moved row 9's verdicts and task 2.8 the row. Obligation 7 says *same commit* | § *Acceptance walk*, task 4.3, *The same-commit clause*; defect rows 13–15 and 21; `71e62f9`, `823fca8`, `16ff3cb`, `21c1c6c` | **3** ledger rows and **1** ruling. Row 9 disagreed with the gate across **6** commits (`16ff3cb`–`96ab70d`, row 21), and `--report` exited **1** at `16ff3cb`. Task 4.3 checked the clause by running `blockcheck` in detached worktrees at **3** commits, with three builds in each, and `--plant` from **4** commits' extracted tools | As ruled for rows 13–15: `/spec:tasks` schedules a gate change and its README row in **one** task. The tasks review checks that every task whose Output moves a gate figure names the README row in the same Output |
| **104** | **The same fix shipped twice.** Row 1's 169 → 170 was found at the requirements review. It was fixed by PR #224 (`1d1c8de`, opened 2026-12-07 15:16) and by task 1.7 (`823fca8`, merged in #223 at 07:56 that day) | § *Acceptance walk*, task 4.4, *Commits in the range that are not this programme's*; defect rows 1 and 15; `1d1c8de`, `641169a`, `85625e8` | **1** PR, **3** commits (the fix, a merge of `master` into it, and its merge) and a net change of **zero**: `git diff f3cd3c7 85625e8` → empty | Give a defect that a review finds one home. Either it is a task in the spec, or it is a side PR merged before the tasks are written, and no task repeats it. `/spec:tasks` checks `gh pr list` for an open PR that touches a file a task changes |
| **105** | **Permission gaps in the command files were found late, and only in the files a phase touched.** `review.md` had not built `refs-v4` since spec 018 phase 2 (defect 8). `/spec:tasks` item 7 named a `git diff` that its own command does not grant (10). `ralph-implement.md` ran an `echo` it did not grant (11). `permcheck.py` was written at task 3.5. Spec 014 phase 6 had run the same check from a scratch file and never committed it. Run over all **10** command files today, it reports `1 missing, 17 unreached` (`design.md:102`, `python3 tools/linkcheck.py`, no grant), none of them ruled. `.claude/settings.json` grants no `refs-v4` build, `echo` or `git diff` (`grep -c` → **0**), an open nit since task 2.9 | § *Phase 2 as executed*, tasks 2.8 and 2.9; § *Phase 3 as executed*, tasks 3.5 and 3.6; defect rows 8, 10, 11; `acc9a00`, `75ac0de` | **3** ledger rows, **3** rulings and **2** fix commits. Seven command files and `settings.json` are still unchecked | Move `permcheck.py` into `tools/`, with a CI job over every `.claude/commands/spec/*.md` and its rulings in a table beside it, red-proven with A–D as task 3.5 did. Rule `design.md:102` and the `settings.json` nit |
| **106** | **A `cd` in one Bash call persists into the next, and the gate injections use paths relative to the repository root.** After a call `cd`'d into `spec/019-tooling_friction/`, `tools/urlmap.py` was run from there | the 2026-12-07 session log, 00:29:25 and 00:29:38, during the tasks review (before `a239daa`): `can't open file '…/spec/019-tooling_friction/tools/urlmap.py'`; `PROMPT.md:53`, lesson (1) | **2** gate runs exited 2, so nothing was checked. Every sub-agent prompt since then has had to say *end every Bash call at the repo root* | Have the gate lines in `review.md` and `ralph-implement.md` run from `$(git rev-parse --show-toplevel)`, so the working directory cannot change what they check. Red-prove this from inside `spec/` |
| **107** | **`pagelint.py <path>` and `blockcheck.py --explain` refuse a page outside `contents/`.** So every red-proof on a scratch page ran twice: once through the module API in the scratchpad, and once as a copy under `contents/`, deleted afterwards and followed by a `git status --porcelain` check | § *Phase 1 as executed*, task 1.5; § *Phase 2 as executed*, tasks 2.4, 2.5, 2.7; § *Acceptance walk*, task 4.2; `PROMPT.md:53`, lesson (2) | **13** temporary pages written under the published tree across **5** tasks (1.5: 4, 2.4: 1, 2.5: 2, 2.7: 1, 4.2: 5) | Give `pagelint` and `blockcheck` a mode that reads a page outside `contents/` as though it were inside, red-proven against the module API. A red-proof is then one run, and nothing is written under `contents/` |
| **108** | **Counts were quoted without the command that measures them, in handoffs and in this file's own ledger.** `PROMPT.md:6` says *all 9 tasks of phase 2 done (16 of 30)*, and the 19:04 handoff repeated 16. Both were **17** (`git show 95b5063:spec/019-tooling_friction/tasks.md \| grep -c '^- \[x\] \*\*Task'`). The 20:28 handoff said *21 of 30*, and it was **23** at `e975127`. It also said phase 4 *has 9 tasks* and called the correct 7 *a miscount*: `grep -c '^- \[.\] \*\*Task 4\.'` → **7**. Defect row 13 said *four commits* where there were six (row 21). `PROMPT.md`'s START HERE still describes session 142 (PR #225 open), but #225 and #226 have both merged | `PROMPT.md:3`–`6`; the session log, 2026-12-08 19:04 and 20:28; defect row 21 | **4** wrong figures. The three handoff figures were corrected only when the next orchestrator grepped, and row 21 cost a PAUSE at task 4.6. This is 018's **#100** again, one place further on | Obligation 1 also covers handoffs and ledger rows. A handoff prints the task count from `grep -c` at the moment it is written, with the command beside it. A ledger row's count carries its command, as every other count in this file does. The START HERE block is rewritten at each phase close, in the close's own task |
| **109** | **`/spec:ralph-implement` was given a bound outside its grammar.** It was invoked with `phase 3`, but the grammar is `next N`, `end of phase`, `X.Y to X.Z`, or empty to ask (`ralph-implement.md:32`–`39`). The orchestrator read it as 3.1–3.6 | the session log, 2026-12-08 19:04; `ralph-implement.md` Step 0.2 | **1** `AskUserQuestion` to confirm a reading that the command does not define. Nothing stopped the next form that falls outside the grammar from being read differently | Add `phase N` as a form, meaning every unchecked task of phase N, which must be the next phase. Any other form outside the grammar is answered as the empty bound is, with `AskUserQuestion`, and never by inference |
| **110** | **The backwards check asserted absolute states, not changes since the spec's base.** `git -C ../Darker status --short` could never print nothing, because `../Darker` was dirty from 2026-01-18 (defect 17). *"Every other changed file is one the design names"* failed for the spec's own `design.md`, `tasks.md` and `.tasks-approved` (18), and for eight acceptance markers from a non-programme commit in the range (19) | § *Acceptance walk*, task 4.4; defect rows 17–19; `af9b27e` | **3** ledger rows, **1** ruling, and a *not met* verdict on **2** of task 4.4's 4 checks, for states the programme did not cause | Record each sibling repository's `git status --short` at the spec's base, in `requirements.md`, and check that it has not changed. Exempt the spec directory's own workflow artefacts from the *named by the design* check. List non-programme commits first, and diff only the programme's |
| **111** | **No SDK pin: CI builds on `9.0.x`, and this machine defaults to `11.0.100`.** There is no `global.json` in the repository (`ls global.json tools/global.json tools/blockcheck/global.json` → none). `.github/workflows/docs.yml` sets `dotnet-version: '9.0.x'` | § *Phase 2 as executed*, task 2.1, and task 2.9's build warning; § *Phase 3 as executed*, task 3.1; § *Acceptance walk*, tasks 4.2 and 4.3 | **1** scratch restore under 9.0.100 to show parity (2.1) and **1** scratch `global.json` (3.1). Tasks 4.2 and 4.3 ran the three builds under 11.0.100 with no parity check. `refs-v4` warns `System.IO.Hashing 11.0.0 doesn't support net9.0` at 2.9, 4.2 and 4.3 | Pin the SDK that the row 9 recipe's builds resolve to CI's `9.0.x`, red-proven with `dotnet --version` in the recipe's working directory. Until then, a task that measures a gate records `dotnet --version` beside the figure |

**Recurrences of 018's ledger** are folded into the entries above rather than numbered again: **#100** (a
figure not re-derived, 108).

---

**Totals: 30 tasks — phase 1: 8, phase 2: 9, phase 3: 6, phase 4: 7.**
