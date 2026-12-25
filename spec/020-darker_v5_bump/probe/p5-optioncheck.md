# P5 — does `optioncheck` skip or mis-bind a Darker options table?

**Decision: Reference sections use prose lists.** A marked Darker table cannot bind, because no Darker assembly is in `optioncheck`'s authority, so tasks 3.9 and 4.9 write lists and the `optioncheck` prediction for Phases 3 and 4 is **unchanged — 0 mismatches / 59 tables / 538 rows**.

**Task:** 3.2 (`design.md` § 9 P5, D13; § Defect ledger row 13). **Run:** 2026-12-22 at `4e01c77`, `PATH=/usr/local/share/dotnet:$PATH`, `dotnet run --project tools/optioncheck -- <path>` (built once, then `--no-build`). The scratch pages live outside the repository, in the session scratchpad (`p5/`); the tool takes a file argument as given and reports it by absolute path (`Program.Files`, `Program.Report`), so nothing had to be placed under the repo. Darker read only at the tag: `git -C ../Darker show 5.0.0:<path>`. Nothing under `contents/` or `tools/` was edited.

## How `optioncheck` binds a table

Read from `tools/optioncheck/` at `4e01c77`:

- **The marker.** `Binding.Parse` binds a table only through `<!-- optioncheck: <Fully.Qualified.Type> -->` (optionally with `omit:` / `manual:` lines and a closing `-->`), followed by a table whose header is exactly `Option | Type | Default | Description`. A table with no marker is never read.
- **The authority.** `Reflect.Resolve` looks the type up in `Authority.Loaded()` — the `PackageReference`s of `tools/optioncheck/optioncheck.csproj`, all `Paramore.Brighter.*` at **10.8.2** (the tool prints *62 pinned packages*) — then falls back to `Type.GetType`. **No Darker package is in that pin**: `grep -in darker tools/optioncheck/*.cs tools/optioncheck/optioncheck.csproj` → nothing; `grep -c 'Paramore\.Darker' tools/optioncheck/obj/project.assets.json` → 0. The nine Darker 5.0.0 packages are in `blockcheck`'s pin (`tools/blockcheck/refs/refs.csproj:283–291`), which `optioncheck` does not read.
- **A mismatch** is, per member: `UNDOCUMENTED`, `WRONG SPELLING`, `WRONG TYPE`, `BLANK DEFAULT`, `WRONG DEFAULT`, `ROW NAMES NOTHING`, and so on (`Program.Check`). An unresolved type short-circuits all of them into one `THE TYPE IS GONE` finding and returns before any row is compared.
- `Synthesise.cs` supplies constructor arguments for types that need them; it is reached only after a type resolves, so it plays no part here.

## (a) Known-present: a Brighter options table

The table and marker are `contents/CommandProcessorConfigurationReference.md:475–480`, copied verbatim.

```markdown
# P5 (a) Brighter Options Table

<!-- optioncheck: Paramore.Brighter.Extensions.DependencyInjection.BrighterPipelineValidationOptions -->

| Option | Type | Default | Description |
|---|---|---|---|
| `ConsumerOwnsValidation` | `bool` | `false` | Whether validation is deferred to the Dispatcher rather than run at host startup. |
| `ThrowOnError` | `bool` | `true` | Whether a validation error stops host startup or is only logged. |
```

```text
$ dotnet run --project tools/optioncheck -- <scratch>/p5/a-brighter.md
optioncheck — Brighter 10.8.2, 62 pinned packages (tools/optioncheck/optioncheck.csproj)

scope: 1 table, 2 rows, 1 type, on 1 page of 1 file scanned.
       0 omit: declarations.
       0 manual: declarations.

0 mismatches across 1 table and 2 rows.
exit 0
```

**Control (a): the instrument can fail.** The same table with `ThrowOnError`'s default written wrong.

