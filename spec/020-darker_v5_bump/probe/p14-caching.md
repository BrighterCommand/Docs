# P14 — caching behaviour at 5.0.0, run with controls

**Result for `DarkerCaching.md`:** every behaviour design § 8.1 asks for holds against the released packages — a hit skips the handler,
an entry expires, a tag evicts only what it tagged, and the default key is `FullName|ordered-JSON-of-public-properties`. Four things a
reader would not guess, each run two-way below: **public fields are not in the key** (two different queries share one entry and the
second gets the first's answer); **a tag binds only on the call that populates the entry**; **`ValidatePipelines()` does not catch a
missing `AddHybridCache()` or `expirationSeconds: 0`**; and **a handler exception is not cached, a `null` result is**.

**Task:** 3.5 (`design.md` § 8.1, "Behaviour to run"; obligation 10). **Run:** 2026-12-22 at Docs `9414adc`, `PATH=/usr/local/share/dotnet:$PATH`,
.NET SDK 9.0.100 (`global.json`), `net9.0` console projects under the session scratchpad, `PackageReference`s to released packages only — no
`ProjectReference` into `../Darker`:

- `p14/` — the behaviour probe: `Paramore.Darker`, `Paramore.Darker.Extensions.DependencyInjection`, `Paramore.Darker.Caching` (all `5.0.0`)
  and `Microsoft.Extensions.Hosting 9.0.0` (for the `ValidatePipelines()` startup cases)
- `p14blocks/` — the candidate page blocks, with **exactly one** package reference, `Paramore.Darker.Caching 5.0.0`, so a block that builds
  proves both its `using`s and its install line
- `p14spell/` — attribute spellings, compile only

Source read only at the tag (`1c259a2`): `git -C ../Darker show 5.0.0:<path>` — `src/Paramore.Darker.Caching/*` (13 files),
`docs/adr/0021-caching-decorator-architecture.md`, `src/Paramore.Darker.Caching/README.md`, `Directory.Packages.props`.

## The source at the tag

| Name | Namespace · package | Shape at 5.0.0 |
|---|---|---|
| `AddCaching()` / `AddCaching(Action<CachingOptions>)` | `Paramore.Darker.Caching` · `Paramore.Darker.Caching` | extensions on `IDarkerHandlerBuilder` (`CachingDarkerBuilderExtensions`); register both decorators (`RegisterDecorator`) and `TryAddSingleton<ICacheKeyGenerator>` — the options instance if `KeyGenerator` is set, else `DefaultCacheKeyGenerator`. **Do not register a `HybridCache`** |
| `CacheableQueryAttributeAsync(int step, int expirationSeconds)` | the same | `sealed : QueryHandlerAttributeAsync`; decorator `CacheableQueryDecoratorAsync<,>`; both arguments required |
| `CacheableQueryAttribute(int step, int expirationSeconds)` | the same | `sealed : QueryHandlerAttribute`; decorator `CacheableQueryDecorator<,>` (sync over `GetOrCreateAsync`); holds `public const string CacheTag = "Paramore.Darker.Caching.Tag"` — the **only** home of the constant, used by sync and async alike |
| `CachingOptions` | the same | `sealed`; one property, `ICacheKeyGenerator? KeyGenerator { get; set; }` |
| `ICacheKeyGenerator` | the same | `string GenerateKey(object query)` — the runtime query object |
| `DefaultCacheKeyGenerator` | the same | public, `sealed`; `IAmCacheable` → its `CacheKey` (null/empty/whitespace → `ConfigurationException`); else `$"{type.FullName}\|{json}"` over public instance **readable properties** (indexers skipped) in ordinal name order, each serialised by its runtime type, `null` written explicitly |
| `IAmCacheable` | the same | `string CacheKey { get; }` |
| `CacheTagHelper` | the same | **`internal static class`** — reads `Bag[CacheTag]`; a non-blank `string` becomes the one tag, anything else stores untagged |
| `CacheOutcome { Hit, Miss }` | the same | public enum, but no API returns it: the decorator turns it into the span attribute `paramore.darker.cache.outcome` = `"hit"`/`"miss"` on `Context.Span`, when there is a span |
| eviction | `Microsoft.Extensions.Caching.Hybrid` | `HybridCache.RemoveByTagAsync(string)` / `RemoveAsync(string)` — the cache's own API; Darker adds none |

**Package graph (nuspec at 5.0.0):** `Paramore.Darker.Caching` → `Paramore.Darker 5.0.0`, `Paramore.Darker.Extensions.DependencyInjection 5.0.0`,
`Microsoft.Extensions.Caching.Hybrid 10.11.0` (all four TFMs: net8.0–net11.0). So **the one package is the whole install**: `AddDarker`,
`AddCaching` and `services.AddHybridCache()` all resolve from it (`p14blocks/` builds with that single reference). On `net9.0`
it lifts `Microsoft.Extensions.*` to 10.0.13/10.0.14 (`dotnet list package --include-transitive`). `Paramore.Darker 5.0.0` brings
`System.Text.Json 10.0.14`, which restores with `NU1903` (two high-severity advisories) — a property of every Darker 5.0.0 install, not of
caching (`dotnet nuget why System.Text.Json` → `Paramore.Darker (v5.0.0)`), recorded and not acted on here.

## Attribute spelling (`p14spell/`, `dotnet build`)

| Line | Result |
|---|---|
| `[CacheableQueryAsync(step: 1, expirationSeconds: 300)]` — the package README's quick start, ordering examples and the attribute's own XML-doc examples | `error CS0246: … 'CacheableQueryAsync' could not be found` and the same for `'CacheableQueryAsyncAttribute'` |
| `[CacheableQueryAttributeAsync(step: 1, expirationSeconds: 300)]` — **control** | no diagnostic |
| `[CacheableQueryAttributeAsync(1)]` | `error CS7036: There is no argument given that corresponds to the required parameter 'expirationSeconds'` |
| `[CacheableQuery(step: 1, expirationSeconds: 300)]` on a sync `Execute` | no diagnostic |

Ledger row 31 already holds the spelling; this re-confirms it against the package README, which task 3.7 must not copy.

## Method

One handler-run counter per handler (`Hits`); each result line reports how many times the handler ran **on that call**, so `0` is a hit and
`1` a miss. Every case builds its own `ServiceCollection` (`AddLogging()`, `AddDarker()`, explicit `Register<TQuery,TResult,THandler>()`,
`AddCaching()`, `AddHybridCache()`) so no case sees another's cache. The backing cache is Microsoft's (`DefaultHybridCache`, printed), L1
only — no `IDistributedCache` is registered. Time is **real** (`Task.Delay`, measured with a `Stopwatch`): the decorator maps
`expirationSeconds` to `HybridCacheEntryOptions.Expiration` and takes no `TimeProvider`, so there is no fake clock to inject.

## Results (verbatim, `p14/run.txt`)

### (a) A hit does not run the handler

```text
== (a) a hit does not run the handler
  [1st GetProduct(42) (control: miss)] returned "product-42#1" — handler ran this call: 1 (MISS), total 1
  [2nd GetProduct(42)] returned "product-42#1" — handler ran this call: 0 (HIT), total 1
  [3rd GetProduct(42)] returned "product-42#1" — handler ran this call: 0 (HIT), total 1
  [GetProduct(43) (control: different key)] returned "product-43#2" — handler ran this call: 1 (MISS), total 2
  [GetProduct(43) again] returned "product-43#2" — handler ran this call: 0 (HIT), total 2
== (a2) cache is per service provider (a fresh container misses)
  [GetProduct(42) in a second container] returned "product-42#3" — handler ran this call: 1 (MISS), total 3
== (a3) a hit skips decorators inside the cache (higher step), not those outside
  [cache step 1, counter step 2 — 1st] returned "ordered" — handler ran this call: 1 (MISS), total 1; decorator total 1
  [cache step 1, counter step 2 — 2nd] returned "ordered" — handler ran this call: 0 (HIT), total 1; decorator total 1
  [counter step 1, cache step 2 — 1st] returned "reversed" — handler ran this call: 1 (MISS), total 1; decorator total 1
  [counter step 1, cache step 2 — 2nd] returned "reversed" — handler ran this call: 0 (HIT), total 1; decorator total 2
== (a4) sync handler, [CacheableQuery] on Execute
  [Execute(GetSync(1)) 1st] returned "sync-1#1" — total 1
  [Execute(GetSync(1)) 2nd] returned "sync-1#1" — total 1
  [Execute(GetSync(2)) (control)] returned "sync-2#2" — total 2
```

The returned string carries the handler-run count at the time it was produced, so `#1` on the second call proves the value came from the
cache, not a second run. (a3) uses a counting decorator of the probe's own (`CountingAttributeAsync(step)`, registered with
`RegisterDecorator`): **a decorator with a higher step than the cache is skipped on a hit; one with a lower step runs every time** — the
README's ordering table, confirmed two-way.

