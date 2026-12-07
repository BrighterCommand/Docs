# Spec 019: Teaching Brighter — Blog and Video Series — Design

**Created:** 2026-12-07
**Status:** Draft — awaiting `/spec:review`

> Derived on **2026-12-07** on branch `spec/019-teaching-brighter-series` at **`5d45b67`**
> (Docs `master` at `9c23145`), `../Brighter` at `db2f5abf6`. Every figure carries the command
> that produced it; the four probes in §2 carry their method, controls and output.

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

Each deliverable re-read against what the probes found. Seven deltas: one already done, three that
changed shape, two that grew, and one defect against approved text.

| # | Requirement said | Measured | Delta |
|---|---|---|---|
| Δ1 | §4: Wolverine's core licence *"not yet verified"* | **MIT**. `curl -s https://raw.githubusercontent.com/JasperFx/wolverine/main/LICENSE \| head -1` → `The MIT License (MIT)`. Current releases: MediatR **15.0.0**, MassTransit **9.3.0**, WolverineFx **6.67.1** (NuGet flat-container index, stable only) | **Already done.** Recorded in `SeriesPlan.md`'s claims register (§4.1) with source and date. CritterWatch, the add-on, stays BSL, and an aside that mentions it says so |
| Δ2 | P0-4: *"reuse a Brighter sample"* first | `samples/CommandProcessor/HelloWorld/HelloWorld.csproj` builds with **`ProjectReference`** into `../Brighter/src`. Under `CLAUDE.md` § *Compiling an example*, that is code nobody can install | **Changed shape.** "Reuse" means **copy the sample's or the tutorial page's code and re-pin it to `PackageReference` 10.8.2** in the episode's `code/`. A Brighter samples PR is needed only when an episode's code would be useful beyond the episode — not for the pilot |
| Δ3 | P0-4: the pilot's code source | `contents/TutorialFirstCommand.md`'s three blocks, extracted verbatim, **build against 10.8.2 and run** (probe 1). The page was replayed against 10.8.2 by bugfix 0004 (`7f9e083`) | **Changed shape.** The pilot's code is the **tutorial page's code**, not the sample's: it is the one already replayed against the released package, and the episode then teaches exactly what the docs teach |
| Δ4 | §3 order: outline → agreed → **slides → code** | A slide that shows code needs the code to be final first; otherwise AC5 fails on the deck the moment the code changes | **Changed shape.** The order is **outline → agreed → code → slides → clips → script and post → check**. AC3a (slides only after the outline is agreed) is unaffected |
| Δ5 | P0-3 lists six commands; code has no command | Building, pinning, running and controlling the code is a step with its own refusals (§5.3) | **Grew.** A seventh command, **`/series:code`** (D3c) |
| Δ6 | D7: `slides.pptx` drafted from the outline | A deck generated straight into `.pptx` cannot be diffed or reviewed, and regenerating it would overwrite Ian's edits (Q13) | **Grew.** A committed **`slides.md`** (the slide spec) is rendered to `slides.pptx` by a new **`tools/makedeck.py`** (D8a). `slides.md` is reviewable text; the `.pptx` is Ian's once edited |
| Δ7 | AC6: AI-tell scan reports **0** hits | Ian's own corpus hits the candidate list at **0.0–0.6 per 1,000 words** (probe 2): *"it's worth noting"* ×2, *"empowering"* ×2, *"leverage"*. A 2,000-word script in his voice would be expected to carry about one | **Defect against approved text.** "0 hits" would make the pipeline rewrite genuine Ian. Recorded here, words left standing, a ruling proposed in §13 (DQ1) |

**Carried forward and re-derived:** Brighter **10.8.2** (`grep -m1 'Paramore.Brighter"'
tools/blockcheck/refs/refs.csproj`); `TutorialFirstCommand.md` **3** C# blocks
(`python3 tools/blockcheck.py --list | grep -c TutorialFirstCommand`); Ian's live rate **≈170 wpm**
(§2 of the requirements, Q6); the written corpus is **5** posts, **24,326** words — the write.as
API reports `total_posts: 5`, which closes the requirements' *"treat 5 as a floor"*
(`curl -s https://write.as/api/collections/ian-cooper/posts`, word counts per post in probe 2).

---

## 2. Probes — run before approval

Four numbers the design rests on, each measured with a two-way control. Scratch files lived in the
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

### Measured later, and how

**Ian's narration rate** is the one number the design cannot measure now. The pilot measures it:
narration words in the recorded `script.md` ÷ the recording's length by `ffprobe`. It replaces the
assumed 140 in `VoiceGuide.md`'s `wpm` marker (§4.2), and AC4 is re-run against it.

