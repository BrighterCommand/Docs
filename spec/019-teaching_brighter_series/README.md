# Spec 019: Teaching Brighter — Blog and Video Series

**Created:** 2026-12-06
**Status:** Tasks approved 2026-12-07 — implementation waits for phase 0 (#224, #222, Sweeper/Archiver)

> **Re-derive this README before executing it.** It was written before anyone looked — check every
> count and every named gap against the tree, with the command beside the figure.

## Topic Overview

A series of blog posts, each paired with a video of **at most 15 minutes**, that teaches Brighter.
The blog post and the video cover the same concepts; the video's narration is recorded by Ian, so
the script has to read aloud as Ian talking, not as AI prose. AI does the heavy lifting —
research, structure, code, first drafts — and Ian's voice is the acceptance bar.

Goals, in priority order:

1. **Introduce Brighter to a new user**
2. **Let an existing user explore deeper**, for example by pointing them on to later episodes
3. **Persuade users of MediatR, MassTransit and Wolverine** that Brighter is a valid alternative

This is unlike every earlier spec: its outputs mostly live **outside** this repository (Ian's blog
at https://write.as/ian-cooper/ and a video host), and its acceptance bar is partly a matter of
voice, which no linter decides.

## Subject

**process** — with a **reader problem** component. The process is producing a paired post and
video in Ian's voice, repeatably; the reader problem is the three audiences above. The first
deliverable is the pipeline (skills, voice guide, series plan), then the episodes.

## Current State

- **Tutorial pages: 5** typed Tutorial —
  `GetStarted.md`, `TutorialFirstCommand.md`, `TutorialFirstMessage.md`,
  `TutorialDurableOutbox.md`, `TutorialStreamingWithKafka.md`.
  `grep -rlE '^> \*\*Tutorial\*\*' contents/`
  These are the natural spine for the first episodes; spec 009 built them.
- **Tutorial samples: 3 rungs** in `../Brighter/samples/Tutorials/` (`02-FirstMessage`,
  `03-DurableOutbox`, `04-Kafka`) — already compiled by Brighter's CI.
  `ls ../Brighter/samples/Tutorials`
  Rung 1 (first command) has no sample directory there; re-check.
- **Competitor coverage: 1 page** mentions MediatR, MassTransit or Wolverine, and only in passing
  (`DefaultMessageMappers.md:240`, the MassTransit transformer package). There is no comparison or
  migration content anywhere in the docs.
  `grep -rliE 'mediatr|masstransit|wolverine' contents/`
- **Skills: none** for blog posts or videos. `.claude/commands/` holds only `spec/`.
  `ls .claude/commands .claude/skills`
- **Voice corpus: not yet gathered.** Ian's blog is the source; nothing from it is in this repo.

## Acceptance criteria

1. **A series plan exists** — episode list, ordering, which goal(s) each serves, and the
   "where next" link from each episode to later ones.
   *No instrument — checked by reading; Ian reads.*
2. **A voice guide exists**, derived from Ian's own writing and cited to it, that a drafting skill
   loads before writing. *No instrument — checked by reading; Ian reads.*
3. **Skills exist for drafting a blog post and a video script** from an episode brief, and each
   names the voice guide and the code-verification step. `ls .claude/commands` (or skills dir)
4. **Every video script fits 15 minutes** at Ian's speaking rate.
   Instrument: word count against a measured words-per-minute — `wc -w` on the narration only,
   with the rate measured from one recorded episode (until then, an assumed rate stated as such).
5. **Every code example in a post or script compiles against released packages**, and any
   behavioural claim is run with a control — the same bar as `CLAUDE.md`
   ([Compiling an example](../../CLAUDE.md)). Instrument: the scratch-project build used by
   specs 016–018; re-check which tool owns it in `tools/README.md`.
6. **Competitor claims are true for the competitor's current release**, and each is sourced.
   *No instrument — checked by reading against the competitor's docs; reviewer TBD.*
7. **Scripts do not read as AI.** *No instrument — checked by Ian reading aloud.* This is the
   criterion most likely to be found unmet at the close, so it is marked as such.

## Open questions

> **Ruled 2026-12-06 — see `requirements.md` §13.** 1, 2, 3, 6 agreed. 4 agreed, with commands
> built *before* any episode needs them, so the pilot tests them. 5: slides are in scope — outline
> agreed first, then slides — and the code must function as a demo. 7 agreed, see 5. The list
> below is kept as it was asked.

1. **Where do the posts live — Ian's write.as blog only, or also in this repo/GitBook?**
   *Recommendation:* drafts and series plan live in this repo under `spec/019…/` (or a new
   `series/` folder) for review; published copy goes to write.as. Keeps `contents/` for docs, not
   marketing. Depends on whether Ian wants the posts on the docs site.
2. **Does the series follow the tutorial ladder, or have its own order?**
   *Recommendation:* episodes 1–4 follow the tutorial rungs so they reuse compiled samples; later
   episodes branch by topic (outbox/inbox, transports, resilience, Darker). Depends on goal 2.
3. **How are competitors handled — dedicated comparison episodes, or a thread through every
   episode?** *Recommendation:* a short "if you're coming from MediatR / MassTransit / Wolverine"
   aside per relevant episode, plus one or two dedicated comparison episodes late in the series,
   since goal 3 ranks last. Comparisons must be fair — overclaiming costs credibility.
4. **New skills or extending `/spec`?** *Recommendation:* new skills — `episode-brief`,
   `blog-post`, `video-script` (and maybe `voice-check`) — with `/spec` used only for the
   series-level plan. Episodes are many and small; a full spec per episode is too heavy.
5. **Video production scope.** Is AI asked for slide/screen-recording outlines, shot lists,
   on-screen code, thumbnails, titles/descriptions? *Recommendation:* script + on-screen beat
   sheet (what is on screen when) + title/description; no visual asset production in v1.
6. **Speaking rate for the 15-minute budget.** *Recommendation:* assume ~140 words/minute
   (≈2,000 narration words incl. pauses for code) until one episode is recorded, then measure.
7. **Does any episode need new sample code in `../Brighter/samples/`?** Allowed only via PR under
   the `CLAUDE.md` samples exception. *Recommendation:* reuse tutorial rungs first.

## Status Checklist

- [x] Requirements gathered
- [x] Requirements reviewed and approved
- [x] Documentation outline created
- [x] Outline reviewed and approved
- [x] Writing tasks identified
- [ ] Writing complete
- [ ] Documentation reviewed
- [ ] Spec closed

## Next Steps

1. Re-derive the counts above
2. Read `SUMMARY.md` and the five tutorial pages for the spine the series can follow
3. Gather source material: Ian's blog (voice corpus), the tutorials and samples, Brighter release
   notes and ADRs, and current MediatR / MassTransit / Wolverine docs (including MediatR's and
   MassTransit's licensing changes — re-verify, do not assume)
4. Run `/spec:requirements`, and get the requirements approved before going further

## Notes

- `CLAUDE.md` is the authority on documentation standards; cite it rather than restating it
- `tools/README.md` is the authority on the gates and their expected numbers
- Source code lives in `../Brighter` and `../Darker`, and is **read-only** (samples via PR only)
- `SUMMARY.md` gets updated whenever a page is added to `contents/` — likely none in this spec
