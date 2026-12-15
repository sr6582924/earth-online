[English](README.md) · **简体中文**

# 运行场景节点

在仓库根目录使用 Python 3.10 或更新版本。前三条命令仅依赖标准库。[节点协议](../docs/scene-node.zh-CN.md)规定目录、资产包和 GLB 的格式。

## 本机试用

```sh
python -m server.scene_node demo
python -m server.scene_node serve west --port 8080
```

第一条命令临时启动三个节点，依次获取西区、东区、主节点损坏后的西区副本，随后自动退出。第二条命令单独运行西区服务，按 Ctrl+C 停止。它只监听本机回环地址。在另一个终端的仓库根目录执行：

```sh
python -m server.scene_node fetch demo-west e3a0ff2dd7147461f1ee18a82c9cc9c4739127a4ef7bc761c78526fc93fefd35 west.glb http://127.0.0.1:8080
```

可追加其他可信 HTTPS 源站，客户端按顺序尝试。输出文件必须不存在。这里固定的摘要只对应当前西区示例。真实数据须从独立可信渠道取得包摘要。示例只做传输测试，审核状态仍为待审。

## 导出静态站点

```sh
python -m server.scene_node export east outputs/east
python -m pip install -r tests/requirements.txt
python -m server.scene_node pack region.json building.glb outputs/my-region
```

第一条命令生成东区示例，无需安装依赖。后两条在虚拟环境中安装依赖并打包自备素材。请用实际路径替换 region.json 和 building.glb。按[世界描述协议](../docs/world-protocol.zh-CN.md)准备清单，包含一个 kind 为 model 的资产，所有地物均引用其 ID，且经过实际审核并标记为 accepted。导出目录必须是新目录。命令输出目录条目及包摘要。

选择一个导出目录作为独立 HTTPS 静态站的站点根目录。例如东区目录下的 earth-online/v1/catalog.json 应出现在站点的 /earth-online/v1/catalog.json。只发布已核准的导出内容，不要公开仓库、私密源文件或本地开发服务器。将 fetch 命令中的区域、摘要、文件名和源站换成对应值即可复验。

**原型限制。** 打包只检查清单、部分语义和 GLB 文件头。发布前请独立核验模型结构、外部依赖、隐私和再分发授权。审核标签不证明审核人身份。客户端只适合手动指定可信源，不自动扫描网络。PostGIS 审核服务、自动发现和区块链尚未实现。
