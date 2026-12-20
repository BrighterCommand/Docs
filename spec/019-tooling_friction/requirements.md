# Spec 019: Tooling Friction — Requirements

**Created:** 2026-11-23
**Status:** **APPROVED 2026-11-23** — `.requirements-approved`

> Every figure here carries the command that produced it, measured 2026-11-23 against Docs `master`
> `5aff5c8`, with Docs pinned to Brighter `10.8.1`. **Brighter 10.8.2 was published 2026-11-23**
> (`gh release list --limit 1` in `../Brighter`), so every gate figure below is a 10.8.1 figure until
> bugfix 0004 moves the pin (§ *Constraints*).
> Gate figures are **cited from `tools/README.md`**, not restated as this document's own, and were
> **not re-run** for this document: `blockcheck --report` is a long build. AC7 re-runs them at close.

> **The README re-derives, but one of its claims was wrong.** It said a fence indented inside a list
> item is invisible to `pagelint` and `blockcheck`, citing PROMPT.md. At `5aff5c8` that is **false for
> every fence in the corpus** (§ *Current state*): all 24 indented fences sit at three spaces, which
> `FENCE_RE` accepts, and all 24 are seen. The gap is real but **prospective** — a fence at four or
> more spaces — and P0-3 is rewritten to match. The README's other figures hold.

## Subject

**Process.** The deliverable is changes to `tools/pagelint.py`, `tools/blockcheck.py` and its
project files, `CLAUDE.md` and `tools/README.md`, plus a page repair wherever a widened gate finds a
defect. **It creates no page.**

| Section | Status |
|---|---|
| **SUMMARY.md changes** | **N/A.** No page is added, moved or retitled. On a process spec this section is a category error, not an empty heading |
| **Mode mix** | **N/A.** No page changes what it is for |
| **Target audience** | **N/A as a design input.** Any page a widened gate makes us repair is still held to `CLAUDE.md`'s reader standards through § *Constraints* |

## Topic overview

Spec 018 closed with a friction ledger, entries **81–100** (`spec/018-compile_residual/tasks.md`
§ *Friction ledger*), of things that cost a task, a ruling or a re-run, or let a defect through.
Count: `grep -cE '^\| \*\*(8[1-9]|9[0-9]|100)\*\* \|' spec/018-compile_residual/tasks.md` → **20**.
Seven of them name an instrument rather than a page, and two of those are open GitHub issues.
This spec makes the gates see what they cannot see today, and writes down the reading for the cases
no gate can catch.

PROMPT.md numbers these differently from the ledger (it calls #211 "95"). **This document uses the
ledger's numbers**, as the file prints them.

## Current state

### Open issues — `gh issue list --state open`

| Issue | Ledger | Defect |
|---|---|---|
| **#211** | 81 | Rule 8 only knows `PAIRED`, the 13 attributes Brighter ships in both forms. `[TimeoutPolicy]` has no async twin, so on `HandleAsync` it compiles, passes every gate, and throws `ConfigurationException` building the async pipeline |
| **#212** | 82 | `blockcheck` compiles with no analyzers, so a source generator in a pinned package never runs. `Logging.md` #5 (`[LoggerMessage]` partial) fails `CS8795` though a reader's project builds it |

Re-derive:

```bash
grep -c 'SYNC_ONLY' tools/pagelint.py                       # 0 — #211 not started
sed -n 182,184p tools/pagelint.py                           # PAIRED, 13 names
python3 tools/blockcheck.py --report | grep 'Logging.md'    # #5 FAILED
```

### The indented-fence claim, re-derived

`FENCE_RE` is `^ {0,3}(`{3,}|~{3,})[ \t]*(\S*)` (`tools/pagelint.py:212`), CommonMark's rule: up to
three spaces. `blockcheck` does not own a second parser; it reuses `pagelint.Page`
(`tools/blockcheck.py:11–21`), so one regex governs both.

```bash
# every fence line with leading whitespace, grouped by indent width
python3 - <<'E'
import re,glob,collections
c=collections.Counter()
for f in glob.glob('contents/*.md'):
    for l in open(f):
        m=re.match(r'^( +)(`{3,}|~{3,})',l)
        if m: c[len(m.group(1))]+=1
