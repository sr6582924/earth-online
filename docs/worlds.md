**English** · [简体中文](worlds.zh-CN.md)

# Digital Earth Mirror and world instances

**Long-term design.** A base snapshot would name compatible regional revisions and immutable assets. An instance would select a snapshot, add a set of changes and run its own rules. The existing [Starport Plaza experiment](experiences.md) demonstrates a separate activity binding. It has no multiplayer server or world persistence.

## Updating the mirror

1. **Observe.** Where permitted, accept satellite imagery, public geodata, street imagery, drone captures, IoT sensors, weather feeds and community photos or video. Record the observation time separately from ingestion and publication. Store spatial uncertainty, source rights and the permitted retention window.
2. **Compare.** Align new evidence to a previous snapshot. Propose changes to buildings, roads, railways, forest cover and river levels. Distinguish short-lived weather, seasonal snow and temporary closures from persistent geometry. Expire transient layers instead of rewriting terrain every time it rains.
3. **Decide.** Route uncertain or conflicting observations to reviewers. Show missing data and separately label observed, reconstructed, inferred and synthetic parts under the [region rules](world-protocol.md). An older observation does not automatically supersede a newer one just because it arrived later.
4. **Publish.** Build only affected dependencies and neighboring seams. Verify rights and issue a versioned delta with an exact parent. Keep authorized history for reproducibility. Stop distributing withdrawn content across every instance, including historical ones.
5. **Measure.** Report last observation, last approval, coverage gaps, uncertainty and update lag by region. Synchronization frequency depends on available evidence. Continuous maintenance does not promise a live feed everywhere.

## What belongs where?

| Data | Proposed owner | Example |
| --- | --- | --- |
| Shared snapshot | Reviewed spatial releases | Terrain, roads, buildings, vegetation definitions, meshes and materials |
| Instance overlay | A named world with its own revision history | Changed bridge, future station, game-only door, NPC spawn or mission |
| Live state | Region simulation or application service | Player positions, physical interactions, inventory, economy and access checks |
| Private records | User or authorized service | Identity, purchase, delivery address or body measurements |

Static objects can travel through HTTP mirrors or a future P2P network. Real-time simulation can use regional servers with explicit handoff of authority when a player crosses a boundary. A scene host cannot mint inventory or authorize an order. Do not put private records or live player movement on a public ledger.

## Eight possible worlds

| Instance | How it would use the base |
| --- | --- |
| Earth Reality | Follow the latest reviewed observations and display uncertainty. |
| Earth History | Pin a date and use sourced reconstructions with visible historical gaps. |
| Earth Future | Overlay speculative infrastructure and civilization scenarios. |
| Earth Sandbox | Save personal construction and demolition as reversible changes. |
| Earth Survival | Add survival rules, NPCs and resources scoped to a session. |
| Earth Robotics | Pin geometry, collision materials and seeds for repeatable embodied training. |
| Earth Science | Attach research inputs, assumptions, units and reproducible simulation results. |
| Earth Commerce | Bind approved venues to independent catalogs, tickets and merchant services. |

## A bridge changes in reality

A sandbox player removes a bridge in snapshot A. A later survey replaces the real bridge in snapshot B. Earth Reality can advance to B after approval. A robotics run stays on A if permitted. The sandbox compares its deletion against the changed feature and asks its owner to keep, reapply or discard the edit. No sandbox action writes back to the shared mirror. A real correction goes through a new evidence review.

Test this with two worlds opening the same assets, one conflicting edit and one withdrawn dependency. Verify shared bytes are reused, state cannot leak between worlds, and neither instance continues serving the withdrawn dependency.
