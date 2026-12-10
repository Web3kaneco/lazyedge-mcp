<p align="center"><img src="assets/logo.png" width="96" alt="LazyEdge"></p>

# LazyEdge MCP server

LazyEdge prices every NBA and NFL game with its own model, before the start and during play, and sets each number beside the live Kalshi and Polymarket price. This is its remote MCP server. Add it to Claude, ChatGPT, Cursor, VS Code, Cline or any MCP client and ask about tonight's games in plain language.

- **Server:** `https://api.lazyedge.net/v1/mcp` (Streamable HTTP)
- **Free with no key:** one NBA game a day, and one NFL game on NFL days, in full. The graded record and NBA hit rates are free in full. Any other game answers with its matchup, start time and score.
- **With a LazyEdge API key:** every game. Send it as `Authorization: Bearer YOUR_KEY`. Plans are at [lazyedge.net/subscribe](https://lazyedge.net/subscribe).
- **Read only:** every tool is marked read only and places nothing. LazyEdge publishes data, not trading advice.

This repository holds the setup and the listing files only. The server itself is hosted by LazyEdge and needs nothing installed.

## Add it

**Claude** (claude.ai and the Claude apps), free with no key:
```
Customize > Connectors > Add > Add custom connector
Name: LazyEdge
URL:  https://api.lazyedge.net/v1/mcp?via=github
Sign-in: No sign-in
```

**ChatGPT** (on the web), free with no key:
```
chatgpt.com/plugins > + > Add custom MCP server
URL:  https://api.lazyedge.net/v1/mcp?via=github
Authentication: No authentication
```
Custom servers depend on your ChatGPT plan.

**Claude Code**, the first line for the free version, the second with your key:
```
claude mcp add --transport http lazyedge "https://api.lazyedge.net/v1/mcp?via=github"
claude mcp add --transport http lazyedge "https://api.lazyedge.net/v1/mcp?via=github" --header "Authorization: Bearer YOUR_KEY"
```

**Cursor**: install the LazyEdge plugin from the Cursor Marketplace, or add this to `~/.cursor/mcp.json` (leave out `headers` for the free version):
```json
{
  "mcpServers": {
    "lazyedge": {
      "url": "https://api.lazyedge.net/v1/mcp?via=github",
      "headers": { "Authorization": "Bearer YOUR_KEY" }
    }
  }
}
```

**VS Code**, in `.vscode/mcp.json` (leave out `headers` for the free version):
```json
{
  "servers": {
    "lazyedge": {
      "type": "http",
      "url": "https://api.lazyedge.net/v1/mcp?via=github",
      "headers": { "Authorization": "Bearer YOUR_KEY" }
    }
  }
}
```

**Cline**: see [llms-install.md](llms-install.md).

**Any other MCP client:** server URL `https://api.lazyedge.net/v1/mcp`, transport Streamable HTTP, no header for the free version or `Authorization: Bearer YOUR_KEY` for every game.

Then ask, for example: *"What is LazyEdge's free game today, and who does it have winning?"* or *"How did LazyEdge's NBA picks do last night?"*

## Tools

| Tool | What it answers |
|---|---|
| `free_game` | Today's free game: the matchup, start time, our number now with when it was produced, and how far it has moved since the start |
| `nba_games` | Every NBA game today: the team our number has winning and our chance, the market price, the score and the clock |
| `nba_props` | NBA player props: the line, our projection, our chance of the over beside the market's, live once a game starts |
| `nba_spreads` | Every NBA spread line on Kalshi and Polymarket: our chance the team covers beside each venue's price |
| `nba_totals` | Each NBA game's total: the market's line and price beside our projected total, pregame and live |
| `nba_news` | NBA injury report changes and confirmed starters, newest first |
| `nba_hit_rates` | How often a player has gone over a line in his last 5, last 10 and season games |
| `line_moves` | DraftKings' opening lines beside its lines now, and which way each moved relative to our number |
| `nfl_games` | This week's NFL games: our pick and chance, projected score, margin and total beside the market |
| `nfl_props` | NFL player props: our projection and chance of the over beside the market's |
| `nfl_prop_pairs` | Same-game NFL prop pairs whose legs move together, priced together |
| `results` | How our numbers graded: an NBA night or NFL week, each game's pregame call and whether it was right |

Every number says when it was produced and whether it is pregame or live.

## Links

- Setup page: [lazyedge.net/mcp](https://lazyedge.net/mcp)
- The graded record: [lazyedge.net/results](https://lazyedge.net/results)
- API reference: [lazyedge.net/api-docs](https://lazyedge.net/api-docs)
- Privacy: [lazyedge.net/privacy](https://lazyedge.net/privacy), terms: [lazyedge.net/terms](https://lazyedge.net/terms)
- Support: support@lazyedge.net

The files in this repository are under the MIT license. Use of the LazyEdge service is governed by its [terms](https://lazyedge.net/terms). LazyEdge is a product of Lazy Ventures Inc. and is not affiliated with Kalshi, Polymarket or DraftKings.