print(c)
E
# Counter({3: 24})        — none at 4+, so none is invisible today
grep -rnP '^\t+(```|~~~)' contents/ | wc -l                    # 0 tab-indented
grep -rnE '^\s*>\s*(```|~~~)' contents/                        # 1 block: TutorialDurableOutbox.md:92, bash
```

All 24 three-space fences were parsed as fence lines by `pagelint.Page` (24 of 24). They sit on
`CloudEventsSupport.md` (12), `CustomScheduler.md` (8), `Telemetry.md` (2) and
`PostgreSQLMessageBroker.md` (2): `grep -rnE '^\s+(```|~~~)' contents/ | cut -d: -f1 | sort | uniq -c`.

What stays true is the *prospective* gap. A fence at four or more spaces inside a nested list item
is a valid fence under CommonMark and a plain indented code block to `FENCE_RE`. An author who writes
one gets no language-tag check, no `using` warning and no compile, and nothing reports it. The one
`> ```bash` in a blockquote is the same class, in a non-C# language, so it costs nothing today.

### Instruments and expected figures — cited from `tools/README.md`

| Gate | Figure at `5aff5c8` | Re-run command |
|---|---|---|
| `blockcheck --report` | 997 blocks / 891 BUILT / 76 FAILED / 30 SKIPPED, 0 findings | `python3 tools/blockcheck.py --report` |
| `pagelint` | 0 errors / 89 warnings; `--plant` 5 of 5 | `python3 tools/pagelint.py` · `python3 tools/pagelint.py --plant` |
| `linkcheck` | 169 files / 0 | `python3 tools/linkcheck.py` |
| `symbolcheck` | 25 / 14 | `python3 tools/symbolcheck.py` |
| `versioncheck` | 0 of 18 | `python3 tools/versioncheck.py` |
| `optioncheck` | 0 / 59 / 533 | `python3 tools/optioncheck.py` |

`pagelint` and `--plant` and `linkcheck` were re-run for this document: **0 errors, 89 warnings,
5 of 5 plants, 169 files**. The others are cited.

### `--plant` does not check its own count (ledger 89)

`tools/pagelint.py:648` prints `len(plants) - failed` of `len(plants)`. Delete a plant from the
table at `:632–640` and it prints "4 of 4 plants behave.", exit 0. Spec 018 8.2 met this reading
AC1's "a plant removed".

### The prose with no owner (ledger 92)

`contents/ReactorAndProactor.md:73` — `grep -n 'will cause runtime errors' contents/ReactorAndProactor.md`
— says mixing sync and async handlers or middleware *"will cause runtime errors"*. Spec 018 5.5 carried
it to "a later spec" and no task read prose a block had not changed. The page says less than 018's
run showed, so the reading is: **what, exactly, does Brighter do** for each mix.

### Process readings with no owner (ledger 86, 94, 95)

| Ledger | Friction | Where it lives |
|---|---|---|
| **86** | A bugfix PR merged between phases falls outside every phase's reading (#206 added `HealthChecks.md` blocks nobody read until acceptance) | `.claude/commands/spec/*.md`, a spec's `tasks.md` |
| **94** | A recurrence grep written for the words stops reading the defect once a repair reshapes the text; every second pass had to widen by shape | the same |
| **95** | `--explain` shows only the first compile; every N.1 needed `probe/second.py` to read *defect* blocks with the `using`s supplied | `tools/blockcheck.py` `--explain` |

Ledger 87 (CLAUDE.md fell out of step with rule 8), 88 (an ordinal named a block that moved), 91
(a criterion counts a string), 99 and 100 (instruments and figures arriving late) are **recurrence
risks for this spec**, not work items. They shape its constraints (§ *Constraints*).

## Target state

1. Rule 8 reports a `SYNC_ONLY` attribute above `HandleAsync`, with a `--plant`, and `CLAUDE.md`'s
   prose and ledger row say so. #211 closes.
2. `blockcheck` supplies the analyzers and source generators from the pinned packages. `Logging.md`
   #5 builds, and nothing else moves without being named as a finding. #212 closes.
3. A fence at four or more spaces is reported by `pagelint`, so the author can never write a C#
   block the gates cannot see.
4. `--plant` exits non-zero if its table has fewer plants than the number the tool expects.
5. `--explain` shows the second compile (`using`s supplied) so the probe script is no longer needed.
6. The `ReactorAndProactor.md` sentence says what Brighter does, as run, or the ruling to leave it
   is recorded.
7. Ledger 86 and 94 each have a written reading in the place the next spec will look.

## Target audience

