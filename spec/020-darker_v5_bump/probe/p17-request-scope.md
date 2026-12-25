# P17 — the request scope at 5.0.0, in a real ASP.NET Core host, with controls

**Results for task 4.7 (`DarkerRequestScope.md`):**

- **The claim holds.** With `AddDarkerRequestScope()` and `HandlerLifetime = ServiceLifetime.Scoped`, the Scoped service a query
  handler receives is the **same instance** the endpoint received in the same HTTP request, for `ExecuteAsync` and for `Execute`
  (`join`: SAME ×3). **Control:** the same program without `AddDarkerRequestScope()` gives the handler a **different** instance
  (`none`: DIFFERENT ×3). This re-measures, with a Scoped `Guid` stand-in, what p12 R5/R3 measured with a real EF Core `DbContext`.
- **Both halves are needed.** With `AddDarkerRequestScope()` and the default `HandlerLifetime` (which is **`Transient`**, not
  Singleton; `DarkerOptions.cs` at the tag) the handler gets its own instance and Darker logs one Warning (`transient+join`).
- **Order: at runtime it does not matter.** `AddDarker(…)` first and `AddDarkerRequestScope()` after still shares (`reverse`: SAME),
  with or without `ValidatePipelines()` on the chain (`reverse+validate`: starts clean, SAME). The order matters to **validation
  only**, because `ValidatePipelines()` reads a snapshot of the service collection taken when it is called:
  - a provider registered after the call is invisible to it, so a misconfiguration goes unreported — `transient+reverse+validate`
    starts with *"found no problems"* and then silently does not share, where the control in the right order
    (`transient+join+validate`) stops the host with `[InertScopeAffinity]`;
  - with `DefaultScopeAffinity = JoinAmbient`, a provider registered after the call is reported **missing** and stops the host
    (`defaultjoin+reverse+validate`); control `defaultjoin+join+validate` starts and shares.
  So the README's rule — register the request scope before a chain that ends in `ValidatePipelines()`, or hold the builder and call
  `ValidatePipelines()` last (`held+validate`: starts clean, SAME) — is about what validation can see, not about `AddDarker`.
- **Concurrent queries.** Under `JoinAmbient`, two queries run under `Task.WhenAll` in one request share the request's Scoped
  instance **and one handler instance** (`/two-quiet`: SHARED, `handlerInstances=one`), and a stand-in for `DbContext`'s concurrency
  check throws on the second (`/two`: 1 of 2 queries threw). With `AddDarkerRequestScope(ScopeAffinity.AlwaysNew)` the two get
  separate instances and neither throws (`alwaysnew`: SEPARATE, no exception).
- **`AlwaysNew` is not per query.** `ScopeAffinity` is set once, by `AddDarkerRequestScope(affinity)` /
  `AddDarkerScopeProvider<T>(affinity)` or by `DarkerOptions.DefaultScopeAffinity`, and applies to every query the processor runs.
  There is no per-query or per-call affinity at 5.0.0. So `AlwaysNew` also stops the **single** query sharing with the endpoint
  (`alwaysnew` `/one`: DIFFERENT) — it is the `none` behaviour with the provider registered.
