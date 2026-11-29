# Documentation Release Checklist

> **Reference** · Applies to **Brighter V10**

Run this on every Brighter release, before the docs are re-published. It is the maintainer's
list, not a published page — it is deliberately absent from `SUMMARY.md`.

`tools/versioncheck.py` proves the *numbers* on the tutorial pages are current. Only running
a tutorial proves the *code* still works. That gap is real: the samples reference Brighter by
`ProjectReference` into `../../../src/`, so Brighter's CI compiles them against tip-of-tree
source and never against the released package a reader installs. This checklist is what
closes it.

## On Every Brighter Release

1. **Run `python3 tools/versioncheck.py`. Expect it to FAIL — that failure is the signal.**
   It exits 1 and names every file, line and package pinned behind the new release. Exit 2
   means it could not reach NuGet, which is not a pass: retry, or pass
   `--release-notes ../Brighter/release_notes.md` to check against a local checkout.
2. **Update the pinned versions it names**, in both the `dotnet add package` line and the
   `.csproj` block on each page.
3. **Run each shipped tutorial end to end on a clean machine** — see the definition below,
   and record the result in the table.
4. **Re-time each one.** If the stated duration has drifted, change the page. A tutorial that
   claims ten minutes and takes forty is a defect a reader meets before anything else.
5. **Bump the pin in `tools/optioncheck/optioncheck.csproj` to the new release, and run
   `dotnet run --project tools/optioncheck`.** One `Version=` per `PackageReference`, all of
   them the same number — the pin lives in that file and nowhere else, which is why this is
   one edit rather than one per table (design §5.2). **Expect it to be green before the bump
   and to have something to say after it**: every mismatch it reports is a default that
   changed in the release, which is the drift spec 012 exists to catch. Fix the row on the
   page; record what it said, because the ledger of what the checker caught is the only
   evidence that the drift was ever real.
6. **Run `python3 tools/linkcheck.py` and `python3 tools/pagelint.py`.**

> **`versioncheck.py` and `optioncheck` are the same family with OPPOSITE triggers, and
> reasoning about them together is a mistake.** `versioncheck.py` resolves the **latest**
> version from NuGet, so a release in another repository turns it red with no commit here —
> it is step 1 and it tells you a release happened. `optioncheck` reflects over a **pinned**
> package, so nothing outside this repository can change its verdict: it goes red at **step
> 5**, when you bump the pin, performed by someone who is at that moment looking for exactly
> this information. That is also why it has no `schedule:` trigger in CI and must not be
> given one (design §6.5, requirements AC4 as amended).

**What this does not cover.** `versioncheck.py` reads only lines naming a
`Paramore.Brighter*` package, by design — a broader match would start policing pages that
quote an old version deliberately. Non-Brighter pins on a tutorial page
(`Microsoft.Extensions.Hosting`, the .NET SDK version, a Docker image tag) are step 3's job,
not the gate's: you meet them when you run the tutorial.

## The Clean-Machine Definition

A fresh clone, an empty NuGet cache, and no Docker volumes left from a previous run.

**"Empty NuGet cache" means four locations, not one.** `NUGET_PACKAGES` moves the global
packages folder and nothing else, so a run that redirects only that variable still reads
downloaded bytes from the machine's HTTP cache and reports a warm restore as cold. Redirect
all four, and verify with `dotnet nuget locals all --list` **before** the run:

```bash
export NUGET_PACKAGES="$SCRATCH/packages"
export NUGET_HTTP_CACHE_PATH="$SCRATCH/http-cache"
export NUGET_SCRATCH="$SCRATCH/scratch"
export NUGET_PLUGINS_CACHE_PATH="$SCRATCH/plugins"
dotnet nuget locals all --list   # every path must be under $SCRATCH, and empty
```

**Afterwards, assert the HTTP cache filled.** An isolated cache that is still empty and a
cache that was bypassed look identical from the outside; files appearing under
`$NUGET_HTTP_CACHE_PATH` is the only positive evidence that bytes crossed the network.

## The Tutorial Run Table

A blank or stale cell is the honest signal that a tutorial is unverified — which is a worse
state than not having the tutorial at all. Add a row when a rung ships.

| Rung | Page | Sample | Against | Last run | Machine time |
|---|---|---|---|---|---|
| 1 | `contents/TutorialFirstCommand.md` | `samples/CommandProcessor/HelloWorld` | 10.8.2 | 2026-11-29 | 8s (SDK 9.0.100; create and restore 6s, build 1s, run 1s; feed at ~20 MB/s) |
| 2 | `contents/TutorialFirstMessage.md` | `samples/Tutorials/02-FirstMessage` | 10.8.2 | 2026-11-29 | 16s create-restore-build for three projects (28 MB downloaded at ~20 MB/s); receiver first, then sender: delivered, acknowledged, queue drained to 0 with 1 consumer |
| 3 | `contents/TutorialDurableOutbox.md` | `samples/Tutorials/03-DurableOutbox` | 10.8.2 | 2026-11-29 | 7s package add, three builds 3s; sweep delay 10.1s; `--fail` left one greeting and no new Outbox row |
| 4 | `contents/TutorialStreamingWithKafka.md` | `samples/Tutorials/04-Kafka` | 10.8.2 | 2026-11-29 | 5s package swap, builds 2s; keys land on partitions 0, 1 and 2 as printed; rebalance, per-key order and offsets as printed; `kill -9` before a commit replays the batch (9 of 9) |

**Machine time is create-restore-build-run**, not the duration the page quotes a reader. The
page's figure is mostly reading and typing; this column is the part a slow feed or a broken
sample would move.

## When a Tutorial Fails

**It is a release blocker for the docs, not a backlog item.** A tutorial that does not run is
worse than no tutorial: it costs a newcomer their first hour and their confidence in
everything else here.

If it cannot be fixed before the docs are re-published, unlink the rung from
`contents/GetStarted.md` and ship the prefix of the ladder that still works. A two-rung
ladder is a coherent published state; a four-rung ladder with a broken third rung is not.
