---
description: "How to run Darker queries against Entity Framework Core: tracking, eager loading, handler lifetime and compiled queries."
layout:
  description:
    visible: false
---

# Entity Framework Core Query Integration

> **How-to** · Applies to **Darker V5** · Prerequisites: [Query Patterns](/contents/QueryPatterns.md)

How to run Darker queries against Entity Framework Core: tracking, eager loading, handler lifetime and compiled queries. For the patterns these build on, see [Query Patterns](/contents/QueryPatterns.md).

## EF Core AsNoTracking for Read-Only Queries

**Always use `AsNoTracking()` for query handlers**. Since queries don't modify data, change tracking is unnecessary overhead.

```csharp
using System.Collections.Generic;
using System.Linq;
using System.Threading;
using System.Threading.Tasks;
using Microsoft.EntityFrameworkCore;

// ✅ Good: AsNoTracking for read-only queries
public override async Task<List<ProductDto>> ExecuteAsync(
    GetProductsQuery query,
    CancellationToken cancellationToken = default)
{
    return await _dbContext.Products
        .AsNoTracking()  // Disables change tracking
        .Select(p => new ProductDto { Id = p.Id, Name = p.Name })
        .ToListAsync(cancellationToken);
}
```

```csharp
using System.Collections.Generic;
using System.Linq;
using System.Threading;
using System.Threading.Tasks;
using Microsoft.EntityFrameworkCore;

// ❌ Bad: Change tracking enabled (default)
public override async Task<List<Product>> ExecuteAsync(
    GetProductEntitiesQuery query,
    CancellationToken cancellationToken = default)
{
    // Change tracking is enabled by default - unnecessary for queries!
    return await _dbContext.Products
        .ToListAsync(cancellationToken);
}
```

**Performance benefits:**
- Reduced memory usage
- Faster query execution
- No overhead for tracking entity state

## EF Core Include for Related Data (Eager Loading)

**Use `Include()` and `ThenInclude()` to load related entities** in a single query, avoiding N+1 query problems.

```csharp
using System.Linq;
using System.Threading;
using System.Threading.Tasks;
using Microsoft.EntityFrameworkCore;

// Load each Order with its Customer, and each OrderItem with its Product
public override async Task<OrderDto?> ExecuteAsync(
    GetOrderQuery query,
    CancellationToken cancellationToken = default)
{
    return await _dbContext.Orders
        .Include(o => o.Customer)           // Load related Customer
        .Include(o => o.Items)              // Load related OrderItems collection
            .ThenInclude(i => i.Product)    // Load Product for each OrderItem
        .Where(o => o.Id == query.OrderId)
        .Select(o => new OrderDto
        {
            OrderId = o.Id,
            CustomerName = o.Customer.Name,  // Access included Customer
            Items = o.Items.Select(i => new OrderItemDto
            {
                ProductName = i.Product.Name  // Access included Product
            }).ToList()
        })
        .AsNoTracking()
        .FirstOrDefaultAsync(cancellationToken);
}
```

**When to use:** When you need related data and want to avoid multiple database round trips.

**Alternative: Projection without Include:**
```csharp
using System.Linq;
using System.Threading;
using System.Threading.Tasks;
using Microsoft.EntityFrameworkCore;

// You don't need Include if you're projecting with Select
public override async Task<OrderDto?> ExecuteAsync(
    GetOrderQuery query,
    CancellationToken cancellationToken = default)
{
    return await _dbContext.Orders
        .Where(o => o.Id == query.OrderId)
        .Select(o => new OrderDto  // Projection handles joins automatically
        {
            OrderId = o.Id,
            CustomerName = o.Customer.Name,  // EF Core joins automatically
            ItemCount = o.Items.Count()
        })
        .AsNoTracking()
        .FirstOrDefaultAsync(cancellationToken);
}
```

## Scoped Handler Lifetime for EF Core

Darker resolves each query's handler from a DI scope, so a handler can take the `DbContext` that EF Core registers as Scoped. Which `DbContext` it gets depends on the handler lifetime and on whether Darker can join the request's scope:

