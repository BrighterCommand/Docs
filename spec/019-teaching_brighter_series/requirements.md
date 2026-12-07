# Spec 019: Teaching Brighter — Blog and Video Series — Requirements

**Created:** 2026-12-06
**Status:** **APPROVED 2026-12-07** — `.requirements-approved`. Reviewed against the `/spec:review`
checklist; seven findings, all applied (§15). Ian approved P0-6 (`episodecheck` promoted to P0)
and ruled Q13 as recommended. Every question is ruled

> Every figure here was derived on **2026-12-06** against Docs `master` at **`9c23145`** and
> `../Brighter` at **`db2f5abf6`**, with the command beside it. Re-derive before quoting.

**Subject: process** — the deliverable is a repeatable way of producing a paired blog post and
video in Ian's voice, then the episodes it produces. That makes three of the template's sections
behave differently, and each is marked where it falls:

- **§10 SUMMARY.md changes — N/A.** Nothing in this spec adds a page under `contents/`. Writing
  "none" would read as an oversight; it is a category error
- **§4 Target audience — kept, deliberately.** A process spec normally has no reader audience.
  This one does: its outputs are published to people, and its three goals *are* audiences
- **§5 Mode mix — kept, per episode, for the same reason.** Episodes are not GitBook pages and
  carry no banner, but an episode still has to choose between teaching and explaining

---

## 1. Topic overview

Ian wants a series of blog posts, each with a companion video of **no more than 15 minutes**,
that covers the same concepts. Ian records the narration himself, so the script has to sound like
Ian talking, not like AI prose. AI does the heavy lifting: research, structure, code, first
drafts and checks.

The goals, **in priority order**:

1. **Introduce Brighter to a new user**
2. **Let an existing user explore deeper**, for example by pointing them on to later episodes
3. **Persuade users of MediatR, MassTransit and Wolverine** that Brighter is a valid alternative

Two things make this unlike the eighteen specs before it:

- **Most of its output lives outside this repository.** Posts are published at
  `https://write.as/ian-cooper/` (which redirects to `https://ian-cooper.writeas.com/`) and videos
  on a video host. This repository holds the drafts, the plan and the tooling. **Publishing is
  always Ian's act** — nothing in this spec posts anywhere
- **Its most important acceptance bar is voice, and no linter decides it.** §12 marks the
  criteria that only Ian can check, rather than pretending a tool can

## 2. Current state — re-derived

**README re-derivation.** README listed four facts and one gap; one of them was wrong.

| README claim | Now | Command |
|---|---|---|
| 5 Tutorial-typed pages | **5** — confirmed | `grep -rlE '^> \*\*Tutorial\*\*' contents/ \| wc -l` |
| "Rung 1 has no sample directory; re-check" | **Not a gap.** Rung 1 deliberately reuses `samples/CommandProcessor/HelloWorld` | `sed -n 7,12p ../Brighter/samples/Tutorials/README.md` |
| 1 page mentions a competitor | **1** — confirmed, `DefaultMessageMappers.md:240`, MassTransit transformer package only | `grep -rliE 'mediatr\|masstransit\|wolverine' contents/` |
| No blog/video skills | **Confirmed.** `.claude/commands/` holds only `spec/` | `ls .claude/commands` |

**What the series can stand on:**

