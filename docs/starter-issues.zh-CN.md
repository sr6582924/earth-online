[English](starter-issues.md) · **简体中文**

# 入门任务

以下是拟开展的任务。开始前先查看[开放的议题](https://github.com/sr6582924/earth-online/issues)，留言说明你的方案。每次修改都应附上验证步骤。

## [#1 添加无效区域清单测试用例](https://github.com/sr6582924/earth-online/issues/1)

在 `tests/` 中构造纬度越界、未知版本和额外字段三个合成样例。逐一断言报错的 JSON 路径，并确保两个有效区域仍能通过校验。

## [#2 开发区域清单命令行校验器](https://github.com/sr6582924/earth-online/issues/2)

在 `validator/` 中实现接收 JSON 文件路径的命令行工具，报告格式错误、重复 ID、边界顺序颠倒和资产引用缺失。说明退出码，测试有效文件、损坏的 JSON 和悬空引用。

## [#3 测试公共边界上的点归属](https://github.com/sr6582924/earth-online/issues/3)

在 `geo/` 中用纯函数实现半开区间规则。分别测试接缝西侧、正好位于接缝上和东侧的点，验证每个点仅属于一个区域。

## [#4 设计照片采集检查清单](https://github.com/sr6582924/earth-online/issues/4)

在 `docs/` 中编写离线检查清单，涵盖拍摄覆盖范围、知情同意、定位精度和元数据清理。提供通过和拒绝的虚构案例各一个。请勿上传照片。

## [#5 制作 Blender 无界面导出原型](https://github.com/sr6582924/earth-online/issues/5)

在 `blender/` 中使用 Blender Python 生成已知比例的虚构建筑并导出 GLB。记录无界面运行命令、Blender 版本和重新导入后的尺寸检查方法。不要提交二进制文件。

## [#6 定义模拟重建工具的接口](https://github.com/sr6582924/earth-online/issues/6)

在 `agent/` 中为离线任务设计 MCP 输入和输出结构。使用不暴露原始信息的资产 ID，展示成功、覆盖不足和传输被拒三种响应。无需凭据或调用模型。
