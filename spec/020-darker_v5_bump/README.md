# Spec 020: Darker V5 Bump

**Created:** 2026-12-10
**Status:** Writing complete / Documentation reviewed — Phase 5 acceptance walk recorded; awaiting the maintainer's approval at task 5.7

> **Re-derive this README before executing it.** It was written before anyone looked — check every
> count and every named gap against the tree, with the command beside the figure.

## Topic Overview

Darker **5.0.0** was released on NuGet on 2026-11-30, but the docs still declare and compile against
Darker V4 (4.1.1). Every Darker page's banner claims the previous major version, and the compile gate checks
Darker examples against packages that were folded or renamed in V5. Tracked as issue #222. Spec 019's
Darker episode of the Brighter series will teach V5 and needs docs that describe it.

## Subject

**feature** (with a **process** element: the closed `APPLIES_TO` vocabulary and the compile pin are the
mechanism that is meant to surface this bump).

## Current State

Measured 2026-12-10 on `master` at `0860a3c`:

| What | Command | Now |
|---|---|---|
| Pages with a Darker V4 banner | `grep -rlE 'Darker V4' contents/ \| wc -l` | **23** |
| Pages naming `Paramore.Darker.AspNetCore` | `grep -rlE 'Paramore\.Darker\.AspNetCore' contents/ \| wc -l` | **8** |
| Pages naming `Paramore.Darker.Policies` | `grep -rlE 'Paramore\.Darker\.Policies' contents/ \| wc -l` | **7** |
| Pages naming `Paramore.Darker.QueryLogging` | `grep -rlE 'Paramore\.Darker\.QueryLogging' contents/ \| wc -l` | **6** |
| Banner vocabulary | `grep -n '^APPLIES_TO' tools/pagelint.py` | `'Brighter V10 and Darker V4'`, `'Brighter V10'`, `'Darker V4'` |
| Compile pin | `grep -n 'Paramore.Darker' tools/blockcheck/refs/refs.csproj` | four packages at 4.1.1 (lines 279–282) |

**Source state.** `../Darker` was updated by the maintainer 2026-12-10: `master` at `9d51a02`, which is
`5.0.0-42-g9d51a02` (`git describe --tags`) — **42 commits past the 5.0.0 release** (`git rev-list --count 5.0.0..origin/master`),
so the source is *ahead of the deployed package*; document 5.0.0 and check the 42 commits (bugfixes #420/#425/#427/#430,
nullable enablement, `IQueryContext` caller cancellation token) before quoting any API from `HEAD`. The tree still has
`?? Darker.sln`; the `Directory.Packages.props` change is gone. `src/Paramore.Darker.{AspNetCore,Policies,QueryLogging,LightInject,SimpleInjector}`
exist on disk as `bin/obj` leftovers only (`git ls-files src | cut -d/ -f2 | sort -u` lists none of them) — do not read them as V5 source.
Tracked V5 `src/`: `Paramore.Darker`, `.Caching`, `.Extensions.AspNetCore`, `.Extensions.DependencyInjection`,
`.Extensions.Diagnostics`, `.Testing`, `.Validation`, `.Validation.DataAnnotations`, `.Validation.FluentValidation`.
V5 ADRs 0006–0027 are under `docs/adr/`. **Never modify `../Darker`.** The working tree is now readable directly;
use `git show 5.0.0:<path>` where the tag, not `HEAD`, is the claim.

**V5 changes per issue #222** (to be verified against the tag, not trusted): `.Policies` and `.QueryLogging` folded
into `Paramore.Darker`; `.AspNetCore` renamed `.Extensions.DependencyInjection`; SimpleInjector and LightInject
removed; Newtonsoft.Json gone and `AddJsonQueryLogging` takes `JsonSerializerOptions`; new caching, validation,
diagnostics, streaming and startup pipeline validation.

## Acceptance criteria

See `requirements.md` § *Acceptance criteria* — eleven, each with the instrument that decides it or the words
"no instrument — checked by reading". They replace the nine this README first listed, which predated the Q5
ruling that every V5 feature gets a page.

## Open questions

All nine are in `requirements.md` § *Open questions*; Q1–Q7 and Q9 are ruled (2026-12-11), Q8 (when to pin the new
packages) was closed by probe P2 (nine packages restore with 0 warnings, task 1.6). The README's first draft assumed a `refs-v4` Darker pin; `refs-v4` is the AWS SDK
V4 second pin and Darker has one pin, in `refs.csproj`.

## Status Checklist

- [x] Requirements gathered
- [x] Requirements reviewed and approved
- [x] Documentation outline created
- [x] Outline reviewed and approved
- [x] Writing tasks identified
- [x] Writing complete
- [x] Documentation reviewed
- [ ] Spec closed

## Next Steps

1. Re-derive the counts above
2. Read `SUMMARY.md` for where this sits, and `contents/` for what already covers it
3. Identify source material — Darker at tag `5.0.0` (`git show`), its ADRs 0006–0027, issue #222 and the V5 announcement
4. Run `/spec:requirements`, and get the requirements approved before going further

## Notes

- `CLAUDE.md` is the authority on documentation standards; cite it rather than restating it
- `tools/README.md` is the authority on the gates and their expected numbers
- Source code lives in `../Brighter` and `../Darker`, and is **read-only**
- `SUMMARY.md` gets updated whenever a page is added, or the page is an orphan

## State at Close

Measured 2026-12-26 at Phase 5 (full walk in `tasks.md` § *Acceptance walk and backwards check*):

| What | Command | At close |
|---|---|---|
| Pages with a Darker V4 banner | `grep -rlE 'Darker V4' contents/ \| wc -l` | **1**, a history sentence, not a banner (`DarkerBasicConfiguration.md:31`); banners: 0 |
| Compile gate | `python3 tools/blockcheck.py --report` | **1036 blocks: 925 BUILT, 82 FAILED, 29 SKIPPED, 0 findings**, baseline 925 |
| Pages | `python3 tools/pagelint.py` | **0 errors, 88 warnings, 169 pages** |
| Links / navigation | `linkcheck`, `urlmap --verify` | **179 files, 0 faults**; **168 predicted = 168 published** |
| Watchlist | `python3 tools/symbolcheck.py` | **0 findings**, 29 entries, 168 pages, 14 silenced; 4 `darker` rows |
| Tasks | `grep -c '^- \[x\] \*\*Task' tasks.md` | against the totals line (76) |

Open at close, for the maintainer: defect rows 52, 53 and 56 (`tasks.md` § *Defect ledger*).

## Residual Gap

The next spec starts from three acceptance criteria whose literal instruments read non-zero on met intent (AC1's history sentence, AC2's XML comment, `DarkerTelemetry.md`'s stale "not yet released" line for Darker #437) and from `QueryPipeline.md`, still 912 lines against the ~500-line guideline.
