[English](README.md) · **简体中文**

# Earth Online — 开放的数字地球镜像

**一个地球，一套开放协议，无限个世界。**

Earth Online 希望由全球社区共同建设和维护一个 **1:1 真实比例的数字地球镜像（Digital Earth Mirror）**，为不同应用提供开放、分布式的三维空间基础设施。居民可以借助 AI 建设自己的街区，独立节点负责托管成果，开发者可以在历史课堂、游戏和机器人仿真中复用同一批建筑。

[项目愿景](docs/vision.zh-CN.md) · [技术架构](ARCHITECTURE.zh-CN.md) · [Earth World Protocol（EWP）](docs/ewp.zh-CN.md) · [八阶段路线图](ROADMAP.zh-CN.md) · [贡献指南](CONTRIBUTING.zh-CN.md)

**[访问项目官网](https://sr6582924.github.io/earth-online/?lang=zh-CN)** · [下载仓库 ZIP](https://github.com/sr6582924/earth-online/archive/refs/heads/main.zip)，解压后打开 `docs/index.html` 也可离线浏览。

## 目前能体验什么？

| 状态 | 范围 |
| --- | --- |
| 本地原型已实现 | 两个合成区域、结构校验、单模型传输与故障切换、投票模拟、双语项目主页 |
| 正在设计 | EWP、[AI 世界构建器](agent/README.zh-CN.md)、[分布式存储与动态路由](docs/distribution.zh-CN.md)，目前均为设计草案 |
| 长期目标 | 持续更新的地球镜像、[独立世界实例](docs/worlds.zh-CN.md)、自动发现节点与全球流式加载 |

公共上传服务、自动重建流水线、三维地球查看器和链上服务均未上线。请勿提交真实采集素材。[容量估算](docs/capacity.zh-CN.md)使用假设场景，不代表已部署的网络规模。

**一个地球，由所有人共同建设，向所有人开放。**

*拍下它，描述它，让 AI 建造它。*

## 从一张照片到一条街道

拟议的流程借鉴 OpenStreetMap 的社区制图方式与 GitHub 的改动评审机制。

1. **描述地点。** 计划让贡献者提供有权使用的照片、视频、GPS 观测和简短说明。处理前先清除敏感元数据并记录授权。
2. **生成候选模型。** 拟由 Codex 编排任务、Blender 生成带地理定位的几何模型、Unreal Engine 5 提供交互审核，其他模型和引擎也可以实现相同步骤。照片可见的正面和 AI 推测的背面会分别标注证据来源。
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

[技术架构](ARCHITECTURE.zh-CN.md)允许替换模型和引擎。[区域清单](docs/world-protocol.zh-CN.md)描述一次修订，[EWP](docs/ewp.zh-CN.md)提议如何在独立部署之间查找和交换它。

## 地图版本如何入选

[治理提案](docs/governance.zh-CN.md)通过共享任务预告减少重复绘制。同一地物出现竞争版本时，由独立审核者投票，仅将胜出版本的摘要写入联盟链，不发行代币。[本地模拟](tests/test_governance.py)演示了规则，投票服务与区块链均未上线。

## 参与建设

从[首批任务](docs/starter-issues.zh-CN.md)中选择一个小改动，说明如何验证结果，并遵循[贡献指南](CONTRIBUTING.zh-CN.md)与[行为准则](CODE_OF_CONDUCT.zh-CN.md)。使用智能体参与时请阅读[智能体指南](AGENTS.zh-CN.md)。敏感问题请按[安全政策](SECURITY.zh-CN.md)私下报告。

欢迎把你对 Earth Online 的建议发到 [sr6582924sr@gmail.com](mailto:sr6582924sr@gmail.com)。

## 复用与署名

原创代码和文档采用 [Apache-2.0](LICENSE)（[中文参考译文](docs/apache-2.0.zh-CN.md)）。地图数据库、采集素材、纹理和三维资产需要分别记录授权。商业使用、再分发和跨引擎复用均须符合相关条款。导入前请阅读[数据政策](docs/data-policy.zh-CN.md)。本项目独立运营。
