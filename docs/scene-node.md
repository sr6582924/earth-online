**English** · [简体中文](scene-node.zh-CN.md)

# Earth Online scene node protocol · v1 draft

**Available** in the [reference prototype](../server/README.md) are a loopback node, static export, configured origins, digest verification and failover. Public discovery, chain finality, automated replication and a viewer are planned. Synthetic fixtures do not represent reviewed real places.

## Participation

Individuals and organizations choose regions, storage and bandwidth. A domain, public IPv4 or IPv6 address works if reachable over valid HTTPS. A public IP alone does not guarantee reachability. Static hosting works too. No fixed IP, official client, token or consensus role is required.

| Role | Responsibility | Does not need |
| --- | --- | --- |
| Scene node | Host selected manifests and assets or mirror them | Other regions or a vote |
| Directory (planned) | Advertise available replicas for selected regions | Models or a global index |
| Permissioned validator (planned) | Finalize revisions, revocations and ordering | All scene files |
| Viewer (planned) | Resolve visible regions, verify and render downloads | A copy of the world |

One region may have many hosts. Mirrors earn no extra votes. The ledger selects the version, directories locate replicas and scene nodes deliver bytes.

## HTTP interface for implementers

Serve GET from the origin root. Return 200 on success and 404 for missing resources. Serve identity bytes without redirects or compression. JSON uses UTF-8 without a BOM. Browser access requires an appropriate CORS policy. Public resources can use `Access-Control-Allow-Origin: *` without credentials.

| Path | Response | Limit |
| --- | --- | --- |
| `/earth-online/v1/catalog.json` | Mutable catalog, application/json | 256 KiB |
| `/earth-online/v1/objects/{package}` | Immutable package descriptor, application/json | 1 MiB |
| `/earth-online/v1/objects/{sha256}` | Immutable self-contained GLB, model/gltf-binary | 16 MiB |

Hashes are SHA-256 of the exact file bytes, encoded as 64 lowercase hex characters. Never reformat JSON after hashing. Revalidate catalogs every 60 seconds as a starting policy. Digest caches must still honor revocation and removal.

### Sample catalog

```json
{"regions":[{"bounds":[0,0,0.001,0.001],"package":"e3a0ff2dd7147461f1ee18a82c9cc9c4739127a4ef7bc761c78526fc93fefd35","region":"demo-west","revision":1}],"version":"1"}
```

Use string `"1"` for `version` and at most one entry per region in each origin's `regions` array. Region ID, positive revision and west/south/east/north bounds must match the embedded [region manifest 0.1](world-protocol.md). The exporter emits one region per run. Other implementations may combine distinct entries and their objects in a shared objects directory. An advertised digest alone cannot prove that a revision won.

### Package

Top-level fields are `version` (string `"1"`), `manifest` (complete region manifest) and `objects` (one element in v1). The manifest has one model asset referenced by every feature. Each object has these fields.

| Field | Requirement |
| --- | --- |
| asset | The sole model ID in the manifest |
| sha256 | Full GLB digest |
| bytes | Positive integer byte count |
| type | Exactly `model/gltf-binary` |

Embed all GLB dependencies. External references are prohibited. For experiments, place the origin at the bounds center in meters, +X east, +Y up, −Z north. Local zero is illustrative. Real ellipsoidal height and precise transforms remain unspecified. Do not use this convention for real survey integration.

## Client and interoperability checks

1. Obtain a region ID and expected package hash independently from a trusted source. The demo uses local pins. An unknown provider should never be the sole source of both bytes and trust.
2. Query configured origins in order. Download only an exact region and pin match. Verify the raw descriptor hash, region, revision and bounds before fetching the GLB. Check its length, hash and header.
3. On timeout, 404, corruption or incomplete data, try another replica. Report unavailable if all fail. Never silently downgrade. The CLI saves only the GLB. Integrated clients should retain the returned manifest for attribution. A download does not grant redistribution rights.
4. Serve an unchanged west export on any static host and follow the [fetch example](../server/README.md). Expect 608 bytes and GLB hash `d84a0252835d0ce142ee4194e6faad9dae81c084d1c692608d7885db886e2cbd`. Changing one byte must trigger rejection and failover.

## Distributed management proposal (not implemented)

- **Discovery.** Clients select multiple regional directories. Nodes send signed advertisements to several directories with network ID, node public key, HTTPS origin, region ID, package hash, increasing sequence and expiry. Suggested renewal is every 10 minutes with a 30-minute lifetime. Verify signatures, endpoint control and actual availability. Reject stale and replayed records. Signature encoding, key rotation and directory APIs need a later specification.
- **Trusted revisions.** Under the [governance draft](governance.md), bind the reviewed regional package digest to the prior head and decision certificate. After a feature vote, rebuild affected packages before finalizing all related regions atomically. Verify finality and revocations against the chosen network's trusted checkpoint. Reject rollbacks or conflicting heads. Keep models, personal data and changing IPs off-chain.
- **Availability.** Seek two independent complete hosts per package before release. Operators may leave. Directories can request replacement replicas from volunteers. Mark a single source degraded. A digest cannot restore a lost file. Stop displaying and copying revoked assets immediately and notify mirrors to purge caches.
- **Scale.** A future 3D Tiles hierarchy could bind individual tile hashes in a manifest. v1 tests small single-model transfers only. Require compatible release snapshots across neighbors to avoid misaligned seams.
