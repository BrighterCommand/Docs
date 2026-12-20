# Spec 019: Teaching Brighter — Blog and Video Series — Design

**Created:** 2026-12-07
**Status:** **APPROVED 2026-12-07** — `.design-approved`. Reviewed against the `/spec:review` checklist; seven findings, all applied (§15); DQ1–DQ3 ruled. Thirteen episodes in two arcs,
each followed by a comparison (§4.1). Implementation waits for Ian's docs work, Darker V5 (Docs #222)
and the Sweeper/Archiver changes; design, review and tasks do not (§8)

> Derived on **2026-12-07** on branch `spec/019-teaching-brighter-series` (from Docs `master` at
> `9c23145`), `../Brighter` at `db2f5abf6`, `../Darker` at `1cfe835`. Every figure carries the
> command that produced it; the six probes in §2 carry their method, controls and output.

**Subject: process** (requirements, subject line). What that makes N/A here:

- **SUMMARY.md changes — N/A** (§11). Nothing under `contents/` is created or moved
- **Page banner, opening sentence, `description:` front matter and heading qualification — N/A.**
  `CLAUDE.md` § *Page Conventions* governs pages GitBook publishes, and `pagelint` walks only
  `contents/` plus `README.md` (`tools/pagelint.py:138-146`). Nothing in `series/` is published by
  GitBook. In their place, every file in `series/` has a **contract** (§4): the fields, markers and
  shapes the commands write and `episodecheck` reads. A contract is to an episode file what a banner
  is to a page: what makes it checkable
- **Redirects — N/A.** No page moves

---

## 1. The requirements, re-verified

Each deliverable re-read against what the probes found and what Ian ruled on 2026-12-07. Ten
deltas: one already done, four that changed shape, three that grew, one defect against approved text
(since ruled), and one new dependency.

| # | Requirement said | Measured | Delta |
|---|---|---|---|
| Δ1 | §4: Wolverine's core licence *"not yet verified"* | **MIT**. `curl -s https://raw.githubusercontent.com/JasperFx/wolverine/main/LICENSE \| head -1` → `The MIT License (MIT)`. Current releases: MediatR **15.0.0**, MassTransit **9.3.0**, WolverineFx **6.67.1** (NuGet flat-container index, stable only) | **Already done.** Recorded in `SeriesPlan.md`'s claims register (§4.1) with source and date. CritterWatch, the add-on, stays BSL, and an aside that mentions it says so |
| Δ2 | P0-4: *"reuse a Brighter sample"* first | `samples/CommandProcessor/HelloWorld/HelloWorld.csproj` builds with **`ProjectReference`** into `../Brighter/src`. Under `CLAUDE.md` § *Compiling an example*, that is code nobody can install | **Changed shape.** "Reuse" means **copy the sample's or the tutorial page's code and re-pin it to `PackageReference` 10.8.2** in the episode's `code/`. A Brighter samples PR is needed only when an episode's code would be useful beyond the episode — not for the pilot |
| Δ3 | P0-4: the pilot's code source | Episode 1 is now command **and** event **and** query (Δ8). No docs page or sample shows all three together. Probe 5 builds them in one app against Brighter 10.8.2 and **Darker 5.0.0** and runs them; probe 1 shows the tutorial's command code does the same | **Changed shape.** The pilot's code is **new**, in its own `code/`, seeded from probe 5 (Appendix A). Its command half matches `TutorialFirstCommand.md`, so the episode and the docs teach the same first step |
| Δ4 | §3 order: outline → agreed → **slides → code** | A slide that shows code needs the code to be final first; otherwise AC5 fails on the deck the moment the code changes | **Changed shape.** The order is **outline → agreed → code → slides → clips → script and post → check**. AC3a (slides only after the outline is agreed) is unaffected |
| Δ5 | P0-3 lists six commands; code has no command | Building, pinning, running and controlling the code is a step with its own refusals (§5.3) | **Grew.** A seventh command, **`/series:code`** (D3c) |
| Δ6 | D7: `slides.pptx` drafted from the outline | A deck generated straight into `.pptx` cannot be diffed or reviewed, and regenerating it would overwrite Ian's edits (Q13) | **Grew.** A committed **`slides.md`** (the slide spec) is rendered to `slides.pptx` by a new **`tools/makedeck.py`** (D8a). `slides.md` is reviewable text; the `.pptx` is Ian's once edited |
| Δ7 | AC6: AI-tell scan reports **0** hits | Ian's own corpus hits the candidate list at **0.0–0.6 per 1,000 words** (probe 2): *"it's worth noting"* ×2, *"empowering"* ×2, *"leverage"*. A 2,000-word script in his voice would be expected to carry about one | **Defect against approved text, ruled.** Ian amended AC6 to a threshold (DQ1); requirements R8 records it |
| Δ10 | Nothing said how a new machine gets the tools | Ian: *"let's add tool dependencies to AGENTS.md and a check for them, with advice on how to install, in case this runs on a new machine"* | **Grew, and delivered early.** `AGENTS.md` and `tools/depcheck.py` (§6.3), built during this review; every `/series:*` command runs `depcheck --for <itself>` first |
| Δ8 | §7.1's eleven candidates; P1-1 *"episodes 2–5, completing the tutorial ladder"*; P2-1/P2-2; Q4 *"two dedicated episodes late"* | **Ruled 2026-12-07**: in-process (1–4), *Coming from MediatR* (5), messaging (6–12) with Kafka at 7 — *"RMQ as an example of a queue and Kafka as an example of a stream"* — and *Coming from MassTransit or Wolverine* (13) | **Changed shape.** §4.1 carries the thirteen. The approved words are left standing and mapped in §12 |
| Δ9 | P0 starts once requirements and design are approved | Ian: *"I will complete the docs work, Darker and the Sweeper/Archiver changes, before tackling the plan, but that doesn't stop us mapping it out"* | **New dependency.** Implementation starts after Docs #222 and the Sweeper/Archiver docs work have closed, so episodes link to docs that describe Darker V5 and the current sweeper. Design, review and tasks proceed now |