```markdown
# P5 (a) Brighter Options Table, Control

<!-- optioncheck: Paramore.Brighter.Extensions.DependencyInjection.BrighterPipelineValidationOptions -->

| Option | Type | Default | Description |
|---|---|---|---|
| `ConsumerOwnsValidation` | `bool` | `false` | Whether validation is deferred to the Dispatcher rather than run at host startup. |
| `ThrowOnError` | `bool` | `false` | Deliberately wrong default: the type's is `true`. |
```

```text
$ dotnet run --project tools/optioncheck -- <scratch>/p5/a-brighter-control.md
optioncheck — Brighter 10.8.2, 62 pinned packages (tools/optioncheck/optioncheck.csproj)

scope: 1 table, 2 rows, 1 type, on 1 page of 1 file scanned.
       0 omit: declarations.
       0 manual: declarations.

<scratch>/p5/a-brighter-control.md:8: WRONG DEFAULT — `ThrowOnError` is `true` on a constructed instance; the table says `false`

1 mismatch across 1 table.
exit 1
```

(a) binds, is counted (1 table, 2 rows), and its control fails on the row that is wrong. The instrument sees a marked table and can tell a right one from a wrong one.

## (b) A Darker options table

Two real 5.0.0 options types the Phase 3 and Phase 4 Reference sections would document:

- `Paramore.Darker.Caching.CachingOptions` (task 3.9) — `git -C ../Darker show 5.0.0:src/Paramore.Darker.Caching/CachingOptions.cs`: one property, `public ICacheKeyGenerator? KeyGenerator { get; set; }`, no initialiser.
- `Paramore.Darker.Extensions.DependencyInjection.DarkerPipelineValidationOptions` (task 4.9) — `…/DarkerPipelineValidationOptions.cs` at the tag: `public bool ThrowOnError { get; set; }`. It is the direct twin of (a)'s Brighter type, so (a) and (b) differ by product and nothing else.

Rows written from the tag's source, as a correct table would be:

```markdown
# P5 (b) Darker Options Tables

<!-- optioncheck: Paramore.Darker.Caching.CachingOptions -->

| Option | Type | Default | Description |
|---|---|---|---|
| `KeyGenerator` | `ICacheKeyGenerator?` | `null` | A custom cache key generator; when null, `DefaultCacheKeyGenerator` is registered. |

<!-- optioncheck: Paramore.Darker.Extensions.DependencyInjection.DarkerPipelineValidationOptions -->

| Option | Type | Default | Description |
|---|---|---|---|
| `ThrowOnError` | `bool` | `false` | Whether a validation error stops host startup or is only logged. |
```

```text
$ dotnet run --project tools/optioncheck -- <scratch>/p5/b-darker.md
optioncheck — Brighter 10.8.2, 62 pinned packages (tools/optioncheck/optioncheck.csproj)

scope: 2 tables, 2 rows, 2 types, on 1 page of 1 file scanned.
       0 omit: declarations.
       0 manual: declarations.

<scratch>/p5/b-darker.md:3: THE TYPE IS GONE — `Paramore.Darker.Caching.CachingOptions` is in none of the 62 pinned packages at 10.8.2. Either it was renamed, or the marker never named a real type
<scratch>/p5/b-darker.md:9: THE TYPE IS GONE — `Paramore.Darker.Extensions.DependencyInjection.DarkerPipelineValidationOptions` is in none of the 62 pinned packages at 10.8.2. Either it was renamed, or the marker never named a real type

2 mismatches across 2 tables.
exit 1
```

**Control (b): a deliberately wrong row.** If the instrument could read a Darker table, this would fail differently from the correct one (`ROW NAMES NOTHING` and `UNDOCUMENTED`).

```markdown
# P5 (b) Darker Options Table, Control

<!-- optioncheck: Paramore.Darker.Caching.CachingOptions -->

| Option | Type | Default | Description |
|---|---|---|---|
| `NoSuchOption` | `int` | `42` | Deliberately wrong row: CachingOptions has no such member. |
```

