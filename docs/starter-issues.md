**English** · [简体中文](starter-issues.zh-CN.md)

# Starter tasks

These are proposed tasks. Check open issues before starting and comment with your approach. Each change should include verification instructions.

## [#1 Add invalid region fixtures](https://github.com/sr6582924/earth-online/issues/1)

Work in `tests/`. Create small synthetic cases for an out-of-range latitude, an unknown version and an extra field. Assert the expected JSON path for each failure and keep both valid regions passing.

## [#2 Build a manifest validation CLI](https://github.com/sr6582924/earth-online/issues/2)

Work in `validator/`. Accept a JSON path and report schema errors, duplicate IDs, reversed bounds and missing asset references. Document exit codes and test a valid file, malformed JSON and a dangling reference.

## [#3 Test shared-edge point ownership](https://github.com/sr6582924/earth-online/issues/3)

Work in `geo/`. Implement the half-open bounds rule in a pure function. Cover points just west, exactly on and just east of the example seam. Demonstrate exactly one owner for each.

## [#4 Design the photo intake checklist](https://github.com/sr6582924/earth-online/issues/4)

Work in `docs/`. Draft an offline checklist for coverage, consent, location precision and metadata removal. Include one fictional accepted case and one rejected case. Do not upload photographs.

## [#5 Prototype a headless Blender export](https://github.com/sr6582924/earth-online/issues/5)

Work in `blender/`. Generate a synthetic building at a known scale and export GLB with Blender Python. Document a headless command, Blender version and reimport dimension check. Keep binaries out of Git.

## [#6 Specify a mock reconstruction tool](https://github.com/sr6582924/earth-online/issues/6)

Work in `agent/`. Propose MCP input and output schemas for an offline job using opaque asset IDs. Include a successful response, insufficient coverage and a denied transfer. Require no credentials or model calls.