**Carried forward and re-derived:** Brighter **10.8.2** (`grep -m1 'Paramore.Brighter"'
tools/blockcheck/refs/refs.csproj`); `TutorialFirstCommand.md` **3** C# blocks
(`python3 tools/blockcheck.py --list | grep -c TutorialFirstCommand`); Ian's live rate **≈170 wpm**
(§2 of the requirements, Q6); the written corpus is **5** posts, **24,326** words — the write.as
API reports `total_posts: 5`, which closes the requirements' *"treat 5 as a floor"*
(`curl -s https://write.as/api/collections/ian-cooper/posts`, word counts per post in probe 2).

---

## 2. Probes — run before approval

Six facts the design rests on, each measured with a two-way control. Scratch files lived in the
session scratchpad and are not committed; each probe is re-runnable from what is written here.

### Probe 1 — the pilot's code builds against the released packages and runs

- **Method.** `dotnet new console -n HelloWorld -f net9.0`; add `Paramore.Brighter` 10.8.2,
  `Paramore.Brighter.Extensions.DependencyInjection` 10.8.2, `Microsoft.Extensions.Hosting` 9.0.0,
  exactly as `TutorialFirstCommand.md:45-49` says; write blocks 1–3 with
  `python3 tools/blockcheck.py --show contents/TutorialFirstCommand.md N 2>/dev/null`; `dotnet run`
- **Output.** Builds; prints the `RequestLoggingHandler` pipeline lines, then `Hello Ian`
- **Control.** Remove the handler's `Console.WriteLine`: `grep -c "Hello Ian"` → **0**. Restore it →
  **1**
- **Instrument defect found on the way.** `--show` writes its header to **stderr**, so a first
  attempt that stripped a header line with `tail -n +2` deleted each block's `using` and failed with
  `CS0246`. The page was fine. `/series:code` extracts with `2>/dev/null` and never trims

### Probe 2 — the AI-tell list separates Ian from AI prose

