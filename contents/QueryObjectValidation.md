---
description: "Darker can validate a query in its pipeline before your handler runs, and throws a QueryValidationException when the query is invalid."
layout:
  description:
    visible: false
---

# Query Object Validation

> **How-to** · Applies to **Darker V5** · Prerequisites: [Queries and Query Objects](/contents/QueriesAndQueryObjects.md)

Darker can validate a query in its pipeline before your handler runs, and throws a `QueryValidationException` when the query is invalid. Validation is opt-in per handler: you mark the handler's `ExecuteAsync` with `[ValidateQueryAttributeAsync]`, and you choose how the query is validated by registering one provider, DataAnnotations or FluentValidation. Simple guard clauses still belong in the query's constructor, and checks that need data belong in the handler.

## Query Validation Decorator

Validation is a [decorator](/contents/QueryPipeline.md): an attribute on the handler's execute method inserts it into the pipeline, and it runs before the handler. When the query is valid, the decorator calls the next step and your handler runs. When it is invalid, the decorator throws `QueryValidationException` and your handler never runs.

Mark the handler's `ExecuteAsync` with `[ValidateQueryAttributeAsync]`:

```csharp
using System.Threading;
using System.Threading.Tasks;
using Paramore.Darker;
using Paramore.Darker.Validation;

public sealed record OrderDto(string OrderId, string Status);

public sealed class GetOrderQuery : IQuery<OrderDto>
{
    public string OrderId { get; init; }
}

public class GetOrderQueryHandler : QueryHandlerAsync<GetOrderQuery, OrderDto>
{
    [ValidateQueryAttributeAsync(step: 1)]
    public override Task<OrderDto> ExecuteAsync(GetOrderQuery query, CancellationToken cancellationToken = default)
    {
        return Task.FromResult(new OrderDto(query.OrderId, "Shipped"));
    }
}
```

The attribute names no provider. Which rules run is decided when you register Darker, by calling `UseDataAnnotations()` or `UseFluentValidation()`, so you can change provider without touching a handler.

**Spell the attribute in full.** The async attribute's class is `ValidateQueryAttributeAsync`, so C# cannot shorten it: `[ValidateQueryAsync]` does not compile (`CS0246`). `step` is required — `[ValidateQueryAttributeAsync]` with no argument is `CS7036` — and it places validation among the handler's other decorators, like every Darker attribute. On a sync handler's `Execute`, use `[ValidateQuery(1)]`.

**The attribute is the switch.** Registering a provider validates nothing on its own: a handler without the attribute runs on an invalid query, with the provider registered.

## Query Validation with DataAnnotations

DataAnnotations reads the `System.ComponentModel.DataAnnotations` attributes on the query's properties, so there is nothing to register per query. Install the provider package:

```bash
dotnet add package Paramore.Darker.Validation.DataAnnotations
```

It brings `Paramore.Darker.Validation` and `Paramore.Darker.Extensions.DependencyInjection` with it, so it is the whole install. Then call `UseDataAnnotations()` on the builder `AddDarker()` returns:

```csharp
using System;
using System.ComponentModel.DataAnnotations;
using System.Threading;
using System.Threading.Tasks;
using Microsoft.Extensions.DependencyInjection;
using Paramore.Darker;
using Paramore.Darker.Extensions.DependencyInjection;
using Paramore.Darker.Validation;
using Paramore.Darker.Validation.DataAnnotations;

var services = new ServiceCollection();
services.AddLogging();
services.AddDarker()
    .AddHandlersFromAssemblies(typeof(GetOrderQueryHandler).Assembly)
    .UseDataAnnotations();

var queryProcessor = services.BuildServiceProvider().GetRequiredService<IQueryProcessor>();

try
{
    await queryProcessor.ExecuteAsync(new GetOrderQuery { OrderId = "", Page = 0 });
}
catch (QueryValidationException ex)
{
    foreach (var error in ex.Errors)
        Console.WriteLine($"{error.PropertyName}: {error.ErrorMessage}");
}

public sealed record OrderDto(string OrderId, string Status);

public sealed class GetOrderQuery : IQuery<OrderDto>
{
    [Required]
    public string OrderId { get; init; }

    [Range(1, 100)]
    public int Page { get; init; } = 1;
}

public class GetOrderQueryHandler : QueryHandlerAsync<GetOrderQuery, OrderDto>
{
    [ValidateQueryAttributeAsync(step: 1)]
    public override Task<OrderDto> ExecuteAsync(GetOrderQuery query, CancellationToken cancellationToken = default)
    {
        return Task.FromResult(new OrderDto(query.OrderId, "Shipped"));
    }
}
```

Both properties are invalid, so the handler does not run and the exception carries both failures:

```text
OrderId: The OrderId field is required.
Page: The field Page must be between 1 and 100.
```