N/A as a design input (see § *Subject*). The readers are the **maintainer**, who reviews each PR and
approves the readings, and **the next spec's author**, who inherits the gates.

## Source material

- `tools/pagelint.py` — `PAIRED` (`:182`), `FENCE_RE` (`:212`), `Page` (`:273`),
  `check_code_blocks` (`:495`), `check_attribute_kind` and `--plant` (`:632–648`)
- `tools/blockcheck.py` — the compile pass; `refs/refs.csproj` (95 packages, per `tools/README.md`
  row 9), `blockcheck.csproj`; `--explain`, `--classify`
- `CLAUDE.md` § *Handler attributes match their handler*, § *Enforcement* and the ledger table
- `tools/README.md` — the authority on expected figures, rows 2 and 9 for `blockcheck`
- `spec/016-compile_gate`, `spec/017-compile_repairs`, `spec/018-compile_residual` — `tasks.md`
  friction ledgers; `spec/018-compile_residual/probe/s5/timeout-policy-kind` and `…/logger-message`
  are the probes #211 and #212 cite
- Brighter at the pinned release: `TimeoutPolicyAttribute` (`[Obsolete]`, `TimeoutPolicyHandler<T> : RequestHandler<T>`);
  the pipeline-build exception text *"All handlers in an async pipeline must derive from
  IHandleRequestsAsync"*; the mixed-pipeline behaviour for ledger 92
- Microsoft.Extensions.Logging's generator in the pinned package's `analyzers/` folder

## Scope

### P0 — the spec is not done without these

1. **#211 / ledger 81.** Add `SYNC_ONLY = ('TimeoutPolicy',)` beside `PAIRED` with a re-derivation
   recipe in its comment, make rule 8 report it above `HandleAsync`, add a `--plant` for it, and
   update `CLAUDE.md` prose and ledger row **in the same commit**, because ledger 87 is what happens
   when they separate.
2. **#212 / ledger 82.** Feed `blockcheck`'s compile the analyzers from the pinned packages. Rebuild
   every block and **list every block whose status moves**; a newly FAILED one is a finding, and
   `Logging.md` #5's entry in 018's *Blocks that stay FAILED* is removed.
3. **Fences the parser cannot see.** Report a line matching `^ {4,}(`{3,}|~{3,})` as an error
   (`INDENTED FENCE`), with a `--plant`, a `CLAUDE.md` ledger row and a `tools/README.md` mention.
   Rewritten from the README's "teach the gates to see them", which the evidence above does not
   support (open question 3).
4. **Ledger 89.** `--plant` fails when the plant table is shorter than the tool's declared minimum.
5. **Gate figures stay honest.** `tools/README.md` rows, `CLAUDE.md` figures and PROMPT.md agree with
   a fresh run at close, and every figure that moves in a commit moves with its row.

### P1 — should, if the P0 work leaves room

6. **Ledger 92.** Run the mixed sync/async pipeline cases against the pinned release, **each with a control**
   (the matched case), then reword `ReactorAndProactor.md:73` to what the run shows.
7. **Ledger 95.** `blockcheck --explain` prints the second compile's diagnostics.
8. **Ledger 86 and 94** as written readings: a bugfix PR landing between phases is read at the next
   phase's open, and a recurrence grep is widened by shape before it is trusted.

### P2 — later, recorded

9. Fences inside blockquotes (`> ````) — one occurrence, `bash`, `TutorialDurableOutbox.md:92`. Record
   it; do not widen `FENCE_RE` for it.
10. The transform attributes with no async twin, which the issue excludes on purpose because they
    decorate mappers and not handlers (`ClaimCheck`, `Compress` …), stay excluded; a recipe to re-derive the exclusion list at a version
    bump.

## Out of scope

- **The Brighter 10.8.2 bump** (bugfix 0004, the shape of `bugfixes/0002`/`0003`): it is its own
  change and lands **before** this spec's first phase (§ *Constraints*). It must also remove the
  `Telemetry.md` stale-monitor skip and re-check *Known Limitations* there. Re-derive the release:
  `gh release list --limit 1` in `../Brighter` says 10.8.2.
- **Ledger 81–100 entries that are page defects already repaired** (e.g. 83–85 are history).
- **Ledger 93 and 96–98**: observations about estimation and rulings, not instruments.
- Any edit to `../Brighter` or `../Darker`.
- A parser that understands CommonMark list structure.

