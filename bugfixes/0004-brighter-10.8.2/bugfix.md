# Bugfix: The documentation is pinned to Brighter 10.8.1, and 10.8.2 has shipped

**Linked release**: Brighter **10.8.2** (published 2026-11-23)
**Status**: Pins, tools and claims fixed in this change; all four tutorial rungs replayed against 10.8.2 with no page change. The follow-ups are listed below
**Source baseline**: Brighter tags `10.8.1` and `10.8.2`; Docs `5aff5c8`
**Procedure**: `RELEASE_CHECKLIST.md`, steps 1–2 and 5–6, plus the two `blockcheck` pins and `symbolcheck`'s release tag, as `bugfixes/0003-brighter-10.8.1/` did

## Symptom

`python3 tools/versioncheck.py` → **18 stale pins of 18, across 5 pages**, the signal that a release happened.

## What changed

| File | Change |
|---|---|
| 5 tutorial pages | the 18 lines `versioncheck` named, 10.8.1 → 10.8.2; it reads 0 of 18 after |
| `tools/optioncheck/optioncheck.csproj`, `tools/blockcheck/refs/refs.csproj`, `refs-v4/refs-v4.csproj` | every Brighter package → 10.8.2; the dependency comments re-read against `Directory.Packages.props` at `10.8.2`, whose third-party changes are the AWS SDK V4 and Aspire versions only |
| `tools/symbolcheck.py` | `PRODUCT_REFS` brighter tag 10.8.1 → 10.8.2 |
| `tools/blockcheck/baseline.tsv`, `tools/README.md` | `Telemetry.md` #9 joins the baseline; rows 6 and 9 |

## What `optioncheck` said

Green before the bump (0 / 59 / 533). After it: **5 mismatches**, each an option the release added, and a sixth the repair itself introduced:

| Page | Finding | Repair |
|---|---|---|
| `AzureServiceBusConfiguration.md` | UNDOCUMENTED `PrefetchCount` | row: default `0`, negative throws `ConfigurationException`, the lock-timer trade-off |
| `CommandProcessorConfigurationReference.md` | UNDOCUMENTED `Publication.StaleMessageAge` | row, linked to *Outbox Stale Message Metrics* |
| `FirestoreOutbox.md`, `MongoDBOutbox.md` | UNDOCUMENTED `OutstandingCountTimeout` | a row on each: 15 s when `null`, the range, and the exception each store throws |
| `SweeperCircuitBreaking.md` | UNDOCUMENTED `MaximumTripDuration`, then WRONG DEFAULT (`5 minutes` against `300000 ms`) | row, in the unit the checker reads |

After the repairs: **0 mismatches across 59 tables, 538 rows**.

## Claims the release made false

- **A circuit-broken topic is retried after `(CooldownCount + 1) × TimerInterval`** (`SweeperCircuitBreaking.md`). From 10.8.2 a trip also ends after `MaximumTripDuration`, 5 minutes by default, so the page's own example (`CooldownCount` 10, `TimerInterval` 60: *11 minutes*) retries at about 5. The formula, the example and its code now say so, and the *Topics Not Recovering* entry stops blaming the cooldown alone.
- **Per-topic stale counts exist on `InMemoryOutbox` only** (`Telemetry.md`). 10.8.2 adds them to MongoDb, the five relational outboxes and both DynamoDB outboxes (#4686–#4688, #4734, #4736); only Firestore stays on the overall count (#4689). *Which Outboxes Offer the Count per Topic*, *Tripped Topics* and *Known Limitations* are rewritten.
- **The relational and MongoDb counts load up to C whole rows** (`Telemetry.md`, #4685). Closed in 10.8.2: the count is server-side. The limitation and its 60 MB figure are removed.
- **The Sqlite count's read keeps a thread until the lock is released**, and **the DynamoDB segments split the ceiling** (`Telemetry.md`): both reworded to 10.8.2's behaviour.
- **MongoDb and Firestore counts have no bound of their own** (`Telemetry.md`, *Choosing the Measurement Timeout*): both now give up after `OutstandingCountTimeout`, 15 s.
- **The MS SQL message broker "loses on fan-out"** (`MSSQLMessageBroker.md`): `MsSqlPublication.SubscriberChannels` and `MsSqlSubscription.IsIndependentSubscriber` give it.
- **The SQS requeue delay is rounded into range** (`BrighterSchedulerSupport.md`): outside zero to 12 hours it throws `ArgumentOutOfRangeException` when a receipt handle is present.
- **`Telemetry.md`'s stale message monitor block** was skipped as unreleased; the skip is removed and the block builds.

## Behavioural claims, run with a control

| Claim | 10.8.2 | Controls | Probe |
|---|---|---|---|
| A trip ends after `MaximumTripDuration` with no cooldown call | default options, 6 minutes: still tripped at 4, **not tripped at 6** | `MaximumTripDuration` 15 minutes, 6 minutes: still tripped. Cooldown 2 with a 1-hour maximum: tripped after 1 and 2 `CoolDown` calls, not after the 3rd | `probe/circuit-breaker` |
| `MaximumTripDuration` must be greater than zero and at most 24 hours | `0` and `25 h` throw `ArgumentOutOfRangeException`; `24 h` is accepted | — | `probe/circuit-breaker` |

**Read from source, not run:** the SQS requeue-delay range (`SqsMessageConsumer.cs:407` at 10.8.2, which needs an AWS queue), the per-topic counts by outbox (`git grep IAmATopicCountingOutbox 10.8.2`, which lists the implementers), and the MS SQL fan-out names.

## Tutorial replays (checklist steps 3–4)

All four rungs replayed from the pages' own blocks, extracted by script: SDK 9.0.100 pinned by `global.json`, all four NuGet caches redirected under a scratch directory and verified empty, the feed at ~20 MB/s, Docker running. Each rung did what its page says: rung 1 prints the greeting and exits `0`; rung 2 delivers and acknowledges, leaving the queue at 0 messages and 1 consumer; rung 3 commits, sweeps in 10.1 s and rolls back under `--fail` leaving no new row; rung 4 lands the three keys on partitions 0, 1 and 2, rebalances to two instances, keeps order per key, shows lag 3 and then 0, and replays a whole batch after `kill -9`. Rung 4's rebalance split came out the other way round from the page's listing, which the page says it may. The page timings all stayed above the measured ones. The run table in `RELEASE_CHECKLIST.md` is updated. **Docker:** a stopped `kafka` container from the Brighter dev stack held the name the rung's compose file wants; it was renamed aside for the run and renamed back.

## Gates

`versioncheck` 0 of 18; `optioncheck` 0 / 59 / 538; `blockcheck --report` **997 / 892 / 76 / 29, 0 findings**, 579 assemblies on the main pin and **580** on the v4 pin (it read 579 at 10.8.1; the cause is not established); `pagelint` 0 / 89; `linkcheck` 169 / 0; `symbolcheck` 25 / 14; shape and redirects clean.

## Follow-ups

- **New features with no page**, not in scope here: SQLite and SQL Server outbox `MessageId` uniqueness and the V9 provisioning migration; the MS SQL consumer purge change; `RMQ.Sync` pool recovery; the SQS FIFO deferral behaviour; `IAmAMongoDbConfiguration.OutstandingCountTimeout` as a source-breaking interface member.
- **The v4 pin's extra assembly** — establish what it is.
