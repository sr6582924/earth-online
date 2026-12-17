**English** · [简体中文](distribution.zh-CN.md)

# Distributed storage and dynamic client routing

**Design draft.** The [scene node v1](scene-node.md) client checks one configured region and digest against explicit origins in sequence. Its [tests](../tests/test_scene_node.py) cover corruption, an offline replica and an independent static server. The discovery, parallel loading and repair algorithms below are proposed.

## Hosting a fraction of the world

A home NAS might retain a neighborhood. A PC might offer spare bandwidth. Enterprise servers or cloud facilities might supply regional replicas or compute jobs. Advertise disk quota, available upload capacity, availability windows and supported formats separately. Storage-only participants need no GPU. Operators choose content, limits and exit policy.

Keep immutable packages and shared assets in content-addressed stores. Partition directories by spatial coverage. Maintain several bootstrap directories operated independently so one outage cannot hide every replica. Hosts renew signed, expiring offers as proposed in the [node draft](scene-node.md). Directories check origin control and sample availability. A directory can suggest locations but cannot select a new authoritative version.

## Example journey from Beijing to another city

1. **Plan locally.** Use the virtual camera position, heading, speed, field of view, draw distance and screen-space error to select cells and LOD. Request coarse visible tiles first. Prefetch a small corridor ahead. Send only needed cell identifiers where possible. Avoid recording personal GPS trails.
2. **Filter candidates.** Resolve the [EWP snapshot](ewp.md). Keep only reachable providers with unexpired offers for the expected digest and a permitted format. Reject revoked content and avoid recently failing providers.
3. **Schedule.** Estimate completion time from measured round-trip latency, queued work and remaining bytes divided by observed throughput. Penalize unreliable transfers. Treat reported load as a hint. Spread comparable requests across operators, cap concurrent work per origin and fetch independent tiles in parallel.
4. **Verify and display.** Check size and hash before decoding. Bound decompression and GPU uploads. Hold a valid coarse parent until required children arrive. Retry a different provider for timeouts, bad hashes or overload. If none succeeds, retain an allowed fallback or show a gap.
5. **Move on.** Cancel stale prefetches after a turn or teleport. Protect visible tiles. Under pressure, drop speculative detail, then evict least recently used objects from separate GPU, RAM and disk budgets. Reuse verified hot resources across nearby regions. Release unneeded Beijing geometry when the destination takes over.
6. **Refresh.** Compare snapshot manifests and download changed objects only. Pin compatible neighbors during a transition. Check withdrawals before serving cached assets. A global PB or EB footprint does not guarantee that a particular local view fits a consumer device.

## Availability and migration

Choose replica targets by demand, permitted geography and failure domain. Two independent hosts are a proposed publication check. The [capacity study](capacity.md) also models three copies. Count operators and shared infrastructure failures, not just endpoints.

On a missed lease, confirm availability independently before scheduling repair. An eligible volunteer copies verified bytes from a healthy replica, checks each digest and advertises readiness. Migrate before retiring an old copy where possible. Limit repair bandwidth and prioritize the last available copy. If all copies are lost, mark the region unavailable and seek an authorized backup. Never restore revoked material.

## Benchmark before choosing a stack

Replay a walking route, a high-speed trip, a city switch and a popular event. Inject overload, provider loss, stale advertisements, corrupted objects and a revoked release. Report time to first coarse view, p95 tile latency, cache hit rate, wasted prefetch, peak RAM/VRAM, traffic per operator and time to restore replica targets.

Compare a Rust node with the Python reference on the same hardware, workload and correctness fixtures. Measure idle memory, throughput, CPU cost and recovery. Evaluate a network of 50,000, 100,000 and 1,000,000 participants in simulations before claiming operational scale. Publish assumptions and distinguish simulated from independently operated hosts.
