**English** · [简体中文](README.zh-CN.md)

# Earth Online

**One Earth. Built by Everyone. Open to Everyone.**

*Photograph it. Describe it. Let AI build it.*

Earth Online aims to build a continuous, interactive 3D Earth from independently contributed places. Think of the community mapping model of OpenStreetMap applied to reusable 3D scenes. A neighborhood should be able to build its own block, inspect what an AI inferred, and connect it to the block next door.

> **Design stage.** This repository contains proposals, a draft JSON Schema, synthetic examples and project checks. There is no upload service, working reconstruction pipeline, viewer or hosted world. Please keep real captures private.

[Roadmap](ROADMAP.md) · [Architecture](ARCHITECTURE.md) · [Protocol](docs/world-protocol.md) · [Voting](docs/governance.md) · [Contributing](CONTRIBUTING.md) · [Agent guide](AGENTS.md)

## From a photograph to a shared street

1. **Describe a place.** A contributor would supply permitted photos, video, GPS observations and a short description. The proposed intake step would remove sensitive metadata and record rights before processing.
2. **Build a candidate.** An agent would plan reconstruction, call tools and export a georeferenced building. A photographed facade and a guessed rear wall would carry different evidence labels.
3. **Review the result.** A human would inspect uncertain geometry, correct alignment and decide which assets can be shared.
4. **Connect the blocks.** Spatial checks would reconcile overlapping contributions, surface conflicts and create streamable tiles. Developers could use the reviewed scenes in games, robotics, driving simulation, VR and film, subject to each asset's terms.

Our [first milestone](ROADMAP.md) is a repeatable photo-to-building workflow and an interactive walk across two independently built adjacent regions.

## Explore the design locally

From the repository root with Python 3.10+ and pip, run the following commands in a virtual environment.

[Examples](examples/README.md) · [Schema](schema/README.md) · [Tests](tests/README.md)

```sh
python -m pip install -r tests/requirements.txt
python -m unittest discover -s tests -v
```

Compare [west](examples/west.json) and [east](examples/east.json). They share one longitude boundary. Change an evidence label to an unknown value and rerun the tests to see the contract reject it. Restore the example before submitting changes. The examples contain metadata only.

## Try Starport Plaza

Use the [offline 2D mall](web/README.md) to earn game coins, try on a jacket, simulate an order and watch an original short with a mock ticket. The [experience extension](docs/experiences.md) associates activities with a building. No real payments, shipping or commercial streams are involved.

## Distributed scene nodes

Each node can serve just one block. Host static files following the [scene node protocol](docs/scene-node.md) or use the [reference implementation](server/README.md). Run `python -m server.scene_node demo` from the repository root for two neighboring regions and a backup. The prototype uses configured origins and pins. No public network or on-chain finality is live.

## Proposed components

| Area | Starting point |
| --- | --- |
| Orchestration | Codex or another model, tool calls via MCP |
| Reconstruction and authoring | Photogrammetry, Gaussian splatting, Blender Python API |
| Geography | OpenStreetMap, WGS84, PostgreSQL with PostGIS |
| Exchange and streaming | glTF / GLB, 3D Tiles, Cesium |
| Clients and services | Unreal Engine 5, CesiumJS, WebGPU, Python / Rust |

These are candidates. The [architecture](ARCHITECTURE.md) keeps model and engine adapters replaceable. The [world description protocol](docs/world-protocol.md) is the proposed common contract for forks and independent deployments.

## Choosing a map revision

The [governance proposal](docs/governance.md) uses shared task notices to reduce duplicate mapping. Independent reviewers vote on competing versions of the same feature. Only the winning revision would be anchored on a permissioned blockchain, without a token. [Local simulations](tests/test_governance.py) illustrate the rules. No voting service or chain is live.

## Join the project

Start with the [starter tasks](docs/starter-issues.md). Pick a small change, explain how to verify it and follow the [contribution guide](CONTRIBUTING.md) and [code of conduct](CODE_OF_CONDUCT.md). Report sensitive concerns [privately](SECURITY.md).

## Reuse and attribution

Original code and documentation are under [Apache-2.0](LICENSE) ([中文参考译文](docs/apache-2.0.zh-CN.md)). Map databases, captures, textures and 3D assets need separate rights records. Commercial use, redistribution and cross-engine reuse depend on all applicable terms. See [data policy](docs/data-policy.md) before importing anything. This is an independent project.
