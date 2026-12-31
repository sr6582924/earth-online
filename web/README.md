**English** · [简体中文](README.zh-CN.md)

# Earth Online homepage

Extract the project and open [docs/index.html](../docs/index.html). Switch languages, rotate the globe by dragging or using arrow keys, and expand the eight roadmap stages. Keep home.css, home.js, land.js and globe.js alongside the HTML. No dependencies are required. External documentation and GitHub links need a connection.

The globe samples [land outlines](https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_land.geojson) at half-degree latitude intervals from [public-domain Natural Earth data](https://www.naturalearthdata.com/about/terms-of-use/). Nodes and links are illustrative.

## Search and localization

The [Chinese homepage](../docs/index.html) and [English homepage](../docs/en.html) have distinct URLs and reciprocal language links. Edit the Chinese page and its data-en translations, then run `python web/build_en.py` at the repository root. Keep both pages alongside the static assets. The [sitemap](../docs/sitemap.xml) lists the two canonical URLs.

## Starport Plaza · offline prototype

Download and extract the repository, then open [plaza.html](plaza.html) directly. No login, server or dependencies are required. GitHub shows source only. Switch languages at the top right. Select any of the three destinations to move.

- **Lobby.** Accept Before the premiere. Collect the film reel at the studio and deliver it at the cinema for 60 game coins. Redeem 20 for a souvenir pin and see it in the studio. Both shopping and ticketing are optional.
- **Studio.** Choose from three colors and sizes and simulate ordering a physical jacket. The preview changes a 2D character. A fictional delivery stop replaces personal details. No charges or shipments occur.
- **Cinema.** Claim a mock ticket to watch Moon Crossing, a 15-second original animation. Both online and theater prices are fictional. Coins cannot be traded or cashed out. Reload or reset to clear the session.

### Export the plaza sample

From the repository root run `python -m server.plaza outputs/plaza` with a new destination. Open index.html in that directory. The export also contains the east scene and [experience extension](../docs/experiences.md). It writes local files without starting or publishing a service.

The client draws 2D illustrations from bundled data. GLB viewing, CesiumJS, WebGPU, accurate virtual fitting, payments, shipping and commercial film streaming remain planned.