| Source | Size | Command |
|---|---|---|
| Tutorial ladder: `GetStarted.md`, `TutorialFirstCommand.md`, `TutorialFirstMessage.md`, `TutorialDurableOutbox.md`, `TutorialStreamingWithKafka.md` | 2,056 lines | `wc -l contents/GetStarted.md contents/Tutorial*.md` |
| Compiled tutorial samples — rungs 2–4 in `../Brighter/samples/Tutorials/`, rung 1 in `samples/CommandProcessor/HelloWorld` | 4 rungs | `ls ../Brighter/samples/Tutorials` |
| `WhyBrighter.md` — Reactor, CQS, type over convention, code over config, attribute middleware | 75 lines, 5 `##` | `grep -n '^#' contents/WhyBrighter.md` |
| `ShowMeTheCode.md` | 289 lines | `wc -l contents/ShowMeTheCode.md` |
| Released Brighter version the docs are pinned to | **10.8.2** | `grep -m1 'Paramore.Brighter"' tools/blockcheck/refs/refs.csproj` |
| Darker: **5.0.0 released** on NuGet (5.0.0-preview1 was announced on Ian's blog 2026-11-10). The local `../Darker` clone's tags stop at the preview, so NuGet is the source | 5.0.0 | `curl -s https://api.nuget.org/v3-flatcontainer/paramore.darker/index.json` |
| **…but the docs still pin Darker V4** — `APPLIES_TO` and the compile pin both say 4.x | stale | `grep -n '^APPLIES_TO' tools/pagelint.py` → line 175; `grep -n 4.1.1 tools/blockcheck/refs/refs.csproj` |

**Gaps:**

- **No comparison or migration material** for MediatR, MassTransit or Wolverine anywhere in the
  docs (command above). Goal 3 starts from nothing
- **The written voice corpus is small.** The blog shows **5 posts**, 2024-06-24 to 2026-11-10
  (*Darker*, *Coding Agents: Driving In Gears*, *The Friction That Stopped Waste*, *Coding Is
  Dead, Long Live Programming*, *Is AI a Silver Bullet?*). Fetched 2026-12-06; no pagination link
  was visible, but the page text was truncated, so treat 5 as a floor. A script is *spoken*, so
  the corpus also holds two talk transcripts (D7a, Q2)
- **`blockcheck` cannot compile episode code.** Its corpus is fixed to what `pagelint` lints —
  `contents/` plus `README.md` (`tools/blockcheck.py:310`). Episode code needs its own build
- **The docs are a Darker major version behind.** `APPLIES_TO` says Darker V4, and Darker 5.0.0
  has shipped, so every Darker page now asserts last release's version. That is the failure the
  closed vocabulary was designed to surface at a bump. Fixing it is not this spec's job, but a
  Darker episode cannot link to V4 docs, so it is a dependency (Q12)

## 3. Target state

A person — Ian, or an agent briefed by him — can go from **one line naming an episode** to:

1. an **episode brief — the outline**: concepts, goal(s) served, prerequisites, competitor asides
   with sourced claims, the code it shows, the slide sequence in one line per slide, and where it
   points next
2. **Ian agrees the outline.** Nothing downstream is drafted until he has — a gate, not a courtesy,
   because slides, code, script and post all inherit the outline's mistakes
3. **slides**, built from the agreed outline
4. a **functioning code project** for the episode — built against the released packages, and
   *runnable* for the demo, not merely compiling — and, where the outline calls for one, a
   **demo clip**: a generated, silent video of that code being shown and run, which Ian plays
   inside the presentation and talks over, so code and concepts arrive together
5. a **video script keyed to the slides** (each beat names its slide or demo) and a **blog post**,
   covering the same concepts from the same outline, both drafted in Ian's voice
6. a **check report**: script runtime against the 15-minute budget, code fences traceable to the
   code project, the code runs, AI-tell scan, "where next" present
7. **Ian edits, reads aloud, records, and publishes.** The spec ends at a draft Ian is willing to
   say out loud

And the series has **a plan** — episode order, goals per episode, the links between them — that
survives the episodes being made out of order.

## 4. Target audience (kept deliberately — see the subject line)

| Goal | Who | What they arrive with | What an episode owes them |
|---|---|---|---|
| 1 | .NET developer new to Brighter | C#, ASP.NET Core, DI. Possibly no messaging background | No unexplained jargon; working code within the first three minutes (Q5) |
| 2 | Existing Brighter user | V9 or early V10 habits | Depth, and a pointer to the episode or docs page that goes further |
| 3 | MediatR / MassTransit / Wolverine user | A working mental model from another framework, and recent licensing changes on two of them | A fair mapping from what they know to Brighter, with claims they can check |

**Goal 3 carries a credibility risk, and it is ranked last for a reason.** One overclaim about a
competitor costs more than ten fair comparisons earn. Current state of the three, as found
2026-12-06 — every one of these is re-verified when an episode uses it (§11):

- **MediatR** went commercial from **v13**, launched **2025-07-02**, with a free Community edition
  for organisations under **US$5M** gross revenue
  ([announcement](https://www.jimmybogard.com/automapper-and-mediatr-commercial-editions-launch-today/))
- **MassTransit v9** is commercial; **v8** stays Apache 2.0 with maintenance committed **through
  the end of 2026** ([v9 announcement](https://masstransit.io/introduction/v9-announcement)) — so
  a v8 user's support horizon is *this month*, which bears on timing
- **Wolverine** — core licence **not yet verified**; the one result found was CritterWatch, a
  JasperFx add-on, under a Business Source License
  ([NuGet](https://feed.nuget.org/packages/Wolverine.CritterWatch.Http/0.7.0/License)). Do not
  print a Wolverine licensing claim until the repo's own `LICENSE` has been read

## 5. Mode mix (kept, per episode)

Diátaxis still applies to an episode even without a banner. The early episodes are **Tutorials**
(the reader builds the tutorial rung alongside); the "why" episodes are **Explanations**; the
"coming from X" episodes are **How-tos** (a reader with a stated goal: move from X). An episode
whose brief cannot pick one is two episodes. The design assigns the mode per episode.

## 6. Source material

- **Voice:** the five blog posts above; transcripts of two of Ian's recorded talks, named in Q2's
  ruling — *TDD, Where Did It All Go Wrong* (`https://youtu.be/EZ05e7EMOLM`) and *Kafka for .NET
  Developers*, NDC Oslo 2024 (`https://youtu.be/tIZC70Swfwk`), which is also source material for
  episode 5; Ian's own existing docs pages, where git blame shows him as author, which the design
  identifies; Ian's edits to the pilot — the
  best evidence of all, because they are corrections
- **Content:** the tutorial ladder and its samples (§2); `WhyBrighter.md`, `BasicConcepts.md`,
  `Glossary.md`, `ReactorAndProactor.md`; `../Brighter/release_notes.md`; ADRs in
  `../Brighter/docs/adr/` for the "why" of each feature
- **Competitors:** each project's own docs and `LICENSE` at its current release — never a
  secondary blog, which is where the contradictory MassTransit v9 claim in §4's research came from
- **Process:** `.claude/commands/spec/*.md` for the command shape the new commands should
  follow; `CLAUDE.md` § *Compiling an example, and against what* for the code bar;
  `tools/README.md` for the gates; `spec/014-documentation_workflow/` for how a process spec here
  records its friction

## 7. Scope

### P0 — the pipeline, proven on one episode

**Ordering ruled 2026-12-06: the commands and guides are built before any episode needs them.**
The pilot is not where the pipeline gets invented; it is the pipeline's **test and feedback
run**. Friction the pilot meets is recorded in §14 and becomes a revision to a command, so
episode 2 runs on a better pipeline than episode 1 did.

- **P0-1 Series plan.** Candidate episodes (§7.1), order, goal(s), mode, prerequisites, and the
  "where next" graph
- **P0-2 Voice guide**, derived from cited passages of Ian's own writing and speech: sentence
  shapes, openings and closings, how he introduces code, what he never says. It includes an
  **AI-tell list** — constructions that mark text as machine-written — which the drafting
  commands avoid and the check scans for
- **P0-3 Commands** in `.claude/commands/series/`: `brief` (the outline), `slides`, `clips`,
  `script`, `post`, `check`. Each drafting command loads the voice guide. `slides` refuses to run until the
  outline is agreed. `script` and `post` both draft from the agreed outline — `script` against
  the slides as well — and not from each other
- **P0-4 Episode code** — **functioning**, not just compiling: it runs, on camera, and shows what
  the script says it shows. Preference order is `CLAUDE.md`'s: reuse a Brighter sample → extend
  one → write new. A new or extended sample goes to `../Brighter/samples/` **by pull request**
  under the samples exception; where it would be of no use beyond the episode, a per-episode
  `code/` project pinned to the same package versions as `tools/blockcheck/refs/refs.csproj`
- **P0-4a Demo clips** (ruled 2026-12-06, Q5). A short, silent video of code being shown and run,
  which Ian plays from the deck and narrates live. Requirements on it, whatever tool makes it
  (Q11):
  - **generated from a committed script**, never hand-captured, so a code change regenerates
    the clip instead of leaving a stale one on screen
  - **shows only code from the episode's code project**, so AC5 covers the clip as it covers a
    slide
  - **legible at 1080p**: font size and pacing set so a viewer can read what is typed
  - **its duration is known**, because it counts against the 15-minute budget (AC4)
- **P0-5 Pilot episode** — episode 1, taken through every command (outline → agreed → slides →
  code and clips → script and post → check), then **edited, read aloud and recorded by Ian**. Two outputs that nothing else produces: Ian's **measured speaking rate**, and
  **his edits**, which are folded back into the voice guide
- **P0-6 `tools/episodecheck.py`** — the instrument behind AC4, AC5, AC5b, AC6, AC7 and AC9:
  runtime budget, fence containment (posts, scripts, the deck's text via `python-pptx` 1.0.2,
  which is installed, and clip scripts), AI-tell count, claims-table presence, "where next"
  presence. It is P0 because the pilot is checked by it, and Q8 rules that the tooling exists
  before an episode needs it

### P1 — the first arc

- **P1-1** Episodes 2–5, completing the tutorial ladder (§7.1)
- **P1-2** "Coming from MediatR / MassTransit / Wolverine" **asides** in the episodes where the
  mapping is natural (pipeline ↔ `IPipelineBehavior`; external bus ↔ MassTransit consumers;
  outbox ↔ both MassTransit's and Wolverine's)

### P2 — deeper and comparative

- **P2-1** Deeper episodes for goal 2 (§7.1, 6–9)
- **P2-2** Dedicated comparison episodes for goal 3 (§7.1, 10–11)
- **P2-3** A link from `GetStarted.md` to the series — a `contents/` change, but a link, not a page

### 7.1 Candidate episodes — for the design to settle, not a commitment

| # | Working title | Goal | Mode | Draws on |
|---|---|---|---|---|
| 1 | Why Brighter, and your first command | 1 | Tutorial | `WhyBrighter.md`, `TutorialFirstCommand.md`, `HelloWorld` |
| 2 | The middleware pipeline: attributes, retries, logging | 1, 2 | Tutorial | `BuildingAPipeline.md`, `HandlerFailure.md` |
| 3 | Your first message over a broker | 1 | Tutorial | `TutorialFirstMessage.md`, `02-FirstMessage` |
| 4 | Not losing messages: the Outbox | 1, 2 | Tutorial | `TutorialDurableOutbox.md`, `03-DurableOutbox` |
| 5 | Streaming with Kafka | 2 | Tutorial | `TutorialStreamingWithKafka.md`, `04-Kafka` |
| 6 | Inbox, idempotency and what happens on failure | 2 | Explanation | Inbox and error-handling pages |
| 7 | Reactor and Proactor | 2 | Explanation | `ReactorAndProactor.md` |
| 8 | Queries with Darker: CQRS end to end | 2 | Tutorial | Darker README, Q7 |
| 9 | Observability | 2 | How-to | Telemetry pages |
| 10 | Coming from MediatR | 3 | How-to | Competitor docs, ep 1–2 |
| 11 | Coming from MassTransit or Wolverine | 3 | How-to | Competitor docs, ep 3–4 |

## 8. Out of scope

- **Publishing** — to write.as, to a video host, or anywhere else. Ian publishes
- **Producing video assets other than slides and demo clips**: editing the final video,
  thumbnails, recording Ian. Slides (Q10) and generated demo clips (Q5) are **in** scope; the
  final cut is Ian's
- **Changing the docs to match the series.** If an episode finds a docs defect, it is recorded
  and handed to a bugfix, not fixed here
- **Bumping `APPLIES_TO` and the compile pin for Darker V5** — a separate bugfix, Docs #222 (Q12)
- **Modifying `../Brighter` or `../Darker`** outside `samples/`, and inside it only by pull
  request

## 9. Deliverables

Paths assume Q1's recommendation. None is a GitBook page, so none takes a banner. The "type"
column records each one's Diátaxis mode where it has one.

| # | Path | Type | Why |
|---|---|---|---|
| D1 | `series/SeriesPlan.md` | Reference | Consulted when choosing or linking an episode, not read through |
| D2 | `series/VoiceGuide.md` | Reference | Loaded by every drafting command; consulted, with cited examples |
| D3 | `.claude/commands/series/brief.md` | — (command) | Episode line → `brief.md`, the outline, for Ian to agree |
| D3a | `.claude/commands/series/slides.md` | — (command) | Agreed outline → slides. Refuses without `.outline-agreed` |
| D4 | `.claude/commands/series/post.md` | — (command) | Agreed outline → `post.md` |
| D5 | `.claude/commands/series/script.md` | — (command) | Agreed outline + slides → `script.md`, each beat keyed to a slide or demo step |
| D3b | `.claude/commands/series/clips.md` | — (command) | Code project + outline → clip scripts → rendered clips, with durations |
| D6 | `.claude/commands/series/check.md` | — (command) | Runs D8, builds and runs the code; reports |
| D7 | `series/episodes/01-first-command/` — `brief.md`, `.outline-agreed`, `slides.pptx`, `clips/*.tape` (rendered MP4s gitignored, Q13), `script.md`, `post.md`, code or sample reference | Tutorial | The pilot (P0-5) |
| D7a | `series/voice/` — `talk-tdd-where-did-it-all-go-wrong.txt`, `talk-kafka-for-dotnet-developers.txt` (**local only, gitignored**, Q14), plus links to the five posts and the two videos | Reference | The corpus `VoiceGuide.md` cites. **Transcripts fetched 2026-12-06** with `yt-dlp` (YouTube auto-captions, `en-orig`, de-duplicated): 11,034 and 9,973 words — `wc -w series/voice/*.txt`. Auto-captions are unpunctuated and mishear names (*Kafka* comes out as "CFA" and "kafer"), so they are evidence for **rhythm and phrasing, not for quotation** |
| D8 | `tools/episodecheck.py` | — (tool) | P0-6. Built before the pilot, so no criterion that names it is checked by hand |
| D9 | `series/episodes/02…05-*/` | Tutorial | P1-1 |
| D10 | `series/episodes/06…11-*/` | per §7.1 | P2 |

**The episode directory is the unit.** One outline, one deck, one script, one post, one piece of
functioning code. `post.md` and `script.md` are siblings drafted from `brief.md`, not one adapted from the
other — a post read aloud is not a script, and a script printed is not a post.

## 10. SUMMARY.md changes — N/A

Category error for a process spec. `series/` is not published by GitBook, and P2-3 adds a link to
an existing page, not a page.

## 11. Constraints

- **Code bar is `CLAUDE.md`'s, unchanged:** compiled against the released packages, not
  `../Brighter/src`; behavioural claims run with a control. Every C# fence in a post, script, slide or clip is
  an excerpt of the episode's compiled code, not freehand
- **Version-mark every post** with a plain line — *"Written for Brighter 10.8"* — for the reason
  the banner exists: pre-V10 Brighter dominates what readers and models find
- **Competitor claims are dated and sourced to the competitor's own docs or `LICENSE`.** Each
  brief carries a claims table: claim, source URL, checked-on date, version. Re-check at recording
- **Comparisons are fair.** Name what the other framework does well. An aside that only scores
  points fails goal 3, because the people goal 3 is for will notice
- **15 minutes is a hard ceiling**, including demo time with no narration
- **British spelling** in posts, scripts and slides (Q3)
- **Terminology** follows `Glossary.md`: *Dispatcher*, not *Service Activator*
- **Ian's voice is the authority.** Where the voice guide and Ian's edit disagree, the edit wins
  and the guide is updated

## 12. Acceptance criteria

| # | Criterion | Instrument |
|---|---|---|
| AC1 | `SeriesPlan.md` **contains** every episode in §7.1 (or a recorded ruling removing it), each with goal(s), mode, prerequisites and at least one "where next" | **No instrument — checked by reading; Ian reads.** D8 can check the columns are filled, not that the graph is sensible |
| AC2 | `VoiceGuide.md` cites Ian's own text for each rule it states, and **contains** the AI-tell list | **No instrument — checked by reading; Ian reads** |
| AC3 | Each drafting command — `brief`, `slides`, `script`, `post` — **contains** a reference to `series/VoiceGuide.md`, and `check` **contains** the build-and-run step — **and every command and D8 were committed before the pilot's first commit, and the pilot was produced by running them** | `for f in brief slides script post; do grep -qs VoiceGuide .claude/commands/series/$f.md \|\| echo MISSING $f; done` prints nothing. Its control is the current tree, where all four are absent and it prints four `MISSING` lines. The ordering half compares `git log --diff-filter=A --format='%h %ad' -- .claude/commands/series/ tools/episodecheck.py` with the first commit under `series/episodes/01-*`. That they were *used* is **checked by reading** the pilot's history, because a file existing is not an instrument |
| AC3a | Slides were drafted **only after** the outline was agreed | `git log --diff-filter=A` on `.outline-agreed` shows it before the slides' first commit. **And `slides` refuses without it**: run it on an episode with no marker, which is the control |
| AC4 | Every script's runtime ≤ **15:00**, summed per beat as the **longer** of the beat's narration (words ÷ Ian's measured wpm) and any clip it plays — Ian talks *over* a clip, so the two overlap rather than add | `python3 tools/episodecheck.py --runtime` (D8), reading clip lengths with `ffprobe -show_entries format=duration`. Before the pilot is recorded the rate is an **assumed 140 wpm**, stated as assumed |
| AC5 | Every C# fence in a `post.md`, `script.md` or slide is **contained verbatim** in the episode's code (its `code/` or the referenced sample), and that code builds | `python3 tools/episodecheck.py --fences` (the deck read with `python-pptx`) + `dotnet build` on the project. Control: alter one character of a fence and see it reported |
| AC5a | The episode's code **runs** and produces the output the script says it does | The run command recorded in `brief.md`, executed by `/series:check`, with its output compared against the expected output the brief records. **The control is to break the handler and see the comparison fail.** A demo that cannot fail proves nothing on camera either |
| AC5b | Every demo clip regenerates from its committed script, and every line of code it shows is **contained in** the episode's code | Regenerate with `/series:clips` and confirm the duration recorded beside the clip still holds. Containment: `episodecheck --fences` reads the clip scripts. **No instrument for legibility — checked by Ian watching it at 1080p** |
| AC6 | AI-tell scan of post and script narration stays at or below **1.0 hit per 1,000 words** and **3.0 em-dashes per 1,000 words**, and prints **every** hit for Ian to keep or cut | `python3 tools/episodecheck.py --voice`. Thresholds sit above Ian's own measured maxima (0.6 and 1.8) and far below AI prose (152.9 and 12.4): design probe 2. **Necessary, not sufficient** — passing it does not make a script sound like Ian; AC8 does |
| AC7 | Every competitor claim **appears in** the brief's claims table with source, date and version, and is true at that date | Presence: `episodecheck --claims`. Truth: **no instrument — checked by reading the sources; reviewer is Ian** |
| AC8 | Ian reads the pilot script aloud and is willing to record it with only light edits | **No instrument — Ian.** The criterion most likely to be found unmet at a close, marked here so it is not |
| AC9 | Every post **contains** a "where next" link to a later episode or a docs page | `episodecheck --next` |
| AC10 | Post and script cover the same concepts — each concept in the brief appears in both | **No instrument — checked by reading; Ian or a reviewer.** A keyword match would pass a post that names a concept without teaching it |
| AC11 | The pilot's measured wpm and Ian's edits are **recorded in** `VoiceGuide.md` | **No instrument — checked by reading** |

## 13. Open questions

Ian ruled Q1–Q12 on 2026-12-06, and Q13 and Q14 on 2026-12-07. The README asked seven of them under different numbers: README 1
→ Q1 · 2 → §7.1's order · 3 → Q4 · 4 → Q8 · 5 → Q10 · 6 → Q6 · 7 → Q9.

| Q | Question | Ruling |
|---|---|---|
| Q1 | Where do drafts live? | **`series/` at the repo root**, beside `spec/` and outside `contents/`, so GitBook never publishes a draft |
| Q2 | Voice from speech or from writing? | **Both.** Two talk transcripts join the five posts (D7a). The pilot tries two routes: AI drafts and Ian edits, and Ian talks through the outline unscripted and AI tidies the transcript. The route that needed fewer edits is kept |
| Q3 | Spelling | **British** |
| Q4 | Competitor handling | **Asides in the early episodes where the mapping is natural (P1-2), two dedicated episodes late (P2-2).** MassTransit v8 maintenance ends with 2026, so its aside lands better early |
| Q5 | Episode 1: why, or code first? | **Code within the first three minutes, "why" folded around it**, delivered partly through demo clips Ian plays and talks over: *"so code and concepts come together"* (P0-4a) |
| Q6 | Speaking rate | **140 wpm until the pilot is measured.** Ian's live talks run at about 170 wpm: 11,034 words in 63:55 is 173, and 9,973 in 60:15 is 166 (`wc -w series/voice/*.txt` against the durations `yt-dlp` reported). That figure includes Q&A, and auto-captions drop words. Recorded narration usually runs slower than a live talk, so 140 stays as the conservative budget |
| Q7 | Darker: V4 or V5? | **V5**, released as 5.0.0. Depends on Q12 |
| Q8 | One spec per episode, or one for the series? | **One for the series.** It builds the pipeline and the pilot; later episodes run through `/series:*`. The ordering is Ian's: *"we need to do these before needing them. This first run will act as test & feedback"* (§7 P0) |
| Q9 | Episode code: per-episode or Brighter samples? | **Reuse a sample → extend one by PR → per-episode `code/`**, and the code must *function* as a demo (P0-4, AC5a) |
| Q10 | Slides | **In scope, as PowerPoint**, drafted only after the outline is agreed: *"we will want slides, outline and agreed first, then the slides"* (AC3a). The pilot deck uses a plain theme unless Ian supplies one |
| Q11 | What generates demo clips? | **VHS.** `vhs` 2.0.0 rendered a smoke `.tape` to MP4 on 2026-12-06 without `ttyd` on the PATH, and `ffprobe` read its length as 1.92 s, which makes `ffprobe` the clip-duration instrument. Clips show code in a terminal (`bat`), not an IDE; IDE footage would be a screen recording Ian makes himself |
| Q12 | The docs' Darker V4 pin | **A separate bugfix**, [BrighterCommand/Docs#222](https://github.com/BrighterCommand/Docs/issues/222). V5 renames `Paramore.Darker.AspNetCore` and folds `.Policies` and `.QueryLogging` into core, so three pinned packages have no 5.0.0. #222 must close before episode 8; it does not block the pilot |

**Q13 — ruled 2026-12-07 as recommended. Generated binaries: committed, or regenerated?** Two artefacts are binary, and each
has a different owner once made.

- **Rendered clips (MP4).** *Recommendation:* commit the `.tape`, gitignore the MP4. The tape is
  the source, `/series:clips` regenerates it, and AC5b already requires regeneration to work. A
  committed MP4 is a second copy that can disagree with its tape
- **The deck (`slides.pptx`).** *Recommendation:* commit it, and treat it as **Ian's once he has
  edited it**. `/series:slides` drafts it once from the agreed outline and never overwrites an
  edited deck. A later outline change produces a new draft beside it, for Ian to merge by hand.
  AC5 still reads the edited deck, so code Ian changes on a slide is still checked against the
  episode's code

Ruling: **tapes committed, MP4s gitignored; the deck committed, and Ian's once edited.**

**Q14 — ruled 2026-12-07. Are the talk transcripts committed?** **No — local only**, with
`series/voice/*.txt` in `.gitignore`. They are near-verbatim captions of recordings published by
NDC and DevTernity, so committing them would republish those recordings' content in a public
repository. `VoiceGuide.md` quotes short passages with a link and a timestamp to each video, so a
reader can still check every citation. The drafting commands read the guide, not the transcripts.
A fresh clone regenerates them with `yt-dlp --write-auto-subs --sub-langs en-orig`.

## 14. Friction ledger

This is a process spec, so friction met while running the spec workflow on a non-docs deliverable
is evidence. Recorded so far:

- `/spec:new`'s template builds the directory name from the whole topic argument; a slug was
  used instead (`019-teaching_brighter_series`)
- The workflow's subject table assumes a process spec has no reader audience. This one does; §4
  and §5 are kept and say why
- A `cd` into the spec directory persisted between shell calls, and `/spec:review`'s gates, which
  use paths relative to the repo root, then failed with *"can't open file … tools/urlmap.py"*.
  Workaround: absolute paths. The commands could guard against it by running from
  `git rev-parse --show-toplevel`
- Four of `/spec:review`'s gates need the network or a NuGet restore. A DNS outage during the
  first run left `versioncheck`, `optioncheck`, `blockcheck` and `--verify` unchecked, and each
  needed a re-run

## 15. Review findings — `/spec:review`, 2026-12-07

| # | Finding | Now |
|---|---|---|
| R1 | Rulings were appended beside the text they superseded, so §13 contradicted itself: Q11 said *"none of which is installed now"* after Ian had installed VHS, and Q10 said *"format open"* after PowerPoint was ruled. The same pattern appeared in the status line and §2 | §13 is one table of rulings. The status line and §2 state the current position |
| R2 | AC3's instrument, `grep -L VoiceGuide …` *"prints nothing"*, also prints nothing when the files do not exist. Run 2026-12-07: empty stdout, exit 2 | A loop that prints `MISSING` per absent or non-citing file. Its control on today's tree prints four lines |
| R3 | AC4, AC5, AC6, AC7 and AC9 named `tools/episodecheck.py` as their instrument, but it was P1 while the pilot it checks was P0. An instrument that cannot run yet is no instrument | Promoted to **P0-6**, following Q8's ordering |
| R4 | §4 said *"working code in the first five minutes"*; the Q5 ruling says three | Three |
| R5 | AC5 named slides but not how a `.pptx` is read, and nothing said clips' code was covered | AC5 names `python-pptx` (1.0.2, installed) and a one-character control. §11 covers slides and clips |
| R6 | The `clips` command (D3b) was missing from P0-3, and listed after `check` among the deliverables | Added to P0-3, and ordered before `check` |
| R7 | Who owns a generated binary after Ian edits it was undecided: a regenerated deck would overwrite his edits | Raised as Q13 |
| R8 | AC6 said *"reports **0** hits"*; Ian's own corpus measures 0.0–0.6 hits per 1,000 words (design probe 2), so zero would rewrite genuine Ian | AC6 amended by Ian's ruling, 2026-12-07 (design DQ1) |
