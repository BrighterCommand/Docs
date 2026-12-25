---
description: "Darker caches a query's result with CacheableQueryAttributeAsync, so a repeated query is answered from a HybridCache without running the handler."
layout:
  description:
    visible: false
---

# Darker Caching

> **How-to** · Applies to **Darker V5** · Prerequisites: [Darker Basic Configuration](/contents/DarkerBasicConfiguration.md)

Darker caches a query's result with `[CacheableQueryAttributeAsync]`, so a repeated query is answered from a [`HybridCache`](/contents/Glossary.md#hybrid-cache) without running the handler. Caching is a [decorator](/contents/Glossary.md#query-decorator) in the query pipeline: you opt a handler in with the attribute, and Darker stores its result under a key derived from the query. When the same query arrives again within the expiry window, that is a *cache hit*: the decorator returns the stored result and your handler does not run.

## Step 1: Add Darker Caching

Install the caching package:

```bash
dotnet add package Paramore.Darker.Caching --version 5.0.0
```

It brings `Paramore.Darker`, `Paramore.Darker.Extensions.DependencyInjection` and `Microsoft.Extensions.Caching.Hybrid` with it, so it is the whole install. Then call `AddCaching()` on the builder that `AddDarker()` returns:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Darker.Caching;
using Paramore.Darker.Extensions.DependencyInjection;

var services = new ServiceCollection();
services.AddLogging();

services.AddDarker()
    .AddHandlersFromAssemblies(typeof(Program).Assembly)
    .AddCaching();
```

`AddCaching()` registers the caching decorators and a default cache key generator. If you build a `ServiceCollection` yourself, as here, call `AddLogging()` too: without it the first query throws a `TypeInitializationException`.

## Step 2: Register a HybridCache

`AddCaching()` does not register a cache. Darker resolves `HybridCache` from the container, so you choose the backing cache with your own registration. Microsoft's implementation is one call:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Darker.Caching;
using Paramore.Darker.Extensions.DependencyInjection;

var services = new ServiceCollection();
services.AddLogging();

services.AddDarker()
    .AddHandlersFromAssemblies(typeof(Program).Assembly)
    .AddCaching();

services.AddHybridCache();
```

FusionCache also provides a `HybridCache` implementation, which the package README names as an alternative.

**Forget this call and your application still starts.** `ValidatePipelines()` does not detect a missing `HybridCache`; the first cached query throws `ConfigurationException`: *"No HybridCache is registered in the DI container. Call services.AddHybridCache() …"*. A missing `AddCaching()` is different: `ValidatePipelines()` reports it at startup as `[DecoratorResolvable]`.

## Step 3: Mark a Handler Cacheable

Put `[CacheableQueryAttributeAsync]` on the handler's `ExecuteAsync`, with a pipeline step and a lifetime in seconds:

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

**Spell the attribute in full.** The class is `CacheableQueryAttributeAsync`, so `[CacheableQueryAsync]` does not compile (`CS0246`), and both arguments are required (`CS7036` without `expirationSeconds`). On a sync handler's `Execute`, use `[CacheableQuery(step: 1, expirationSeconds: 300)]`. The sync attribute on `ExecuteAsync` compiles, then throws `ConfigurationException` on the first query; `ValidatePipelines()` reports it at startup as `[DecoratorAttributeKind]`.

**The step decides what a hit skips.** A hit returns before the rest of the pipeline runs, so a decorator with a higher step than the cache runs only on a miss, and one with a lower step runs on every call. Give the cache a higher step than anything that must see every query.

What the decorator stores:

- **Expiry is absolute.** `expirationSeconds` counts from when the entry is stored; reading the entry does not extend it. It must be positive: `expirationSeconds: 0` throws `ConfigurationException` on the first query, and `ValidatePipelines()` does not catch it.
- **An exception is not cached.** It reaches the caller as the handler threw it, and the next call runs the handler again.
- **A `null` result is cached.** "Not found" is stored for the full lifetime, like any other result.

## Step 4: Choose the Cache Key

By default the key is the query's full type name, a `|`, and the query's public readable properties as compact JSON in ordinal name order, with `null` values written: Step 3's `GetProduct(42)`, declared in a namespace `Shop`, keys as `Shop.GetProduct|{"ProductId":42}`. Two instances with equal property values share one entry, whether the query is a record or a plain class.

**Keep a query's data in public properties.** Fields are not part of the default key. A query that holds its data in a public field, or in a private field captured by its constructor, keys as `{}`, so every instance shares one entry and a second query is answered with the first query's result, with no error. A record's positional parameters are properties, so records are safe.

To control the key for one query type, implement `IAmCacheable`:

```csharp
using Paramore.Darker;
using Paramore.Darker.Caching;

public sealed record GetCustomer(int CustomerId) : IQuery<string>, IAmCacheable
{
    public string CacheKey => $"customer-{CustomerId}";
}
```

The `CacheKey` is used as the whole key, with no type name added, so it must be unique across query types: two types that return the same key share one slot, and each replaces the other's entry, so alternating calls miss every time. A null, empty or whitespace `CacheKey` throws `ConfigurationException` before the handler runs.

