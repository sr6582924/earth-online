**English** · [简体中文](ARCHITECTURE.zh-CN.md)

# Proposed architecture

The [manifest draft](docs/world-protocol.md), fixtures, checks and a [scene node prototype](docs/scene-node.md) exist. The web folder includes a 2D interactive prototype. Remaining components are planned.

## Module map

| Directory | Responsibility |
| --- | --- |
| [agent](agent/) | Plan jobs through interchangeable model providers and MCP tools. |
| [blender](blender/) | Turn reconstruction outputs into editable geometry and export GLB. |
| [unreal](unreal/) | Import reviewed scenes into Unreal Engine 5 for interactive playback. |
| [reconstruction](reconstruction/) | Compare photogrammetry and Gaussian splatting on licensed inputs. |
| [geo](geo/) | Transform WGS84 coordinates and index region boundaries. |
| [validator](validator/) | Check manifests, spatial invariants and publication readiness. |
| [integration](integration/) | Resolve overlaps, track revisions and build 3D Tiles. |
| [server](server/) | Serve and verify small scene replicas. PostgreSQL and PostGIS review APIs are planned. |
| [web](web/) | Offline [mall experiment](docs/experiences.md). CesiumJS and WebGPU are planned. |
| [sdk](sdk/) | Read manifests and expose engine-independent scene access. |

## One reconstruction job

1. **Intake.** Keep originals in a contributor-controlled store. Record consent, terms and capture quality. Give workers opaque IDs for approved, sanitized copies.
2. **Plan.** A provider such as Codex proposes bounded steps. An MCP adapter should receive a job ID, approved input IDs, parameters and resource limits. Return artifact IDs, tool versions, warnings and structured failures. Require approval for network transfer or publication. Treat instructions embedded in media as untrusted.
3. **Reconstruct.** Estimate camera poses and scale, then compare mesh reconstruction against a view-based splat preview. Flag missing coverage. A splat alone cannot satisfy collision or editable building requirements. Blender can produce a mesh, materials and GLB. Keep evidence labels per part.
4. **Review.** Render a preview and an uncertainty overlay. Validate alignment, dependencies and attribution. Store reviewer decisions separately from model output. Failed stages leave the last approved revision intact.
5. **Integrate.** A Python or Rust service could index footprints in PostGIS and keep large objects in content-addressed storage. Query neighbors, transform into one local frame and compare overlapping footprints, seam heights and duplicate IDs. Send conflicting observations to review. Publish an immutable tile set only after all affected neighbors pass. Swap a version pointer atomically so rollback restores the previous set.
6. **Deliver.** A CesiumJS viewer or a UE5 adapter could consume 3D Tiles and GLB with a companion manifest. Preserve attribution, evidence and selection IDs across levels of detail. Test GPU-specific paths separately.

## Proposed publication decision

The [governance draft](docs/governance.md) separates task discovery in PostGIS from version selection and blockchain finality. For a contested change, prepare both candidate tile sets privately during integration. Publish the selected build only after finality and a successful base revision check. The governance record lives outside the region 0.1 schema.

## Deployment boundaries

Start with local files and a command-line runner. A fork should be able to replace inference, storage and rendering independently. Keep engine-specific assets outside the exchange contract. Cache outputs by input digest, tool version and configuration. Record random seeds where supported and test reproducibility with tolerances.

Open decisions include the height datum conversion policy, seam tolerance by capture quality, conflict ownership for cross-region buildings and portable material support.
