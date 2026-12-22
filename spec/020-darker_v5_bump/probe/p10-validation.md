# P10 — `[ValidateQuery]`, `UseDataAnnotations()` and `UseFluentValidation()` at 5.0.0

**Task:** 2.5 (`design.md` § 9 P10, § 3 row 2.4; obligation 10). **Run:** 2026-12-21, `PATH=/usr/local/share/dotnet:$PATH`, .NET SDK
9.0.100 (`global.json`), `net9.0` console projects under the session scratchpad with `PackageReference`s to the released packages only —
no `ProjectReference` into `../Darker`:

- `p10/` — the behaviour probe: `Paramore.Darker`, `Paramore.Darker.Extensions.DependencyInjection`, `Paramore.Darker.Validation`,
  `Paramore.Darker.Validation.DataAnnotations`, `Paramore.Darker.Validation.FluentValidation` (all `5.0.0`) and
  `Microsoft.Extensions.Hosting 9.0.0`
- `p10spell/` — attribute spellings, same packages, compile only
- `p10block1/`–`p10block3/` — the three candidate page blocks, **each in its own project with exactly one package reference**, so a
  block that builds proves both its `using`s and its install line

Source read only at the tag: `git -C ../Darker show 5.0.0:<path>`.

## Method

`p10/` follows p6 and p9. One query type `Q` carries **both** DataAnnotations attributes (`[Required] OrderId`, `[Range(1, 100)] Page`)
and a FluentValidation validator (`RuleFor(q => q.CustomerName).NotEmpty()`), so the two providers judge **different properties** and
the `PropertyName`s that come back name the provider that ran. Every handler counts its own executions; "handler ran: 0" proves the
pipeline stopped before the handler. Each case registers **one** handler alone (`AddAsyncHandlers`/`AddHandlers` with an explicit
`Register`) and runs twice:

- **Runtime** — `ServiceCollection` → `BuildServiceProvider()` → one `ExecuteAsync`/`Execute`. No validation.
- **Startup** — `Host.CreateApplicationBuilder()`, the same registration with `.ValidatePipelines()` last, `host.StartAsync()`; if the host
  starts, the same single query.

Runtime and startup agree on every case where the host starts, so the tables give one result and say where startup differs.

## The source at the tag

| Type | Namespace · package | Shape at 5.0.0 |
|---|---|---|
| `ValidateQueryAttribute` | `Paramore.Darker.Validation` · `Paramore.Darker.Validation` | `: QueryHandlerAttribute`, ctor `(int step)`; decorator `ValidateQueryDecorator<,>` (abstract) |
| `ValidateQueryAttributeAsync` | the same | `: QueryHandlerAttributeAsync`, ctor `(int step)`; decorator `ValidateQueryDecoratorAsync<,>` (abstract) |
| `QueryValidationException` | the same | `sealed : Exception`; `IReadOnlyCollection<QueryValidationError> Errors`; message `$"Query validation failed with {errors.Count} error(s)."` |
| `QueryValidationError` | the same | `sealed record (string PropertyName, string ErrorMessage, object? AttemptedValue = null, string? ErrorCode = null)` |
| `UseDataAnnotations()` | `Paramore.Darker.Validation.DataAnnotations` · `Paramore.Darker.Validation.DataAnnotations` | extension on `IDarkerHandlerBuilder`; adds two **transient** open-generic descriptors, `ValidateQueryDecorator<,>` → `DataAnnotationsQueryValidatorDecorator<,>` and the async pair |
| `UseFluentValidation()` | `Paramore.Darker.Validation.FluentValidation` · `Paramore.Darker.Validation.FluentValidation` | the same two descriptors, mapped to `FluentValidationQueryValidatorDecorator[Async]<,>`, which resolve `IValidator<>` of `query.GetType()` from `IServiceProvider` and throw `ConfigurationException` if none |