- **Method.** A candidate list (25 words, 17 phrases; it becomes `VoiceGuide.md`'s list, §4.2) and an
  em-dash count, per 1,000 words, over Ian's five posts (write.as API, markdown bodies) and his two
  talk transcripts
- **Known-present control.** A 242-word Brighter introduction written in default AI register. It is
  synthetic and exaggerated, so it proves the instrument fires, not that real drafts look like it
- **Output.**

  | Corpus | Words | Hits / 1k | Em-dashes / 1k |
  |---|---|---|---|
  | 5 posts | 24,326 | **0.0–0.6** | 0.0–1.8 |
  | 2 talks | 21,064 | **0.1–0.3** | 0.2 |
  | AI control | 242 | **152.9** | **12.4** |

- **Reading.** Separation is two orders of magnitude, so the list is worth having. But Ian is not at
  zero, and the talks — 2017 and 2024, unambiguously his own speech — are the cleanest baseline.
  That is Δ7, and DQ1's threshold

### Probe 3 — code survives a round trip through `.pptx`

- **Method.** `python-pptx` 1.0.2 writes `TutorialFirstCommand.md` block 2 to a slide, one paragraph
  per line, Menlo 14 pt; read back and joined with `\n`
- **Output.** Byte-identical round trip: **True**. Contained in the project's
  `GreetingCommandHandler.cs`: **True**
- **Control.** One character changed (`Hello {` → `Hallo {`): contained → **False**
- **Limit.** Code Ian pastes by hand returns line breaks as `\x0b` inside one paragraph, and
  PowerPoint's AutoCorrect can curl quotes. `episodecheck` normalises `\x0b` and reports curled quotes
  as a defect rather than forgiving them (§6)

### Probe 4 — a generated clip is legible and its length is measurable

- **Method.** A VHS tape at 1920×1080, FontSize 26, TypingSpeed 60 ms: `cat GreetingCommandHandler.cs`,
  pause 5 s, `dotnet run --no-build`, pause 6 s. Setup (`cd`, `clear`) inside `Hide`
- **Output.** Renders; `ffprobe -show_entries format=duration` → **13.64 s**. The final frame shows
  the whole handler and the run output, readable at full size (inspected by eye)
- **Found on the way.** VHS rejects an unquoted absolute `Output` path (`Invalid command: private`).
  Tape rule: every path quoted, and relative to the episode directory (§4.6)
- **Limit.** Monochrome: `bat` is not installed (`which bat` finds nothing). DQ3

### Probe 5 — command, event and query together, on the released packages

- **Method.** A `net9.0` console app with `Paramore.Brighter` and
  `Paramore.Brighter.Extensions.DependencyInjection` 10.8.2, `Paramore.Darker` and
  `Paramore.Darker.Extensions.DependencyInjection` 5.0.0, `Microsoft.Extensions.Hosting` 9.0.0. An
  `AddGreeting` command whose handler stores the name and `Publish`es `GreetingAdded`; two event
  handlers; a `GetGreetings` query through Darker. Source in Appendix A
- **Output.** One `Send` prints `Logged: Ian`, `Welcome, Ian`, then the query's `Hello Ian`
- **Control.** Remove `WelcomeGreetingAdded`: counts 1 / **0** / 1 — only that handler's line goes.
  Restored: 1. So the run proves an event reaches *every* handler, which is the point episode 1 makes
- **Found on the way.** The first attempt added no packages: in `zsh`, `set -- $pkg` does not split
  an unquoted variable, so `dotnet add package` got one malformed argument, and a `grep` filter hid
  the error. **`/series:code` checks the `.csproj` for every pin after adding them**, rather than
  trusting the command's exit

### Probe 6 — episode 3's streaming API is in the released Darker 5.0.0

- **Method.** In probe 5's project, a `StreamGreetings : IStreamQuery<string>`, a handler implementing
  `IStreamQueryHandler<StreamGreetings, string>` whose `ExecuteAsync` yields
  `IAsyncEnumerable<string>`, and a call to `IQueryProcessor.ExecuteStream(…)`; `dotnet build`
- **Output.** `Build succeeded` against `Paramore.Darker` 5.0.0 from NuGet
- **Control.** The call misspelt `ExecuteStreamX`: the build fails with `CS1061`
- **Found on the way.** The 5.0.0 package ships no XML documentation, so a `grep` of its docs for
  the API returns **0** whether the API exists or not. Compiling is the instrument; the docs grep is
  not one

### Measured later, and how

**Ian's narration rate** is the one number the design cannot measure now. The pilot measures it:
narration words in the recorded `script.md` ÷ the recording's length by `ffprobe`. It replaces the
assumed 140 in `VoiceGuide.md`'s `wpm` marker (§4.2), and AC4 is re-run against it.

---

## 3. File tree

```text
.gitignore                                  + series/episodes/*/clips/*.mp4
                                            + series/episodes/*/ramble.*     (DQ2; never .md)
.claude/commands/series/
├── brief.md        /series:brief  <ep>     episode line → brief.md (the outline)
├── code.md         /series:code   <ep>     agreed outline → code/, built, run, controlled
├── slides.md       /series:slides <ep>     agreed outline + code → slides.md → slides.pptx
├── clips.md        /series:clips  <ep>     agreed outline + code → clips/*.tape → MP4 + durations
├── script.md       /series:script <ep>     outline + slides + durations → script.md
├── post.md         /series:post   <ep>     outline + code → post.md
└── check.md        /series:check  <ep>     runs episodecheck; reports
series/
├── SeriesPlan.md                           D1  episode table, where-next graph, claims register
├── VoiceGuide.md                           D2  voice rules with citations, AI-tell list, wpm
├── voice/                                  D7a gitignored transcripts (Q14), local only
└── episodes/
    └── 01-first-cqrs/                      D7  the pilot
        ├── brief.md                        the outline, with machine-read front matter
        ├── .outline-agreed                 Ian's agreement: date + sha256 of brief.md
        ├── code/Greetings/                 net9.0 console; Brighter 10.8.2, Darker 5.0.0
        ├── slides.md                       slide spec — rendered by tools/makedeck.py
        ├── slides.pptx                     Ian's once edited (Q13)
        ├── .slides-generated               sha256 of the deck makedeck last wrote
        ├── clips/
        │   ├── *.tape                      committed
        │   ├── *.mp4                       gitignored, regenerated
        │   └── durations.tsv               name, seconds, sha256 of the tape
        ├── script.md                       spoken; beats keyed to slides and clips
        └── post.md                         written; for write.as
AGENTS.md                                   D11 tool dependencies, for a new machine (delivered)
tools/
├── depcheck.py                             D12 installed? with install advice (§6.3, delivered)
├── episodecheck.py                         D8  the instrument (§6)
└── makedeck.py                             D8a slides.md → slides.pptx (§6.2)
```

**`tools/` stays standalone.** Neither new tool imports `pagelint`, `blockcheck` or `linkcheck`;
`episodecheck` calls `python3 tools/urlmap.py` as a subprocess and reads its output. Neither is added
to `tools/README.md`'s gate table or to CI in this spec. That keeps this branch clear of the Darker
V5 work (Docs #222), which is changing the gates' own files.

---

## 4. File contracts

### 4.1 `series/SeriesPlan.md` — D1, Reference

**Purpose.** The one place that says what the series is: which episodes, in what order, for which
goal, and what each points on to. **About 150 lines.**

| Section | Contents |
|---|---|
| `## Series Episodes` | One table row per episode: `#`, slug, working title, goal(s), mode, prerequisites (episode numbers), next (episode numbers or docs paths), status (`planned` · `outline` · `agreed` · `drafted` · `recorded` · `published`), published URL |
| `## Series Where-Next Graph` | The `next` column as a list, so a reader sees the paths through the series at a glance |
| `## Competitor Claims Register` | Every competitor fact any episode relies on: claim, source URL, checked-on date, version. Seeded with Δ1 and the requirements' §4 facts. A brief's claims table copies rows from here, so a fact is checked once and re-checked in one place |
| `## Series Plan Rulings` | Episodes added, removed or reordered, with the ruling — AC1's *"or a recorded ruling removing it"* |

**Seed content — option A with Kafka at 7, ruled 2026-12-07:**

| # | Slug | Working title | Goal | Mode | Prereq | Next | Draws on |
|---|---|---|---|---|---|---|---|
| 1 | first-cqrs | First command, first query, first event: CQRS in 15 minutes | 1 | Tutorial | — | 2, 6 | `TutorialFirstCommand.md`, `DispatchingARequest.md`, `ImplementAQueryHandler.md`, `CQRSWithBrighterAndDarker.md` |
| 2 | pipeline | The pipeline: resilience and validation, Brighter and Darker | 1, 2 | Tutorial | 1 | 3 | `BuildingAPipeline.md`, `PolicyRetryAndCircuitBreaker.md`, `RequestValidation.md`, `QueryPipelinePolicies.md`, `QueryObjectValidation.md` |
| 3 | lifetime-efcore | Lifetime, scope and EF Core, with streaming queries | 2 | Tutorial | 1 | 4 | Darker's README § *Lifetime and scope rules*, `EFCoreQueryIntegration.md`, `DarkerConfigurationReference.md`. **Docs gap:** no Brighter page on handler lifetime and scope — `grep -rlE 'HandlerLifetime\|ServiceLifetime\.Scoped\|CreateScope' contents/` finds 8 pages, none about it |
| 4 | agreement-dispatcher | The Agreement Dispatcher | 2 | Explanation | 1 | 5 | `AgreementDispatcher.md` |
| 5 | from-mediatr | Coming from MediatR | 3 | How-to | — | 1, 6 | MediatR 15.0.0's own docs; the claims register |
| 6 | first-message | Your first message: sending and receiving over RabbitMQ, a queue | 1 | Tutorial | 1 | 7 | `TutorialFirstMessage.md` (sender and receiver, both processes), `../Brighter/samples/Tutorials/02-FirstMessage`, `ImplementingExternalBus.md`, `MessageMappers.md`, `Routing.md`, `RabbitMQConfiguration.md` |
| 7 | kafka | Kafka: a stream, not a queue | 1, 2 | Tutorial | 6 | 8 | `TutorialStreamingWithKafka.md` and its compiled sample `../Brighter/samples/Tutorials/04-Kafka`, `KafkaConfiguration.md`; Ian's *Kafka for .NET Developers* talk, already in the voice corpus |
| 8 | receiving | Receiving in depth: the Dispatcher, Reactor and Proactor | 2 | Explanation | 7 | 9, 10 | `ReactorAndProactor.md`, `DispatcherConfigurationReference.md` |
| 9 | failure | When handling fails: requeue with delay, reject, don't-ack | 2 | How-to | 8 | 10 | `HandlerFailure.md` |
| 10 | outbox-inbox | Outbox and Inbox | 1, 2 | Tutorial | 8 | 11 | `TutorialDurableOutbox.md`, `OutboxPattern.md`, `BrighterInboxSupport.md` |
| 11 | running-it | Running it: sweeper, archiver, health checks, deployment | 2 | How-to | 10 | 12 | `OutboxArchiver.md`, `SweeperCircuitBreaking.md`, `HealthChecks.md` — **after Ian's Sweeper/Archiver docs work.** **Docs gap:** no deployment page — `grep -rliE '^#+ .*deploy' contents/` finds 3 pages, none about deploying |
| 12 | observability | Observability | 2 | How-to | 8 | 13 | `Telemetry.md`, `ConfiguringOpenTelemetry.md` |
| 13 | from-masstransit-wolverine | Coming from MassTransit or Wolverine | 3 | How-to | — | 6, 10 | MassTransit 9.3.0's and WolverineFx 6.67.1's own docs; the claims register |

The two comparison episodes have no prerequisite and point *into* the arcs: a reader coming from
another framework starts at their comparison and is sent on from there. **Option A's trade**, ruled
by Ian over separate MassTransit and Wolverine episodes: those two audiences share the messaging
vocabulary episodes 6–12 build, so one comparison serves both without repeating itself, and the
failure and production episodes keep room to breathe.

**Queue, then stream.** Episode 6 sends and receives over RabbitMQ as *the* example of a queue — two
processes, as `TutorialFirstMessage.md` builds them. Episode 7 swaps the transport for Kafka as *the*
example of a stream — partitions, consumer groups, per-key ordering, offsets — and names the Reactor
in a sentence, pointing on to 8. The pairing is the tutorial ladder's own: rung 4 is written as a
delta from rung 2, so the contrast is already in compiled code. Episode 8 then goes deeper on what
both transports share: the Dispatcher, and the Reactor/Proactor choice (DQ6).

**The two docs gaps are recorded, not fixed here** (requirements §8). Episodes 3 and 11 are
researched from source, and what they find goes to a docs bugfix — which is how this series feeds
back into the docs it depends on.

**Machine-read:** the episodes table, by `episodecheck --plan` (§6) — every row has goal, mode and
at least one `next`. That the graph makes sense is AC1's reading, Ian's.

### 4.2 `series/VoiceGuide.md` — D2, Reference

**Purpose.** What makes a draft sound like Ian, stated as rules, each with a cited example. Every
drafting command loads it. **About 250 lines.**

| Section | Contents |
|---|---|
| `## Voice Guide Sources` | The five posts (URL each), the two talks (URL each). Citations elsewhere are `[post-slug]` or `[talk: mm:ss]`, short, and link to the source — never long passages (Q14) |
| `## Spoken Register` | From the talks: signposting (*"I will signpost most of what you need to know"*), audience questions, *"sort of"*, *"okay"*, asides; what fillers the **script keeps** (some — it is speech) and what it drops (*"uh"*, *"um"*) |
| `## Written Register` | From the posts: short declarative claims, then longer clause-heavy explanation; one-line paragraphs for emphasis; an aphoristic close; *"Right?"*; prose before code, little after |
| `## How Ian Introduces Code` | From the *Darker* post: one or two sentences of why, then the block, then move on |
| `## Openings and Closings` | Posts open with a definition or the problem, not a hook; close with the argument restated, then a call to try it |
| `## British Spelling` | `-ise`, `-our`, `modelling`, `judgement`, `licence` (noun) / `license` (verb) |
| `## Terminology` | Defers to `contents/Glossary.md`; the *Dispatcher* rule |
| `## AI Tells` | The list from probe 2, between `<!-- ai-tells:start -->` and `<!-- ai-tells:end -->`, one regex per line. The **single source** `episodecheck --voice` reads. Plus the thresholds DQ1 rules |
| `## Narration Rate` | `<!-- wpm: 140 (assumed) -->` — the single source `--runtime` reads; the pilot rewrites it as `(measured YYYY-MM-DD)` |
| `## Voice Guide Corrections` | Ian's edits to drafts, each as *wrote → Ian changed it to*, newest first. AC11's evidence, and the guide's best rules |

### 4.3 `brief.md` — the outline

YAML front matter is what the tools read. The body is what Ian agrees.

```yaml
---
episode: 1
slug: first-cqrs
title: "First command, first query, first event"
goals: [1]
mode: Tutorial
prerequisites: []
next: [2, 6]
brighter: "10.8.2"
darker: "5.0.0"
code:
  project: code/Greetings
  derived_from: "probe 5 (design Appendix A); command half as contents/TutorialFirstCommand.md"
  run: "dotnet run --project code/Greetings"
  expect: ["Logged: Ian", "Welcome, Ian", "Hello Ian"]
  control: {file: "code/Greetings/Greetings.cs",
            find: 'Console.WriteLine($"Welcome, {@event.Name}");', replace: "",
            vanishes: ["Welcome, Ian"]}
claims: []
---
```

Body sections: **Concepts** (the list AC10 reads against), **Slide Sequence** (one line per slide,
marking which slides play a clip), **Demo Beats** (what each clip shows), **Competitor Aside**,
**Where Next**. The `control` is executable: `/series:check` applies it to a temporary copy and expects
the `vanishes` lines to go **and every other `expect` line to stay** — probe 5's two-way control,
written down so it runs every time. Without `vanishes`, every `expect` line must go.

### 4.4 `slides.md` — the slide spec

One `## [S<n>] <title>` per slide; under it, bullets, and code as a fenced block **copied from
`code/`**. A clip slide carries `clip: <name>`. `tools/makedeck.py` renders it; code boxes are named
`code:<n>` so they can be found again in a deck Ian has edited.

### 4.5 `script.md` — spoken

```text
## [S1] Why commands?
Narration — counted.
> On screen: the title slide. (Stage direction — not counted.)

## [C1 handler-and-run]
Narration over the clip — counted, and timed against the clip's length.
```

Every beat names a slide (`S<n>`) or a clip (`C<n> <name>`) from `slides.md`. Narration is all
non-blank lines outside headings, blockquotes and fences.

### 4.6 `clips/` — tapes, rendered MP4s, durations

- **Tape rules**, from probe 4: paths quoted and relative to the episode directory; setup inside
  `Hide`/`Show`; 1920×1080, FontSize ≥ 24
- **Code on screen comes only from `code/`**: shown by `cat <file under code/>`, never typed in as
  text. A `Type` line that is not a shell command must be contained in `code/`. That is AC5b's
  containment rule made checkable
- **`durations.tsv`**: `name`, `seconds` (by `ffprobe`), `sha256` of the tape at render time. A tape
  whose hash no longer matches its row is a **stale clip**, which fails `--runtime`. MP4s are
  gitignored (Q13), so this file is what a fresh clone has instead

### 4.7 `post.md` — written, for write.as

Markdown as write.as renders it. First line after the title: *"Written for Brighter 10.8."* Ends
with `## Where Next`, which links to a published docs page by its **GitBook URL** (validated
against `urlmap`), names the next episode, and links to it once `SeriesPlan.md` has its URL.
`/contents/…` paths are refused: they are links that work in this repository and nowhere a reader
of the post can follow.

### 4.8 `code/` — functioning code

A `net9.0` console project per episode, `PackageReference` pins copied from the tutorial page the
code derives from (10.8.2 for the pilot) — copied, not shared with `refs.csproj`, which the Darker
V5 work will change. `bin/` and `obj/` are already ignored (`.gitignore:12-13`).

---

## 5. The commands

Each is a `.claude/commands/series/<name>.md` with the frontmatter shape of
`.claude/commands/spec/*.md` (`allowed-tools`, `description`), takes an episode number, and resolves
the directory from `SeriesPlan.md`. **Every one starts by `cd`-ing to
`git rev-parse --show-toplevel`**, because of the friction ledger's `cd` failure, **then runs
`python3 tools/depcheck.py --for <its name>`** and stops on exit 1, printing the install advice.
Each ends by naming the next command.

| Command | Reads | Writes | Refuses when |
|---|---|---|---|
| **5.1 `brief`** | `SeriesPlan.md` row, its source pages, `VoiceGuide.md` (slide titles are on screen), the claims register | `brief.md`; status → `outline` | an `.outline-agreed` exists (re-agreeing is Ian's act, not a regeneration) |
| **5.2 agreeing** | — | `.outline-agreed`: date + sha256 of `brief.md` | not a command: Ian says the outline is agreed, as he approves a spec phase. Every later command **checks the hash**, and an outline edited after agreement sends it back to Ian |
| **5.3 `code`** | `brief.md`, the source page's blocks (`blockcheck --show … 2>/dev/null`) | `code/`; builds, runs, applies the control | no agreement, or the control does not change the output: an instrument that cannot fail |
| **5.4 `slides`** | `brief.md`, `code/`, `VoiceGuide.md` | `slides.md` → `tools/makedeck.py` → `slides.pptx` + `.slides-generated` | no agreement; **or the deck's sha256 differs from `.slides-generated`** — Ian has edited it, so the new render goes to `slides.draft-<date>.pptx` (Q13) |
| **5.5 `clips`** | `brief.md` demo beats, `code/` | `clips/*.tape`, renders with `vhs`, writes `durations.tsv` | no agreement; a tape that shows code not in `code/` |
| **5.6 `script`** | `brief.md`, `slides.md`, `durations.tsv`, `VoiceGuide.md` (spoken register) | `script.md` | no agreement. `--from-ramble <file>` drafts from Ian's transcribed ramble instead (Q2's second route) |
| **5.7 `post`** | `brief.md`, `code/`, `VoiceGuide.md` (written register), `urlmap` | `post.md`; status → `drafted` | no agreement |
| **5.8 `check`** | everything | a report; nothing else | — runs `python3 tools/episodecheck.py <ep>`, all checks, and prints them |

`script` and `post` both draft from the outline and never from each other (requirements §9).

---

## 6. The tools

### 6.1 `tools/episodecheck.py` — D8

```bash
python3 tools/episodecheck.py series/episodes/01-first-cqrs            # every check
python3 tools/episodecheck.py series/episodes/01-first-cqrs --runtime  # one
python3 tools/episodecheck.py --plan                                      # SeriesPlan.md only
```

Exit 1 on any error, 0 clean, **2 when nothing was checked** (no episode, no `dotnet` for `--run`,
an unreadable deck) — `tools/README.md`'s contract, so exit 2 is never read as a pass.

| Check | AC | Reads | Fails when |
|---|---|---|---|
| `--brief` | — | front matter | a required field is missing; the agreement hash mismatches |
| `--plan` | AC1 (columns) | `SeriesPlan.md` | a row lacks goal, mode or `next` |
| `--runtime` | AC4 | `script.md`, `durations.tsv`, `wpm`; an MP4 where present | Σ max(words ÷ wpm, clip) > 900 s; a beat names an unknown slide or clip; a tape's hash differs from its row (stale); a present MP4's `ffprobe` length differs from its row. Clip lengths come from `durations.tsv`, so a fresh clone without MP4s is still checked. Prints the wpm and whether it is *assumed* or *measured* |
| `--fences` | AC5, AC5b | C# fences in `post.md`, `script.md`, `slides.md`; `code:*` and monospace text frames in `slides.pptx`; `Type` lines and `cat` targets in tapes | a block's lines are not a contiguous run of lines in some file under `code/`, after normalising `\x0b` and trailing whitespace. Curled quotes in a code frame are their own error |
| `--run` | AC5, AC5a | `code` in front matter | build fails; any `expect` line is absent; **under the control, a `vanishes` line survives or another `expect` line goes** |
| `--voice` | AC6 | `post.md`, `script.md` narration; the `ai-tells` block | per DQ1. Every hit is printed, always, with its line |
| `--claims` | AC7 (presence) | `claims`; the register | a claim has no register row, or its row lacks source, date or version |
| `--next` | AC9 | `post.md` `## Where Next` | no link that is a GitBook URL `urlmap` knows, or a published episode URL from the plan; any `/contents/` link |

**Red-proofs, one per check**, each a two-way control the tasks phase builds: a fixture episode that
passes, and for each check a copy with one planted defect that it must report. The `--fences`
control is probe 3's one-character change; `--run`'s is probe 5's removed event handler; `--voice`'s
is probe 2's control text.

### 6.2 `tools/makedeck.py` — D8a

`python3 tools/makedeck.py series/episodes/01-first-cqrs` → `slides.pptx`. 16:9, a plain theme,
titles from `## [S<n>]`, bullets, code in Menlo one paragraph per line (probe 3's verbatim form) in
shapes named `code:<n>`, and a placeholder with the clip's name on clip slides, for Ian to swap for
the video. Writes `.slides-generated`. Deterministic: the same `slides.md` gives the same text, so a
re-render can be compared.

### 6.3 `tools/depcheck.py` and `AGENTS.md` — D12, D11, delivered during the design review

`python3 tools/depcheck.py [--for gates|series|<command>|--list]`. Twelve dependencies, each
**required** by some targets and **optional** for others, each with a probe and an install command:
Python ≥ 3.9, .NET SDK ≥ 9, the .NET 9 runtime (a newer SDK builds `net9.0` but cannot run it),
`python-pptx`, `vhs` ≥ 2.0, `ffmpeg`, `ffprobe`, `bat`, `whisper-cli`, a whisper model,
`yt-dlp`, `gh`. Exit 1 when a required one is missing, 0 otherwise, 2 on bad arguments.
`AGENTS.md` carries the same table for a reader and says to change both together.

**Red-proof, run 2026-12-07.** `--for clips` with everything installed: exit **0**. The same with
`PATH` narrowed to `/usr/bin:/bin` and the Python directory: exit **1**, **3** `MISSING`
(`vhs`, `ffmpeg`, `ffprobe`), each with its install line. With
`WHISPER_MODEL=/nonexistent/ggml.bin`, `--for script-ramble` exits **1** and prints the download
and a pointer to `AGENTS.md` § *Installing a Whisper Model*; with the model installed it exits
**0**. `--for nope`: exit **2**, *"nothing was checked"*.

**The whisper model is the one dependency Homebrew cannot install**, so `AGENTS.md` carries a
section for it: download, confirm with `depcheck`, test on a recording, and choosing `small.en`
over `base.en` via `$WHISPER_MODEL`. Both model URLs were checked live (HTTP 200).

---

## 7. The pilot — episode 1, *First command, first query, first event*

Not the outline — `/series:brief` writes that and Ian agrees it. This is enough for the tasks
phase to size it, and for the review to object to the shape now rather than later.

- **Mode** Tutorial · **Goal** 1 · **Next** 2 (the pipeline), 6 (your first message)
- **Code** new, seeded from probe 5 (Appendix A); expect `Logged: Ian`, `Welcome, Ian`,
  `Hello Ian`; control: remove one event handler, and its line goes
- **Concepts**: a command is an instruction with exactly one handler; an event is a fact with any
  number of handlers, zero included; a query asks and changes nothing, and Darker answers it; the
  command processor and query processor find the handlers; that split *is* CQRS, at its smallest
  (`BasicConcepts.md`, `CQRSWithBrighterAndDarker.md`)
- **Shape against Q5** — code inside three minutes:

  | Time | Beat |
  |---|---|
  | 0:00–1:00 | One problem: code that changes things and code that asks questions, tangled together |
  | 1:00–3:30 | **C1**: a command and its handler, run — the name is stored |
  | 3:30–6:30 | **C2**: an event, two handlers, both fire; then remove one — the control, shown on screen |
  | 6:30–9:00 | **C3**: a query through Darker — `Hello Ian` |
  | 9:00–11:30 | Why separate them: Command Query Separation, and where it leads |
  | 11:30–12:45 | The wiring: `AddBrighter().AutoFromAssemblies()`, `AddDarker().AddHandlersFromAssemblies(…)` |
  | 12:45–13:30 | One line for MediatR users — *"episode 5 is for you"* — and where next |

  ≈ 13:30 at 140 wpm ≈ **1,900 words**, with 1:30 of margin; three clips of roughly probe 4's
  14 s each, talked over
- **Two routes (Q2)**: route A, `/series:script` drafts and Ian edits; route B, Ian rambles through
  the agreed outline, the ramble is transcribed (DQ2), and `/series:script --from-ramble` tidies it.
  Compared by the number of edits Ian then makes, recorded in `VoiceGuide.md`

### 7.1 The API this episode prints — verified

Probes 1 and 5 compiled and ran every one of these against the **released** packages, which is
stronger than a source grep. **All live.**

- **Brighter 10.8.2**: `Command`, `Event`, `Id.Random()`, `RequestHandler<T>`, `Handle`, `Send`,
  `Publish`, `IAmACommandProcessor`, `AddBrighter()`, `AutoFromAssemblies()`, `RequestLogging`,
  `HandlerTiming.Before`
- **Darker 5.0.0**: `IQuery<TResult>`, `QueryHandler<TQuery, TResult>`, `Execute`, `IQueryProcessor`,
  `AddDarker()`, `AddHandlersFromAssemblies(…)`

For the reader who greps rather than builds:

```bash
git -C ../Brighter grep -n 'void Publish<TRequest>' -- src/Paramore.Brighter/IAmACommandProcessor.cs
# src/Paramore.Brighter/IAmACommandProcessor.cs:136  — live, on the interface the episode resolves
```

The implementation names its type parameter `T`, not `TRequest`
(`CommandProcessor.cs:474`). A grep for the interface's spelling against the implementation finds
nothing, and that zero is about the pattern, not the API.

**Episode 3's streaming API, verified now so the plan does not promise a missing feature:**
`IAsyncEnumerable<TResult> ExecuteStream<TResult>(IStreamQuery<TResult> …)`
(`git -C ../Darker grep -n ExecuteStream -- src/Paramore.Darker/IQueryProcessor.cs` → line 17) and
`IStreamQueryHandler<in TQuery, TResult>` (`src/Paramore.Darker/IStreamQueryHandler.cs:9`), both
**compiled against the released 5.0.0** by probe 6.

## 8. Phases

The tasks phase owns the detail; this is the shape it should take, **one PR per phase**.

**Phase 0 is a gate, not work (Δ9):** implementation starts when Docs #222 (Darker V5) and Ian's
Sweeper/Archiver docs work have merged. The tasks phase can be written and approved before then.

| Phase | Delivers | Ends with |
|---|---|---|
| 1 | `SeriesPlan.md`, `VoiceGuide.md` (draft, cited), `.gitignore` lines | Ian reads the voice guide (AC2) |
| 2 | `tools/episodecheck.py` and `tools/makedeck.py`, with fixtures and red-proofs | every check fails its planted defect and passes its fixture |
| 3 | The seven commands | AC3's loop prints nothing |
| 4 | Pilot: `/series:brief`, **stop for Ian's agreement** | `.outline-agreed` |
| 5 | Pilot: code → slides → clips → script (both routes) → post → check | `episodecheck` clean |
| 6 | Ian edits, reads, records; the measured wpm and his edits go into `VoiceGuide.md`; commands revised from the friction ledger | AC8, AC11 |
| 7 | Acceptance walk | `.accepted` |

Episodes 2–13 run through the commands after phase 7, without a spec each (Q8). §12 maps them onto the requirements' P1 and P2.

---

## 9. Gate movement predicted

`tools/README.md` has each gate's expected figure; these are the movements, by cause.

| Gate | Walks | Movement | Cause |
|---|---|---|---|
| `linkcheck` | every `.md` on disk except under `.git`, `.github`, `.claude`, `.repomix`, `spec`, `node_modules` (`tools/linkcheck.py:52,108-113`) — **gitignored files included**: it walks the filesystem, not the index | **+1 per `.md` under `series/`**: +2 in phase 1, **+4** in phase 4–5 (`brief`, `slides`, `script`, `post`), so **+6 by the pilot's end**; +4 per later episode. **Plus 1 for `AGENTS.md`, already moved: 170 → 171** during the design review. Broken: 0 | `series/` is inside its walk. The commands, under `.claude/`, are not. **This is a movement the README's row 1 will need**, and its links — relative ones between series files — are checked, which is wanted. Posts' `https://` links are skipped by design (`tools/linkcheck.py:200`) |
| `pagelint` | `contents/` + `README.md` | **none** | no published page touched |
| shape · redirects · `--verify` | `SUMMARY.md`, `.gitbook.yaml`, the live site | **none** | no `SUMMARY.md` change |
| `symbolcheck` | `contents/` (`PAGES_DIR`) | **none** | |
| `versioncheck` | `TUTORIAL_PAGES`, listed | **none** | |
| `optioncheck` | the configuration tables in `contents/` | **none** | |
| `blockcheck` | `pagelint`'s corpus | **none** | episode code is built by `episodecheck --run`, not `blockcheck` |

**`linkcheck` is the trap this section exists for**: nothing published changes, and its count still
moves by six. And because it walks the disk, a gitignored `.md` under `series/` would make the count
differ between a working copy and CI. So every gitignored artefact under `series/` (transcripts,
rambles, rendered clips) is `.txt`, `.mp4` or audio, never `.md`, and `/series:script --from-ramble`
reads `ramble.txt`. The PR for phase 1 updates row 1 of `tools/README.md` with the new count and the
cause, as PR #224 does for bugfix 0004, which must merge first, since both edit that row.

---

## 10. Cross-links and glossary

Posts link to the published docs by GitBook URL; the briefs link to `/contents/` paths so
`linkcheck` checks them. Terms an episode defines on first use come from `contents/Glossary.md`
(*Command*, *Handler*, *Command Processor*, *Dispatcher*, *Pipeline*); an episode never coins a term
the glossary lacks — it records the gap in the friction ledger for a docs bugfix (requirements §8).

## 11. SUMMARY.md changes — N/A

A category error for a process spec. `series/` is not published by GitBook, and P2-3's link from
`GetStarted.md` is a link in an existing page, made after this spec's pilot.

---

## 12. Design defects against approved text

| # | Approved text | Measured | Status |
|---|---|---|---|
| D-AC6 | AC6: *"AI-tell scan reports **0** hits on post and script"* | Ian's own text: 0.0–0.6 hits / 1k (probe 2) | Words left standing; DQ1 proposes the ruling |
| D-SCOPE | P1-1 *"Episodes 2–5, completing the tutorial ladder"*; P2-1 *"Deeper episodes for goal 2 (§7.1, 6–9)"*; P2-2 *"Dedicated comparison episodes (§7.1, 10–11)"* | Ruled 2026-12-07, option A (Δ8) | Words left standing. **Mapping:** P1-1 → episodes 2–5 of §4.1 (the in-process arc and *Coming from MediatR*); P2-1 → episodes 6–12; P2-2 → episode 13. AC1 reads §4.1's thirteen, not §7.1's eleven |
| D-Q4 | Q4 ruling: *"asides early, two dedicated episodes late"* | Ruled 2026-12-07: the MediatR comparison is episode **5**, mid-series; one comparison for MassTransit and Wolverine at 13 | Superseded by the later ruling. Asides survive as one-line pointers to the comparison episode (DQ4) |

## 13. Design questions

1. **DQ1 — AC6's threshold.** *Ruled 2026-12-07:* fail above **1.0 hit per 1,000 words** or **3.0
   em-dashes per 1,000 words**, above Ian's measured maxima (0.6 and 1.8) and far below the control
   (152.9 and 12.4), and print **every** hit regardless. AC6 amended accordingly
2. **DQ2 — route B's transcription.** *Ruled 2026-12-07:* `whisper-cpp`, run locally, so the
   recording never leaves the machine; ramble audio and `ramble.txt` gitignored like the talks.
   Ian installed whisper.cpp 1.9.6 and the `base.en` model; `depcheck --for script-ramble` exits
   0. A new machine is pointed at `AGENTS.md` § *Installing a Whisper Model* by `depcheck` itself
3. **DQ3 — colour in clips.** *Ruled 2026-12-07:* `bat`, installed (0.27.0). Optional in
   `depcheck`: tapes fall back to `cat` when it is absent, so a clip regenerates either way
4. **DQ4 — the MediatR aside in the pilot.** *Resolved by the restructure:* episode 5 is the MediatR
   episode, so episode 1 carries one sentence pointing to it, not an aside. The claims machinery is
   first exercised in episode 5; `--claims` is still red-proofed in phase 2 with a fixture, so it is
   tested before it is needed
5. **DQ5 — Kafka.** *Resolved:* episode 7, the stream beside RabbitMQ's queue (Δ8)
6. **DQ6 — Kafka before receiving.** *Ruled 2026-12-07:* episode 6 sends **and** receives over
   RabbitMQ, as `TutorialFirstMessage.md` does, and episode 8 is *Receiving in depth*. Episode 7
   follows the Kafka tutorial, which consumes (Step 4, *"Consume as a Reactor"*; Steps 5–8, consumer
   groups and offsets), so receiving is met in 6 before Kafka in 7; the Reactor is named in a sentence
   in 7 and explained in 8

## 14. Friction ledger — added at design

- `blockcheck --show` writes its header to stderr. A consumer that trims the first line of its
  stdout silently deletes code (probe 1)
- VHS's tape parser rejects an unquoted absolute path with a misleading error, `Invalid command`
  (probe 4)
- `zsh` does not word-split an unquoted variable, so a loop of `set -- $pkg` lines added no packages,
  and a `grep` filter hid the failure (probe 5)
- Darker 5.0.0 ships no XML docs, so grepping the package for an API is not an instrument (probe 6)

## 15. Review findings — `/spec:review`, 2026-12-07

| # | Finding | Now |
|---|---|---|
| DR1 | Rulings were appended beside superseded text again: the status line; Δ8's *"messaging (6–11)"* after Kafka made it 6–12; Δ7 placed after Δ8 and Δ9; DQ6 carrying both its ruling and *"Depends on Ian"*; §7's *"6 (sending a message)"* | Rewritten to the current position |
| DR2 | The header and §2 said *four* probes; there were five, and the review added a sixth | Six |
| DR3 | `linkcheck` walks the filesystem, gitignored files included, so a gitignored `.md` under `series/`, such as a ramble transcript, would make its count differ between a working copy and CI | Gitignored artefacts under `series/` are never `.md`; `ramble.txt` (§3, §9) |
| DR4 | Episode 3's streaming API was read from the local clone, *"not compiled against 5.0.0"* | Compiled against the released 5.0.0, with a control (probe 6) |
| DR5 | `episodecheck` exited 2 without `ffprobe`, though MP4s are gitignored and a fresh clone has none | Clip lengths come from `durations.tsv`; `ffprobe` only confirms an MP4 that exists |
| DR6 | The phase 1 PR edits `tools/README.md` row 1, as open PR #224 does | Ordering stated: #224 first |
| DR7 | Nothing told a new machine what to install | `AGENTS.md` and `tools/depcheck.py`, red-proofed (§6.3) |

## Appendix A — probe 5's source, the seed for episode 1's `code/`

Not yet the episode's code: `/series:code` writes that from the agreed outline. Kept so that probe 5
is re-runnable, and so the outline can be argued against something that runs.

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using Paramore.Brighter;
using Paramore.Darker;

namespace Greetings;

public sealed class GreetingStore { public List<string> Names { get; } = new(); }

public sealed class AddGreeting(string name) : Command(Id.Random()) { public string Name { get; } = name; }
public sealed class GreetingAdded(string name) : Event(Id.Random()) { public string Name { get; } = name; }
public sealed class GetGreetings : IQuery<IReadOnlyList<string>> { }

public sealed class AddGreetingHandler(GreetingStore store, IAmACommandProcessor commandProcessor) : RequestHandler<AddGreeting>
{
    public override AddGreeting Handle(AddGreeting command)
    {
        store.Names.Add(command.Name);
        commandProcessor.Publish(new GreetingAdded(command.Name));
        return base.Handle(command);
    }
}

public sealed class LogGreetingAdded : RequestHandler<GreetingAdded>
{
    public override GreetingAdded Handle(GreetingAdded @event)
    {
        Console.WriteLine($"Logged: {@event.Name}");
        return base.Handle(@event);
    }
}

public sealed class WelcomeGreetingAdded : RequestHandler<GreetingAdded>
{
    public override GreetingAdded Handle(GreetingAdded @event)
    {
        Console.WriteLine($"Welcome, {@event.Name}");
        return base.Handle(@event);
    }
}

public sealed class GetGreetingsHandler(GreetingStore store) : QueryHandler<GetGreetings, IReadOnlyList<string>>
{
    public override IReadOnlyList<string> Execute(GetGreetings query) => store.Names.Select(n => $"Hello {n}").ToList();
}
```

```csharp
using System;
using Greetings;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Paramore.Brighter;
using Paramore.Brighter.Extensions.DependencyInjection;
using Paramore.Darker;
using Paramore.Darker.Extensions.DependencyInjection;

var builder = Host.CreateApplicationBuilder();
builder.Services.AddSingleton<GreetingStore>();
builder.Services.AddBrighter().AutoFromAssemblies();
builder.Services.AddDarker().AddHandlersFromAssemblies(typeof(GetGreetingsHandler).Assembly);
var host = builder.Build();

var commandProcessor = host.Services.GetRequiredService<IAmACommandProcessor>();
var queryProcessor = host.Services.GetRequiredService<IQueryProcessor>();

commandProcessor.Send(new AddGreeting("Ian"));
foreach (var greeting in queryProcessor.Execute(new GetGreetings()))
    Console.WriteLine(greeting);
```
