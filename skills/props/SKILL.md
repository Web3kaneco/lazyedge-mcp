---
name: props
description: LazyEdge's player prop numbers for the NBA and NFL, where our chance of the over sits furthest from the market's, with each NBA player's hit rate over the same line. Use when someone asks about player props, a player's line, or where the model and the market disagree on props. Takes an optional player, stat, team or game.
allowed-tools: mcp__plugin_lazyedge_lazyedge__nba_props mcp__plugin_lazyedge_lazyedge__nfl_props mcp__plugin_lazyedge_lazyedge__nba_hit_rates mcp__plugin_lazyedge_lazyedge__nba_games mcp__plugin_lazyedge_lazyedge__nfl_games mcp__plugin_lazyedge_lazyedge__free_game
---

# Player props

Follow the reading-lazyedge skill for what each number means and for the free version.

## Steps

1. **Pick the sport.** Use the sport the person named, or the one the player plays. With no player or sport named, use the NBA on a night with NBA games.
2. **Read the props.**
   - NBA: call `nba_props`, passing `player`, `stat` (pts, reb, ast or 3pm) or `game_id` when given. To find a game's id, call `nba_games`.
   - NFL: call `nfl_props`, passing `player`, `stat` (pass_yds, rush_yds, rec_yds or receptions) or `game_id` when given. To find a game's id, call `nfl_games`.
   - With nothing named, ask for the 10 rows with the largest edges.
3. **Add hit rates for the NBA.** For up to the five rows shown first, call `nba_hit_rates` with the player, the stat and the line, to get how often he went over it in his last 5, last 10 and season games.

## The answer

A table: the player, the stat, the line, our projection, our chance of the over, the market's chance, the edge in points, and for the NBA the last 10 games over the line. Order it by the edge's size, either way.

Then a sentence or two from the data, such as the row where our number and the market's differ most, and whether the player's recent hit rate agrees with our number or with the market's.

Close with the time the numbers were read and whether they are pregame or live.

## Reading the edge

A positive edge means our chance of the over is above the market's. A negative edge means the market prices the over above our chance. Say which, in plain words. Do not recommend the over or the under, and do not suggest a stake.

Without a plan, props open for today's free game only. Say which game is free, and that a LazyEdge plan opens every game at lazyedge.net/subscribe.
