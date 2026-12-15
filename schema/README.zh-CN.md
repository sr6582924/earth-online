[English](README.md) · **简体中文**

# 区域结构规范

[region.schema.json](region.schema.json) 采用 JSON Schema 2020-12，接受版本 `0.1`。资产必填字段为 `id`（标识）、`kind`（类别）、`source`（来源）、`license`（授权）和 `attribution`（署名）。类别可选 `map`（地图）、`photo`（照片）、`video`（视频）、`texture`（纹理）、`model`（模型）或 `metadata`（元数据）。地物必须填写 `id`、`asset`（资产引用）、`evidence`（证据）和 `review`（审核状态）。字段含义和空间规则见[协议](../docs/world-protocol.zh-CN.md)。