## Query Validation with FluentValidation

FluentValidation keeps the rules in a validator class beside the query rather than on it. Install the provider package:

```bash
dotnet add package Paramore.Darker.Validation.FluentValidation
```

It brings `Paramore.Darker.Validation`, `Paramore.Darker.Extensions.DependencyInjection` and FluentValidation 11.12.0. Call `UseFluentValidation()`, and register an `IValidator<T>` for each query whose handler carries the attribute — `UseFluentValidation()` does not find validators for you:

```csharp
using System;
using System.Threading;
using System.Threading.Tasks;
using FluentValidation;
using Microsoft.Extensions.DependencyInjection;
using Paramore.Darker;
using Paramore.Darker.Extensions.DependencyInjection;
using Paramore.Darker.Validation;
using Paramore.Darker.Validation.FluentValidation;

var services = new ServiceCollection();
services.AddLogging();
services.AddDarker()
    .AddHandlersFromAssemblies(typeof(GetOrderQueryHandler).Assembly)
    .UseFluentValidation();
services.AddScoped<IValidator<GetOrderQuery>, GetOrderQueryValidator>();

var queryProcessor = services.BuildServiceProvider().GetRequiredService<IQueryProcessor>();

try
{
    await queryProcessor.ExecuteAsync(new GetOrderQuery { OrderId = "" });
}
catch (QueryValidationException ex)
{
    foreach (var error in ex.Errors)
        Console.WriteLine($"{error.PropertyName}: {error.ErrorMessage} ({error.ErrorCode})");
}

public sealed record OrderDto(string OrderId, string Status);

public sealed class GetOrderQuery : IQuery<OrderDto>
{
    public string OrderId { get; init; }
}

public sealed class GetOrderQueryValidator : AbstractValidator<GetOrderQuery>
{
    public GetOrderQueryValidator()
    {
        RuleFor(q => q.OrderId).NotEmpty();
    }
}

public class GetOrderQueryHandler : QueryHandlerAsync<GetOrderQuery, OrderDto>
{
    [ValidateQueryAttributeAsync(step: 1)]
    public override Task<OrderDto> ExecuteAsync(GetOrderQuery query, CancellationToken cancellationToken = default)
    {
        return Task.FromResult(new OrderDto(query.OrderId, "Shipped"));
    }
}
```

```text
OrderId: 'Order Id' must not be empty. (NotEmptyValidator)
```

A query whose handler carries the attribute but has no registered validator is a configuration error, not a pass. The first such query throws `Paramore.Darker.Exceptions.ConfigurationException`, *"No FluentValidation IValidator<GetOrderQuery> is registered. Register a validator for GetOrderQuery or remove [ValidateQueryAsync] from the handler."*, and the handler does not run. The message names the attribute by a spelling that does not compile; the attribute to remove is `[ValidateQueryAttributeAsync]`.

## Handling a Query Validation Failure

Both providers throw the same exception, so code at the edge — an API endpoint mapping a failure to a 400 response, say — catches one type whichever provider you chose. `Paramore.Darker.Validation.QueryValidationException` has the message *"Query validation failed with N error(s)."*, and its `Errors` collection holds one `QueryValidationError` per failure:

| Member | Holds | DataAnnotations | FluentValidation |
|---|---|---|---|
| `PropertyName` | the property that failed | `OrderId` | `OrderId` |
| `ErrorMessage` | the provider's message | `The OrderId field is required.` | `'Order Id' must not be empty.` |
| `AttemptedValue` | the value that failed | always `null` | the value, here the empty string |
| `ErrorCode` | the rule that failed | always `null` | the validator's code, here `NotEmptyValidator` |

The shape is the same across providers; the values are not. Key a response on `PropertyName` if it must not change when the provider does.

## Query Object Constructor Validation

Use guard clauses in the constructor for simple validation, so an invalid query cannot be created at all:

```csharp
using System;
using Paramore.Darker;

public sealed class GetOrdersPageQuery : IQuery<PagedResult<Order>>
{
    public GetOrdersPageQuery(int pageNumber, int pageSize)
    {
        if (pageNumber < 1)
            throw new ArgumentOutOfRangeException(
                nameof(pageNumber),
                pageNumber,
                "Page number must be positive");

        if (pageSize < 1 || pageSize > 100)
            throw new ArgumentOutOfRangeException(
                nameof(pageSize),
                pageSize,
                "Page size must be between 1 and 100");

        PageNumber = pageNumber;
        PageSize = pageSize;
    }

    public int PageNumber { get; }
    public int PageSize { get; }
}
```

A constructor guard throws where the query is built, before it reaches the query processor, and stops at the first failure. Pipeline validation suits a query with settable properties, and reports every failure at once.

## Query Object Validation Attributes

For ASP.NET scenarios, you can use data annotations that are validated by the framework:

