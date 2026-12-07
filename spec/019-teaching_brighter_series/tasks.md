# Spec 019: Teaching Brighter — Blog and Video Series — Tasks

**Status:** **APPROVED 2026-12-07** — `.tasks-approved`. Four review findings applied (§11)
**Requirements:** approved 2026-12-07 · **Design:** approved 2026-12-07

**Seven phases, 65 tasks, one pull request per phase**, behind a phase 0 that is a gate and not
work. Phases merge under `tools/README.md` § *One phase is one pull request*, in order, each before
the next branch starts. **No phase changes a page under `contents/`** (design §11), so none needs
the published-site sign-off. Every phase still owes that contract's items 1, 2 and 4.

**The phases follow the design's deliverables, not Research → Core → Supporting → Polish.** That
default is the wrong shape here for two reasons. The research is already done: six probes ran at
design. And the order is fixed by Q8, *tools before episodes*: the guides, then the instrument,
then the commands that call it, then the pilot those commands produce. Ian's agreement to the
outline is a hard stop inside the pilot (AC3a), so the pilot is split at that stop into phases 4
and 5. Phase 6 is Ian's pass, which nothing else can do. Phase 7 is acceptance.

---

## 1. Standing obligations — stated once, binding every task

They are not repeated per task. A task that seems to need one restated is a task that has
forgotten this section.

**The programme's seven:**

1. **Re-derive any count before quoting it**, with the command beside the figure and **two methods
   that agree**. A figure inherited from `requirements.md`, `design.md`, `PROMPT.md` or an earlier
   phase is stale until it has been re-derived
2. **Record the mismatch before fixing it**, once, as a fact (*said A; measured B*), in §7 or §8 of
   this file. Then rewrite the text. Do not narrate how it was found, and do not leave the original
   standing beside the correction
3. **A check that has never failed has not been shown to work.** Every new check, refusal and
   control gets a red-proof with its output recorded in §5, and **every control is two-way**: a
   known-present case and a known-absent one
4. **Prose and permission ship together**, read in both directions. In every command file a phase
   touches, every tool the prose names is granted, and every grant is reached by the prose
5. **Cite `CLAUDE.md`, `tools/README.md` and `design.md`; never restate them.** The file contracts
   are design §4, and the command table is design §5. A task names the section it implements
6. **Predict gate movement before the work, including "none"**, with the mechanism, in §4. Then
   reconcile, and explain any difference rather than adopting the new number
7. **Ask before merging**, and ask for the head-ref deletion **by name** in the same breath. This
   repository does not auto-delete branches

**019 adds these, from its own friction ledgers** (requirements §14, design §14) **and its subject:**

8. **Every command runs from `git rev-parse --show-toplevel`**, and every path in a task is from
   the repository root. A `cd` persists between shell calls (requirements §14)
9. **An offline gate is not a pass.** `versioncheck`, `optioncheck`, `blockcheck` and `--verify`
   report "nothing checked" without the network. Re-run them, and record a gate as green only when
   it checked something
10. **Ian's acts are Ian's.** Agreeing an outline, editing a draft, reading aloud, recording,
    watching a clip for legibility and publishing are all done by Ian, never by Claude. A task Ian
    owns is marked **(Ian)**. `.outline-agreed` is written only after Ian has said, in the session,
    that the outline is agreed. Nothing in this spec posts anywhere (requirements §8)
11. **Code is built against released packages**: Brighter 10.8.2 and Darker 5.0.0 from NuGet,
    never a `ProjectReference` into `../Brighter/src` (`CLAUDE.md` § *Compiling an example*). An
    API is verified by compiling it, because Darker 5.0.0 ships no XML docs (probe 6). After
    `dotnet add package`, check the `.csproj` for every pin rather than trusting the exit code
    (probe 5)
12. **`blockcheck --show` stdout is never trimmed.** Extract with `2>/dev/null`; the header goes to
    stderr (probe 1)
13. **No `.md` file under `series/` is gitignored.** `linkcheck` walks the disk, so a gitignored
    `.md` would give a different count in a working copy than in CI (design DR3). Transcripts,
    rambles and rendered clips are `.txt`, audio or `.mp4`
14. **Ian's edit beats the guide, and regeneration never reverts it.** An edit Ian makes to a draft
    becomes a row in `VoiceGuide.md` § *Voice Guide Corrections*. A deck Ian has edited is never
    overwritten (Q13)