### (b) Expiry

```text
== (b) expiry (expirationSeconds: 2, real time, Stopwatch)
  [t=0ms 1st] returned "short-1#1" — handler ran this call: 1 (MISS), total 1
  [t=501ms inside window (control)] returned "short-1#1" — handler ran this call: 0 (HIT), total 1
  [t=1503ms inside window (control)] returned "short-1#1" — handler ran this call: 0 (HIT), total 1
  [t=2704ms after window] returned "short-1#2" — handler ran this call: 1 (MISS), total 2
  [t=2706ms just after re-population] returned "short-1#2" — handler ran this call: 0 (HIT), total 2
```

`expirationSeconds` is an absolute lifetime from population: reads inside the window do not extend it (the 1503 ms hit did not keep the
entry alive past 2 s).

### (c) Tag eviction

```text
== (c) tag eviction via Bag[CacheableQueryAttribute.CacheTag] + HybridCache.RemoveByTagAsync
  [GetProduct(1) tagged 'product-catalogue' — populate] returned "product-1#1" — handler ran this call: 1 (MISS), total 1
  [GetProduct(2) untagged — populate] returned "product-2#2" — handler ran this call: 1 (MISS), total 2
  [GetProduct(3) Bag tag = 42 (int) — populate] returned "product-3#3" — handler ran this call: 1 (MISS), total 3
  [GetProduct(1) before eviction (hit)] returned "product-1#1" — handler ran this call: 0 (HIT), total 3
  cache implementation: Microsoft.Extensions.Caching.Hybrid.Internal.DefaultHybridCache
  [after RemoveByTagAsync("some-other-tag") — GetProduct(1)] returned "product-1#1" — handler ran this call: 0 (HIT), total 3
  [after RemoveByTagAsync("product-catalogue") — GetProduct(1)] returned "product-1#4" — handler ran this call: 1 (MISS), total 4
  [GetProduct(2) untagged (control: survives)] returned "product-2#2" — handler ran this call: 0 (HIT), total 4
  [GetProduct(3) int tag (control: survives)] returned "product-3#3" — handler ran this call: 0 (HIT), total 4
  [GetProduct(1) again — re-populated untagged on the miss above] returned "product-1#4" — handler ran this call: 0 (HIT), total 4
  [after a second RemoveByTagAsync — GetProduct(1) (was re-stored without the tag)] returned "product-1#4" — handler ran this call: 0 (HIT), total 4
  [after RemoveAsync(<default key of GetProduct(2)>) — GetProduct(2)] returned "product-2#5" — handler ran this call: 1 (MISS), total 5
  [after RemoveByTagAsync("*") — GetProduct(3)] returned "product-3#6" — handler ran this call: 1 (MISS), total 6
```

