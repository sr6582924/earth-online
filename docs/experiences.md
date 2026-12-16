**English** · [简体中文](experiences.zh-CN.md)

# Scene experiences · v1 experiment

One building could host an independent community story, a retailer's catalog and cinema listings. A player could opt into just the map. The map ballot selects the building revision. Clients choose which merchants and experiences to show separately.

## What works today

The [plaza exporter](../server/plaza.py) preserves all bytes of the east [scene node](scene-node.md) and adds these resources.

| Path | Purpose |
| --- | --- |
| /index.html | First-party offline demo with a fixed experience |
| /earth-online/experiences/v1/demo-east.json | Binding with string version 1, package for the region digest and experience for the activity digest |
| /earth-online/v1/objects/{experience} | Exact bytes of the [experience JSON](../examples/plaza.json), addressed by SHA-256 |

The [schema](../schema/experience.schema.json) covers only the three-stop quest, one product and one short. Region and feature identify the building. Label arrays use Simplified Chinese followed by English. Prices use hundredths of a yuan. Game coins are counted separately. The prototype reads only bundled data and has no remote loader or external script interpreter. Keep the embedded spec in sync with the example. Export again whenever bytes change.

## Planned interoperability

1. Creators could publish activities bound to a region package, feature, author and revision on independent hosts. Allow multiple activities. Identify authors, operators and commercial content. Allow users to hide, report or disable them. Recheck anchors after map changes.
2. Clients should verify trusted publishers and revocations, both hashes, feature references, structure and resource limits. Digests establish byte integrity only. Skip unknown capabilities, expired or untrusted activities while keeping the building available. Support bounded declarative actions. Reject executable code from providers.
3. Track quest completion by player, quest revision and run. Settle retries once. Keep game coins separate from goods and tickets. Mirrors cannot award coins.
4. A verified retailer should supply sizing, stock, shipping, returns and a final quote. Open separate merchant checkout only after confirmation. The retailer handles payment, addresses, shipping and refunds. Query status by order reference. A browser success screen cannot establish payment.
5. An authorized streaming partner should manage titles, territories, viewing windows, pricing and refunds. Verify entitlements before time-limited playback. Scene hosts provide listings without mirroring restricted media. Discounts depend on partner terms.
6. Exclude orders, addresses, body measurements, viewing history and credentials from public directories and ledgers. Disable unavailable commerce or cinema services while retaining the map and free missions.