---

## 3. File tree

```text
.gitignore                                  + series/episodes/*/clips/*.mp4
                                            + series/episodes/*/ramble.*     (DQ2)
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
    └── 01-first-command/                   D7  the pilot
        ├── brief.md                        the outline, with machine-read front matter
        ├── .outline-agreed                 Ian's agreement: date + sha256 of brief.md
        ├── code/HelloWorld/                net9.0 console, PackageReference 10.8.2
        ├── slides.md                       slide spec — rendered by tools/makedeck.py
        ├── slides.pptx                     Ian's once edited (Q13)
        ├── .slides-generated               sha256 of the deck makedeck last wrote
        ├── clips/
        │   ├── *.tape                      committed
        │   ├── *.mp4                       gitignored, regenerated
        │   └── durations.tsv               name, seconds, sha256 of the tape
        ├── script.md                       spoken; beats keyed to slides and clips
        └── post.md                         written; for write.as
tools/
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

**Seed content — §7.1 of the requirements, with `next` filled in:**

| # | Slug | Goal | Mode | Prereq | Next |
|---|---|---|---|---|---|
| 1 | first-command | 1 | Tutorial | — | 2, 3 |
| 2 | pipeline | 1, 2 | Tutorial | 1 | 3, 6 |
| 3 | first-message | 1 | Tutorial | 1 | 4, 5 |
| 4 | outbox | 1, 2 | Tutorial | 3 | 5, 6 |
| 5 | kafka | 2 | Tutorial | 3 | 7 |
| 6 | inbox-and-failure | 2 | Explanation | 2, 4 | 7 |
| 7 | reactor-proactor | 2 | Explanation | 3 | 9 |
| 8 | darker | 2 | Tutorial | 1 | 9 — **blocked on Docs #222** |
| 9 | observability | 2 | How-to | 3 | 10, 11 |
| 10 | from-mediatr | 3 | How-to | 1, 2 | 1 |
| 11 | from-masstransit-wolverine | 3 | How-to | 3, 4 | 3 |

Episodes 10 and 11 point *back* into the arc on purpose: a reader coming from another framework
starts at their comparison episode and is sent to the tutorial episodes from there.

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
slug: first-command
title: "Your first command"
goals: [1]
mode: Tutorial
prerequisites: []
next: [2, 3]
brighter: "10.8.2"
code:
  project: code/HelloWorld
  derived_from: "contents/TutorialFirstCommand.md blocks 1-3"
  run: "dotnet run --project code/HelloWorld"
  expect: ["Hello Ian"]
  control: {file: "code/HelloWorld/GreetingCommandHandler.cs",
            find: 'Console.WriteLine($"Hello {greetingCommand.Name}");', replace: ""}
claims:
  - {claim: "MediatR is commercially licensed from v13", register: "mediatr-commercial"}
---
```

Body sections: **Concepts** (the list AC10 reads against), **Slide Sequence** (one line per slide,
marking which slides play a clip), **Demo Beats** (what each clip shows), **Competitor Aside**,
**Where Next**. The `control` is executable: `/series:check` applies it to a temporary copy and
expects every `expect` line to vanish — probe 1's control, written down so it runs every time.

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
`git rev-parse --show-toplevel`**, because of the friction ledger's `cd` failure. Each ends by
naming the next command.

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
python3 tools/episodecheck.py series/episodes/01-first-command            # every check
python3 tools/episodecheck.py series/episodes/01-first-command --runtime  # one
python3 tools/episodecheck.py --plan                                      # SeriesPlan.md only
```

Exit 1 on any error, 0 clean, **2 when nothing was checked** (no episode, no `ffprobe`, no
`dotnet`, an unreadable deck) — `tools/README.md`'s contract, so exit 2 is never read as a pass.

| Check | AC | Reads | Fails when |
|---|---|---|---|
| `--brief` | — | front matter | a required field is missing; the agreement hash mismatches |
| `--plan` | AC1 (columns) | `SeriesPlan.md` | a row lacks goal, mode or `next` |
| `--runtime` | AC4 | `script.md`, `durations.tsv`, `wpm` | Σ max(words ÷ wpm, clip) > 900 s; a beat names an unknown slide or clip; a clip is stale. Prints the wpm and whether it is *assumed* or *measured* |
| `--fences` | AC5, AC5b | C# fences in `post.md`, `script.md`, `slides.md`; `code:*` and monospace text frames in `slides.pptx`; `Type` lines and `cat` targets in tapes | a block's lines are not a contiguous run of lines in some file under `code/`, after normalising `\x0b` and trailing whitespace. Curled quotes in a code frame are their own error |
| `--run` | AC5, AC5a | `code` in front matter | build fails; any `expect` line is absent; **the control leaves any `expect` line present** |
| `--voice` | AC6 | `post.md`, `script.md` narration; the `ai-tells` block | per DQ1. Every hit is printed, always, with its line |
| `--claims` | AC7 (presence) | `claims`; the register | a claim has no register row, or its row lacks source, date or version |
| `--next` | AC9 | `post.md` `## Where Next` | no link that is a GitBook URL `urlmap` knows, or a published episode URL from the plan; any `/contents/` link |

