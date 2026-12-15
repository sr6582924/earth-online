**English** · [简体中文](README.zh-CN.md)

# Region schema

[region.schema.json](region.schema.json) uses JSON Schema 2020-12. It accepts version `0.1`. Required asset fields are `id`, `kind`, `source`, `license` and `attribution`. Choose `map`, `photo`, `video`, `texture`, `model` or `metadata` for `kind`. Each feature needs `id`, `asset`, `evidence` and `review`. See the [protocol](../docs/world-protocol.md) for meanings and spatial rules.