```csharp
using System.Collections.Generic;
using System.ComponentModel.DataAnnotations;
using Paramore.Darker;

public sealed class SearchProductsQuery : IQuery<IReadOnlyList<Product>>
{
    [Required]
    [StringLength(100, MinimumLength = 2)]
    public string SearchTerm { get; init; } = string.Empty;

    [Range(1, 1000)]
    public int MaxResults { get; init; } = 50;
}
```

ASP.NET Core checks these attributes when it binds the query from a request, but it rejects an invalid query for you in only two cases:

- A controller marked `[ApiController]` returns 400 before the action runs
- A minimal API endpoint returns 400 once you call `builder.Services.AddValidation()`, which needs .NET 10 or later

Anywhere else ASP.NET Core lets the invalid query reach your code. A controller without `[ApiController]` runs the action with `ModelState.IsValid` set to `false`, so check it before you send the query; a minimal API without `AddValidation()` does not check the attributes at all.

The same attributes are what `UseDataAnnotations()` reads. If the query's handler carries `[ValidateQueryAttributeAsync]`, Darker rejects `SearchTerm = "a"` and `MaxResults = 0` with a `QueryValidationException` naming both properties, however the query reached the query processor — from a controller, a minimal API, a background job or a test.

## Where to Validate a Query Object

**Constructor validation (simple invariants):**

- Parameter null checks
- Range validation for numeric values
- Format validation for strings
- Basic business invariants

**Pipeline validation (`[ValidateQueryAttributeAsync]` with one provider):**

- Rules on a query that callers build through property setters
- Every failure reported at once, in one exception type
- The same rules applied whichever host sends the query

**Handler validation (rules that need data):**

- Database existence checks
- Authorization checks
- Complex business rules
- Cross-field validation

**Framework validation (ASP.NET):**

- Model binding validation
- Data annotations
- Request validation

```csharp
using System;
using System.Threading;
using System.Threading.Tasks;
using Paramore.Darker;

// Simple validation in constructor
public sealed class GetUserQuery : IQuery<User>
{
    public GetUserQuery(string email)
    {
        Email = !string.IsNullOrWhiteSpace(email)
            ? email
            : throw new ArgumentException("Email cannot be empty", nameof(email));
    }

    public string Email { get; }
}

// Complex validation in handler
public class GetUserQueryHandler : QueryHandlerAsync<GetUserQuery, User>
{
    private readonly IUserRepository _repository;

    public GetUserQueryHandler(IUserRepository repository)
    {
        _repository = repository;
    }

    public override async Task<User> ExecuteAsync(
        GetUserQuery query,
        CancellationToken cancellationToken = default)
    {
        // Check if user exists (complex validation)
        var user = await _repository.FindByEmailAsync(query.Email, cancellationToken);

        if (user == null)
            throw new UserNotFoundException($"User with email {query.Email} not found");

        return user;
    }
}
```

## Query Validation Pitfalls

**Choose one provider per application.** `UseDataAnnotations()` and `UseFluentValidation()` register the same decorator, so with both called the last call wins and the other provider's rules are skipped without a warning. A query with DataAnnotations attributes and a FluentValidation validator is checked by only one of them.

**The attribute without a provider fails.** `[ValidateQueryAttributeAsync]` with neither `Use*` call throws `ConfigurationException`, *"Decorator could not be created for type: …ValidateQueryDecoratorAsync…. Ensure it is registered in the decorator registry."*, on the first query. With `ValidatePipelines()` at the end of the registration, the host fails to start instead, with a `[DecoratorResolvable]` error.

**A sync attribute on `ExecuteAsync` does not validate.** `[ValidateQuery(1)]` on `ExecuteAsync` throws `ConfigurationException`, *"Async handler has sync attribute(s) on ExecuteAsync. …"*, before the handler runs — so the query is never validated, and the exception is not a `QueryValidationException`. `ValidatePipelines()` reports it at startup as `[DecoratorAttributeKind]`.

**`ValidatePipelines()` does not find a missing validator.** It checks that the decorator is registered, not that FluentValidation has a validator for each query, so the host starts and the first query throws the `ConfigurationException` shown in [Query Validation with FluentValidation](#query-validation-with-fluentvalidation).

## Further Reading

- [Queries and Query Objects](/contents/QueriesAndQueryObjects.md) - The query objects being validated
- [Query Pipeline and Decorators](/contents/QueryPipeline.md) - How an attribute adds a decorator, and how `step` orders them
- [Query Result Types](/contents/QueryResultTypes.md) - What a validated query returns
- [Implementing a Query Handler](/contents/ImplementAQueryHandler.md) - Where an invalid query would otherwise arrive
- [Request Validation](/contents/RequestValidation.md) - Brighter's equivalent for commands and events
