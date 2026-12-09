# Spec 019: Tooling Friction

**Created:** 2026-11-23
**Status:** **Complete — 30 of 30; ready for acceptance.** `.accepted` pending the maintainer's approval of
the walk. The residual gap is the last item of § *Status Checklist*

> **Re-derive this README before executing it.** It was written before anyone looked — check every
> count and every named gap against the tree, with the command beside the figure.

## Topic Overview

Spec 018 closed with a friction ledger (**81–100**) of things that cost a task, a ruling or a re-run, or let
a defect through. Most are about the *instruments* (`pagelint`, `blockcheck`, `--plant`, `--explain`) rather
than the pages. Two are open GitHub issues (#211, #212). Session 140 added a third gap: a fence indented
inside a list item is invisible to `pagelint` and `blockcheck`, so a block there is never linted or built.

This spec makes the gates see what they currently cannot, and records a reading for the cases no gate can
catch. The deliverable is mostly `tools/`, `CLAUDE.md` and `tools/README.md`, with a page repair wherever a
widened gate finds a defect.

## Subject

**process** — the authoring gates and the conventions they enforce. No feature research; research runs
against the tools' own code, `CLAUDE.md`, and the closed specs (016–018).

## Current State

Re-derive each figure before relying on it.

- **Open issues:** #211 and #212 — `gh issue list --state open`.
- **#211 — rule 8 misses sync-only attributes.** `PAIRED` (`tools/pagelint.py:182`) lists the 13 attributes
  shipped in both forms; `[TimeoutPolicy]` has no async twin and is never matched. Fix per the issue: a
  `SYNC_ONLY` tuple beside `PAIRED`, a `--plant` case, and the `CLAUDE.md` ledger row kept in step.
  Check: `grep -n 'SYNC_ONLY' tools/pagelint.py` (expected 0 today).
- **#212 — `blockcheck` runs no analyzers or source generators.** `Logging.md` #5 (`[LoggerMessage]`
  partial) stays FAILED on `CS8795`. Check: `python3 tools/blockcheck.py --report` and look for
  `Logging.md` #5 among the FAILED set.
- **Indented fences are invisible.** A fence inside a list item is skipped by `pagelint` and `blockcheck`.
  Count: `grep -rnE '^\s+(```|~~~)' contents/ | wc -l` (24 matches on 2026-11-23, an upper bound — it also
  matches fences in nested blockquotes and non-C# fences; each needs reading).
- **Ledger entries that name an instrument** (`spec/018-compile_residual/tasks.md` § *Friction ledger*;
  numbers as that file prints them, and PROMPT.md's shorthand differs): **81** (= #211), **82** (= #212),
  **86** (a bugfix PR merged between phases is outside every reading), **89** (`--plant` does not check its
  own plant count), **92** (`ReactorAndProactor.md` § *Handler and Mapper Requirements*, *"will cause
  runtime errors"*, carried with no owner), **94** (recurrence greps stop reading the defect once a repair
  reshapes the text), **95** (`--explain` shows only the first compile).
  Check: `grep -cE '^\| \*\*(8[1-9]|9[0-9]|100)\*\* \|' spec/018-compile_residual/tasks.md` (20).
- **Gate baseline at `5aff5c8`:** `blockcheck --report` 997 / 891 / 76 / 30, 0 findings; `pagelint` 0 errors /
  89 warnings, `--plant` 5/5; `linkcheck` 169 / 0; `symbolcheck` 25 / 14; `versioncheck` 0 of 18;
  `optioncheck` 0 / 59 / 533. Check: `tools/README.md` and run each gate.
- **Not in scope:** the Brighter 10.8.2 bump (waits on the release) and ledger entries that are content
  defects already repaired.

## Acceptance criteria

1. `[TimeoutPolicy]` on `HandleAsync` is an error under rule 8, and a `--plant` case proves it fires.
   Decided by: `python3 tools/pagelint.py --plant` (plant count rises by 1) and a scratch page that carries
   the mistake.
2. `CLAUDE.md` § *Handler attributes match their handler* and its ledger row describe the new behaviour.
   Decided by: **no instrument — checked by reading**, by the maintainer at the design review.
3. `Logging.md` #5 builds under `blockcheck` with the pinned generators, and no other block moves status
   unexplained. Decided by: `python3 tools/blockcheck.py --report` against baseline 891, with each newly
   FAILED block listed as a finding.
4. A C# fence indented inside a list item is seen by `pagelint` and `blockcheck`, or the page is rewritten
   so it is not indented. Decided by: a planted indented block that the gates report, and the count of
   indented fences in `contents/` re-derived.
5. `--plant` fails when its plant table shrinks below an expected count. Decided by: delete a plant, run
   `--plant`, exit non-zero.
6. The `ReactorAndProactor.md` claim is either reworded to what a run shows or left, with the ruling recorded.
   Decided by: a probe run with a control; **no instrument for the wording — checked by reading**.
7. Every gate figure in `tools/README.md` matches a fresh run at close. Decided by:
   `python3 tools/blockcheck.py --report`, `pagelint`, `linkcheck`, `symbolcheck`, `versioncheck`,
   `optioncheck` and the urlmap checks, each compared to the README's row.
8. #211 and #212 close from the merged PRs. Decided by: `gh issue view 211 212 --json state`.

## Open questions

1. **One spec or two?** Gate fixes (211, 212, indented fences, `--plant`) are code; 86, 92, 94 and 95 are
   process readings. *Recommendation:* one spec with the gate fixes first and the readings last, as 018 did
   with its phase 8. Depends on how large the indented-fence repair turns out to be.
2. **How does `blockcheck` find analyzers?** From the pinned packages' `analyzers/` folders (the issue's
   proposal), or only the Logging generator by name. *Recommendation:* all shipped analyzers, with every
   newly FAILED block treated as a finding, since a selective list would rot at the next pin. Depends on the
   size of the diff when run.
