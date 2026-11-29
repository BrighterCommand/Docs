using Paramore.Brighter;
using Paramore.Brighter.CircuitBreaker;

var clock = new Clock();
bool Tripped(InMemoryOutboxCircuitBreaker b) => b.TrippedTopics.Any();

// A: default options (CooldownCount 10, MaximumTripDuration 5 min): 6 minutes pass, no CoolDown call
var a = new InMemoryOutboxCircuitBreaker(new OutboxCircuitBreakerOptions(), timeProvider: clock);
a.TripTopic(new RoutingKey("t")); clock.Advance(TimeSpan.FromMinutes(4)); var a4 = Tripped(a);
clock.Advance(TimeSpan.FromMinutes(2)); Console.WriteLine($"A default: tripped at 4 min={a4}, at 6 min={Tripped(a)}");
// B control: MaximumTripDuration 15 min, same 6 minutes
var b = new InMemoryOutboxCircuitBreaker(new OutboxCircuitBreakerOptions { MaximumTripDuration = TimeSpan.FromMinutes(15) }, timeProvider: clock);
b.TripTopic(new RoutingKey("t")); clock.Advance(TimeSpan.FromMinutes(6)); Console.WriteLine($"B max 15 min: tripped at 6 min={Tripped(b)}");
// C control: cooldown alone ends the trip: CooldownCount 2, 3 CoolDown calls, no time
var c = new InMemoryOutboxCircuitBreaker(new OutboxCircuitBreakerOptions { CooldownCount = 2, MaximumTripDuration = TimeSpan.FromHours(1) }, timeProvider: clock);
c.TripTopic(new RoutingKey("t")); var seq = new List<bool>(); for (int i = 0; i < 3; i++) { c.CoolDown(); seq.Add(Tripped(c)); }
Console.WriteLine($"C cooldown 2: tripped after each CoolDown = {string.Join(",", seq)}");
// D: limits
foreach (var d in new[] { TimeSpan.Zero, TimeSpan.FromHours(25) })
    try { new InMemoryOutboxCircuitBreaker(new OutboxCircuitBreakerOptions { MaximumTripDuration = d }); Console.WriteLine($"D {d}: accepted"); }
    catch (ArgumentOutOfRangeException) { Console.WriteLine($"D {d}: ArgumentOutOfRangeException"); }
Console.WriteLine($"D 24h accepted: {new InMemoryOutboxCircuitBreaker(new OutboxCircuitBreakerOptions { MaximumTripDuration = TimeSpan.FromHours(24) }) is not null}");

class Clock : TimeProvider
{
    long _ticks;
    public override long TimestampFrequency => TimeSpan.TicksPerSecond;
    public override long GetTimestamp() => _ticks;
    public void Advance(TimeSpan t) => _ticks += t.Ticks;
}