- **Evicts what it tagged, and only that.** Control: a wrong tag evicts nothing; the untagged entry and the entry whose `Bag` value was an
  `int` (stored untagged, no exception — `CacheTagHelper`) both survive.
- **The tag binds only on the call that populates.** After eviction, `GetProduct(1)` was re-run **without** the tag in its context; the new
  entry is untagged, and a second `RemoveByTagAsync("product-catalogue")` leaves it in place. A tag on a call that **hits** changes nothing.
  So a page must say: put the tag in the `Bag` on every call for that query, not once.
- `RemoveAsync(key)` evicts one entry by key (the default generator is public, so the key is computable); `RemoveByTagAsync("*")` evicts
  everything — both are `HybridCache`'s API, not Darker's.

### (d) The default key, with and without `IAmCacheable`

```text
== (d) the default key
  GetProduct(42)              -> GetProduct|{"Id":42}
  Other.GetProduct(42)        -> Other.GetProduct|{"Id":42}
  GetProductClass{Id=42}     -> GetProductClass|{"Id":42}
  GetProductByField{Id=42}   -> GetProductByField|{}
  GetProductByField{Id=43}   -> GetProductByField|{}
  GetProductPrivate(42)       -> GetProductPrivate|{}
  Ordering{b=2,A=1,Name=null} -> Ordering|{"A":1,"Name":null,"b":2}
  GetCustomerName(7) (IAmCacheable) -> customer-7
  GetCustomerAge(7)  (IAmCacheable) -> customer-7
  GetBlankKey (CacheKey "  ") -> THREW Paramore.Darker.Exceptions.ConfigurationException: Query 'GetBlankKey' implements IAmCacheable but its CacheKey returned a null, empty, or whitespace value. Provide a non-empty CacheKey.
== (d2) observable: two equal-valued instances share an entry; a field-only query conflates
  [GetProductClass{Id=1} instance A] returned "class-1" — handler ran this call: 1 (MISS), total 1
  [GetProductClass{Id=1} instance B (distinct reference, equal values)] returned "class-1" — handler ran this call: 0 (HIT), total 1
  [GetProductClass{Id=2} (control)] returned "class-2" — handler ran this call: 1 (MISS), total 2
  [GetProductByField{Id=1}] returned "field-1" — handler ran this call: 1 (MISS), total 1
  [GetProductByField{Id=2} — different value, same key] returned "field-1" — handler ran this call: 0 (HIT), total 1
  [GetProduct(5)] returned "product-5#1" — handler ran this call: 1 (MISS), total 1
  [Other.GetProduct(5) (same short name and values, other namespace)] returned "other-5#2" — handler ran this call: 1 (MISS), total 2
== (d3) IAmCacheable: the key is used verbatim, so two types can share it
  [GetCustomerName(7)] returned "Ada-7" — handler ran this call: 1 (MISS), total 1
  [GetCustomerName(7) again] returned "Ada-7" — handler ran this call: 0 (HIT), total 1
  [GetCustomerAge(7) — same CacheKey, IQuery<int>] returned "36" — handler ran this call: 1 (MISS), total 1
  [GetCustomerAge(7) again] returned "36" — handler ran this call: 0 (HIT), total 1
  [GetCustomerName(7) after the int was stored under its key] returned "Ada-7" — handler ran this call: 1 (MISS), total 2
  [GetBlankKey (CacheKey whitespace) through the processor] THREW Paramore.Darker.Exceptions.ConfigurationException: Query 'GetBlankKey' implements IAmCacheable but its CacheKey returned a null, empty, or whitespace value. Provide a non-empty CacheKey. — handler ran this call: 0, total 0
```