**Red-proofs, one per check**, each a two-way control the tasks phase builds: a fixture episode that
passes, and for each check a copy with one planted defect that it must report. The `--fences`
control is probe 3's one-character change; `--run`'s is probe 1's removed `WriteLine`; `--voice`'s
is probe 2's control text.

### 6.2 `tools/makedeck.py` — D8a

`python3 tools/makedeck.py series/episodes/01-first-command` → `slides.pptx`. 16:9, a plain theme,
titles from `## [S<n>]`, bullets, code in Menlo one paragraph per line (probe 3's verbatim form) in
shapes named `code:<n>`, and a placeholder with the clip's name on clip slides, for Ian to swap for
the video. Writes `.slides-generated`. Deterministic: the same `slides.md` gives the same text, so a
re-render can be compared.

---

## 7. The pilot — episode 1, *Your first command*

Not the outline — `/series:brief` writes that and Ian agrees it. This is enough for the tasks
phase to size it, and for the review to object to the shape now rather than later.

- **Mode** Tutorial · **Goal** 1 · **Next** 2 (the pipeline), 3 (your first message)
- **Code** `TutorialFirstCommand.md` blocks 1–3, as probe 1 built them; expect `Hello Ian`
- **Concepts**: a command is an instruction (`BasicConcepts.md`); a handler does the work; the
  command processor finds the handler; the pipeline wraps it — and `[RequestLogging]` is there to
  show it, which is why the run's log lines are worth having on screen; `Send` versus `Publish`,
  named and deferred to episode 3
- **Shape against Q5** — code inside three minutes:

  | Time | Beat |
  |---|---|
  | 0:00–1:00 | What Brighter is for, in one problem |
  | 1:00–3:00 | **C1**: the command and handler on screen, then run — `Hello Ian` |
  | 3:00–8:00 | What just happened: command, handler, processor, the pipeline in the log lines |
  | 8:00–10:00 | The wiring: `AddBrighter().AutoFromAssemblies()` |
  | 10:00–12:00 | *"If you're coming from MediatR"* — the aside |
  | 12:00–13:30 | Where next |

  ≈ 13:30 of narration at 140 wpm ≈ **1,900 words**, leaving 1:30 of margin
- **The aside**, kept fair: MediatR's `IRequest`/`IRequestHandler` and `Send` map closely onto
  Brighter's `Command`/`RequestHandler<T>` and `Send`; Brighter's pipeline is attributes on the
  handler where MediatR's is registered `IPipelineBehavior`s; MediatR is commercially licensed from
  v13 with a free Community edition. **Every MediatR API named is verified against MediatR 15.0.0
  before the outline is agreed** — the design names the mapping, the brief proves it. It exercises
  the claims register once, which is what Q8 asks of the pilot
- **Two routes (Q2)**: route A, `/series:script` drafts and Ian edits; route B, Ian rambles through
  the agreed outline, the ramble is transcribed (DQ2), and `/series:script --from-ramble` tidies it.
  Compared by the number of edits Ian then makes, recorded in `VoiceGuide.md`

### 7.1 The API this episode prints — verified

Probe 1 compiled every one of these against the **released** 10.8.2 packages, which is stronger
than a source grep: `Command`, `Id.Random()`, `RequestHandler<T>`, `Handle`, `RequestLogging`,
`HandlerTiming.Before`, `AddBrighter()`, `AutoFromAssemblies()`, `IAmACommandProcessor`, `Send`.
**All live.** `Publish` is named but not shown:

```bash
git -C ../Brighter grep -n 'void Publish<TRequest>' -- src/Paramore.Brighter/IAmACommandProcessor.cs
# src/Paramore.Brighter/IAmACommandProcessor.cs:136  — live, on the interface the episode resolves
```

The implementation names its type parameter `T`, not `TRequest`
(`CommandProcessor.cs:474`). A grep for the interface's spelling against the implementation finds
nothing, and that zero is about the pattern, not the API.

---

## 8. Phases

The tasks phase owns the detail; this is the shape it should take, **one PR per phase**.

| Phase | Delivers | Ends with |
|---|---|---|
| 1 | `SeriesPlan.md`, `VoiceGuide.md` (draft, cited), `.gitignore` lines | Ian reads the voice guide (AC2) |
| 2 | `tools/episodecheck.py` and `tools/makedeck.py`, with fixtures and red-proofs | every check fails its planted defect and passes its fixture |
| 3 | The seven commands | AC3's loop prints nothing |
| 4 | Pilot: `/series:brief`, **stop for Ian's agreement** | `.outline-agreed` |
| 5 | Pilot: code → slides → clips → script (both routes) → post → check | `episodecheck` clean |
| 6 | Ian edits, reads, records; the measured wpm and his edits go into `VoiceGuide.md`; commands revised from the friction ledger | AC8, AC11 |
| 7 | Acceptance walk | `.accepted` |

Episodes 2–5 (P1) and 6–11 (P2) run through the commands after phase 7, without a spec each (Q8).

---

## 9. Gate movement predicted

`tools/README.md` has each gate's expected figure; these are the movements, by cause.

| Gate | Walks | Movement | Cause |
|---|---|---|---|
| `linkcheck` | every `.md` except under `.git`, `.github`, `.claude`, `.repomix`, `spec`, `node_modules` (`tools/linkcheck.py:52,108-113`) | **+1 per `.md` under `series/`**: +2 in phase 1, **+4** in phase 4–5 (`brief`, `slides`, `script`, `post`), so **+6 by the pilot's end**; +4 per later episode. Broken: 0 | `series/` is inside its walk. The commands, under `.claude/`, are not. **This is a movement the README's row 1 will need**, and its links — relative ones between series files — are checked, which is wanted. Posts' `https://` links are skipped by design (`tools/linkcheck.py:200`) |
| `pagelint` | `contents/` + `README.md` | **none** | no published page touched |
| shape · redirects · `--verify` | `SUMMARY.md`, `.gitbook.yaml`, the live site | **none** | no `SUMMARY.md` change |
| `symbolcheck` | `contents/` (`PAGES_DIR`) | **none** | |
| `versioncheck` | `TUTORIAL_PAGES`, listed | **none** | |
| `optioncheck` | the configuration tables in `contents/` | **none** | |
| `blockcheck` | `pagelint`'s corpus | **none** | episode code is built by `episodecheck --run`, not `blockcheck` |

**`linkcheck` is the trap this section exists for**: nothing published changes, and its count still
moves by six. The PR for phase 1 updates row 1 of `tools/README.md` with the new count and the
cause, as PR #224 did for bugfix 0004.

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

## 13. Design questions

1. **DQ1 — AC6's threshold.** *Recommendation:* fail above **1.0 hit per 1,000 words** or **3.0
   em-dashes per 1,000 words** — above Ian's measured maxima (0.6 and 1.8), far below the control
   (152.9 and 12.4) — and print **every** hit regardless, so Ian sees each one and keeps or cuts it.
   Requires Ian to amend AC6, since it is approved text
2. **DQ2 — route B's transcription.** Ian's ramble needs turning into text. *Recommendation:*
   `brew install whisper-cpp` with a small English model, run locally, so the recording never leaves
   the machine; ramble audio and transcript gitignored like the talks. The alternative, an unlisted
   YouTube upload and `yt-dlp` captions, publishes the ramble. Depends on Ian's preference and
   permission to install
3. **DQ3 — colour in clips.** *Recommendation:* `brew install bat` for syntax-highlighted `cat`
   output. Probe 4 shows monochrome is legible; colour is easier to follow. Cheap, and optional:
   tapes fall back to `cat` when `bat` is absent, so a clip regenerates either way
4. **DQ4 — the MediatR aside in the pilot.** *Recommendation:* keep it (§7). It is the only way the
   claims machinery gets tested before episodes 2–4 need it, and it serves goal 3 from episode 1.
   The risk is spending two of fifteen minutes of a newcomer's first episode on a framework they may
   not use; the aside is cut first if the script runs long

## 14. Friction ledger — added at design

- `blockcheck --show` writes its header to stderr. A consumer that trims the first line of its
  stdout silently deletes code (probe 1)
- VHS's tape parser rejects an unquoted absolute path with a misleading error, `Invalid command`
  (probe 4)
