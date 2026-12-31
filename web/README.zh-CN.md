[English](README.md) · **简体中文**

# Earth Online 项目主页

下载并解压项目后，打开 [docs/index.html](../docs/index.html)。主页支持中英切换、拖动或按方向键旋转地球、展开八阶段路线图。HTML 与同目录中的 home.css、home.js、land.js 和 globe.js 一起使用，无需安装依赖。外部文档和 GitHub 链接需联网。

地球使用 [Natural Earth 公共领域数据](https://www.naturalearthdata.com/about/terms-of-use/)，由[陆地轮廓](https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_land.geojson)按半度纬度间隔采样。节点与连线仅作示意。

## 搜索与多语言

[中文主页](../docs/index.html)和[英文主页](../docs/en.html)各有独立网址，并互相标记语言版本。修改中文页及其中的 data-en 译文后，在仓库根目录运行 `python web/build_en.py`，将两份页面与静态资源保存在同一目录。[站点地图](../docs/sitemap.xml)列出两个规范网址。

## 星港广场 · 离线互动原型

下载仓库并解压后，双击 [plaza.html](plaza.html)。无需登录、服务器或安装依赖。GitHub 文件页只显示源码。界面右上角可以切换语言。点击三个地点切换场景。

- **前台**接取“赶上首映”，到试衣间拿胶片，然后在影院交付，获得 60 枚游戏金币。花 20 枚兑换纪念章，回试衣间查看。购物和购票均为自选。
- **试衣间**可切换三种颜色、三个尺码，模拟购买一件实物夹克。试穿只改变二维角色外观。演示使用虚构收件点，不收集地址、不扣款、不发货。
- **电影院**可领取模拟票，观看 15 秒原创动画《月光航线》。线上价与影厅价均为虚构示例。金币不可交易或提现。刷新或重置会清空所有状态。

### 导出商场样例

在仓库根目录执行 `python -m server.plaza outputs/plaza`。目标目录必须尚不存在。双击其中的 index.html 即可使用。该目录还包含东区场景和[互动扩展描述](../docs/experiences.zh-CN.md)。仅向本地写文件，不会自动启动或公开服务。

当前使用二维插画和内置数据，未加载 GLB。CesiumJS、WebGPU、真实试衣、支付、物流和商业影片均为规划。
