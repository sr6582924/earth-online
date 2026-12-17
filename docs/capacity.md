**English** · [简体中文](capacity.zh-CN.md)

# Global storage scenarios

**Planning exercise.** No global Earth Online dataset has been measured. The starting value of **720 PB** comes from a rough linear comparison with the map area and installation size of Grand Theft Auto V. The underlying area definition, game edition and breakdown of installed assets are unspecified. Treat 720 PB as an input to sensitivity analysis. It is neither a measured requirement nor a target.

## Reproduce the arithmetic

Use decimal units. One PB is 1,000 TB or 1,000,000 GB. The comparison assumes a uniform density across the [surface of Earth](vision.md). Dividing 720 PB by 510.1 million km² implies roughly **1.41 GB/km²**. This reverse calculation makes the assumption visible without validating it.

Let B be the unoptimized logical size in PB. Let R count **all copies including the first**, F be the assumed reduction factor and N the number of equally loaded storage nodes.

```text
physical_PB = B × R / F
average_TB_per_node = physical_PB × 1,000 / N
```

| B | N | R | F | Physical total | Average per node |
| --- | ---: | ---: | ---: | ---: | ---: |
| 720 PB | 50,000 | 1 | 1× | 720 PB | 14.4 TB |
| 720 PB | 50,000 | 3 | 1× | 2,160 PB | 43.2 TB |
| 720 PB | 50,000 | 3 | 10× | 216 PB | 4.32 TB |
| 720 PB | 50,000 | 3 | 100× | 21.6 PB | 432 GB |
| 720 PB | 100,000 | 3 | 1× | 2,160 PB | 21.6 TB |
| 720 PB | 1,000,000 | 3 | 1× | 2,160 PB | 2.16 TB |

These are averages across storage contributors. A compute-only participant adds no storage. Three copies are a scenario alongside the [node draft](scene-node.md)'s suggested two independent hosts before release. The prototype does not enforce either policy. Neither 10× nor 100× has been demonstrated.

## Where the estimate can fail

- A game installation can include code, audio, missions and shared assets. Scaling every byte by area counts some fixed costs many times.
- Open water, forest, dense streets, unique monuments and permitted interiors have radically different densities. Stacked floors add detail without increasing land area.
- The table excludes source captures, revision history, temporary builds, indexes, caches, free space for repairs and network traffic. A storage average cannot predict bandwidth or latency.
- Reuse, compression and procedural generation may overlap. Measure the combined result at comparable visual and geometric quality. Include client CPU, GPU, memory and energy costs.

## Replace the assumption with evidence

Start with the [two-block pilot](../ROADMAP.md). Measure unique stored bytes by hash before and after each optimization, including textures, materials, LODs and generator dependencies. Report extent, observation date, resolution, tool versions, reconstruction error, cold-load time and changed bytes per revision.

Then sample each terrain and urban class independently. Count globally shared resources once, add regional placements and unique objects, apply measured replication and reserve policies, and report low, central and high estimates. Keep indoor floor area separate. Test loss of an operator and measure [repair time](distribution.md) before setting hardware guidance.
