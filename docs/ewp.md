**English** · [简体中文](ewp.zh-CN.md)

# Earth World Protocol (EWP) · design draft

EWP is a proposed family of open, engine-independent agreements for describing, finding, transferring, verifying and updating parts of Earth. Its purpose is for independently written clients and providers to interoperate. There is no ratified EWP standard, production network or EWP-wide version number.

## What can be implemented today?

| Contract | Current boundary |
| --- | --- |
| [Region manifest 0.1](world-protocol.md) | UTF-8 JSON for one revision. The [schema](../schema/region.schema.json) rejects unknown fields and versions. The bounds use WGS84 longitude then latitude. |
| [Scene node v1](scene-node.md) | Catalog → pinned package → one self-contained GLB up to 16 MiB. The Python client tries configured origins sequentially. |
| [Experience v1 experiment](experiences.md) | A separate descriptor links the east package and a single offline activity by digest. The page reads embedded data. |
| [Governance draft](governance.md) | Local voting simulations only. A proposed permissioned ledger could confirm accepted digests. Serving assets requires no vote or token. |

These contracts have separate versions. This draft changes no fields, paths, pins or review semantics. A new dependency graph or signature envelope needs a separately versioned profile, migration fixtures and explicit capability negotiation. Retain a v1 fallback only if its content is authorized and compatible.

## Proposed resolution sequence

1. **Locate.** Resolve a spatial query to a network, layer, region and level of detail (LOD). Preserve the [half-open edge rule](world-protocol.md). Evaluate S2 Geometry and H3 by indexing cost, boundary artifacts and neighbor lookup. Specify vertical datum and local transforms before exchanging real placements.
2. **Select a snapshot.** Resolve a trusted release to exact region revisions and package digests. A stable feature ID can survive a geometry change. A digest identifies exact bytes. A host URL is replaceable. Never use a nearby host's latest revision as a trust decision.
3. **Discover and fetch.** Find eligible providers using [distributed routing](distribution.md). Request a coarse tile first. A future tile manifest should link geometry, textures, materials, collision data and optional generator recipes by digest, size, media type and dependency. Deduplicate identical bytes while retaining each usage's attribution.
4. **Verify.** Check the publisher's signed release against the client's trust policy, revocation status, parent revision and freshness. Hash raw bytes before parsing and bound decoded size, nesting and dependencies. A valid digest alone proves neither authorship nor geographic truth. Reject unsupported mandatory capabilities.
5. **Render.** Map standardized units, axes, materials, evidence and feature IDs into an engine adapter. Keep source credit visible. Compare placement, dimensions, seams and collision behavior in two engines before claiming interoperability.
6. **Update.** Compare successive release manifests. Fetch only missing objects, validate the full changed dependency set and switch affected neighbors together. If interrupted, retain the last permitted snapshot. A withdrawal blocks reuse even when the bytes are cached.

### Example of a compatible change

A reviewer approves a new west facade while east stays unchanged. If the shared edge is untouched, the next snapshot can keep the old east digest. If the curb crosses the seam, rebuild both affected tiles and test their alignment before publishing. Keep unrelated world overlays pinned until their anchors are checked. Today's two demo packages exercise transfer only.

## Evidence, permissions and identity

Keep the existing values `observed`, `reconstructed`, `inferred` and `synthetic`. A measured location and an invented tree crown need separate evidence records. Procedural generation describes a method. Record its inputs, seed and generator version separately in a future profile. Do not introduce a fifth evidence value into 0.1.

Future records should carry contributor credit, license dependencies, observation time, uncertainty and withdrawal references. Keep private source locations, account details and raw captures out of public manifests. Apply the [data policy](data-policy.md) across exports and [world instances](worlds.md).

## Open choices and tests

- Compare glTF / GLB for runtime delivery, OpenUSD for authoring interchange and 3D Tiles for hierarchical streaming. Test loss of metadata and materials on round trips.
- Evaluate IPFS and BitTorrent for distribution, libp2p and a Kademlia DHT for discovery, QUIC for transport and Zstandard for compression. Measure cold start, overhead, recovery and decoder cost against static HTTPS. No candidate is mandatory.
- Specify signed bytes, algorithms, key rotation, directory expiry and replay protection before a public trial. Include fixtures for expired offers, conflicting heads, oversized objects, wrong hashes and incompatible coordinate systems.

Start with the [reference node](../server/README.md). Serve the west example from an independent static server. Verify that the client reproduces the documented digest and rejects corrupted transfers.