**Package graph (nuspecs at 5.0.0):** `Paramore.Darker.Validation` → `Paramore.Darker`; `…Validation.DataAnnotations` →
`…Validation` + `…Extensions.DependencyInjection`; `…Validation.FluentValidation` → the same two + `FluentValidation 11.12.0`. So one
provider package is the whole install, and `UseFluentValidation()` does **not** register validators: the application registers
`IValidator<TQuery>` itself (`FluentValidation.DependencyInjectionExtensions`' `AddValidatorsFromAssembly` is not a dependency).

## Attribute spelling (`p10spell/`, `dotnet build`)

| Line | Result |
|---|---|
| `[ValidateQueryAsync(1)]` — the spelling in ADR 0020 Implementation Approach step 7 **and in the async FluentValidation decorator's own exception message** (below) | `error CS0246: The type or namespace name 'ValidateQueryAsync' could not be found` and the same for `'ValidateQueryAsyncAttribute'` |
| `[ValidateQueryAttributeAsync(1)]` — **control** | no diagnostic |
| `[ValidateQueryAttributeAsync(step: 1)]` | no diagnostic |
| `[ValidateQueryAttributeAsync]` | `error CS7036: There is no argument given that corresponds to the required parameter 'step'` |

The p9 pattern again: the async attribute is `<Name>AttributeAsync`, so C# cannot shorten it. On `Execute`, `[ValidateQuery(1)]` resolves to
`ValidateQueryAttribute`.

## Results — async handlers (`[ValidateQueryAttributeAsync(1)]` on `ExecuteAsync`)

| Case | Result (runtime; startup identical unless stated) |
|---|---|
| **DA-valid control:** `UseDataAnnotations()`, valid query | returned — `handler ran: 1` |
| **DA-invalid:** `UseDataAnnotations()`, `OrderId = null`, `Page = 0` | `Paramore.Darker.Validation.QueryValidationException` — `handler ran: 0`; message `Query validation failed with 2 error(s).`; `Errors`: `PropertyName=OrderId · ErrorMessage=The OrderId field is required. · AttemptedValue=null · ErrorCode=null` and `PropertyName=Page · ErrorMessage=The field Page must be between 1 and 100. · AttemptedValue=null · ErrorCode=null`; thrown at `ValidateQueryDecoratorAsync`2.ExecuteAsync` |
| **DA known-absent:** the same invalid query, handler **without** the attribute, `UseDataAnnotations()` registered | returned — `handler ran: 1` |
| **FV-valid control:** `UseFluentValidation()` + `AddScoped<IValidator<Q>, QValidator>()`, valid query | returned — `handler ran: 1` |
| **FV-invalid:** the same, `CustomerName = ""` | `QueryValidationException` — `handler ran: 0`; `Query validation failed with 1 error(s).`; `PropertyName=CustomerName · ErrorMessage='Customer Name' must not be empty. · AttemptedValue= (the empty string) · ErrorCode=NotEmptyValidator` |
| **FV known-absent:** the invalid query, handler without the attribute | returned — `handler ran: 1` |
| **FV, no `IValidator<Q>` registered**, valid query | `Paramore.Darker.Exceptions.ConfigurationException: No FluentValidation IValidator<Q> is registered. Register a validator for Q or remove [ValidateQueryAsync] from the handler.` — `handler ran: 0`. **Startup: `host started`** — `ValidatePipelines()` does not look for validators; the first query throws the same |
| **Attribute, no `Use*` call** | `ConfigurationException: Decorator could not be created for type: Paramore.Darker.Validation.ValidateQueryDecoratorAsync`2[[Paramore.Darker.IQuery`1[[System.String …]] …]]. Ensure it is registered in the decorator registry.` — `handler ran: 0`. **Startup: host does not start** — `PipelineValidationException: Pipeline validation failed with 1 error(s): [DecoratorResolvable] Handler 'AsyncValidated': … uses 'ValidateQueryDecoratorAsync<,>', which is not registered. Register it with the container.` |
| **Wrong kind:** sync `[ValidateQuery(1)]` on `ExecuteAsync` + `UseDataAnnotations()`, invalid query | `ConfigurationException: Async handler has sync attribute(s) on ExecuteAsync. Use async attributes (e.g. QueryHandlerAttributeAsync) for async handlers, or switch to a sync handler with Execute.` — `handler ran: 0`, so **the invalid query is not validated and the message is not a validation error**. Startup: `[DecoratorAttributeKind] … carries 'ValidateQueryAttribute' on its method, which belongs to another path. Use 'QueryHandlerAttributeAsync' instead.` |

**What the controls prove.** Each provider's valid query reaches the handler and its invalid twin does not, so the throw is the decorator
judging the query, not a pipeline that always throws. The known-absent cases send the **same invalid query** to a handler without the
attribute, with the provider still registered, and it runs: registering a provider validates nothing; the attribute is the switch. Each
of the three could fail, and the misconfiguration rows show the instrument reporting something other than `QueryValidationException`
when the wiring is wrong.

## Results — sync handlers (`[ValidateQuery(1)]` on `Execute`)

| Case | Result (runtime and startup) |
|---|---|
| DA-valid control | returned — `handler ran: 1` |
| DA-invalid | `QueryValidationException`, the same two errors as async — `handler ran: 0`; thrown at `ValidateQueryDecorator`2.Execute` |
| DA known-absent (no attribute) | returned — `handler ran: 1` |
| FV-valid control / FV-invalid | returned `handler ran: 1` / `QueryValidationException`, `CustomerName`, `NotEmptyValidator` — `handler ran: 0` |
| FV, no `IValidator<Q>` | `ConfigurationException: … or remove [ValidateQuery] from the handler.` — `handler ran: 0`; host starts |

## Both providers registered — the last `Use*` wins, and only one runs

Both `Use*` calls add a descriptor for the **same** service type (`ValidateQueryDecoratorAsync<,>`), and the container resolves the last.

