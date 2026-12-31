**English** · [简体中文](ROADMAP.zh-CN.md)

# Roadmap · eight stages

**Current state.** The [node prototype](server/README.md), [project homepage](web/README.md), schema checks and governance simulations run locally. Design work covers [EWP](docs/ewp.md), the [AI World Builder](agent/README.md) and [routing](docs/distribution.md). The eight stages below are planned acceptance goals. No stage is declared complete and no delivery dates are promised.

## 1 · Two neighboring blocks at real scale

Use controlled inputs and a local workflow to test WGS84 placement, tile boundaries and automatic integration before building a public service. Preserve the original photo-to-building milestone.

- [ ] Prepare two independently captured, rights-cleared sets and surveyed control points. Keep raw data private. Document hardware and reproducible settings.
- [ ] Run a single local job per set from photos and a description to a scaled building GLB, preview, provenance and diagnostics. Require no manual mesh authoring for the baseline.
- [ ] Review inferred surfaces, location and usage rights. Test that rejection prevents publication.
- [ ] Align both blocks, report seam distances in meters and identify duplicate structures. Agree on a numeric tolerance before the trial and retain the measurements.
- [ ] Walk across the boundary in one viewer without a visible gap or collision break. Select a building on each side and inspect evidence and attribution.
- [ ] Repeat from clean inputs and publish the commands, limitations and permitted demonstration outputs.

## 2 · Shared assets and collaborative revisions

Version the base format and a shared asset library. Test content addressing, per-use attribution and migration from region 0.1. Two contributors should edit one boundary without silent data loss. Demonstrate conflict review, withdrawal, rollback and self-hosting from a clean checkout.

## 3 · Distributed delivery

Extend the existing single-GLB trial to multiple tiles, independently operated hosts, discovery and dynamic routing. Disconnect a provider mid-route, repair a replica and verify a revoked asset is blocked. Measure tile generation, loading latency and memory. Verify one scene in two clients.

## 4 · AI-assisted public contributions

Turn the controlled first-stage workflow into a repeatable intake experience. A newcomer should be able to submit permitted photos and a description, review an AI-generated preview, correct it and authorize publication. Test refusal, redaction, reproducibility and recovery without exposing private inputs.

## 5 · City-scale pilot

Build a licensed 1:1 city pilot with dense streets, vegetation and varied building types. Measure [storage](docs/capacity.md), LOD performance, positioning error, review workload and update cost. Review privacy, local restrictions and maintenance costs before expanding.

## 6 · National and global distribution

Federate independently operated regional networks. Simulate 50,000, 100,000 and 1,000,000 nodes. Record performance under churn, regional outages and uneven demand. Publish actual node counts separately. Demonstrate recovery without a single project-operated directory.

## 7 · Living mirror and independent worlds

Process a documented real-world change through review and incremental delivery. Reproduce a historical snapshot, a live revision and an isolated simulation using [shared assets](docs/worlds.md). Show cross-engine behavior, conflict handling and propagation of withdrawals.

## 8 · Open global infrastructure

An independent team should be able to implement a client, operate a network and maintain a compatible fork from published specifications. Publish conformance examples, version support policies, governance procedures, resource costs and realistic coverage limits. Track long-term interoperability as the [vision](docs/vision.md) evolves.