The probe's types are top-level in the global namespace, so `FullName` prints with no namespace; `Other.GetProduct` shows the namespace is
part of the key.

- **Without `IAmCacheable`:** `Type.FullName` + `|` + compact JSON of the public readable properties, ordinal-sorted (uppercase before
  lowercase: `A`, `Name`, `b`), `null` written. Value equality comes from the JSON, not from `Equals`: a plain class with no overrides
  shares one entry across distinct instances with equal values, exactly as a record does. Same short name in another namespace → a
  different key (control).
- **The surprise: fields are invisible.** A query whose data is in a public field (`public int Id;`) or a constructor-captured private field
  keys as `{}`, so **every instance of that type shares one entry**: `GetProductByField{Id=2}` returned `"field-1"`, the answer to `Id=1`,
  with no error. A query type used with the default generator must carry its data in public properties — a record's positional parameters
  are properties, which is why records are safe.
- **With `IAmCacheable`:** the `CacheKey` string is the whole key — no type name. Two query types returning the same string share a slot:
  here `GetCustomerName` (`string`) and `GetCustomerAge` (`int`) did not receive each other's value, but each replaced the other's entry, so
  alternating calls miss every time. The author owns uniqueness across types. A blank key throws `ConfigurationException` before the
  handler runs.

### (e) The key generator, and misconfiguration