```text
$ dotnet run --project tools/optioncheck -- <scratch>/p5/b-darker-control.md
optioncheck — Brighter 10.8.2, 62 pinned packages (tools/optioncheck/optioncheck.csproj)

scope: 1 table, 1 row, 1 type, on 1 page of 1 file scanned.
       0 omit: declarations.
       0 manual: declarations.

<scratch>/p5/b-darker-control.md:3: THE TYPE IS GONE — `Paramore.Darker.Caching.CachingOptions` is in none of the 62 pinned packages at 10.8.2. Either it was renamed, or the marker never named a real type

1 mismatch across 1 table.
exit 1
```

**The same table, unmarked.** The other way a Darker table could enter the corpus:

```markdown
# P5 (b) Darker Options Table, Unmarked

| Option | Type | Default | Description |
|---|---|---|---|
| `KeyGenerator` | `ICacheKeyGenerator?` | `null` | A custom cache key generator; when null, `DefaultCacheKeyGenerator` is registered. |
```

```text
$ dotnet run --project tools/optioncheck -- <scratch>/p5/b-darker-unmarked.md
optioncheck — Brighter 10.8.2, 62 pinned packages (tools/optioncheck/optioncheck.csproj)

scope: NOTHING. 1 file scanned and not one `<!-- optioncheck: -->` marker in any of them.
       A run that reaches no table checks no default. This is not a pass with nothing to do;
       it is a pass with nothing in scope, and the two look identical in a CI log that prints only a verdict.

0 mismatches across 0 tables and 0 rows.
exit 0
```

**`--describe`**, the tool's instrument for writing a table from the type (`Program.Describe`):

```text
$ dotnet run --project tools/optioncheck -- --describe Paramore.Darker.Caching.CachingOptions
optioncheck: THE TYPE IS GONE — `Paramore.Darker.Caching.CachingOptions` is in none of the 62 pinned packages at 10.8.2
exit 1
```

## Result for (b)

| Question | Marked table | Unmarked table |
|---|---|---|
| Bound to its type? | **no** — `THE TYPE IS GONE` | no — never read |
| Counted? | yes, as a table and its rows (`scope: 2 tables, 2 rows`) | no (`scope: NOTHING`) |
| Mismatches | **1 per table, whatever the rows say** — the correct table and the wrong control print the same finding, and the run exits 1 | 0 — a vacuous pass |
| Can the control fail differently from the correct table? | **no** | no |

So the tool neither skips nor binds a marked Darker table: it **errors** on it (exit 1, a red build), and that error carries no information about the rows — the correct (b) and its wrong control are indistinguishable. An unmarked table is **skipped silently**: it adds nothing to the scope line, so it would be a table on a Reference page that looks like the 59 checked ones and is checked by nothing. Neither is a table the instrument checks, which is the case `design.md` § 9 P5 names: *"If it mis-binds, Reference sections use prose and a list, not a table."*

**What would make tables possible**, and why it is not done here: adding the Darker 5.0.0 packages to `tools/optioncheck/optioncheck.csproj`. That is a change to the tool's pin — and to its scope line, which prints `Brighter {Pin}` as the whole authority — so it is a package addition reserved to the maintainer and outside spec 020's scope. The decision below does not need it, so no pause is raised; it is recorded so that a later spec can take it up.

## Decision

**Reference sections use prose lists.** Tasks 3.9 (`## Darker Caching Options`) and 4.9 (`## Darker Request Scope Options`, `## Darker Pipeline Validation Options`, `## Darker Telemetry Options`) write each option as a list item — name, type, default, meaning — with no `<!-- optioncheck: -->` marker and no four-column options table. **Consequence for the prediction:** § *Phase 3 prediction*'s `optioncheck` row resolves to its *lists* branch, **unchanged — 0 mismatches / 59 tables / 538 rows**, and the same holds for Phase 4. § Defect ledger row 13 (D13, "`optioncheck` rises with Reference sections") is answered: it does not rise.

## Checks after the probe

- `dotnet run --project tools/optioncheck` (whole repo) → `0 mismatches across 59 tables and 538 rows.`
- `git status --porcelain -- contents tools` → empty
- `python3 tools/linkcheck.py` → `No broken internal links (174 files checked).`