## Deliverables

No pages are created, so no page type is declared. Files changed:

| File | Change | Priority |
|---|---|---|
| `tools/pagelint.py` | `SYNC_ONLY`, rule 8 extension, `INDENTED FENCE` rule, plant-count check, new plants | P0 |
| `tools/blockcheck.py`, `tools/blockcheck/*.csproj` | analyzer input; `--explain` second compile (P1) | P0 / P1 |
| `tools/blockcheck/baseline.tsv` | any block that moves to BUILT | P0 |
| `CLAUDE.md` | rule 8 prose, ledger rows for the new rule | P0 |
| `tools/README.md` | figures and rows, and the `--plant` line at `:241` that says *five* | P0 |
| `contents/Logging.md` | only if a block's status changes need a repair | P0 |
| `contents/ReactorAndProactor.md` | the reworded sentence | P1 |
| `.claude/commands/spec/*.md` | the readings for 86 and 94 (open question 4) | P1 |
| `spec/019-tooling_friction/` | `requirements.md`, `design.md`, `tasks.md` | P0 |

## SUMMARY.md changes

**N/A** — see § *Subject*. Check at close: `python3 tools/linkcheck.py` reports 0 orphans.

## Constraints

- **Branch before committing; one PR per phase** that touches `contents/` or `tools/`; the
  maintainer signs off each, then `gh pr merge N --merge --admin --delete-branch` once CI is green.
- **Move the figure with its row.** Every commit that changes a gate figure changes the `tools/README.md`
  row in the same commit (ledger 87, 100).
- **Name a block by page and ordinal and re-measure the ordinal** at the commit you cite (ledger 88).
- **A criterion that counts a string must say which string** and be re-run at close (ledger 91).
- **Behavioural claims are run with a control**, compiled against released packages, never `src/`
  (`CLAUDE.md` § *Compiling an example, and against what*). This binds P0-1, P0-2 and P1-6.
- **Do not edit `../Brighter`.** Probes live in `spec/019-tooling_friction/probe/`.
- **Bugfix 0004 lands first.** The pins move from Brighter 10.8.1 to 10.8.2 in that change, which
  re-runs every gate and re-states `tools/README.md`'s figures; this spec's figures are then
  re-derived from the new baseline before phase 1 opens. After that the pins stay at Brighter 10.8.2,
  Darker 4.1.1 throughout, and `tools/versioncheck.py` must stay at 0 of 18.
- **Run `pagelint --plant` after any rule edit**, because a rule whose plant was removed passes it
  (ledger 89 is the instrument for that, and is P0-4).

## Acceptance criteria

1. `[TimeoutPolicy]` above `HandleAsync` is an error under rule 8. **Instrument:** a scratch page
   carrying it under `python3 tools/pagelint.py <scratch>` reports `ATTRIBUTE KIND` ×1, and a
   *control* with `[TimeoutPolicy]` above `Handle` reports 0. Mirror it as a plant:
   `python3 tools/pagelint.py --plant` prints one more OK line than the **5** it prints today.
2. `CLAUDE.md` § *Handler attributes match their handler* and its ledger row describe `SYNC_ONLY`.
   **No instrument — checked by reading**, by the maintainer at the design review, reading both
   against the `pagelint.py` diff. Partial mechanical check:
   `grep -c 'SYNC_ONLY' tools/pagelint.py CLAUDE.md` is at least 1 in each.
3. `Logging.md` #5 builds. **Instrument:** `python3 tools/blockcheck.py --report` — FAILED falls by
   at least 1, BUILT rises by the same, and 0 findings. Every other block whose status moved is
   **listed in `tasks.md`**; the join is a command, e.g.
   `python3 tools/blockcheck.py --report > after.txt` diffed against a `before.txt` taken at the commit before the change, on the 10.8.2 pin. `--report` prints one row per block (`tools/blockcheck.py:44`).
4. A fence at four spaces is an error. **Instrument:** a plant for it under `--plant`, plus
   `python3 tools/pagelint.py` reporting 0 `INDENTED FENCE` across the corpus (the 24 three-space
   fences remain legal, so **a plant at three spaces expects 0 hits**).
5. `--plant` fails when a plant is removed. **Instrument:** delete one plant locally, run
   `python3 tools/pagelint.py --plant; echo $?` → non-zero; restore it → 0. This **is a red-proof**
   and its output goes in `tasks.md`.
