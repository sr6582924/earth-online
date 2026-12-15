**English** · [简体中文](README.zh-CN.md)

# Run a scene node

Use Python 3.10+ from the repository root. The first three commands require only the standard library. The [node protocol](../docs/scene-node.md) defines catalogs, packages and GLB transport.

## Local trial

```sh
python -m server.scene_node demo
python -m server.scene_node serve west --port 8080
```

The first command starts three temporary nodes, fetches west, east and the west replica after simulated primary corruption, then exits. The second serves west on loopback only until Ctrl+C. From another terminal at the repository root run the following.

```sh
python -m server.scene_node fetch demo-west e3a0ff2dd7147461f1ee18a82c9cc9c4739127a4ef7bc761c78526fc93fefd35 west.glb http://127.0.0.1:8080
```

Append other trusted HTTPS origins for ordered failover. Use a new output file. This pin belongs only to the current west fixture. Obtain real package pins independently. The fixtures test transport and remain pending review.

## Export a static site

```sh
python -m server.scene_node export east outputs/east
python -m pip install -r tests/requirements.txt
python -m server.scene_node pack region.json building.glb outputs/my-region
```

The first command exports east without dependencies. The last two install dependencies in a virtual environment and package your own inputs. Substitute actual paths for region.json and building.glb. Follow the [world protocol](../docs/world-protocol.md) with one model asset referenced by every feature. All features must have passed review and be marked accepted. Choose a new export directory. The command prints the catalog entry and package hash.

Use one export directory as the document root of a dedicated HTTPS static site. For example, earth-online/v1/catalog.json inside the east export must appear at /earth-online/v1/catalog.json. Publish only approved exported content. Keep the repository, private inputs and development server private. Substitute your region, pin, filename and origin in the fetch example to verify.

**Prototype limits.** Packing checks the schema, selected invariants and GLB header only. Independently verify model structure, external dependencies, privacy and redistribution rights before publishing. Review labels cannot authenticate reviewers. Configure trusted origins manually. The client does not scan networks. PostGIS review services, automatic discovery and blockchain integration remain planned.