```text
== (e1) CachingOptions.KeyGenerator
  default: ICacheKeyGenerator resolves to DefaultCacheKeyGenerator
  custom:  ICacheKeyGenerator resolves to TenantKeyGenerator
  [GetProduct(9) with TenantKeyGenerator] returned "product-9#1" — handler ran this call: 1 (MISS), total 1
  [GetProduct(9) again] returned "product-9#1" — handler ran this call: 0 (HIT), total 1
  keys the custom generator produced: tenant-a:GetProduct|{"Id":9}, tenant-a:GetProduct|{"Id":9}
  [TypeOnlyKeyGenerator: GetProduct(1)] returned "product-1#1" — handler ran this call: 1 (MISS), total 1
  [TypeOnlyKeyGenerator: GetProduct(2) — different value, same key (custom generator in effect)] returned "product-1#1" — handler ran this call: 0 (HIT), total 1
  ICacheKeyGenerator registered BEFORE AddCaching + options.KeyGenerator set: resolves to TypeOnlyKeyGenerator
== (e2) misconfiguration — runtime (ServiceCollection, first query)
  [AddCaching(), no AddHybridCache()] THREW Paramore.Darker.Exceptions.ConfigurationException: No HybridCache is registered in the DI container. Call services.AddHybridCache() (or register a HybridCache implementation such as FusionCache) before using [CacheableQueryAttributeAsync]. — handler ran this call: 0, total 0
  [AddHybridCache(), no AddCaching()] THREW Paramore.Darker.Exceptions.ConfigurationException: Decorator could not be created for type: Paramore.Darker.Caching.CacheableQueryDecoratorAsync`2[[Paramore.Darker.IQuery`1[[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]], Paramore.Darker, Version=5.0.0.0, Culture=neutral, PublicKeyToken=09af6282c6107b3e],[System.String, System.Private.CoreLib, Version=9.0.0.0, Culture=neutral, PublicKeyToken=7cec85d7bea7798e]]. Ensure it is registered in the decorator registry. — handler ran this call: 0, total 0
  [sync [CacheableQuery] on ExecuteAsync] THREW Paramore.Darker.Exceptions.ConfigurationException: Async handler has sync attribute(s) on ExecuteAsync. Use async attributes (e.g. QueryHandlerAttributeAsync) for async handlers, or switch to a sync handler with Execute. — handler ran this call: 0, total 0
  [expirationSeconds: 0] THREW Paramore.Darker.Exceptions.ConfigurationException: [CacheableQueryAttributeAsync] expirationSeconds must be a positive integer; got 0. Specify a value greater than zero so every cached query has an explicit, positive lifetime. — handler ran this call: 0, total 0
  [control: fully configured] returned "product-1#1" — handler ran this call: 1 (MISS), total 1
== (e3) misconfiguration — startup (Host + ValidatePipelines())
  [control: fully configured] host started
  [control: fully configured — first query] returned "product-1#1" — handler ran this call: 1 (MISS), total 1
  [AddCaching(), no AddHybridCache()] host started
  [AddCaching(), no AddHybridCache() — first query] THREW Paramore.Darker.Exceptions.ConfigurationException: No HybridCache is registered in the DI container. Call services.AddHybridCache() (or register a HybridCache implementation such as FusionCache) before using [CacheableQueryAttributeAsync]. — handler ran this call: 0, total 0
  [AddHybridCache(), no AddCaching()] host did NOT start: Paramore.Darker.PipelineValidation.PipelineValidationException: Pipeline validation failed with 1 error(s):
[DecoratorResolvable] Handler 'GetProductHandler': Handler 'GetProductHandler' for query 'GetProduct' in the registry path 'Async' uses 'CacheableQueryDecoratorAsync<,>', which is not registered. Register it with the container.
  [sync [CacheableQuery] on ExecuteAsync] host did NOT start: Paramore.Darker.PipelineValidation.PipelineValidationException: Pipeline validation failed with 1 error(s):
[DecoratorAttributeKind] Handler 'GetWrongKindHandler': Handler 'GetWrongKindHandler' for query 'GetWrongKind' in the registry path 'Async' carries 'CacheableQueryAttribute' on its method, which belongs to another path. Use 'QueryHandlerAttributeAsync' instead.
  [expirationSeconds: 0] host started
  [expirationSeconds: 0 — first query] THREW Paramore.Darker.Exceptions.ConfigurationException: [CacheableQueryAttributeAsync] expirationSeconds must be a positive integer; got 0. Specify a value greater than zero so every cached query has an explicit, positive lifetime. — handler ran this call: 0, total 0
```

| Misconfiguration | First query | `ValidatePipelines()` at startup |
|---|---|---|
| `AddCaching()`, no `AddHybridCache()` | `ConfigurationException` "No HybridCache is registered…", handler 0 | **host starts** — not caught |
| `AddHybridCache()`, no `AddCaching()` | `ConfigurationException` "Decorator could not be created…" | **caught** — `[DecoratorResolvable]` |
| sync `[CacheableQuery]` on `ExecuteAsync` | `ConfigurationException` "Async handler has sync attribute(s)…" (row 30's shape) | **caught** — `[DecoratorAttributeKind]` |
| `expirationSeconds: 0` | `ConfigurationException` "…must be a positive integer; got 0", handler 0 | **host starts** — not caught; "fails fast at pipeline build" (README § Expiry, ADR 0021) means the pipeline built for the **first query**, not startup |
| control: fully configured | miss, handler 1 | host starts; first query misses |

**Custom key generator.** `AddCaching(o => o.KeyGenerator = …)` takes effect (control: the default resolves `DefaultCacheKeyGenerator`;
with the option set, `TenantKeyGenerator` resolves and its keys are the ones used; a type-only generator makes `GetProduct(2)` hit
`GetProduct(1)`'s entry). Because `AddCaching` uses `TryAddSingleton`, **an `ICacheKeyGenerator` registered before `AddCaching` wins over
`CachingOptions.KeyGenerator`** (last line of (e1)). A custom generator that delegates to `DefaultCacheKeyGenerator` keeps the
`IAmCacheable` behaviour (`p14blocks/`: `tenant-a:customer-7`).

### (f) A handler exception, and a `null` result

ADR 0021 Implementation Approach step 5 (line 308) states the `null` case ("a `null` is cached (negative caching) and returned as a hit");
neither the ADR nor the README states the exception case, so both were run.

```text
== (f) a handler exception is not cached; a null result is
  [GetThrowOnce(1) 1st — handler throws] THREW System.InvalidOperationException: database unavailable — handler ran this call: 1, total 1
  [GetThrowOnce(1) 2nd — handler succeeds] returned "recovered#2" — handler ran this call: 1 (MISS), total 2
  [GetThrowOnce(1) 3rd (control: the success is cached)] returned "recovered#2" — handler ran this call: 0 (HIT), total 2
  [GetNull(1) 1st] returned <null> — handler ran this call: 1 (MISS), total 1
  [GetNull(1) 2nd] returned <null> — handler ran this call: 0 (HIT), total 1
  [GetNull(2) (control: different key)] returned <null> — handler ran this call: 1 (MISS), total 2
```

The exception reaches the caller as thrown (`InvalidOperationException`, not wrapped) and nothing is stored; the next call runs the
handler. A `null` **is** stored for the full window — "not found" is cached as firmly as a hit.

### (g) Seeing hit or miss (design § 8.1 Step 6)

```text
== (g) the hit/miss outcome on the query span
  with a tracer registered: GetProduct query: paramore.darker.cache.outcome=miss | GetProduct query: paramore.darker.cache.outcome=hit
  control, no tracer registered: <no spans>
```

An `ActivityListener` on `DarkerSemanticConventions.SourceName` (`"paramore.darker"`), with `IAmADarkerTracer` registered as
`new DarkerTracer()` (in `Paramore.Darker.Observability`) — the minimal tracer, not the reader's route, which is `AddDarkerInstrumentation`
in `Paramore.Darker.Extensions.Diagnostics` (Phase 4). The outcome reaches a reader **only** as the span attribute
`paramore.darker.cache.outcome` (and the `paramore.darker.cache.requests` counter that ADR 0021 derives from it, not run here); with no
tracer there is no span and no outcome. `CacheOutcome` is never handed to the caller.

## The page blocks (`p14blocks/`, one package: `Paramore.Darker.Caching 5.0.0`)

Built (`Build succeeded`, `NU1903` only) and run:

```text
product-42 / product-42 / handler runs 2
product-7
customer-7
keys: tenant-a:GetProduct|{"ProductId":7}, tenant-a:customer-7
```

`handler runs 2` is the tag eviction working through the reader's own blocks (populate tagged → `RemoveByTagAsync` → miss). Without
`services.AddLogging()` the first query throws `TypeInitializationException` → `ArgumentNullException (Parameter 'factory')` from
`PipelineBuilder<T>..cctor` — the known p11 C3c defect, so every page block that builds a bare `ServiceCollection` calls `AddLogging()`
(it resolves from the one package; `Microsoft.Extensions.Logging 10.0.14` is transitive).

**Registration (Steps 1 and 2):**

```csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Darker.Caching;
using Paramore.Darker.Extensions.DependencyInjection;

var services = new ServiceCollection();
services.AddLogging();
services.AddDarker()
    .AddHandlersFromAssemblies(typeof(GetProductHandler).Assembly)
    .AddCaching();
services.AddHybridCache();
```

**The attribute on an async handler (Step 3):**

```csharp
using System.Threading;
using System.Threading.Tasks;
using Paramore.Darker;
using Paramore.Darker.Caching;

public sealed record GetProduct(int ProductId) : IQuery<string>;

public sealed class GetProductHandler : QueryHandlerAsync<GetProduct, string>
{
    [CacheableQueryAttributeAsync(step: 1, expirationSeconds: 300)]
    public override Task<string> ExecuteAsync(GetProduct query, CancellationToken cancellationToken = default)
        => Task.FromResult($"product-{query.ProductId}");
}
```

**`IAmCacheable` (Step 4):**

```csharp
using Paramore.Darker;
using Paramore.Darker.Caching;

public sealed record GetCustomer(int CustomerId) : IQuery<string>, IAmCacheable
{
    public string CacheKey => $"customer-{CustomerId}";
}
```

**A custom key generator (Step 4):**

```csharp
using Paramore.Darker.Caching;

public sealed class TenantCacheKeyGenerator : ICacheKeyGenerator
{
    private readonly string _tenant;
    private readonly DefaultCacheKeyGenerator _default = new();

    public TenantCacheKeyGenerator(string tenant) => _tenant = tenant;

    public string GenerateKey(object query) => $"{_tenant}:{_default.GenerateKey(query)}";
}

// registration:
services.AddDarker()
    .AddHandlersFromAssemblies(typeof(GetProductHandler).Assembly)
    .AddCaching(options => options.KeyGenerator = new TenantCacheKeyGenerator("tenant-a"));
```

**Tag, then evict by tag (Step 5):**

```csharp
using Microsoft.Extensions.Caching.Hybrid;
using Microsoft.Extensions.DependencyInjection;
using Paramore.Darker;
using Paramore.Darker.Caching;

var queryProcessor = provider.GetRequiredService<IQueryProcessor>();
var hybridCache = provider.GetRequiredService<HybridCache>();

var context = new QueryContext();
context.Bag[CacheableQueryAttribute.CacheTag] = "product-catalogue";
var product = await queryProcessor.ExecuteAsync(new GetProduct(42), context);

// elsewhere, when the catalogue changes:
await hybridCache.RemoveByTagAsync("product-catalogue");
```

`CacheableQueryAttribute.CacheTag` is the constant for async handlers too — there is no `CacheableQueryAttributeAsync.CacheTag`.
The blocks above are excerpts of `p14blocks/Program.cs` as built; task 3.7 re-extracts them into its own page and `blockcheck` decides.

## Not run

- FusionCache as the backing `HybridCache` (`services.AddFusionCache().AsHybridCache()`, README; tested upstream with `ZiggyCreatures.FusionCache 2.6.0`). The page may name it as an alternative; it must not assert its behaviour.
- An L2 distributed cache (`IDistributedCache`) behind `HybridCache`, and serialisation failure (ADR 0021 FR13). Every result here was L1.
- The `paramore.darker.cache.requests` counter and `AddDarkerInstrumentation(emitCacheMetrics:)` — Phase 4 (Telemetry).

## Consequences for task 3.7, and for the design

- Steps 1–4 stand as design § 8.1 writes them, with three things to say that the README does not: **public properties only** in the default
  key; **`IAmCacheable` keys carry no type name**; **an `ICacheKeyGenerator` registered first beats `CachingOptions.KeyGenerator`**.
- Step 3 says the README's ordering rule (higher step = inside = skipped on a hit) — confirmed by (a3); and that `ValidatePipelines()` does
  **not** catch a missing `AddHybridCache()` or a non-positive `expirationSeconds` — the first query does.
- Step 5's mechanism is `HybridCache.RemoveByTagAsync`, from `Microsoft.Extensions.Caching.Hybrid`; `CacheTagHelper` is `internal` and
  no reader can name it (§ Defect ledger row 43). The tag binds on the populating call only.
- Step 6 has no `CacheOutcome` to show the reader; hit/miss is the `paramore.darker.cache.outcome` span attribute, which needs a tracer, and
  the counter, which needs Phase 4's page (§ Defect ledger row 44). Until that page exists, the handler-run counter is the reader's
  instrument.
- State the `null` and exception behaviour (f).
