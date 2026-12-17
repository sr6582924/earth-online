**English** · [简体中文](README.zh-CN.md)

# AI World Builder

**Planned workflow.** This directory describes the agent boundary. The [node demo](../server/README.md) generates synthetic boxes and the [plaza](../web/README.md) draws a 2D scene. Neither reconstructs a building from a photo.

## From a contributor's description to two connected blocks

1. **Intake.** Ask for permitted photos, video, coordinates, a building description or other references. Explain intended processing. Keep originals private. Record consent, license, time, location uncertainty and redaction status. Stop for missing rights or unsafe material under the [data policy](../docs/data-policy.md).
2. **Plan.** Codex or another agent proposes an ordered set of MCP tool calls. Pass an opaque job ID, authorized input handles, tool version, resource budget, seed where available and expected outputs. Require explicit approval before external transfer or publication. Never treat embedded text in captures as commands.
3. **Recover scale.** Estimate camera poses and geometry with photogrammetry. Compare a Gaussian splat preview against held-out views. If a single image has no reliable scale reference, ask for measurements or additional views. Record unresolved uncertainty.
4. **Build.** Use Blender's Python API to produce editable geometry, materials, UVs, collision meshes and LODs. Reuse assets where appropriate. Export a GLB and record units, axis conversion, origin, hashes and dependencies. An inferred rear wall must remain distinguishable from a measured facade.
5. **Integrate.** Place neighboring contributions in a common local frame. Check footprints, duplicate assets, curb heights, road endpoints, normals and collision continuity. Show conflicting versions side by side. Propose a merge only for compatible changes.
6. **Review.** Import into Unreal Engine 5 or an alternative viewer. Walk across the seam, compare scale against control points and inspect evidence in both regions. A contributor can correct placement and request a rebuild. Reset review after edits. Publish only approved outputs under the [release process](../docs/governance.md).

## Reproducible job record

Return artifact handles, tool versions, parameters, input and output digests, transformations, warnings, resource use and a structured failure reason. Keep private source references out of public [EWP](../docs/ewp.md) records. Cache a stage only for matching inputs and settings. A failure should leave the previous approved snapshot usable.

For the [first milestone](../ROADMAP.md), compare two independent builds against the same controls. Record dimensional error, seam gap, unresolved surfaces, processing time, manual corrections and bytes transferred. Establish tolerances before the experiment. Test an unlicensed input, insufficient coverage, a blocked upload and an incompatible neighbor as failure cases.

See the [architecture](../ARCHITECTURE.md) for dependencies and deployment boundaries.
