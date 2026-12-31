**English** · [简体中文](README.zh-CN.md)

# Earth Online — The Open Digital Mirror of Earth

**One Earth. One Open Protocol. Infinite Worlds.**

Earth Online aims to build a **1:1 Digital Earth Mirror** maintained by a global community. The goal is open, distributed 3D infrastructure. A neighborhood could map its streets with AI assistance. Independent hosts could serve the results, and developers could reuse the same buildings in a history lesson, a game or a robotics simulation.

[Vision](docs/vision.md) · [Architecture](ARCHITECTURE.md) · [Earth World Protocol (EWP)](docs/ewp.md) · [Eight-stage roadmap](ROADMAP.md) · [Contributing](CONTRIBUTING.md)

## What can I try today?

| Status | Scope |
| --- | --- |
| Working locally | Two synthetic regions, schema checks, verified single-model transfers with failover, simulated ballots and an offline 2D mall |
| Design in progress | EWP, [AI World Builder](agent/README.md), [storage and routing](docs/distribution.md). These are design drafts. |
| Long-term goals | A continuously updated mirror, [independent worlds](docs/worlds.md), automatic node discovery and global streaming |

There is no public upload service, automated reconstruction pipeline, 3D Earth viewer or live ledger. Keep real captures private. The [capacity study](docs/capacity.md) explores assumptions, with no deployed network implied.

**One Earth. Built by Everyone. Open to Everyone.**

*Photograph it. Describe it. Let AI build it.*

## From a photograph to a shared street

The proposed workflow combines community mapping inspired by OpenStreetMap with change review inspired by GitHub.

1. **Describe a place.** A contributor would supply permitted photos, video, GPS observations and a short description. The proposed intake step would remove sensitive metadata and record rights before processing.
2. **Build a candidate.** Codex could plan the work, Blender could produce georeferenced geometry and Unreal Engine 5 could support interactive review. Other models and engines could implement the same steps. A photographed facade and a guessed rear wall would carry different evidence labels.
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

These are candidates. The [architecture](ARCHITECTURE.md) keeps model and engine adapters replaceable. The [region manifest](docs/world-protocol.md) describes a revision. [EWP](docs/ewp.md) proposes how independent deployments could locate and exchange it.

## Choosing a map revision

The [governance proposal](docs/governance.md) uses shared task notices to reduce duplicate mapping. Independent reviewers vote on competing versions of the same feature. Only the winning revision would be anchored on a permissioned blockchain, without a token. [Local simulations](tests/test_governance.py) illustrate the rules. No voting service or chain is live.

## Join the project

Start with the [starter tasks](docs/starter-issues.md). Pick a small change, explain how to verify it and follow the [contribution guide](CONTRIBUTING.md) and [code of conduct](CODE_OF_CONDUCT.md). See the [agent guide](AGENTS.md) for automated contributions. Report sensitive concerns [privately](SECURITY.md).

Have an idea for Earth Online? Email your suggestions to [sr6582924sr@gmail.com](mailto:sr6582924sr@gmail.com).

## Reuse and attribution

Original code and documentation are under [Apache-2.0](LICENSE) ([中文参考译文](docs/apache-2.0.zh-CN.md)). Map databases, captures, textures and 3D assets need separate rights records. Commercial use, redistribution and cross-engine reuse depend on all applicable terms. See [data policy](docs/data-policy.md) before importing anything. This is an independent project.
