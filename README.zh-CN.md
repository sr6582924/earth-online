[English](README.md) · **简体中文**

# Earth Online

**同一个地球，人人共建，人人共享。**

*拍下它，描述它，让 AI 建造它。*

Earth Online 希望让全球社区共同建设一个连续、可交互的三维地球。我们借鉴 OpenStreetMap 的协作方式，把贡献范围扩展到可复用的三维场景。居民可以独立建设自己的街区，检查 AI 推测的部分，再与相邻街区拼接。

> **当前处于设计阶段。** 仓库包含技术提案、JSON Schema 草案、合成示例和项目检查。上传服务、自动重建流水线、三维查看器和在线世界均未实现。请勿提交真实采集素材。

[路线图](ROADMAP.zh-CN.md) · [技术架构](ARCHITECTURE.zh-CN.md) · [世界协议](docs/world-protocol.zh-CN.md) · [投票治理](docs/governance.zh-CN.md) · [贡献指南](CONTRIBUTING.zh-CN.md) · [智能体指南](AGENTS.zh-CN.md)

## 从一张照片到一条街道

1. **描述地点。** 计划让贡献者提供有权使用的照片、视频、GPS 观测和简短说明。处理前先清除敏感元数据并记录授权。
2. **生成候选模型。** 计划由智能体编排重建工具，输出带地理定位的建筑。照片可见的正面和 AI 推测的背面会分别标注证据来源。
3. **人工审核。** 贡献者检查不确定的几何细节，微调位置，确认哪些资产可以共享。
4. **连接街区。** 计划通过空间检查识别重叠、提交冲突供审核并生成可流式加载的瓦片。在授权允许时，开发者可将场景用于游戏、机器人训练、自动驾驶仿真、虚拟现实和影视制作。

[首个里程碑](ROADMAP.zh-CN.md)是打通可重复执行的照片到建筑生成流程，并让用户在两个独立建设的相邻区域间连续漫游。

## 本地体验协议草案

在仓库根目录使用 Python 3.10 以上版本（含 3.10）和 pip，在虚拟环境中运行以下命令。

[示例解读](examples/README.zh-CN.md) · [结构规范](schema/README.zh-CN.md) · [测试说明](tests/README.zh-CN.md)

```sh
python -m pip install -r tests/requirements.txt
python -m unittest discover -s tests -v
```

对照[西区](examples/west.json)和[东区](examples/east.json)，两者共用一条经线边界。可将一个证据标签改为未定义的值，再运行测试观察校验失败。提交前请恢复示例。示例仅包含元数据。

## 试玩星港广场

[离线样例](web/README.zh-CN.md)让你在二维商场中完成任务赚取游戏金币、试穿夹克、模拟下单和购票观看原创短片。[互动扩展](docs/experiences.zh-CN.md)把活动与建筑关联。仅限本地演示，无真实交易、物流或商业影片。

## 分布式场景节点

每个节点可以只提供一个街区。按[场景节点协议](docs/scene-node.zh-CN.md)托管静态文件，或运行[开源参考程序](server/README.zh-CN.md)。在仓库根目录执行 `python -m server.scene_node demo`，体验两个相邻区域和一个备用节点。原型使用手动指定的源站和摘要，暂无公共网络或链上确认。

## 技术选型提案

| 领域 | 候选方案 |
| --- | --- |
| 智能体编排 | Codex 或其他模型，通过 MCP 调用工具 |
| 重建与建模 | 摄影测量、Gaussian Splatting、Blender Python API |
| 地理信息 | OpenStreetMap、WGS84、PostgreSQL 与 PostGIS |
| 交换与加载 | glTF / GLB、3D Tiles、Cesium |
| 客户端和服务 | Unreal Engine 5、CesiumJS、WebGPU、Python / Rust |

[技术架构](ARCHITECTURE.zh-CN.md)允许替换模型和引擎。[世界描述协议](docs/world-protocol.zh-CN.md)拟作为各个分支和独立部署之间的交换规范。

## 地图版本如何入选

[治理提案](docs/governance.zh-CN.md)通过共享任务预告减少重复绘制。同一地物出现竞争版本时，由独立审核者投票，仅将胜出版本的摘要写入联盟链，不发行代币。[本地模拟](tests/test_governance.py)演示了规则，投票服务与区块链均未上线。

## 参与建设

从[首批任务](docs/starter-issues.zh-CN.md)中选择一个小改动，说明如何验证结果，并遵循[贡献指南](CONTRIBUTING.zh-CN.md)与[行为准则](CODE_OF_CONDUCT.zh-CN.md)。敏感问题请按[安全政策](SECURITY.zh-CN.md)私下报告。

## 复用与署名

原创代码和文档采用 [Apache-2.0](LICENSE)（[中文参考译文](docs/apache-2.0.zh-CN.md)）。地图数据库、采集素材、纹理和三维资产需要分别记录授权。商业使用、再分发和跨引擎复用均须符合相关条款。导入前请阅读[数据政策](docs/data-policy.zh-CN.md)。本项目独立运营。
