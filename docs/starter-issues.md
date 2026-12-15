# Starter tasks

These are proposed tasks. Check open issues before starting and comment with your approach. Each change should include verification instructions.

## Add invalid region fixtures

Work in `tests/`. Create small synthetic cases for an out-of-range latitude, an unknown version and an extra field. Assert the expected JSON path for each failure and keep both valid regions passing.

## Build a manifest validation CLI

Work in `validator/`. Accept a JSON path and report schema errors, duplicate IDs, reversed bounds and missing asset references. Document exit codes and test a valid file, malformed JSON and a dangling reference.

## Test shared-edge point ownership

Work in `geo/`. Implement the half-open bounds rule in a pure function. Cover points just west, exactly on and just east of the example seam. Demonstrate exactly one owner for each.

## Design the photo intake checklist

Work in `docs/`. Draft an offline checklist for coverage, consent, location precision and metadata removal. Include one fictional accepted case and one rejected case. Do not upload photographs.

## Prototype a headless Blender export

Work in `blender/`. Generate a synthetic building at a known scale and export GLB with Blender Python. Document a headless command, Blender version and reimport dimension check. Keep binaries out of Git.

## Specify a mock reconstruction tool

Work in `agent/`. Propose MCP input and output schemas for an offline job using opaque asset IDs. Include a successful response, insufficient coverage and a denied transfer. Require no credentials or model calls.
