# PLAN.md — spec 019's operating memory, in transit

> **Rename this back to `PROMPT.md` when work resumes on the new machine, and commit the removal.**
> `PROMPT.md` is gitignored (`.gitignore:16`), so this file is only committed under another name so
> it can travel with the branch. **If that machine already has a `PROMPT.md`** (the one for the Docs
> work on Darker V5 and the Sweeper/Archiver), merge this into it rather than overwriting it.
>
> **Until it is renamed it moves `linkcheck` by +1**, because `linkcheck` skips `PROMPT.md` but not
> `PLAN.md` (`tools/linkcheck.py:55`). Rename it before task 1.2 measures anything.
>
> Re-derive every figure here before quoting it: a number without a ref is not a fact.

## Where We Are

- **Spec 019, Teaching Brighter**: a blog and video series. Requirements, design and tasks are
  **approved** (2026-12-07). Branch `spec/019-teaching-brighter-series`, **draft PR #228**
- **Next step: task 1.1** in `spec/019-teaching_brighter_series/tasks.md`, once phase 0 is met.
  Phase 0 is three merges: **PR #224** (`tools/README.md` row 1 → 170; it must merge before phase 1,
  which edits the same row), **Docs #222** (Darker V5), and Ian's **Sweeper/Archiver** docs work.
  Ian: *"I will complete the docs work … before tackling the plan, but that doesn't stop us mapping
  it out"*
- Phase 1 continues on this branch and PR. Then rebase it onto `master` (task 1.2)

## Setting Up the New Machine

1. `git fetch && git switch spec/019-teaching-brighter-series`; check that `git log -1` matches the PR head
2. Clone `../Brighter` and `../Darker` beside `Docs`. Their exact commits don't matter: episode code
   builds against released NuGet packages
3. `python3 tools/depcheck.py --for series` and `--for gates`. Each missing tool prints its install
   line; `AGENTS.md` has the full table
4. The whisper model: `AGENTS.md` § *Installing a Whisper Model*. Put any `WHISPER_MODEL` export in
   `~/.zshenv`, not `~/.zshrc`
5. Build `blockcheck`'s reference projects once (`AGENTS.md`, the three `dotnet build` lines)
6. Regenerate the talk transcripts in `series/voice/`, which are gitignored (Q14):
   `yt-dlp --write-auto-subs --sub-langs en-orig`, then `depcheck --for voice-corpus`. Task 1.10
   needs them
7. Rename this file to `PROMPT.md`

## Read These First

| File | What it holds |
|---|---|
| `spec/019-teaching_brighter_series/tasks.md` | §1 the standing obligations, which include every gotcha met so far; §2 the baseline figures; §3 the 65 tasks; §7–§8 the ledgers |
| `spec/019-teaching_brighter_series/design.md` | §4.1 the 13 episodes; §4 the file contracts; §5 the commands; §6 the tools; §7 the pilot; §9 the gate predictions |
| `spec/019-teaching_brighter_series/requirements.md` | §12 the acceptance criteria (AC6 amended); §13 Q1–Q14 rulings |
| `AGENTS.md` | tool dependencies and how to install them |

## Rulings Not to Relitigate

- **Goals, in order:** introduce Brighter to newcomers, then let existing users go deeper, then
  persuade MediatR, MassTransit and Wolverine users. Videos are at most 15 minutes, and the post and
  the video cover the same concepts
- **Ian records the narration**, so scripts must sound like Ian. Publishing is always Ian's act;
  nothing in this spec posts anywhere
- **Per episode:** outline → **Ian agrees** → code → slides → clips → script and post → check. An
  edited deck is Ian's and is never overwritten (Q13)
- **Code is built against released packages**: Brighter 10.8.2 and Darker 5.0.0
- **British spelling.** A budget of 140 wpm until the pilot measures Ian
- **One spec for the series, and tools before episodes** (Q8). Episodes 2–13 run through
  `/series:*` without a spec each
