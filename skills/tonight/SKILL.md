---
name: tonight
description: Tonight's NBA and NFL slate from LazyEdge in one brief, with each game's start time, our winner and chance, the market price beside it, the biggest disagreements with the market, the lines that moved and the late injury news. Use when someone asks what is on tonight, who LazyEdge has winning, or for today's picks. Takes an optional sport, nba or nfl.
allowed-tools: mcp__plugin_lazyedge_lazyedge__free_game mcp__plugin_lazyedge_lazyedge__nba_games mcp__plugin_lazyedge_lazyedge__nfl_games mcp__plugin_lazyedge_lazyedge__line_moves mcp__plugin_lazyedge_lazyedge__nba_news
---

# Tonight's slate

Build a short brief of today's games. Follow the reading-lazyedge skill for what each number means and for the free version.

## Steps

1. **Pick the sports.** If the person named nba or nfl, use that sport. Otherwise use the NBA, and add the NFL when `nfl_games` lists a game starting today.
2. **Read the games.** Call `nba_games` and, for the NFL, `nfl_games`. Call `free_game` as well, so the brief can name today's free game.
3. **Read what moved.** Call `line_moves` for each sport, and for the NBA call `nba_news` with `kind` set to `status_change`, to catch players whose status changed today.
4. **Write the brief.**

## The brief

- **One table per sport,** in start order: the matchup, the start time in Eastern time (or the score and clock once it has started), our winner and our chance, the market price on our winner, and the edge in points. For an NFL game, add our projected score.
- **Then three short lines,** each from the data:
  - the game where our number and the market's differ most, by the edge's size;
  - our most confident winner, by chance, with the record of our picks at that chance when the tool gives it;
  - the biggest line move since the open and which way it went relative to our number, or the biggest status change in the injury news.
- **Close with** the time the numbers were read, that pregame numbers can change at the tip, and the graded record at lazyedge.net/results.

## Without a plan

Show today's free game in full. List the other games with their start times and mark them locked. Say once that a LazyEdge plan opens every game at lazyedge.net/subscribe. Do not estimate locked games.

Keep it to data. Do not recommend a side or a stake.