| Registration | Query (DA verdict / FV verdict) | Result |
|---|---|---|
| `.UseDataAnnotations().UseFluentValidation()` | ok / bad | `QueryValidationException`, `CustomerName` only |
| the same | **bad / ok** | **returned — `handler ran: 1`**: the DataAnnotations failures on `OrderId` and `Page` are not reported |
| `.UseFluentValidation().UseDataAnnotations()` | **ok / bad** | **returned — `handler ran: 1`**: the FluentValidation failure is not reported |
| the same | bad / ok | `QueryValidationException`, `OrderId` and `Page` only |

This is ADR 0020's design, not a fault: § *Alternatives Considered* chooses "one `[ValidateQuery]` whose provider is swapped at
registration", and the ADR never describes two providers at once. **A query that carries DataAnnotations attributes and a FluentValidation
validator is validated by whichever `Use*` was called last, silently** — no warning, and `ValidatePipelines()` starts the host. Task 2.10
says "choose one provider per application" and does not show both.

## The blocks task 2.10 prints — compiled and run against 5.0.0

Each block is the whole of `Block.cs` in its own project; the project's single `PackageReference` is the install line the page gives.
`dotnet build` → `Build succeeded.` with no `CS` warning for all three; blocks 2 and 3 were also run.

**1. The attribute** — `p10block1/`, `PackageReference Include="Paramore.Darker.Validation" Version="5.0.0"`, `OutputType` Library:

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

**2. DataAnnotations** — `p10block2/`, `PackageReference Include="Paramore.Darker.Validation.DataAnnotations" Version="5.0.0"` alone:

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

Output (`dotnet run`, exit 0):

```text
OrderId: The OrderId field is required.
Page: The field Page must be between 1 and 100.
```

**3. FluentValidation** — `p10block3/`, `PackageReference Include="Paramore.Darker.Validation.FluentValidation" Version="5.0.0"` alone
(`FluentValidation 11.12.0` arrives transitively):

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

Output (`dotnet run`, exit 0):

```text
OrderId: 'Order Id' must not be empty. (NotEmptyValidator)
```

The valid-query control for blocks 2 and 3 is the DA-valid and FV-valid rows above: same packages, same attribute, same registration.

## What task 2.10 prints

- **Spelling.** On `ExecuteAsync`: `[ValidateQueryAttributeAsync(step: 1)]`. On `Execute`: `[ValidateQuery(1)]`. Never
  `[ValidateQueryAsync]` (`CS0246`), even though ADR 0020 and the FluentValidation decorator's own exception message use it — the page
  quotes that message verbatim if it quotes it at all, and says the attribute to remove is `[ValidateQueryAttributeAsync]`. Never the sync
  attribute on `ExecuteAsync`: it does not validate, it throws `ConfigurationException` before the handler.
- **Install:** one provider package, `Paramore.Darker.Validation.DataAnnotations` or `Paramore.Darker.Validation.FluentValidation`, at
  `5.0.0`; it brings `Paramore.Darker.Validation` and `Paramore.Darker.Extensions.DependencyInjection`.
- **Registration:** `services.AddDarker()` → `.UseDataAnnotations()` or `.UseFluentValidation()` on the `IDarkerHandlerBuilder`. For
  FluentValidation the application also registers each `IValidator<TQuery>`; without it the first query throws `ConfigurationException`
  and **`ValidatePipelines()` does not catch it** (the host starts).
- **The exception:** `Paramore.Darker.Validation.QueryValidationException`, message `Query validation failed with N error(s).`; the failing
  member is `Errors[i].PropertyName`, beside `ErrorMessage`, `AttemptedValue` and `ErrorCode`. DataAnnotations leaves `AttemptedValue` and
  `ErrorCode` null; FluentValidation fills both (`NotEmptyValidator`). Same shape, different values — ADR 0020 § *Risks* says so.
- **Opt-in:** registering a provider validates nothing; a handler without the attribute runs on an invalid query (both known-absent rows).
- **One provider per application:** with both `Use*` calls the last wins and the other's rules are silently skipped.
- **`ValidatePipelines()` catches** a missing `Use*` call (`[DecoratorResolvable]`) and a sync attribute on `ExecuteAsync`
  (`[DecoratorAttributeKind]`) at host start; it does **not** catch a missing FluentValidation validator.

No defect outside ledger rows 1–37: no page under `contents/` names `ValidateQuery`, `QueryValidationException`, `Paramore.Darker.Validation`,
`UseDataAnnotations` or `UseFluentValidation` outside `RequestValidation.md`'s Brighter content (`grep -rn` of the five names over
`contents/`, minus that page → 0 lines); its one Darker sentence, 517–518, is task 2.11's. `QueryObjectValidation.md`'s claim that Darker
has no validation of its own is § *Phase 2 read* row 12, owned by task 2.10. The `[ValidateQueryAsync]` spelling lives in `../Darker` (ADR
and exception text), which this repository does not change; it is guidance for 2.10, not a published error.
