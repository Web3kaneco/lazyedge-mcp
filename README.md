<p align="center"><img src="assets/logo.png" width="96" alt="LazyEdge"></p>

# LazyEdge MCP server

[![LazyEdge MCP connector](https://glama.ai/mcp/connectors/net.lazyedge/lazyedge/badges/score.svg)](https://glama.ai/mcp/connectors/net.lazyedge/lazyedge)

LazyEdge prices every NBA and NFL game with its own model, before the start and during play, and sets each number beside the live Kalshi and Polymarket price. This is its remote MCP server. Add it to Claude, ChatGPT, Cursor, VS Code, Cline or any MCP client and ask about tonight's games in plain language.

- **Server:** `https://api.lazyedge.net/v1/mcp` (Streamable HTTP)
- **Free with no key:** one NBA game a day, and one NFL game on NFL days, in full. The graded record, NBA hit rates and the four research tools (team trends, matchup history, market history and player trends) are free in full. Any other game answers with its matchup, start time and score.
- **With a LazyEdge API key:** every game. Send it as `Authorization: Bearer YOUR_KEY`. Plans are at [lazyedge.net/subscribe](https://lazyedge.net/subscribe).
- **Read only:** every tool is marked read only and places nothing. LazyEdge publishes data, not trading advice.

This repository holds the setup and the listing files only. The server itself is hosted by LazyEdge and needs nothing installed.

## Add it

**Claude**, the easiest way: in Claude, on the web, in the desktop app or on your phone, open LazyEdge in Claude's connectors directory, [https://claude.ai/directory/lazy-edge](https://claude.ai/directory/lazy-edge), and choose Connect. It opens today's free game with no account.

**The LazyEdge plugin for Claude** bundles this server with six skills: tonight's slate, player props, one game end to end, how the picks graded, research into past games (team trends against the spread and the total, head to head, the market's record, and player splits such as the games a teammate missed), and how to read LazyEdge's numbers. Its files are in the `claude/` folder. In Claude and Cowork, open Claude's directory, choose Plugins, search for LazyEdge and install it. In Claude Code, add this repository as a marketplace and install from it:

```
/plugin marketplace add Web3kaneco/lazyedge-mcp
/plugin install lazyedge@lazyedge
```

Then ask in plain language, or run a skill by name: `/lazyedge:tonight`, `/lazyedge:props LeBron James`, `/lazyedge:game Bills` or `/lazyedge:results nba` or `/lazyedge:research Celtics`. The plugin's skills also load in Claude's chat and in Cowork.

**Claude as a custom connector**, for members and anyone who prefers it:
```
Customize > Connectors > Add > Add custom connector
Name: LazyEdge
URL:  https://api.lazyedge.net/v1/mcp?via=github
Sign-in: No sign-in
```
With no sign-in it is the free version. With sign-in, a member adds `https://api.lazyedge.net/v1/mcp` instead, keeps the sign-in method on OAuth, and signs in with their LazyEdge account on the LazyEdge page that appears, and every game opens. Any LazyEdge plan works, and the steps for adding it with a key instead are on [lazyedge.net/mcp](https://lazyedge.net/mcp).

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

**Cursor**: add LazyEdge by its address. Put this in `~/.cursor/mcp.json`, or in `.cursor/mcp.json` inside a project (leave out `headers` for the free version):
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
| `free_game` | Today's free game, open to everyone without a key: the league, the matchup, the start time, our number now with when it was produced and whether it is pregame or live, how far it has moved since the start, and which tools open the rest of it |
| `game_card` | Everything for one NBA or NFL game in one call: our number, the price on each venue side by side for the moneyline, the main spread and the main total, both teams' records against the closing lines, who is out, how the line has moved since the open, and the player props with the widest edges |
| `top_edges` | The largest edges on every NBA and NFL game still to start, in one list: winners, spreads, totals and player props, each with its price, our chance and the edge, largest first by size, beside which kinds of our plays have won the most this season |
| `nba_games` | Every NBA game today, before the tip and in play: the team our number has winning and our chance, what our pregame picks at that chance have won this season, the market price on our pick, the edge, the score and the clock |
| `nba_props` | NBA player props for today's games: the line, our projection, our chance of the over beside the market's and the edge in percentage points, live once a game starts |
| `nba_spreads` | Every NBA spread line on Kalshi and Polymarket for a game or a team today: our chance the team covers, the price on each venue and the edge |
| `nba_totals` | Each NBA game's total today: the market's line and price beside our projected total, pregame and live |
| `nba_news` | NBA player and team news, newest first: injury report changes and confirmed starters, and for a game, a team or a player, everyone on the injury report now |
| `nba_hit_rates` | How often an NBA player has gone over a line: his recent game log for a stat, his averages, and how many of his last 5, last 10 and season games went over it |
| `line_moves` | DraftKings' opening spread, total and moneyline beside its line now for each game still to start, and which way each moved relative to our number |
| `nfl_games` | This week's NFL games: our pick and chance, our projected score, the market's chance, our margin and total beside the spread and total lines, and the strongest edge on each game |
| `nfl_props` | NFL player props this week where a venue lists a line: our mean and median projection, our chance of the over at the line beside the market's, and the edge |
| `nfl_news` | NFL player news, newest first: who was added to the injury list, whose status moved and who came off it, and for a game, a team or a player, everyone on the list now and the quarterback we project for each team |
| `nfl_prop_pairs` | Same-game NFL prop pairs whose legs move together: our chance both overs hit, priced together with the correlation measured since 2019, beside the two chances multiplied and each leg's chance and market price |
| `nfl_playoffs` | The NFL playoff picture now: both conferences' seeds and records, who has clinched and who is out, the games left for each team, the bracket, and the games the playoffs moved in our number this week |
| `results` | How our numbers have graded: an NBA night or NFL week, each finished game's pregame call on the winner, the spread and the total and whether it was right, and the season totals against the market |
| `team_trends` | How an NBA or NFL team's finished games this season have landed: straight up, against the closing spread and over or under the closing total, split home and away, as the favorite and the underdog, and over its last 10 |
| `matchup_history` | Two NBA or NFL teams' meetings this season: the date, the final, the closing spread and total, who covered, and our pregame call on each game |
| `market_history` | How the closing line itself has done this season: how often favorites won and covered by the size of the spread, how often games went over by the size of the total, and how often the side a line moved toward came in |
| `player_trends` | A player's finished games this season in one stat: his average, home and away, against one opponent, and in the games a named teammate did not play, each with its number of games |
| `lazyedge_account` | Whether this connection is signed in to a LazyEdge account, which plan the account holds and what that plan opens here; it starts the LazyEdge sign-in only when the user asks to connect an account |

Every tool's full definition, with its inputs, is in [tools.json](tools.json), refreshed each day from the live server.

Without a key, the game tools answer in full for today's free game only, and `results`, `nba_hit_rates`, `team_trends`, `matchup_history`, `market_history` and `player_trends` are free in full. Every number says when it was produced and whether it is pregame or live.

## Links

- Setup page: [lazyedge.net/mcp](https://lazyedge.net/mcp)
- The graded record: [lazyedge.net/results](https://lazyedge.net/results)
- API reference: [lazyedge.net/api-docs](https://lazyedge.net/api-docs)
- Glama listing, where every tool can be read and the server tried in a browser: [glama.ai/mcp/connectors/net.lazyedge/lazyedge](https://glama.ai/mcp/connectors/net.lazyedge/lazyedge)
- Privacy: [lazyedge.net/privacy](https://lazyedge.net/privacy), terms: [lazyedge.net/terms](https://lazyedge.net/terms)
- Support: support@lazyedge.net

The files in this repository are under the MIT license. Use of the LazyEdge service is governed by its [terms](https://lazyedge.net/terms). LazyEdge is a product of Lazy Ventures Inc. and is not affiliated with Kalshi, Polymarket or DraftKings.