6. `ReactorAndProactor.md:73` states what Brighter does, as run. **Instrument:** the probe program
   and its output are committed under `probe/`, with the matched case as control. The *wording* has
   **no instrument — checked by reading**, by the maintainer.
7. Every gate figure at close matches `tools/README.md`. **Instrument:** run the commands in
   § *Instruments and expected figures*, `python3 tools/urlmap.py` and its `--verify`, and compare each
   to its row; `linkcheck` reports 0 orphans. Where a figure moved, the README row moved with it
   **in the same commit** (`git log -p -- tools/README.md`).
8. #211 and #212 are closed by merged PRs. **Instrument:**
   `gh issue view 211 --json state,closedByPullRequestsReferences` and `212`.
9. The readings for ledger 86 and 94 exist where the next spec looks. **No instrument — checked by
   reading**, by the maintainer. The place is open question 4.
10. `--explain` prints the second compile. **Instrument:** run it on a block 018 found mixed
    (`probe/second.py` names them) and compare to that script's output.

Criteria 2, 6 (wording) and 9 are the **unmarked-by-instrument ones**, and are marked.

## Open questions

1. **One spec or two?** Gate fixes (#211, #212, indented fences, `--plant`) are code; ledger 86, 92
   and 94 are readings. **Recommend one spec**, gate fixes first and readings last, the shape 018
   had. Depends on how large the #212 analyzer diff turns out to be.
2. **How does `blockcheck` find analyzers?** Every `analyzers/` folder in the pinned packages, or only
   the Logging generator by name. **Recommend all of them**, treating each newly FAILED block as a
   finding, because a name list rots at the next pin. Depends on the diff size when run; if it moves
   more than a handful of blocks, fall back to the one generator and record why.
3. **What to do about fences at four or more spaces?** (a) Make `FENCE_RE` accept any indent,
   (b) make the indent an error, (c) do nothing, since the corpus has none. **Recommend (b).**
   (a) misreads a genuine four-space indented code block, which CommonMark defines, and the
   corpus would have to be re-examined to tell them apart; (b) costs nothing today (0 hits) and
   makes the invisible case loud. Depends on none of the 24 three-space fences being list-nested in
   a way that matters — to be read at design.
4. **Where do the readings for 86 and 94 live?** `.claude/commands/spec/*.md`, `CLAUDE.md`, or a
   new section in `tools/README.md`. **Recommend the command files**: a reading is an instruction
   to whoever runs a phase, and `CLAUDE.md` § *Enforcement* is about gate behaviour. Depends on
   nothing further: `.claude/commands/spec/` is tracked in this repository
   (`git ls-files .claude | head` lists the command files).
5. **Does 019 wait for the 10.8.2 bump?** 10.8.2 is published. **Recommend the bump lands first**
   as bugfix 0004, then 019 opens on the new baseline, because AC3's before/after and every gate
   figure here are pin-dependent, and a pin that moves mid-spec is ledger 86 again. Depends on the
   maintainer's order of work.
6. **Should `--plant` count be a literal or derived?** A literal in the code (`EXPECTED_PLANTS`)
   reproduces ledger 89 one level up, since someone must edit it. **Recommend** the tool reads the
   expected count from `tools/README.md`'s row, or equivalently that the plant *names* are listed in
   the README and compared. A row in the README is **not** machine-readable today: `tools/README.md:241`
   says "rule 8's five in-memory plants" in prose. Depends on whether that sentence is worth turning
   into something a tool reads; the alternative is a literal with a comment, accepted as the
   residual risk.
7. **Is #211's `SYNC_ONLY` list to be derived or written?** Written, with a recipe (as `PAIRED` has),
   because a derivation needs `../Brighter` at the tag. **Recommend written, plus a recipe comment.**

## Quality checklist

Applied to this document:

- [x] Readable with no prior context — the subject, the two issues and the ledger numbering are explained
- [x] P0 / P1 / P2 distinct
- [x] Names source files with line numbers, not gestures
- [x] A command beside every figure — except the six gate figures cited from `tools/README.md`, which
      say so and are re-run at AC7
- [x] Every criterion names an instrument or says it has none: **2, 6 (wording) and 9**
- [x] No criterion is "a file exists", and none says *ends with* where it means *contains*
- [x] The README's wrong claim is corrected, not repeated
- [x] Questions 4 and 6 read against the tree: the commands are tracked, the README row is prose