3. **Are indented fences a gate fix or a page rewrite?** Teaching the parsers to see them, or unindenting
   the 24 (or fewer) cases. *Recommendation:* do both — unindent where the page allows, and make the gates
   see the rest, because the convention is only as strong as the next author's habit. Depends on the
   re-derived count and what the fences hold.
4. **Do the process readings (86, 94, 95) belong in `CLAUDE.md` or in the spec commands?** *Recommendation:*
   spec commands for the readings, `CLAUDE.md` only for gate behaviour. Depends on whether those commands
   live in this repository or the plugin.
5. **Does 019 wait for 10.8.2?** *Recommendation:* no. The bump is a bugfix PR in its own right (shape of
   `bugfixes/0002`/`0003`); item 86's reading is the answer to what happens when it lands mid-spec.

## Status Checklist

- [x] Requirements gathered — `requirements.md`, 2026-11-23
- [x] Requirements reviewed and approved — 2026-11-23, `.requirements-approved` (committed at `2735b4d`)
- [x] Documentation outline created — `design.md`, 2026-12-01
- [x] Outline reviewed and approved — 2026-12-07, `.design-approved` (`2b34101`)
- [x] Writing tasks identified — `tasks.md`, 30 tasks in four phases, 2026-12-07, `.tasks-approved` (`a239daa`)
- [x] Writing complete — **30 of 30**, re-derived:
      `grep -c '^- \[x\] \*\*Task' spec/019-tooling_friction/tasks.md` against
      `grep -c '^- \[.\] \*\*Task' spec/019-tooling_friction/tasks.md`.
      PRs #223 (phase 1, closed #211), #225 (phase 2, closed #212), #226 (phase 3), and the phase 4 PR
- [x] Documentation reviewed — `tasks.md` § *Acceptance walk*. AC2, AC6 (wording) and AC9 read by the
      maintainer and accepted, 2026-12-08 (task 4.1). AC1, AC3, AC4, AC5 and AC10 met by instrument, AC1 on
      design D8's *at least one more* reading (task 4.2). AC7's figures and AC8 met; AC7's same-commit clause
      not met, and ruled a residual 2026-12-08 (task 4.3, defect rows 13–15, row 21 confirmed 2026-12-09).
      The backwards check met for `contents/` and `../Brighter`, with rows 17–19 ruled accepted 2026-12-08
      (task 4.4). Defect ledger: 21 rows, 5 found by instrument and 16 by re-derivation. Friction ledger:
      101–111
- [ ] Spec closed — pending: `.accepted` is written only after the maintainer approves the walk. **The
      line the next spec starts from is obligation 4 with no standing gate:** `probe/permcheck.py` over all
      ten `.claude/commands/spec/*.md` reports `1 missing, 17 unreached`, none ruled, and
      `.claude/settings.json` grants no `refs-v4` build, `echo` or `git diff` (friction 105), and it leads because it
      is the one residual the record leaves unruled and its class produced defect rows 8, 10 and 11, one of which
      let a `/spec:review` gate run check nothing

## Next Steps

1. The maintainer approves the walk (`tasks.md` § *Acceptance walk*), and `.accepted` is written
2. The next spec starts from the residual line above, with `tasks.md` § *Friction ledger* 101–111 as its
   inputs

## Notes

- `CLAUDE.md` is the authority on documentation standards; cite it rather than restating it
- `tools/README.md` is the authority on the gates and their expected numbers
- Source code lives in `../Brighter` and `../Darker`, and is **read-only**
- `SUMMARY.md` gets updated whenever a page is added, or the page is an orphan
