**English** · [简体中文](ROADMAP.zh-CN.md)

# Roadmap

No release dates are committed. The current foundation includes documentation, a draft schema, two synthetic manifests and tests.

## M1 · From photos to two connected blocks — planned

- [ ] Prepare two independently captured, rights-cleared sets and surveyed control points. Keep raw data private. Document hardware and reproducible settings.
- [ ] Run a single local job per set from photos and a description to a scaled building GLB, preview, provenance and diagnostics. Require no manual mesh authoring for the baseline.
- [ ] Review inferred surfaces, location and usage rights. Test that rejection prevents publication.
- [ ] Align both blocks, report seam distances in meters and identify duplicate structures. Agree on a numeric tolerance before the trial and retain the measurements.
- [ ] Walk across the boundary in one viewer without a visible gap or collision break. Select a building on each side and inspect evidence and attribution.
- [ ] Repeat from clean inputs and publish the commands, limitations and permitted demonstration outputs.

## M2 · Collaborative revisions — planned

Prototype concurrent edits, conflict review, withdrawal, rollback and a self-hosting guide. Demonstrate two contributors editing the same boundary without silently losing changes.

## M3 · Regional streaming — planned

Benchmark tile generation, memory and loading latency. Verify one scene in two clients. Consider larger deployments only after reviewing privacy, maintenance cost and local restrictions.

The [node prototype](server/README.md) supports single-model delivery. Next test discovery, revocation, outage recovery and multi-tile streaming across independent operators.