To change the key for every query, implement `ICacheKeyGenerator` and pass it to `AddCaching()`. Delegating to `DefaultCacheKeyGenerator` keeps the behaviour above, including `IAmCacheable`:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Darker.Caching;
using Paramore.Darker.Extensions.DependencyInjection;

var services = new ServiceCollection();
services.AddLogging();

services.AddDarker()
    .AddHandlersFromAssemblies(typeof(Program).Assembly)
    .AddCaching(options => options.KeyGenerator = new TenantCacheKeyGenerator("tenant-a"));

services.AddHybridCache();

public sealed class TenantCacheKeyGenerator : ICacheKeyGenerator
{
    private readonly string _tenant;
    private readonly DefaultCacheKeyGenerator _default = new();

    public TenantCacheKeyGenerator(string tenant) => _tenant = tenant;

    public string GenerateKey(object query) => $"{_tenant}:{_default.GenerateKey(query)}";
}
```

`AddCaching()` adds the generator only if none is registered, so an `ICacheKeyGenerator` you register in the container before `AddCaching()` wins over `CachingOptions.KeyGenerator`.

## Step 5: Evict a Cache Entry by Tag

To remove entries before they expire, tag them when they are stored and evict by tag. Put the tag in the query context's `Bag` under `CacheableQueryAttribute.CacheTag`, then call `HybridCache.RemoveByTagAsync` when the data changes:

```csharp
using System.Threading;
using System.Threading.Tasks;
using Microsoft.Extensions.Caching.Hybrid;
using Paramore.Darker;
using Paramore.Darker.Caching;

public sealed record GetProductSummary(int ProductId) : IQuery<string>;

public sealed class ProductCatalogue(IQueryProcessor queryProcessor, HybridCache hybridCache)
{
    private const string CatalogueTag = "product-catalogue";

    public Task<string> GetProductSummaryAsync(int productId, CancellationToken cancellationToken = default)
    {
        var context = new QueryContext();
        context.Bag[CacheableQueryAttribute.CacheTag] = CatalogueTag;
        return queryProcessor.ExecuteAsync(new GetProductSummary(productId), context, cancellationToken);
    }

    public ValueTask CatalogueChangedAsync(CancellationToken cancellationToken = default)
        => hybridCache.RemoveByTagAsync(CatalogueTag, cancellationToken);
}
```

`GetProductSummary`'s handler carries `[CacheableQueryAttributeAsync]` as in Step 3. The constant lives on the sync `CacheableQueryAttribute` and serves async handlers too. Eviction is `HybridCache`'s own API, from `Microsoft.Extensions.Caching.Hybrid`; Darker adds none.

**Tag every call, not the first.** The tag applies only on the call that fills the entry. An entry stored by a call without the tag is untagged, and `RemoveByTagAsync` leaves it in place; a tag on a call that hits changes nothing. Routing every call for the query through one method, as `ProductCatalogue` does, keeps the tag on all of them. A `Bag` value that is not a string, such as an `int`, stores the entry untagged, without an error.

To evict one entry rather than a group, call `HybridCache.RemoveAsync` with its key; `DefaultCacheKeyGenerator` is public, so you can compute the key.

## Step 6: Confirm a Cache Hit

The simplest check is the handler itself: it runs only on a miss. Here is Step 3's handler with a log line; a repeated query that writes no line was answered from the cache:

```csharp
using System.Threading;
using System.Threading.Tasks;
using Microsoft.Extensions.Logging;
using Paramore.Darker;
using Paramore.Darker.Caching;

public sealed record GetProduct(int ProductId) : IQuery<string>;

public sealed class GetProductHandler(ILogger<GetProductHandler> logger) : QueryHandlerAsync<GetProduct, string>
{
    [CacheableQueryAttributeAsync(step: 1, expirationSeconds: 300)]
    public override Task<string> ExecuteAsync(GetProduct query, CancellationToken cancellationToken = default)
    {
        logger.LogInformation("Cache miss: loading product {ProductId}", query.ProductId);
        return Task.FromResult($"product-{query.ProductId}");
    }
}
```

Run `GetProduct(42)` twice and the line appears once; `GetProduct(43)` writes it again, because it has a different key. The cache is per service provider, so a second container starts empty.

Darker also records the outcome on the query's tracing span, as the attribute `paramore.darker.cache.outcome` with the value `hit` or `miss`. It is there only when Darker tracing is on, that is, when an `IAmADarkerTracer` is registered; with no tracer there is no span and no outcome. No Darker API returns the outcome to your code.

## Further Reading

- [Query Pipeline and Decorators](/contents/QueryPipeline.md) — how decorators and their steps form the pipeline the cache sits in
- [Darker Configuration Reference](/contents/DarkerConfigurationReference.md) — query processor lifetime and handler registration options
- [Darker Basic Configuration](/contents/DarkerBasicConfiguration.md) — registering Darker and its handlers
- The design rationale for the caching decorator: `Darker/docs/adr/0021-caching-decorator-architecture.md`