15. **Transcripts are quoted briefly, with a link and a timestamp, and never at length** (Q14)
16. **Every helper and probe used by more than one task is committed** under
    `spec/019-teaching_brighter_series/probe/`, and a §5 row names its file (018 #69). Probe 2's
    `tells.py` and `ai_control.md` were rescued there at tasks (§2)

---

## 2. Measured at tasks — 2026-12-07, branch tip `df06e64`, `master` at `9c23145`

Phase 1's first two tasks re-derive this table at the rebased base. Until then it is a baseline,
not the current state.

| Figure | Method 1 | Method 2 | Agrees? |
|---|---|---|---|
| `linkcheck` files | `python3 tools/linkcheck.py` → **171 files checked**, 0 broken | `find . -name '*.md'` without `linkcheck`'s `SKIP_DIRS` (`tools/linkcheck.py:52`) → **173**, less its `SKIP_FILES` `CLAUDE.md` and `PROMPT.md` (`:55`) → **171** | **yes** |
| `tools/README.md` row 1 | `grep -n linkcheck tools/README.md` line 145 → **169** | PR #224 sets it to **170**; +1 for `AGENTS.md` on this branch gives 171 | **yes**: the README is stale by two, both explained |
| AC3's control | `for f in brief slides script post; do grep -qs VoiceGuide .claude/commands/series/$f.md \|\| echo MISSING $f; done` → **4** `MISSING` lines | `ls .claude/commands` → `spec` only, so no `series/` | **yes** |
| `depcheck --for series` | exit **0**; *"11 dependencies checked … 0 required missing, 0 optional missing"* | `depcheck --list` names all seven commands, plus `script-ramble`, `gates` and `voice-corpus` | **yes** |
| Probe 2's list, as rescued | `python3 spec/019-teaching_brighter_series/probe/probe2/tells.py …/ai_control.md series/voice/*.txt` → control **152.9** hits/1k, **12.4** em-dashes/1k; talks **0.1** and **0.3** hits/1k, **0.2** em-dashes/1k | design §2 probe 2's table: 152.9 / 12.4; talks 0.1–0.3 / 0.2 | **yes** |
| Talk words | the same run: 10,000 + 11,064 = **21,064** | design §2: 21,064 | **yes** |
| Blockers | `gh pr view 224 --json state` → **OPEN** | `gh issue view 222 --json state` → **OPEN** | — phase 0 not met |

**Probe 2's instrument was in a session scratchpad and nowhere else.** It is now at
`spec/019-teaching_brighter_series/probe/probe2/` (`tells.py`, `ai_control.md`), uncommitted. The five
posts' bodies came from the write.as API and were not kept. Task 1.10 re-fetches them.

---

## 3. The phases

### Phase 0 — the gate (no tasks, no pull request)

Implementation starts when three things have merged to `master` (design Δ9, DR6):

- **PR #224**, `tools/README.md` row 1 → 170. Phase 1 edits the same row
- **Docs #222**, Darker V5: `APPLIES_TO`, the compile pin, the pages episodes 1–3 link to
- **Ian's Sweeper/Archiver docs work**, which episode 11 depends on

This tasks file can be reviewed and approved before then. Task 1.1 records that the gate was met.

---

### Phase 1 — the guides and the plan (13 tasks, one PR)

**Delivers** D1 `series/SeriesPlan.md`, D2 `series/VoiceGuide.md`, the `.gitignore` lines, and
`tools/README.md` row 1. The PR also carries this branch's earlier commits: the spec,
`AGENTS.md` and `tools/depcheck.py`. **Ends with** Ian reading the voice guide (AC2).

- [ ] **Task 1.1:** Record that phase 0's gate has been met
  - Input: §3 Phase 0; `gh pr view 224`, `gh issue view 222`; Ian's word on Sweeper/Archiver
  - Output: a *Phase 0 gate* row in §2 naming #224's merge SHA, #222's closing PR and merge SHA,
    and the Sweeper/Archiver PR and merge SHA
  - Notes: if any one of them is open, stop. Nothing below starts

- [ ] **Task 1.2:** Rebase the branch onto `master`, then re-derive §2's table
  - Input: §2; `git log --oneline master..HEAD`
  - Output: a *Measured at phase 1* table in §2, each figure by two methods, at the new base SHA
  - Notes: #222 adds and changes files `linkcheck` walks, so 171 will move. Measure it; do not
    predict it from the PR's diff. Depends on 1.1

- [ ] **Task 1.3:** Predict phase 1's gate movement
  - Input: design §9; 1.2's table
  - Output: phase 1 rows in §4: `linkcheck` **+2** (`SeriesPlan.md`, `VoiceGuide.md`) on 1.2's
    figure, 0 broken; every other gate **none**, each with its mechanism
  - Notes: depends on 1.2

- [ ] **Task 1.4:** Add the two `.gitignore` lines, and red-proof them
  - Input: design §3 (the `.gitignore` entries), obligation 13
  - Output: `series/episodes/*/clips/*.mp4` and `series/episodes/*/ramble.*` in `.gitignore`, and a
    §5 row: `git check-ignore -v` on a scratch `series/episodes/99-x/clips/a.mp4` and
    `…/ramble.txt` → both ignored (present); on `…/clips/a.tape` and `…/brief.md` → neither
    (absent). Delete the scratch directory afterwards
  - Notes: `ramble.*` would also match a `ramble.md`. Obligation 13 forbids writing one, and the
    absent-case control has to show that `brief.md` stays tracked

- [ ] **Task 1.5:** Write `series/SeriesPlan.md`'s episodes table and where-next graph
  - Input: design §4.1, the seed table and the four section headings; design §12 D-SCOPE
  - Output: `series/SeriesPlan.md` with `## Series Episodes` (**13** rows, every column in §4.1
    filled, status `planned`, URL empty) and `## Series Where-Next Graph`
  - Notes: re-derive the two docs-gap greps in §4.1 (episodes 3 and 11) before quoting them. A
    count that has moved is a §7 row. `/contents/` links here are checked by `linkcheck`, so each
    must resolve

- [ ] **Task 1.6:** Write `## Competitor Claims Register` and `## Series Plan Rulings`
  - Input: design Δ1; requirements §4; the NuGet flat-container index; each project's `LICENSE`
  - Output: register rows for the MediatR, MassTransit and WolverineFx current versions and
    licences, plus CritterWatch's BSL. Each row has claim, source URL, checked-on date and
    version. A rulings section records the 2026-12-07 ruling, option A with Kafka at 7, which
    replaces requirements §7.1's eleven
  - Notes: fetch live. Do not copy design Δ1's versions. Where a version has moved since
    2026-12-07, add a §7 row *said A; measured B*. Depends on 1.5 (same file)

- [ ] **Task 1.7:** Write `VoiceGuide.md`'s sources and the two register sections
  - Input: design §4.2; `series/voice/*.txt`; the five posts (write.as API,
    `https://write.as/api/collections/ian-cooper/posts`)
  - Output: `series/VoiceGuide.md` with `## Voice Guide Sources` (5 post URLs, 2 talk URLs),
    `## Spoken Register` and `## Written Register`. Every rule carries a citation, either
    `[post-slug]` or `[talk: mm:ss]`
  - Notes: obligation 15 applies. Auto-captions are evidence for rhythm, not for quotation
    (requirements D7a). A talk citation therefore quotes a phrase and links its timestamp

- [ ] **Task 1.8:** Write `## How Ian Introduces Code`, `## Openings and Closings`,
  `## British Spelling` and `## Terminology`
  - Input: design §4.2; the *Darker* post; `contents/Glossary.md`; `CLAUDE.md` § *Terminology
    Pitfalls*
  - Output: four sections in `series/VoiceGuide.md`. Each rule is cited. Terminology cites the
    glossary and does not copy it
  - Notes: depends on 1.7 (same file)

- [ ] **Task 1.9:** Write `## AI Tells`, `## Narration Rate` and an empty
  `## Voice Guide Corrections`
  - Input: `spec/019-teaching_brighter_series/probe/probe2/tells.py` (`WORDS`, `PHRASES`); DQ1;
    design §4.2
  - Output: an `<!-- ai-tells:start -->` … `<!-- ai-tells:end -->` block with **one regex per
    line**: 25 word patterns and 17 phrase patterns, taken from `tells.py`; the DQ1 thresholds
    (1.0 hits/1k, 3.0 em-dashes/1k); `<!-- wpm: 140 (assumed) -->`; a Corrections section holding
    only its explanatory sentence
  - Notes: count the patterns in the block and in `tells.py` by two methods before writing *25*
    and *17*. Depends on 1.8

- [ ] **Task 1.10:** Red-proof the committed AI-tell block against the corpus and the control
  - Input: 1.9's block; `probe/probe2/ai_control.md`; the five posts and two talks
  - Output: `spec/019-teaching_brighter_series/probe/probe2/scan_block.py`, which reads its
    patterns **from `VoiceGuide.md`'s block** and not from `tells.py`. Its §5 row records: the
    control above both thresholds (known-present); all seven corpus texts at or below both
    (known-absent); the per-1k figures matching design §2 probe 2
  - Notes: this proves the list *as committed*. A transcription slip in 1.9 shows up here as a
    figure that has moved. `episodecheck --voice` (2.8) must reproduce this run

- [ ] **Task 1.11:** Update `tools/README.md` row 1 with the new `linkcheck` count and its cause
  - Input: 1.2's figure; 1.3's prediction; the row as #224 left it
  - Output: row 1 reads the measured count. The cause names `AGENTS.md` and the two `series/`
    files, in the row's existing *"it read N at …"* style
  - Notes: depends on 1.5–1.9 existing on disk

- [ ] **Task 1.12:** Run every gate, reconcile against 1.3, and open the PR
  - Input: `tools/README.md` gate table; §4
  - Output: §4's phase 1 rows completed with measured figures and *reconciled: yes/no + why*; a PR
    opened against `master`
  - Notes: obligation 9 applies. Depends on 1.4–1.11

- [ ] **Task 1.13 (Ian):** Read `VoiceGuide.md` and `SeriesPlan.md`
  - Input: the two files in the PR
  - Output: §6 rows: AC2's reading and AC1's first reading, each with Ian's verdict and date. Each
    edit Ian asks for is made, and is recorded as a Corrections row if it is about voice
  - Notes: the merge waits for this. Then obligation 7

---

### Phase 2 — the instrument: `episodecheck` and `makedeck` (15 tasks, one PR)

**Delivers** D8 `tools/episodecheck.py` and D8a `tools/makedeck.py` (design §6.1, §6.2), a fixture
episode, and a red-proof for every check. **Ends with** every check failing its planted defect and
passing the clean fixture. `tools/README.md` item 3, a gate merging with its corpus, does not apply:
neither tool joins the gate table or CI in this spec (design §3).

- [ ] **Task 2.1:** Record design gap D-T1, and predict phase 2's gate movement
  - Input: design §6.1 *"a fixture episode that passes"*; design §9's phase 2 row (no row:
    *none* implied)
  - Output: §7 row D-T1: *design §9 predicts no movement in phase 2; a fixture under `tools/`
    holds four `.md` files, which is +4 to `linkcheck`*. The resolution is that the fixture lives
    under `spec/019-teaching_brighter_series/fixture/`, inside `linkcheck`'s `spec` skip. §4's
    phase 2 rows: **none** for every gate
  - Notes: `--plan` therefore needs a `--plan-file <path>` argument, so the fixture can carry its
    own plan

