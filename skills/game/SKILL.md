---
name: game
description: One NBA or NFL game end to end from LazyEdge, with our winner and chance beside the market, the spread and total lines with our chance at each, the player props, the injury news, the line moves, and the score and live numbers once it starts. Use when someone asks about a specific game or team tonight or this week. Takes a team or a matchup.
allowed-tools: mcp__plugin_lazyedge_lazyedge__nba_games mcp__plugin_lazyedge_lazyedge__nfl_games mcp__plugin_lazyedge_lazyedge__nba_spreads mcp__plugin_lazyedge_lazyedge__nba_totals mcp__plugin_lazyedge_lazyedge__nba_props mcp__plugin_lazyedge_lazyedge__nba_news mcp__plugin_lazyedge_lazyedge__nfl_props mcp__plugin_lazyedge_lazyedge__nfl_prop_pairs mcp__plugin_lazyedge_lazyedge__line_moves mcp__plugin_lazyedge_lazyedge__free_game
---

# One game

Follow the reading-lazyedge skill for what each number means and for the free version.

## Steps

1. **Find the game.** From the team or matchup the person named, call `nba_games` or `nfl_games` and find the game and its `game_id`. If the name fits more than one game, or none, say so and list today's games.
2. **Read everything on it,** with that `game_id`:
   - NBA: `nba_spreads`, `nba_totals`, `nba_props` (the 8 largest edges), `nba_news` (the injury report and confirmed starters), and `line_moves` for the NBA.
   - NFL: the game's row from `nfl_games` (our projected score, our margin and total beside the spread and total lines), `nfl_props` (the 8 largest edges), `nfl_prop_pairs`, and `line_moves` for the NFL.

## The answer

1. **The headline.** The matchup, the start time in Eastern time or the score and clock if it has started, our winner and our chance, the market's price on that side, and the time the number was produced.
2. **Spread and total.** The line, our chance at it, and the market's price, on Kalshi and Polymarket where both list it. For the NFL, our projected margin and total beside the lines.
3. **Props.** A short table of the largest edges, with the sign of each explained in plain words.
4. **News and moves.** Who is out or questionable, who starts, and how the line moved since the open relative to our number.
5. **Close** with whether the numbers are pregame or live, and that our picks are graded in public at lazyedge.net/results.

If the game is locked in the free version, give its matchup, start time and score, name today's free game, and say that a LazyEdge plan opens every game at lazyedge.net/subscribe.

Keep it to data. Do not recommend a side or a stake.
