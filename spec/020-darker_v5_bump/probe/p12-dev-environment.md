# Probe p12-dev: what a Scoped or default QueryProcessor does in Development, and what a Singleton handler does

> Recorded by the orchestrator at task 2.12a (ledger row 39). The sub-agent that ran it could not write under `probe/`, so the run output is committed here from the scratch project `p12dev` (a copy of the p12 web app with the environment switched). Built against the released 5.0.0 packages only, as p12 was.

**Claim tested** (`DarkerBasicConfiguration.md` and `DarkerConfigurationReference.md`, V4 wording): without a Scoped `QueryProcessor` the first query throws `InvalidOperationException` in Development, and elsewhere every query shares one `DbContext`.

**Result: false at 5.0.0.** The default processor and a Scoped processor both return 200 in Development, give the handler a different, disposed `DbContext`, and throw nothing. Each configuration line below reads `[processor handler-lifetime request-scope]`.

**Control (the instrument can fail):** `HandlerLifetime = Singleton` fails the host build in Development with scope validation, and in Production shares one `DbContext` across requests (`SHARED`, `live`).

## Raw output

```text
[Singleton Transient no]
  200 async: endpoint=3e7814fe handler=ac2e2cd6 same=DIFFERENT handlerCtxAfterQuery=disposed afterRequest=disposed
  200 sync: endpoint=fbbdff94 handler=ed67836c same=DIFFERENT handlerCtxAfterQuery=disposed afterRequest=disposed
  200 async: endpoint=3615fbc8 handler=c86e52f6 same=DIFFERENT handlerCtxAfterQuery=disposed afterRequest=disposed
  200 pair: q1=aadcd77f q2=93f0d440 SEPARATE
  (env=Development)
[Scoped Transient no]
  200 async: endpoint=2ce03e49 handler=6d1a2a44 same=DIFFERENT handlerCtxAfterQuery=disposed afterRequest=disposed
  200 sync: endpoint=336d70bc handler=074eb526 same=DIFFERENT handlerCtxAfterQuery=disposed afterRequest=disposed
  200 async: endpoint=03e25f62 handler=4d1b90a3 same=DIFFERENT handlerCtxAfterQuery=disposed afterRequest=disposed
  200 pair: q1=3e44b536 q2=9744e10d SEPARATE
  (env=Development)
Unhandled exception. System.AggregateException: Some services are not able to be constructed (Error while validating the service descriptor 'ServiceType: WhichDbContextSyncHandler Lifetime: Singleton ImplementationType: WhichDbContextSyncHandler': Cannot consume scoped service 'AppDbContext' from singleton 'WhichDbContextSyncHandler'.) (Error while validating the service descriptor 'ServiceType: W
 ---> System.InvalidOperationException: Error while validating the service descriptor 'ServiceType: WhichDbContextSyncHandler Lifetime: Singleton ImplementationType: WhichDbContextSyncHandler': Cannot consume scoped service 'AppDbContext' from singleton 'WhichDbContextSyncHandler'.
 ---> System.InvalidOperationException: Cannot consume scoped service 'AppDbContext' from singleton 'WhichDbContextSyncHandler'.
   at Microsoft.Extensions.DependencyInjection.ServiceLookup.CallSiteValidator.VisitCallSite(ServiceCallSite callSite, CallSiteValidatorState argument)
   at Microsoft.Extensions.DependencyInjection.ServiceLookup.CallSiteValidator.VisitConstructor(ConstructorCallSite constructorCallSite, CallSiteValidatorState state)
   at Microsoft.Extensions.DependencyInjection.ServiceLookup.CallSiteVisitor`2.VisitCallSiteMain(ServiceCallSite callSite, TArgument argument)
   at Microsoft.Extensions.DependencyInjection.ServiceLookup.CallSiteValidator.VisitRootCache(ServiceCallSite singletonCallSite, CallSiteValidatorState state)
   at Microsoft.Extensions.DependencyInjection.ServiceLookup.CallSiteVisitor`2.VisitCallSite(ServiceCallSite callSite, TArgument argument)
  (env=Development)
[Singleton Singleton no]
  200 async: endpoint=996dc17e handler=0a68caaf same=DIFFERENT handlerCtxAfterQuery=live afterRequest=live
  200 sync: endpoint=659d643b handler=0a68caaf same=DIFFERENT handlerCtxAfterQuery=live afterRequest=live
  200 async: endpoint=aabf445d handler=0a68caaf same=DIFFERENT handlerCtxAfterQuery=live afterRequest=live
  200 pair: q1=0a68caaf q2=0a68caaf SHARED
  (env=Production)
```

See also `p12-lifetimes.md`, which holds the ten-configuration run and its two-way control.