- [ ] **Task 2.2:** Build the clean fixture episode
  - Input: design §4.3–§4.8; Appendix A
  - Output: `spec/019-teaching_brighter_series/fixture/00-fixture/` with `brief.md` (full front
    matter, including an executable `control` with `vanishes`), `.outline-agreed` holding the
    correct sha256, `code/Fixture/` (Appendix A, pinned 10.8.2 / 5.0.0), `slides.md` with one code
    slide and one clip slide, `clips/c1.tape`, `clips/durations.tsv`, `script.md`, `post.md`;
    and `fixture/SeriesPlan.md` with two rows
  - Notes: `dotnet run` prints every `expect` line. Show that here, before any check exists

- [ ] **Task 2.3:** Write `episodecheck.py`'s frame: arguments, exit contract, front matter,
  `--brief`
  - Input: design §6.1 (usage, exit codes, `--brief` row); `tools/README.md`'s exit contract
  - Output: `tools/episodecheck.py` with `<episode-dir>`, one flag per check, `--plan`, and
    `--plan-file`. Exit 0/1/2 as specified. `--brief` reports a missing required field and an
    agreement hash that does not match
  - Notes: standalone, so it imports no other tool (design §3). Every later check task depends on
    this one

- [ ] **Task 2.4:** Implement `--plan`
  - Input: design §4.1 *Machine-read*; §6.1
  - Output: `--plan` fails a row that lacks goal, mode or `next`, naming the row
  - Notes: 2.4–2.10 are independent of each other once 2.3 exists