- **By default, and with `QueryProcessorLifetime = ServiceLifetime.Scoped`**, Darker creates a new scope for each query. The handler gets its own `DbContext`, not the one your controller or endpoint received in the same request, and Darker disposes it after the query. A Scoped `QueryProcessor` does not change this: the scope Darker creates for the query is still a sibling of the request's scope, not a child of it.
- **To share the request's `DbContext`**, set `HandlerLifetime = ServiceLifetime.Scoped` and call `AddDarkerRequestScope()` from the `Paramore.Darker.Extensions.AspNetCore` package. The handler then resolves from the request's scope, and ASP.NET Core disposes the `DbContext` at the end of the request. Both are needed: with a Transient handler, `AddDarkerRequestScope()` still gives each query its own scope.

```csharp
using Microsoft.Extensions.DependencyInjection;
using Paramore.Darker.Extensions.DependencyInjection;

// Paramore.Darker.Extensions.AspNetCore: offer the request's scope to Darker
builder.Services.AddDarkerRequestScope();

builder.Services.AddDarker(options =>
{
    // Resolve handlers from the request's scope, so they share its DbContext
    options.HandlerLifetime = ServiceLifetime.Scoped;
})
.AddHandlersFromAssemblies(typeof(Program).Assembly);
```

Queries in one request then share one `DbContext`. A `DbContext` does not support concurrent operations, so if you run queries in one request concurrently — for example with `Task.WhenAll` — call `AddDarkerRequestScope(ScopeAffinity.AlwaysNew)` instead, which gives each query its own scope again.

The default `HandlerLifetime` is `Transient`, so a handler shares the request's `DbContext` only once you set it to `Scoped` and call `AddDarkerRequestScope()`: [Sharing the Request Scope with Darker](/contents/DarkerRequestScope.md) walks through the setup step by step.

For more details, see [Darker Configuration Reference](/contents/DarkerConfigurationReference.md#darker-query-processor-lifetime).

## EF Core Compiled Queries

**Use compiled queries for frequently executed queries** to improve performance by caching the query translation.

```csharp
using Microsoft.EntityFrameworkCore;
using Paramore.Darker;
using System;
using System.Linq;
using System.Threading;
using System.Threading.Tasks;

public class GetCustomerByIdQueryHandler : QueryHandlerAsync<GetCustomerByIdQuery, CustomerDto?>
{
    private static readonly Func<ApplicationDbContext, int, CancellationToken, Task<CustomerDto?>>
        CompiledQuery = EF.CompileAsyncQuery(
            (ApplicationDbContext context, int customerId, CancellationToken ct) =>
                context.Customers
                    .Where(c => c.Id == customerId)
                    .Select(c => new CustomerDto
                    {
                        Id = c.Id,
                        Name = c.Name,
                        Email = c.Email
                    })
                    .AsNoTracking()
                    .FirstOrDefault());

    private readonly ApplicationDbContext _dbContext;

    public GetCustomerByIdQueryHandler(ApplicationDbContext dbContext)
    {
        _dbContext = dbContext;
    }

    public override async Task<CustomerDto?> ExecuteAsync(
        GetCustomerByIdQuery query,
        CancellationToken cancellationToken = default)
    {
        return await CompiledQuery(_dbContext, query.CustomerId, cancellationToken);
    }
}
```

**When to use:** Hot-path queries executed frequently (thousands of times per second).

**Trade-offs:**
- ✅ Faster query execution (cached translation)
- ❌ More complex code
- ❌ Only beneficial for high-frequency queries

## Further Reading

- [Query Patterns](/contents/QueryPatterns.md) - Performance guidance and a worked example
- [Parameterized Query Patterns](/contents/ParameterizedQueryPatterns.md) - Lookups, filtered lists and multi-criteria search
- [Pagination Query Patterns](/contents/PaginationQueryPatterns.md) - Offset-based and cursor-based paging
- [Projection Query Patterns](/contents/ProjectionQueryPatterns.md) - Returning only the fields a caller needs
- [Collection and Aggregation Query Patterns](/contents/AggregationQueryPatterns.md) - Collections, counts and summary statistics
