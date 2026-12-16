**English** · [简体中文](README.zh-CN.md)

# Starport Plaza · offline prototype

Download and extract the repository, then open [plaza.html](plaza.html) directly. No login, server or dependencies are required. GitHub shows source only. Switch languages at the top right. Select any of the three destinations to move.

- **Lobby.** Accept Before the premiere. Collect the film reel at the studio and deliver it at the cinema for 60 game coins. Redeem 20 for a souvenir pin and see it in the studio. Both shopping and ticketing are optional.
- **Studio.** Choose from three colors and sizes and simulate ordering a physical jacket. The preview changes a 2D character. A fictional delivery stop replaces personal details. No charges or shipments occur.
- **Cinema.** Claim a mock ticket to watch Moon Crossing, a 15-second original animation. Both online and theater prices are fictional. Coins cannot be traded or cashed out. Reload or reset to clear the session.

## Export a local sample

From the repository root run `python -m server.plaza outputs/plaza` with a new destination. Open index.html in that directory. The export also contains the east scene and [experience extension](../docs/experiences.md). It writes local files without starting or publishing a service.

The client draws 2D illustrations from bundled data. GLB viewing, CesiumJS, WebGPU, accurate virtual fitting, payments, shipping and commercial film streaming remain planned.