- [ ] **Task 2.5:** Implement `--runtime`
  - Input: design §4.5, §4.6, §6.1 `--runtime` row; DR5
  - Output: `--runtime` sums max(words ÷ wpm, clip) per beat and fails above 900 s, on an unknown
    beat, on a stale tape hash, and on an MP4 whose `ffprobe` length differs from its row. It
    prints the wpm and whether that figure is *assumed* or *measured*. With no MP4 present, it
    still checks from `durations.tsv`

- [ ] **Task 2.6:** Implement `--fences`
  - Input: design §4.4, §4.6, §6.1 `--fences` row; probe 3's limit
  - Output: `--fences` checks C# fences in `post.md`, `script.md` and `slides.md`; the `code:*` and
    monospace frames in `slides.pptx` through `python-pptx`; and tape `Type` lines and `cat`
    targets. A block passes only as a contiguous run of lines in some file under `code/`. `\x0b` and
    trailing whitespace are normalised. A curled quote is its own error

- [ ] **Task 2.7:** Implement `--run`
  - Input: design §4.3 (`code`, `control`), §6.1 `--run` row
  - Output: `--run` builds and runs the code and fails on an absent `expect` line. Under the
    control, applied to a temporary copy, it fails if a `vanishes` line survives or another
    `expect` line goes. It exits 2 when `dotnet` is absent

- [ ] **Task 2.8:** Implement `--voice`
  - Input: design §6.1 `--voice` row; DQ1; 1.10's script and figures
  - Output: `--voice` reads the patterns from `VoiceGuide.md`'s block, counts narration only
    (design §4.5), prints **every** hit with its line, and fails above either threshold. Run over
    1.10's inputs, it gives 1.10's figures
  - Notes: depends on 1.9 being merged, which phase ordering guarantees

- [ ] **Task 2.9:** Implement `--claims`
  - Input: design §4.1 register; §4.3 `claims`; §6.1; DQ4
  - Output: `--claims` fails a brief claim with no register row, and a row that lacks source, date
    or version

- [ ] **Task 2.10:** Implement `--next`
  - Input: design §4.7; §6.1 `--next` row; `python3 tools/urlmap.py`'s output format
  - Output: `--next` reads `## Where Next` in `post.md`. It passes with a GitBook URL that `urlmap`
    knows, or with a published episode URL from the plan. It fails on a `/contents/` link, and when
    no qualifying link is present
  - Notes: `urlmap` is called as a subprocess (design §3)

- [ ] **Task 2.11:** Write `tools/makedeck.py`
  - Input: design §4.4, §6.2; probe 3's method
  - Output: `tools/makedeck.py <episode-dir>` writes a 16:9 `slides.pptx` with titles, bullets,
    Menlo code one paragraph per line in shapes named `code:<n>`, and clip placeholders. It writes
    `.slides-generated` (sha256 of the deck)
  - Notes: independent of 2.3–2.10