- **Singleton handler** (not the default; set explicitly). In Production the handler captures one Scoped instance from the root for the
  life of the app (`singleton+join`, `singleton+none`: the handler's id is one value across every request, DIFFERENT from the
  endpoint's); with `AddDarkerRequestScope()` Darker logs one Warning. In Development, `WebApplication` builds the container with
  scope validation and **the host fails to build** (`Cannot consume scoped service 'RequestCorrelation' from singleton …`). With
  `ValidatePipelines()` the host stops on `[InertScopeAffinity]` and reports one `[CaptiveDependency]` warning per Scoped parameter.

**Task:** 4.4 (`design.md` § 8.4; obligation 10). **Run:** 2026-12-25 at Docs `4e1aafb`, `PATH=/usr/local/share/dotnet:$PATH`, .NET
SDK 9.0.100 (`global.json`, `{ "sdk": { "version": "9.0.100", "rollForward": "latestFeature" } }`), one `Microsoft.NET.Sdk.Web`
`net9.0` project under the session scratchpad (`p17web/`), `PackageReference` only (no `ProjectReference` into `../Darker`).
`dotnet list package` → `Paramore.Darker` 5.0.0, `Paramore.Darker.Extensions.AspNetCore` 5.0.0,
`Paramore.Darker.Extensions.DependencyInjection` 5.0.0. Every scenario ran in its own process, twice; the two outputs were identical
once the eight-hex-digit ids were masked (`sed -E 's/=[0-9a-f]{8}/=X/g'` of both, then `diff` → no difference; 19 scenarios each).

Source read only at the tag (`1c259a2`), with `git -C ../Darker show 5.0.0:<path>`:
`src/Paramore.Darker/ScopeAffinity.cs`; `src/Paramore.Darker.Extensions.AspNetCore/*.cs`;
`src/Paramore.Darker.Extensions.DependencyInjection/{DarkerOptions,ServiceCollectionExtensions,ServiceProviderComponentFactory,ScopeAffinityRegistration,ScopeConfigurationRules,PipelineValidationExtensions}.cs`;
`README.md`; `release_notes.md` (spec 015); `samples/SampleMinimalApi/Program.cs`.

## The source at the tag

- `ScopeAffinity` (namespace `Paramore.Darker`) is an enum: `AlwaysNew = 0`, `JoinAmbient`. The name and members match the task text.
- **Where it is set.** Three places, all registration-time: `AddDarkerRequestScope(this IServiceCollection services, ScopeAffinity
  affinity = ScopeAffinity.JoinAmbient)` (package `Paramore.Darker.Extensions.AspNetCore`, namespace
  `Paramore.Darker.Extensions.DependencyInjection`); `AddDarkerScopeProvider<TProvider>(affinity = JoinAmbient)`; and
  `DarkerOptions.DefaultScopeAffinity` (default `AlwaysNew`). The first two `Replace` a singleton `ScopeAffinityRegistration`, which
  overrides the option. `BuildQueryProcessor` reads `affinityRegistration?.Affinity ?? options.DefaultScopeAffinity` once, when the
  `QueryProcessor` is built, and hands it to `ServiceProviderComponentFactory`, which evaluates adoption once
  (`_adoptionEnabled`). Nothing on `IQueryProcessor`, `IQueryContext` or a query chooses an affinity.
- `AddDarkerRequestScope` calls `AddHttpContextAccessor()` and `AddDarkerScopeProvider<HttpContextScopeProvider>(affinity)`. The
  provider offers `HttpContext.RequestServices` in an `HttpRequestScope` whose `Dispose` does nothing.
- **Adoption** (`EvaluateAdoption`) needs `affinity == JoinAmbient`, `HandlerLifetime == Scoped` and a provider; otherwise
  `AdoptionDiagnostics.WarnOnce` logs one Warning naming the reason. `CreatePipelineScope()` returns `null` for a Singleton handler
  lifetime, and `Resolve` then resolves from the root provider.
- **`DarkerOptions` defaults:** `HandlerLifetime = Transient`, `QueryProcessorLifetime = Singleton`, `DefaultScopeAffinity = AlwaysNew`.
  The task brief's "Singleton-lifetime handler (HandlerLifetime default)" is wrong about the default: it is **Transient**. The Singleton
  case was run with `HandlerLifetime = ServiceLifetime.Singleton` set explicitly.
- **Validation snapshot.** `ValidatePipelines()` calls `ServiceRegistrationSnapshot.Capture(services, options)` at the call, and the
  `InertScopeAffinity` rule reads the affinity and provider from that snapshot. The rule fires only when the snapshot's affinity is
  `JoinAmbient`; with no registration in the snapshot the affinity is `DefaultScopeAffinity`, `AlwaysNew` by default — which is why
  the plain reverse order passes validation.
- `samples/SampleMinimalApi/Program.cs` lines 12–16 register `AddDarkerRequestScope()` before `AddDarker(options =>
  options.HandlerLifetime = ServiceLifetime.Scoped)…ValidatePipelines()`; lines 39–40 are the comment *"the endpoint and the handler see
  the same Scoped RequestCorrelation, so the two ids match. Without AddDarkerRequestScope() the handler gets its own scope and they
  differ."* This probe confirms both halves.

## Method

One web app per scenario: `WebApplication.CreateBuilder(new WebApplicationOptions { EnvironmentName = … })` (Production unless
stated), Kestrel on `http://127.0.0.1:0`, driven by an `HttpClient` in the same process. Logging providers cleared and replaced by a
console sink at Debug for `Paramore.*` categories (pipeline-builder chatter below Warning dropped).

- `RequestCorrelation` — Scoped, a `Guid` per instance: the stand-in for a `DbContext`.
- `InUseGuard` — Scoped; a second overlapping `UseAsync` on the **same instance** throws `InvalidOperationException("stand-in: …")`:
  the stand-in for `DbContext`'s concurrent-use check. Not EF Core.
- Handlers, registered explicitly (`AddAsyncHandlers` / `AddHandlers`, `r.Register<,,>()`): `GetCorrelationHandler`
  (`QueryHandlerAsync`, takes both, holds the guard for 100 ms), `GetCorrelationQuietHandler` (async, `RequestCorrelation` only, 100 ms
  delay), `GetCorrelationSyncHandler` (`QueryHandler`, `RequestCorrelation` only). Each returns its `RequestCorrelation.Id` and
  `RuntimeHelpers.GetHashCode(this)`.
- Endpoints, each taking `IQueryProcessor` and the request's `RequestCorrelation`: `/one` (`ExecuteAsync`), `/one-sync` (`Execute`),
  `/two` (two `GetCorrelation` under `Task.WhenAll`), `/two-quiet` (two `GetCorrelationQuiet` under `Task.WhenAll`). Requests per
  run: `/one`, `/one-sync`, `/one`, `/two`, `/two-quiet`.

| Scenario | Registration |
|---|---|
| `join` (case) | `AddDarkerRequestScope()`, then `AddDarker(o => o.HandlerLifetime = Scoped)` |
| `none` (control) | `AddDarker(o => o.HandlerLifetime = Scoped)` only |
| `alwaysnew` | `AddDarkerRequestScope(ScopeAffinity.AlwaysNew)`, then Scoped `AddDarker` |
| `reverse` | Scoped `AddDarker`, then `AddDarkerRequestScope()` |
| `join+validate`, `alwaysnew+validate` | as `join` / `alwaysnew`, chain ending `.ValidatePipelines()` |
| `reverse+validate` | Scoped `AddDarker(…)….ValidatePipelines()`, then `AddDarkerRequestScope()` |
| `held+validate` | `var d = AddDarker(Scoped)…; AddDarkerRequestScope(); d.ValidatePipelines();` (the README's second shape) |
| `transient+join`, `transient+join+validate` | `AddDarkerRequestScope()`, then `AddDarker()` with the default lifetime (± validation) |
| `transient+reverse+validate` | default-lifetime `AddDarker()….ValidatePipelines()`, then `AddDarkerRequestScope()` |
| `defaultjoin+join+validate` / `defaultjoin+reverse+validate` | Scoped, `DefaultScopeAffinity = JoinAmbient`, the request scope before / after a chain ending `ValidatePipelines()` |
| `singleton+join`, `singleton+join+validate`, `singleton+none` | `HandlerLifetime = Singleton`, with / without the request scope (± validation); also in Development |

## Output (verbatim, `p17web/run1.txt`; four long warning lines folded, as marked)

```text
== join (environment Production)
  host started
  200 /one: async endpoint=9c538d9e handler=9c538d9e SAME handlerInstance=01b6d401
  200 /one-sync: sync  endpoint=9ad0bc2e handler=9ad0bc2e SAME handlerInstance=024cbd2a
  200 /one: async endpoint=7c589a5f handler=7c589a5f SAME handlerInstance=02281665
  200 /two: two   endpoint=4d5d9ff1 1 of 2 queries threw: System.InvalidOperationException: stand-in: a second operation started on this Scoped instance before the first completed
  200 /two-quiet: twoq  endpoint=6d99db06 q1=6d99db06 q2=6d99db06 SHARED handlerInstances=one
== none (environment Production)
  host started
  200 /one: async endpoint=5587888c handler=1ac83a7d DIFFERENT handlerInstance=019e7843
  200 /one-sync: sync  endpoint=49bfb85d handler=d9d7e5a5 DIFFERENT handlerInstance=0273e403
  200 /one: async endpoint=a0378245 handler=f65b150d DIFFERENT handlerInstance=02281665
  200 /two: two   endpoint=7500968b q1=54b55a84 q2=f58da8cb SEPARATE handlerInstances=two no exception
  200 /two-quiet: twoq  endpoint=323b0dce q1=21fb68ef q2=16ecce14 SEPARATE handlerInstances=two
== alwaysnew (environment Production)
  host started
  200 /one: async endpoint=a2bf9b1f handler=4f8cba97 DIFFERENT handlerInstance=01b6d401
  200 /one-sync: sync  endpoint=f29709a8 handler=6bc827d9 DIFFERENT handlerInstance=02428e43
  200 /one: async endpoint=96f38a76 handler=73b35030 DIFFERENT handlerInstance=03c773ff
  200 /two: two   endpoint=c455d750 q1=debf0a49 q2=43ce8d87 SEPARATE handlerInstances=two no exception
  200 /two-quiet: twoq  endpoint=c492a25e q1=8a506971 q2=16801da7 SEPARATE handlerInstances=two
== reverse (environment Production)
  host started
  200 /one: async endpoint=277165fd handler=277165fd SAME handlerInstance=01b6d401
  200 /one-sync: sync  endpoint=49c53dba handler=49c53dba SAME handlerInstance=02428e43
  200 /one: async endpoint=a366b327 handler=a366b327 SAME handlerInstance=03c773ff
  200 /two: two   endpoint=312cbc10 1 of 2 queries threw: System.InvalidOperationException: stand-in: a second operation started on this Scoped instance before the first completed
  200 /two-quiet: twoq  endpoint=954a19c9 q1=954a19c9 q2=954a19c9 SHARED handlerInstances=one
== join+validate (environment Production)
    log [Debug] Paramore.Darker.Extensions.DependencyInjection.DarkerValidationHostedService: Pipeline validation found no problems
  host started
  200 /one: async endpoint=dd20261f handler=dd20261f SAME handlerInstance=031b7cc7
  200 /one-sync: sync  endpoint=f9b046cc handler=f9b046cc SAME handlerInstance=0273e403
  200 /one: async endpoint=5bc5315d handler=5bc5315d SAME handlerInstance=025f14a9
  200 /two: two   endpoint=d61d4154 1 of 2 queries threw: System.InvalidOperationException: stand-in: a second operation started on this Scoped instance before the first completed
  200 /two-quiet: twoq  endpoint=be85ef1b q1=be85ef1b q2=be85ef1b SHARED handlerInstances=one
== alwaysnew+validate (environment Production)
    log [Debug] Paramore.Darker.Extensions.DependencyInjection.DarkerValidationHostedService: Pipeline validation found no problems
  host started
  200 /one: async endpoint=d1f7ef16 handler=2d403a4d DIFFERENT handlerInstance=031b7cc7
  200 /one-sync: sync  endpoint=cea5ff7c handler=77064d55 DIFFERENT handlerInstance=02428e43
  200 /one: async endpoint=3c355582 handler=0e331b35 DIFFERENT handlerInstance=03c773ff
  200 /two: two   endpoint=fb485814 q1=d60c7e58 q2=9f04af7e SEPARATE handlerInstances=two no exception
  200 /two-quiet: twoq  endpoint=e23afc80 q1=c20ebccc q2=ec12ee9e SEPARATE handlerInstances=two
== reverse+validate (environment Production)
    log [Debug] Paramore.Darker.Extensions.DependencyInjection.DarkerValidationHostedService: Pipeline validation found no problems
  host started
  200 /one: async endpoint=a5b50c48 handler=a5b50c48 SAME handlerInstance=031b7cc7
  200 /one-sync: sync  endpoint=9735fc07 handler=9735fc07 SAME handlerInstance=02428e43
  200 /one: async endpoint=d6d00347 handler=d6d00347 SAME handlerInstance=03c773ff
  200 /two: two   endpoint=67c8e871 1 of 2 queries threw: System.InvalidOperationException: stand-in: a second operation started on this Scoped instance before the first completed
  200 /two-quiet: twoq  endpoint=f3a802ff q1=f3a802ff q2=f3a802ff SHARED handlerInstances=one
== held+validate (environment Production)
    log [Debug] Paramore.Darker.Extensions.DependencyInjection.DarkerValidationHostedService: Pipeline validation found no problems
  host started
  200 /one: async endpoint=9a042431 handler=9a042431 SAME handlerInstance=031b7cc7
  200 /one-sync: sync  endpoint=939c86b7 handler=939c86b7 SAME handlerInstance=02428e43
  200 /one: async endpoint=13cbe922 handler=13cbe922 SAME handlerInstance=02281665
  200 /two: two   endpoint=b6d91b49 1 of 2 queries threw: System.InvalidOperationException: stand-in: a second operation started on this Scoped instance before the first completed
  200 /two-quiet: twoq  endpoint=49027349 q1=49027349 q2=49027349 SHARED handlerInstances=one
== transient+join (environment Production)
  host started
    log [Warning] Paramore.Darker.Extensions.DependencyInjection.AdoptionDiagnostics: The scope affinity is JoinAmbient, but the handler lifetime is Transient. Adopting an ambient scope needs a Scoped handler lifetime, so each query gets a scope of its own.
  200 /one: async endpoint=8167e90f handler=2bfa6333 DIFFERENT handlerInstance=01b60425
  200 /one-sync: sync  endpoint=d738b683 handler=7596350f DIFFERENT handlerInstance=0273e403
  200 /one: async endpoint=59281e0d handler=2c361108 DIFFERENT handlerInstance=02281665
  200 /two: two   endpoint=7f77e38c q1=56eb2b9b q2=9ccdb172 SEPARATE handlerInstances=two no exception
  200 /two-quiet: twoq  endpoint=06331bdd q1=a5490dcf q2=fd997f72 SEPARATE handlerInstances=two
== transient+join+validate (environment Production)
  host START failed: Paramore.Darker.PipelineValidation.PipelineValidationException: Pipeline validation failed with 1 error(s):
[InertScopeAffinity] Scope affinity: The scope affinity JoinAmbient from HttpContextScopeProvider cannot take effect, so each query gets a scope of its own. HandlerLifetime is Transient. Set ServiceLifetime.Scoped. Use ScopeAffinity.AlwaysNew if joining is not wanted. https://github.com/BrighterCommand/Darker/blob/master/README.md#inertscopeaffinity
== transient+reverse+validate (environment Production)
    log [Debug] Paramore.Darker.Extensions.DependencyInjection.DarkerValidationHostedService: Pipeline validation found no problems
  host started
    log [Warning] Paramore.Darker.Extensions.DependencyInjection.AdoptionDiagnostics: The scope affinity is JoinAmbient, but the handler lifetime is Transient. Adopting an ambient scope needs a Scoped handler lifetime, so each query gets a scope of its own.
  200 /one: async endpoint=e43f192b handler=df46f497 DIFFERENT handlerInstance=031b7cc7
  200 /one-sync: sync  endpoint=d0b9c472 handler=ae8aefc3 DIFFERENT handlerInstance=0273e403
  200 /one: async endpoint=53bdaab1 handler=a08107a0 DIFFERENT handlerInstance=02281665
  200 /two: two   endpoint=7701c627 q1=aa17c5a4 q2=e1eeb419 SEPARATE handlerInstances=two no exception
  200 /two-quiet: twoq  endpoint=9f61f525 q1=04699444 q2=4825db36 SEPARATE handlerInstances=two
== defaultjoin+join+validate (environment Production)
    log [Debug] Paramore.Darker.Extensions.DependencyInjection.DarkerValidationHostedService: Pipeline validation found no problems
  host started
  200 /one: async endpoint=1bf34e45 handler=1bf34e45 SAME handlerInstance=031b7cc7
  200 /one-sync: sync  endpoint=3b63c7b2 handler=3b63c7b2 SAME handlerInstance=0273e403
  200 /one: async endpoint=2f295272 handler=2f295272 SAME handlerInstance=025f14a9
  200 /two: two   endpoint=f843f7c3 1 of 2 queries threw: System.InvalidOperationException: stand-in: a second operation started on this Scoped instance before the first completed
  200 /two-quiet: twoq  endpoint=065f25c9 q1=065f25c9 q2=065f25c9 SHARED handlerInstances=one
== defaultjoin+reverse+validate (environment Production)
  host START failed: Paramore.Darker.PipelineValidation.PipelineValidationException: Pipeline validation failed with 1 error(s):
[InertScopeAffinity] Scope affinity: The scope affinity JoinAmbient from DarkerOptions.DefaultScopeAffinity cannot take effect, so each query gets a scope of its own. no IAmAScopeProvider is registered. Call AddDarkerScopeProvider, or AddDarkerRequestScope() in ASP.NET Core. Use ScopeAffinity.AlwaysNew if joining is not wanted. https://github.com/BrighterCommand/Darker/blob/master/README.md#inertscopeaffinity
== singleton+join (environment Production)
  host started
    log [Warning] Paramore.Darker.Extensions.DependencyInjection.AdoptionDiagnostics: The scope affinity is JoinAmbient, but the handler lifetime is Singleton. Adopting an ambient scope needs a Scoped handler lifetime, so each query gets a scope of its own.
  200 /one: async endpoint=8cb1bb35 handler=e7f99ea7 DIFFERENT handlerInstance=0319a542
  200 /one-sync: sync  endpoint=9d23e996 handler=e7f99ea7 DIFFERENT handlerInstance=0273e403
  200 /one: async endpoint=329eaee2 handler=e7f99ea7 DIFFERENT handlerInstance=0319a542
  200 /two: two   endpoint=82c9d177 1 of 2 queries threw: System.InvalidOperationException: stand-in: a second operation started on this Scoped instance before the first completed
  200 /two-quiet: twoq  endpoint=24ab6cb0 q1=e7f99ea7 q2=e7f99ea7 SHARED handlerInstances=one
== singleton+join+validate (environment Production)
    log [Warning] …DarkerValidationHostedService: Pipeline validation [CaptiveDependency] … (4 lines, each the same text as one [CaptiveDependency] line of the exception below)
  host START failed: Paramore.Darker.PipelineValidation.PipelineValidationException: Pipeline validation failed with 1 error(s):
[InertScopeAffinity] Scope affinity: The scope affinity JoinAmbient from HttpContextScopeProvider cannot take effect, so each query gets a scope of its own. HandlerLifetime is Singleton. Set ServiceLifetime.Scoped. Use ScopeAffinity.AlwaysNew if joining is not wanted. https://github.com/BrighterCommand/Darker/blob/master/README.md#inertscopeaffinity
[CaptiveDependency] Handler 'GetCorrelationHandler': GetCorrelationHandler counts as Singleton because HandlerLifetime is Singleton, but its constructor parameter 'correlation' of type RequestCorrelation is registered Scoped, so one instance is captured for the life of the container. Register RequestCorrelation Singleton or Transient, or change the lifetime of GetCorrelationHandler. https://github.com/BrighterCommand/Darker/blob/master/README.md#captivedependency
[CaptiveDependency] Handler 'GetCorrelationHandler': GetCorrelationHandler counts as Singleton because HandlerLifetime is Singleton, but its constructor parameter 'guard' of type InUseGuard is registered Scoped, so one instance is captured for the life of the container. Register InUseGuard Singleton or Transient, or change the lifetime of GetCorrelationHandler. https://github.com/BrighterCommand/Darker/blob/master/README.md#captivedependency
[CaptiveDependency] Handler 'GetCorrelationQuietHandler': GetCorrelationQuietHandler counts as Singleton because HandlerLifetime is Singleton, but its constructor parameter 'correlation' of type RequestCorrelation is registered Scoped, so one instance is captured for the life of the container. Register RequestCorrelation Singleton or Transient, or change the lifetime of GetCorrelationQuietHandler. https://github.com/BrighterCommand/Darker/blob/master/README.md#captivedependency
[CaptiveDependency] Handler 'GetCorrelationSyncHandler': GetCorrelationSyncHandler counts as Singleton because HandlerLifetime is Singleton, but its constructor parameter 'correlation' of type RequestCorrelation is registered Scoped, so one instance is captured for the life of the container. Register RequestCorrelation Singleton or Transient, or change the lifetime of GetCorrelationSyncHandler. https://github.com/BrighterCommand/Darker/blob/master/README.md#captivedependency
== singleton+none (environment Production)
  host started
  200 /one: async endpoint=52043585 handler=38e1618e DIFFERENT handlerInstance=02797d77
  200 /one-sync: sync  endpoint=661151e6 handler=38e1618e DIFFERENT handlerInstance=0273e403
  200 /one: async endpoint=5f2253ae handler=38e1618e DIFFERENT handlerInstance=02797d77
  200 /two: two   endpoint=4b2aeafa 1 of 2 queries threw: System.InvalidOperationException: stand-in: a second operation started on this Scoped instance before the first completed
  200 /two-quiet: twoq  endpoint=b4cab079 q1=38e1618e q2=38e1618e SHARED handlerInstances=one
== singleton+join (environment Development)
  host BUILD failed: System.AggregateException: System.InvalidOperationException: Error while validating the service descriptor 'ServiceType: GetCorrelationHandler Lifetime: Singleton ImplementationType: GetCorrelationHandler': Cannot consume scoped service 'RequestCorrelation' from singleton 'GetCorrelationHandler'. || System.InvalidOperationException: Error while validating the service descriptor 'ServiceType: GetCorrelationQuietHandler Lifetime: Singleton ImplementationType: GetCorrelationQuietHandler': Cannot consume scoped service 'RequestCorrelation' from singleton 'GetCorrelationQuietHandler'. || System.InvalidOperationException: Error while validating the service descriptor 'ServiceType: GetCorrelationSyncHandler Lifetime: Singleton ImplementationType: GetCorrelationSyncHandler': Cannot consume scoped service 'RequestCorrelation' from singleton 'GetCorrelationSyncHandler'.
== singleton+none (environment Development)
  host BUILD failed: System.AggregateException: System.InvalidOperationException: Error while validating the service descriptor 'ServiceType: GetCorrelationHandler Lifetime: Singleton ImplementationType: GetCorrelationHandler': Cannot consume scoped service 'RequestCorrelation' from singleton 'GetCorrelationHandler'. || System.InvalidOperationException: Error while validating the service descriptor 'ServiceType: GetCorrelationQuietHandler Lifetime: Singleton ImplementationType: GetCorrelationQuietHandler': Cannot consume scoped service 'RequestCorrelation' from singleton 'GetCorrelationQuietHandler'. || System.InvalidOperationException: Error while validating the service descriptor 'ServiceType: GetCorrelationSyncHandler Lifetime: Singleton ImplementationType: GetCorrelationSyncHandler': Cannot consume scoped service 'RequestCorrelation' from singleton 'GetCorrelationSyncHandler'.
== join (environment Development)
  host started
  200 /one: async endpoint=ee79083e handler=ee79083e SAME handlerInstance=00903a94
  200 /one-sync: sync  endpoint=3b8197d7 handler=3b8197d7 SAME handlerInstance=024cbd2a
  200 /one: async endpoint=7151ab94 handler=7151ab94 SAME handlerInstance=02281665
  200 /two: two   endpoint=5289c7f0 1 of 2 queries threw: System.InvalidOperationException: stand-in: a second operation started on this Scoped instance before the first completed
  200 /two-quiet: twoq  endpoint=d155be37 q1=d155be37 q2=d155be37 SHARED handlerInstances=one
```

## Reading

| Claim | Case | Control | Result |
|---|---|---|---|
| Same instance in handler and endpoint with the request scope | `join`: SAME, SAME (sync), SAME | `none`: DIFFERENT ×3 | **holds**, async and sync |
| …in Development too | `join` (Development): SAME ×3 | — | holds |
| Needs `HandlerLifetime = Scoped` | `transient+join`: DIFFERENT ×3, one Warning | `join` | holds; the Warning is the only runtime signal |
| `AddDarkerRequestScope()` before `AddDarker` | `reverse`, `reverse+validate`: SAME | `join` | **not needed at runtime**; needed so validation sees the provider: `transient+reverse+validate` passes and does not share, `defaultjoin+reverse+validate` fails on a provider that exists |
| `AlwaysNew`, two concurrent queries do not share | `alwaysnew` `/two`: SEPARATE, no exception; `/two-quiet`: SEPARATE | `join` `/two`: the stand-in throws on 1 of 2; `/two-quiet`: SHARED, one handler instance | **holds** |
| `AlwaysNew` validates clean | `alwaysnew+validate`: *found no problems* | `transient+join+validate`: `[InertScopeAffinity]` | holds |

The instrument is two-way on each axis: the same endpoint prints SAME and DIFFERENT, SHARED and SEPARATE, and the stand-in both throws
and does not, depending only on the registration.

`handlerInstance` hash codes are printed but read only within one request (`/two-quiet`): across requests a freed object's hash code
can be reused, so equal values there mean nothing.

## As emitted, for the page

- Adoption Warning, category `Paramore.Darker.Extensions.DependencyInjection.AdoptionDiagnostics`, once per container:
  *"The scope affinity is JoinAmbient, but the handler lifetime is Transient. Adopting an ambient scope needs a Scoped handler
  lifetime, so each query gets a scope of its own."* (`Singleton` in place of `Transient` for that case).
- `PipelineValidationException.Message` for a Transient handler with the request scope:
  `Pipeline validation failed with 1 error(s):` then
  `[InertScopeAffinity] Scope affinity: The scope affinity JoinAmbient from HttpContextScopeProvider cannot take effect, so each query gets a scope of its own. HandlerLifetime is Transient. Set ServiceLifetime.Scoped. Use ScopeAffinity.AlwaysNew if joining is not wanted. https://github.com/BrighterCommand/Darker/blob/master/README.md#inertscopeaffinity`.
- The message's count counts **errors only**, but the lines below it include the warnings: `singleton+join+validate` reads *"failed with
  1 error(s)"* and lists five findings (one `[InertScopeAffinity]`, four `[CaptiveDependency]`). Task 4.5 (p18) re-checks this shape.

## Not run

- A real EF Core `DbContext` (p12 did, at R3/R5/R6/R9; this probe used the stand-ins named above, so it does not show EF Core's own
  exception text for concurrent use).
- `AddBrighterRequestScope()` beside it (design § 8.4 Step 5). Neither its independence from `AddDarkerRequestScope()` nor any
  Brighter behaviour was run; the page may state the README's *"The two opt-in calls are independent"* as the README's, not as measured.
- `AddDarkerScopeProvider<T>()` with a custom provider, stream queries under the request scope (the source says the scope is read on the
  first `MoveNextAsync`), `QueryProcessorLifetime = Scoped` (p12 R6), and a host other than ASP.NET Core.

## Consequences for task 4.7, and for the design

- **Steps 3 and the banner's claim** are confirmed: `AddDarkerRequestScope()` plus `HandlerLifetime = ServiceLifetime.Scoped`. Show
  `AddDarkerRequestScope()` before `AddDarker` (task 4.7 Notes, the README), and give the reason the run supports: **so that
  `ValidatePipelines()` sees it**. The page must not say the order changes runtime behaviour — `reverse` shares.
- **Step 4** must say that `ScopeAffinity.AlwaysNew` is passed to `AddDarkerRequestScope(…)` and applies to **every** query, so choosing it
  gives up sharing the request's `DbContext` everywhere, not just for the concurrent pair. There is no per-query switch at 5.0.0.
- **Troubleshooting:** a handler that does not see the request's instance with no error is a Transient (default) or Singleton handler
  lifetime; the only runtime signal is the one Warning; `ValidatePipelines()` turns it into `[InertScopeAffinity]` — if it is called after
  the request scope is registered.
- No § *Defect ledger* row. Nothing in `design.md`, `tasks.md`, `requirements.md` or `contents/` states a fact the run contradicts:
  design § 8.4 Step 3's "before `AddDarker`, so `ValidatePipelines()` sees it" gives the reason the run confirms, and
  `EFCoreQueryIntegration.md:143` already says `AddDarkerRequestScope(ScopeAffinity.AlwaysNew)` "gives each query its own scope again".
  The one false statement (the default handler lifetime) is in the brief for this task, not in a written artefact, and is corrected
  above.
