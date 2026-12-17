**English** · [简体中文](world-protocol.zh-CN.md)

# World description protocol · 0.1 draft

This page defines the region manifest used by the [Earth World Protocol (EWP) proposal](ewp.md). Version 0.1 applies only to this manifest.

Each UTF-8 JSON document describes one region revision. The [schema](../schema/region.schema.json) defines the wire shape. Unknown fields and versions fail validation. Breaking revisions should include migration examples.

| Field | Contract |
| --- | --- |
| version | Exact string `0.1` |
| region, revision | Stable ID within a deployment and an increasing positive integer. Preserve old revisions for rollback. |
| bounds | WGS84 decimal degrees ordered west, south, east, north. Require west < east and south < north. Split antimeridian crossings. |
| assets | Unique local IDs, kind, public source description, license identifier or terms reference, and attribution. |
| features | Stable IDs within a region, each referencing a local asset ID and carrying evidence and review labels. |

## Evidence and review

Use `observed` for direct observations, `reconstructed` for geometry derived from measurements, `inferred` for guesses such as an unseen roof, and `synthetic` for fictional fixtures. Split parts with different evidence into separate features. Preserve these labels across exports.

Start at `pending`. A reviewer can mark a feature `accepted` or `rejected`. Material edits reset review. Acceptance never changes evidence. A future publisher must independently verify reviewer authority, lineage and rights.

## Spatial rules

Use half-open bounds for point ownership, including west and south and excluding east and north. At longitude 0.001 and latitude 0.0005 the [east region](../examples/east.json) owns the point. Adjacent meshes may share edge vertices. Future crossing features should have one owner and references from neighbors.

Schema checks cover types, ranges and enumerations. The example tests additionally check ordering, ID integrity and a shared edge. Neither step verifies geometry or rights.

Future versions should add artifact hashes, input lineage, capture uncertainty, tool versions, a WGS84 ellipsoidal-height anchor in meters and local east/north/up coordinates. Specify asset axis transforms and test round trips before tiling. Never assume a missing elevation is sea level.