- [ ] **Task 2.12:** Write the red-proof harness, and run it
  - Input: 2.2's fixture; 2.3–2.10
  - Output: `spec/019-teaching_brighter_series/probe/redproof.py`, which copies the fixture to a
    temporary directory per case. §5 holds one row **per *Fails when* clause in design §6.1**, not
    one per check, each with its known-absent result (clean fixture → exit 0) and its known-present
    result (that clause's planted defect → exit 1, with the message). The clauses and their plants:
    - `--brief`: a required field removed; `brief.md` edited after agreement
    - `--plan`: a row with no goal; no mode; no `next`
    - `--runtime`: narration padded past 900 s; a beat naming an unknown slide; another naming an
      unknown clip; a tape edited after its row was written; an MP4 whose length differs from its
      row
    - `--fences`: probe 3's one character, once each in `post.md`, `script.md`, `slides.md`, a tape
      `Type` line and a tape `cat` target (the deck's frames are 2.13's)
    - `--run`: a build error; an `expect` line removed from the output; probe 5's removed handler
      line, so the control's `vanishes` survives; a control that also removes another `expect` line
    - `--voice`: `ai_control.md` pasted into the narration (hits); em-dashes alone past 3.0/1k
    - `--claims`: a claim with no register row; a row with no source; no date; no version
    - `--next`: a `/contents/` link; no `## Where Next` link at all; a GitBook URL `urlmap` does
      not know
    Plus three exit-2 cases: no episode directory, `--run` with `dotnet` hidden from `PATH`, and an
    unreadable deck
  - Notes: an exit 2 case that returns 0 or 1 is a defect in 2.3, not a pass

- [ ] **Task 2.13:** Red-proof `makedeck` and its round trip through `--fences`
  - Input: 2.11; 2.6
  - Output: §5 rows. (a) Two renders of the fixture give identical extracted text (determinism).
    (b) `--fences` passes on the rendered deck (known-absent). (c) One character changed in a
    `code:` frame is reported (known-present). (d) A curled quote is reported as its own error.
    (e) A hand-pasted `\x0b` form passes

- [ ] **Task 2.14:** Confirm `depcheck`'s targets name what the two tools need
  - Input: `python3 tools/depcheck.py --list`; `tools/depcheck.py`'s table; `AGENTS.md`
  - Output: `depcheck --for check` requires `ffprobe` only as optional (DR5), plus `.NET` and
    `python-pptx`; `--for slides` requires `python-pptx`. Where it does not, both `depcheck.py`
    and `AGENTS.md` are changed together, with a §5 row showing the change red-proofed
  - Notes: `AGENTS.md` says the two are changed together. This task is that rule's first test

- [ ] **Task 2.15:** Run every gate, reconcile against 2.1, and open the PR
  - Input: §4
  - Output: §4's phase 2 rows reconciled; a PR opened
  - Notes: obligation 7

---

### Phase 3 — the seven commands (11 tasks, one PR)

**Delivers** D3–D6, the seven `.claude/commands/series/*.md` files (design §5). **Ends with** AC3's
loop printing nothing, and every refusal red-proofed on the fixture. AC3's ordering half
requires this phase to merge before phase 4's first commit.

- [ ] **Task 3.1:** Predict phase 3's gate movement
  - Input: design §9; `tools/linkcheck.py:52`
  - Output: §4's phase 3 rows: **none** for every gate, because `.claude` is in `SKIP_DIRS`

- [ ] **Task 3.2:** Write `/series:brief`
  - Input: design §5 (shared preamble, 5.1, 5.2); §4.3; `.claude/commands/spec/tasks.md` for the
    frontmatter shape
  - Output: `.claude/commands/series/brief.md`. It starts at the repository root, runs
    `depcheck --for brief`, reads `VoiceGuide.md`, writes `brief.md` and status `outline`, refuses
    when `.outline-agreed` exists, and ends by naming `/series:code` after agreement
  - Notes: 3.2–3.8 can be written in parallel. Each shares the preamble in design §5 verbatim,
    and each takes **either an episode number, resolved through `series/SeriesPlan.md`, or an
    episode directory path**, so that 3.10 can run it on the fixture (D-T3)

- [ ] **Task 3.3:** Write `/series:code`
  - Input: design §5.3; §4.3, §4.8; obligations 11 and 12
  - Output: `.claude/commands/series/code.md`. It checks the agreement hash, builds against the
    pinned packages, checks the `.csproj` for every pin, runs, applies the control, and refuses
    when the control does not change the output

- [ ] **Task 3.4:** Write `/series:slides`
  - Input: design §5.4; §4.4; §6.2; Q13
  - Output: `.claude/commands/series/slides.md`. It reads `VoiceGuide.md`, writes `slides.md`, and
    renders through `makedeck`. It refuses without agreement. When the deck's sha256 differs from
    `.slides-generated`, it writes `slides.draft-<date>.pptx` instead

- [ ] **Task 3.5:** Write `/series:clips`
  - Input: design §5.5; §4.6; probe 4; DQ3
  - Output: `.claude/commands/series/clips.md`. It writes tapes under the tape rules, falls back to
    `cat` when `bat` is absent, renders with `vhs`, and writes `durations.tsv` through `ffprobe`
    and `shasum -a 256`. It refuses a tape that shows code not in `code/`

- [ ] **Task 3.6:** Write `/series:script`, with `--from-ramble`
  - Input: design §5.6; §4.5; DQ2; `AGENTS.md` § *Installing a Whisper Model*
  - Output: `.claude/commands/series/script.md`. It reads `VoiceGuide.md`'s spoken register,
    `slides.md` and `durations.tsv`, and keys every beat to `S<n>` or `C<n> <name>`.
    `--from-ramble` runs `depcheck --for script-ramble`, transcribes with `whisper-cli` to
    `ramble.txt`, and writes route B's draft to `script.route-b.md` (D-T2, task 5.1)
  - Notes: it never reads `post.md` (requirements §9)

- [ ] **Task 3.7:** Write `/series:post`
  - Input: design §5.7; §4.7
  - Output: `.claude/commands/series/post.md`. It reads `VoiceGuide.md`'s written register, writes
    the version line and `## Where Next` from `urlmap`, refuses `/contents/` links, and sets
    status `drafted`
  - Notes: it never reads `script.md`

- [ ] **Task 3.8:** Write `/series:check`
  - Input: design §5.8; §6.1
  - Output: `.claude/commands/series/check.md`. It runs `python3 tools/episodecheck.py <dir>`,
    which includes `--run`, the build-and-run step AC3 names, and prints every check's result. It
    writes nothing

- [ ] **Task 3.9:** Check prose against permission in both directions, for all seven commands
  - Input: 3.2–3.8; obligation 4
  - Output: a §5 table with one row per command: the tools its prose names, its `allowed-tools`,
    the names that have no grant (must be none) and the grants no prose reaches (must be none)

- [ ] **Task 3.10:** Red-proof every refusal on copies of the fixture
  - Input: design §5's *Refuses when* column; 2.2's fixture
  - Output: §5 rows, each two-way. `slides` on a copy with no `.outline-agreed` refuses, and with
    one proceeds (AC3a's control). `brief` with a marker present refuses, and without one proceeds.
    `code` with `brief.md` edited after agreement refuses, and with it unedited proceeds. `code`
    with an inert control (its `find` text absent) refuses. `clips` with a tape `Type`-ing code that
    is not in `code/` refuses. `slides` with the deck edited writes `slides.draft-<date>.pptx` and
    leaves `slides.pptx` byte-identical (compare sha256)
  - Notes: commands are given the fixture's directory path (D-T3), never an episode number, because
    `series/episodes/` does not exist yet and the fixture has no row in `series/SeriesPlan.md`

- [ ] **Task 3.11:** Run AC3's loop, run every gate, reconcile, and open the PR
  - Input: requirements AC3; §2's control (4 `MISSING`); §4
  - Output: a §5 row with the loop's empty output beside the four-line control from §2. A second
    row holds AC3's other half, that `check` **contains the build-and-run step**:
    `grep -n 'episodecheck' .claude/commands/series/check.md`, with a line that runs it without
    excluding `--run`, beside the control of the same grep on `post.md`, which finds nothing. §4's
    phase 3 rows reconciled; a PR opened
  - Notes: obligation 7. Phase 4 starts only after this merges

---

### Phase 4 — the pilot's outline, then Ian's agreement (4 tasks, one PR)

**Delivers** `series/episodes/01-first-cqrs/brief.md` and `.outline-agreed`. **Ends with** Ian's
agreement. This is the hard stop AC3a measures.

- [ ] **Task 4.1:** Predict phase 4's gate movement, and run `/series:brief 1`
  - Input: design §7; §9; the merged commands
  - Output: §4's phase 4 rows (`linkcheck` **+1**, every other gate none);
    `series/episodes/01-first-cqrs/brief.md`; `SeriesPlan.md` row 1 at status `outline`
  - Notes: produced by running the command, not by hand (AC3's *used* half). Any hand fix is a §8
    friction row, and becomes a command revision in 6.6

- [ ] **Task 4.2:** Check the outline with `episodecheck --brief` and `--plan`
  - Input: 4.1's brief
  - Output: a §5 row. `--plan` exits 0. `--brief` exits 0 on its fields and reports **no
    agreement** (known-absent)

- [ ] **Task 4.3 (Ian):** Review the outline until Ian agrees it, then write `.outline-agreed`
  - Input: `brief.md`; design §7's beat table
  - Output: `series/episodes/01-first-cqrs/.outline-agreed` holding the date and the sha256 of
    `brief.md`, written only after Ian's words of agreement, which are quoted in §6. Ian's
    voice-related edits to the outline are rows in Corrections
  - Notes: obligation 10. Re-run `--brief`, which now exits 0 with the hash matching

- [ ] **Task 4.4:** Run every gate, reconcile, and open the PR
  - Input: §4
  - Output: §4's phase 4 rows reconciled; a PR opened
  - Notes: AC3a's ordering is decided by this PR's commit of `.outline-agreed` predating phase 5's
    first commit of `slides.md`

---

### Phase 5 — the pilot, produced (9 tasks, one PR)

**Delivers** the rest of D7: `code/`, `slides.md` and `slides.pptx`, clips, both script routes, and
`post.md`. **Ends with** `episodecheck` clean on every check.

- [ ] **Task 5.1:** Record design gap D-T2, and predict phase 5's gate movement
  - Input: design §9 (*"+4 in phase 4–5"*); §7 *Two routes*
  - Output: §7 row D-T2: *design §9 counts one `script.md`; the two-route comparison needs both
    drafts kept, so route B is `script.route-b.md`, which is one more `.md`*. §4's phase 5 rows:
    `linkcheck` **+4** (`slides.md`, `script.md`, `script.route-b.md`, `post.md`), every other gate
    none

- [ ] **Task 5.2:** Run `/series:code 1`
  - Input: the agreed brief; Appendix A; `contents/TutorialFirstCommand.md`
  - Output: `series/episodes/01-first-cqrs/code/Greetings/`, which builds against 10.8.2 and 5.0.0
    and prints the three `expect` lines. A §5 row holds the run, and the control's run with
    `Welcome, Ian` gone and the other two lines present

- [ ] **Task 5.3:** Run `/series:slides 1`
  - Input: 5.2's code; the agreed brief
  - Output: `slides.md`, `slides.pptx` and `.slides-generated` in the episode directory
  - Notes: depends on 5.2 (Δ4: code before slides)

- [ ] **Task 5.4:** Run `/series:clips 1`
  - Input: the brief's demo beats; 5.2's code
  - Output: `clips/c1-*.tape`, `clips/c2-*.tape` and `clips/c3-*.tape`; `clips/durations.tsv` with
    three rows; MP4s on disk and ignored (`git status --short` shows none)
  - Notes: 5.3 and 5.4 can run in parallel

- [ ] **Task 5.5:** Run `/series:script 1` (route A)
  - Input: the brief, `slides.md`, `durations.tsv`, `VoiceGuide.md`
  - Output: `script.md`, with every beat keyed to a slide or clip, and its first `--runtime` result
    at the assumed 140 wpm in §5
  - Notes: depends on 5.3 and 5.4

- [ ] **Task 5.6 (Ian):** Ramble through the agreed outline, then run `/series:script 1 --from-ramble`
  (route B)
  - Input: Ian's recording; DQ2
  - Output: `ramble.txt` (ignored, so `git check-ignore` confirms it); `script.route-b.md`
  - Notes: the recording stays on the machine. 5.5 and 5.6 are independent

- [ ] **Task 5.7:** Run `/series:post 1`
  - Input: the brief, `code/`, `VoiceGuide.md`, `urlmap`
  - Output: `post.md` with the version line and a `## Where Next`; `SeriesPlan.md` row 1 at status
    `drafted`
  - Notes: independent of 5.3–5.6

- [ ] **Task 5.8:** Run `/series:check 1`, and fix whatever it reports through the commands
  - Input: the whole episode
  - Output: a §5 row with `episodecheck`'s full output, every check exiting 0, and `--voice`'s
    printed hits. Each defect it found on the way is a §7 row, and a defect caused by a command is
    also a §8 row
  - Notes: route B's draft is also run through `--voice` and `--fences` by path, so the comparison
    in 6.1 starts from two drafts that both pass

- [ ] **Task 5.9:** Run every gate, reconcile, and open the PR
  - Input: §4
  - Output: §4's phase 5 rows reconciled; a PR opened

---

### Phase 6 — Ian's pass, and what it teaches the pipeline (7 tasks, one PR)

**Delivers** the measured narration rate, Ian's edits folded into `VoiceGuide.md`, and the commands
revised from the friction ledger. **Ends with** AC8 and AC11 met, and `episodecheck` clean against
the edited episode.

- [ ] **Task 6.1 (Ian):** Edit both drafts, and count the edits per route
  - Input: `script.md`, `script.route-b.md`
  - Output: Ian's edited `script.md`, which is the route he keeps. A §6 row gives each route's
    edits, by two methods: `git diff --word-diff=porcelain` lines changed, and words changed. It
    names the route Ian keeps (Q2)
  - Notes: the route not kept stays committed as evidence until 7.3 decides what to do with it

- [ ] **Task 6.2 (Ian):** Watch the clips at 1080p, edit the deck, and edit `post.md`
  - Input: the rendered MP4s; `slides.pptx`; `post.md`
  - Output: a §6 row with AC5b's legibility verdict; Ian's edited `slides.pptx`; his edited
    `post.md`
  - Notes: from here the deck is Ian's (Q13)

- [ ] **Task 6.3 (Ian):** Read the script aloud, and record it
  - Input: the edited `script.md`
  - Output: a §6 row for AC8 with Ian's words on whether he would record it with light edits; the
    recording's length by `ffprobe -show_entries format=duration`
  - Notes: the recording is not committed. If AC8 is not met, the edits needed are rows in
    Corrections and 6.1 is repeated

- [ ] **Task 6.4:** Measure Ian's narration rate, and re-run `--runtime` with it
  - Input: 6.3's duration; `episodecheck`'s narration word count on the recorded script
  - Output: `<!-- wpm: N (measured YYYY-MM-DD) -->` in `VoiceGuide.md`, with words and seconds
    beside it. The word count is taken by two methods: `episodecheck`'s count, and a `wc -w` over
    narration lines extracted per design §4.5. A §5 row holds `--runtime` at the measured rate
  - Notes: if the measured rate pushes the runtime over 900 s, that is a §7 row, and the script is
    cut

- [ ] **Task 6.5:** Fold Ian's edits into `VoiceGuide.md`
  - Input: the diffs from 4.3, 6.1 and 6.2
  - Output: Corrections rows (*wrote → Ian changed it to*, newest first) for every voice-related
    edit, and every rule those rows change rewritten in place (obligation 2's form, not an
    addendum)
  - Notes: AC11's evidence

- [ ] **Task 6.6:** Revise the commands from the friction ledger
  - Input: §8; 3.9's table
  - Output: each revision cites its §8 row. 3.9's table is re-run for every command touched, and
    3.10's refusal row is re-run for any refusal touched

- [ ] **Task 6.7:** Re-run `/series:check 1` on the edited episode, run every gate, and open the PR
  - Input: the edited episode; §4
  - Output: a §5 row with `episodecheck` clean, including `--fences` reading Ian's edited deck;
    §4's phase 6 rows (predicted **none**) reconciled; a PR opened

---

### Phase 7 — acceptance (6 tasks, one PR)

**Delivers** the walk, the backwards check, both ledgers closed, and `.accepted`.

- [ ] **Task 7.1:** Walk the criteria that have no instrument, first
  - Input: requirements §12; §6
  - Output: §9 rows for **AC8, AC2, AC1, AC10, AC11**, AC7's *truth* half and AC5b's
    *legibility* half. Each gives the reader, the date, the verdict, and the §6 row it rests on.
    AC1 is read against design §4.1's thirteen, under D-SCOPE. AC7's truth half is
    *N/A — no claims*, because episode 1 makes none (DQ4), and the row says so
  - Notes: AC8 is the criterion the requirements expect to be found unmet. It is walked first

- [ ] **Task 7.2:** Walk the instrumented criteria
  - Input: requirements §12; `tools/episodecheck.py`
  - Output: §9 rows for AC3 (the loop's output; 3.11's `check.md` grep; `git log --diff-filter=A --format='%h %ad' --
    .claude/commands/series/ tools/episodecheck.py` against the first commit under
    `series/episodes/01-*`), AC3a, AC4, AC5 (with `dotnet build`), AC5a, AC5b (regenerate with
    `/series:clips 1`, and check that `durations.tsv` holds), AC6, AC7 presence and AC9. Each names
    its command and quotes its output
  - Notes: 7.1 and 7.2 are independent

- [ ] **Task 7.3:** Run the backwards check
  - Input: `git diff --stat <phase 1's base SHA>..HEAD`
  - Output: a §9 row: `git diff --stat <base>..HEAD -- contents SUMMARY.md .gitbook.yaml` is
    empty, and every changed path maps to a deliverable in requirements §9 or design §3. Any path
    that maps to nothing is either reverted or ruled on, in a recorded ruling. The fate of the
    route not kept from 6.1 is ruled here. If it is removed, §4 gets a phase 7 row predicting
    `linkcheck` **−1** before the file goes, and **none** for every other gate
  - Notes: *"while I'm here"* is how a spec quietly widens

- [ ] **Task 7.4:** Close the defect ledger
  - Input: §7
  - Output: every §7 row has a *found by* value (an instrument, by name, or *re-derivation*), a
    status, and the commit that closed it. A summary line counts the instrument's wins against the
    re-derivation's, by two methods

- [ ] **Task 7.5:** Close the friction ledger
  - Input: §8; requirements §14; design §14
  - Output: every §8 row is marked *fixed in* (a command or tool, with commit), *carried* (to whom),
    or *accepted*. The carried rows are what episode 2 inherits

- [ ] **Task 7.6:** Close the spec
  - Input: `spec/019-teaching_brighter_series/README.md` status checklist; §4
  - Output: the README checklist ticked; the README status at *Accepted*; `.accepted`; a final §4
    reconciliation; a §10 *What 019 shipped* ending in **one sentence naming the residual gap**; a
    PR opened
  - Notes: obligation 7

---

## 4. Gate movement — predicted, then reconciled

One row per gate per phase, written before the phase's work (obligation 6). Columns: phase · gate ·
predicted · mechanism · measured · reconciled.

*(empty until task 1.3)*

## 5. Red-proofs and runs

Each row: what was checked · known-present case and output · known-absent case and output · the
committed file that runs it (obligation 16).

*(empty until task 1.4)*

## 6. Ian's readings and rulings

Each row: date · what Ian read, watched or recorded · his words · what changed as a result.

*(empty until task 1.13)*

## 7. Defect ledger

Columns: # · defect (*said A; measured B*) · where · found by · status · closed in.

| # | Defect | Where | Found by | Status |
|---|---|---|---|---|
| D-T1 | Design §9 predicts no movement in phase 2. The red-proof fixture holds four `.md` files, which is +4 to `linkcheck` if it lives under `tools/` | design §6.1, §9 | re-derivation, at tasks | resolved in the plan: fixture under `spec/` (task 2.1) |
| D-T3 | Design §5 says each command *"takes an episode number, and resolves the directory from `SeriesPlan.md`"*. The fixture has no row in `series/SeriesPlan.md`, so no command can be pointed at it, and 3.10's refusal red-proofs could not run | design §5 | `/spec:review` of tasks | resolved in the plan: each command also takes a directory path (3.2) |
| D-T2 | Design §9 counts one `script.md` per episode. The two-route comparison (§7) keeps both drafts, so the pilot adds one more `.md` | design §7, §9 | re-derivation, at tasks | resolved in the plan: `script.route-b.md`, predicted in task 5.1 |

## 8. Friction ledger

Carried from requirements §14 and design §14. Append rows as the workflow gets in the way.

| # | Friction | Where met | Status |
|---|---|---|---|
| F1 | Probe 2's instrument lived only in a session scratchpad, which a reboot clears. The design cited its figures, but nothing committed could reproduce them | tasks, 2026-12-07 | rescued to `probe/probe2/`; obligation 16 |

## 9. Acceptance walk

*(empty until phase 7)*

## 11. What the tasks review found — `/spec:review`, 2026-12-07

| # | Finding | Now |
|---|---|---|
| TR1 | Task 3.10 ran the commands on the fixture, but design §5 has them resolve an episode number through `series/SeriesPlan.md`, where the fixture has no row | Commands also take a directory path (3.2, 3.10); D-T3 in §7 |
| TR2 | Task 2.12 planted one defect per check, but design §6.1 gives most checks several *Fails when* clauses. The 900 s ceiling, which is AC4 itself, was never planted | One plant per clause, listed in 2.12 |
| TR3 | AC3 has two halves. Task 3.11 measured the `VoiceGuide` half and not *"`check` contains the build-and-run step"* | 3.11 and 7.2 measure both halves |
| TR4 | Task 7.3 could remove `script.route-b.md` without a gate prediction | 7.3 predicts `linkcheck` −1 before it removes the file |

---

**Totals:** 65 tasks: phase 1 has 13, phase 2 has 15, phase 3 has 11, phase 4 has 4, phase 5 has
9, phase 6 has 7, and phase 7 has 6.
