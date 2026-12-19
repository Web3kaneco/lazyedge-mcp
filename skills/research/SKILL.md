---
name: research
description: Research NBA and NFL history the way a bettor does, from LazyEdge's graded record of finished games this season. Covers a team against the spread and the total, two teams' meetings, how the closing line itself has done, a player's splits including the games a teammate missed, and how LazyEdge's own picks did on a team. Free with no account. Use when someone asks about trends, a team's or player's history, head to head, how favorites or overs have done, or what happens when a player sits.
allowed-tools: mcp__plugin_lazyedge_lazyedge__team_trends mcp__plugin_lazyedge_lazyedge__matchup_history mcp__plugin_lazyedge_lazyedge__market_history mcp__plugin_lazyedge_lazyedge__player_trends mcp__plugin_lazyedge_lazyedge__nba_hit_rates mcp__plugin_lazyedge_lazyedge__results mcp__plugin_lazyedge_lazyedge__nba_news mcp__plugin_lazyedge_lazyedge__nba_games mcp__plugin_lazyedge_lazyedge__nfl_games
---

# Research

These tools read finished games only, this season, and they are free with no account. Follow the reading-lazyedge skill for what our numbers mean and for data, not advice.

## Pick the tool for the question

- **A team:** `team_trends` with the sport and the team. It returns the record straight up, against the closing spread (pushes counted apart) and over or under the closing total, split home and away, as the favorite and the underdog, over the last 10 and, in the NBA, on the second night of a back-to-back. It also says how our pregame numbers did on that team's games. Use `last_n` for recent form and `venue` for home or road only.
- **Two teams:** `matchup_history` with both teams, for each meeting this season with its closing line, who covered and over or under.
- **The market:** `market_history`, for how the closing line itself has done: favorites by the size of the spread, home against road favorites, overs by the size of the total, and how often the side a line moved toward came in. Add `team` or `since` to narrow it.
- **A player:** `player_trends` with the player and the stat, plus a `line` to count overs. Add `opponent` for games against one team, and `without` with a teammate's name for the games that teammate did not play. For the NBA, `nba_hit_rates` gives the recent game log at a line.
- **Our own record:** `results` for a night or a week, and the `team_trends` line on our picks for one team.

## Build a workup for a game

When someone asks for research on a game tonight or this week:
1. Find the matchup with `nba_games` or `nfl_games`.
2. Call `team_trends` for both teams, with `venue` set to how each plays tonight (home or away), and `matchup_history` for the two of them.
3. If a player is out or questionable (`nba_news` for the NBA), call `player_trends` with `without` set to that player for the teammates who take his minutes.
4. Add `market_history` for the size of tonight's spread or total when it helps.

## Present it

- Give every figure with its count and its dates: "covered 9 of 12, with 1 push, Sep 13 to Dec 13", not "75%". Name small samples as small, and say when a split has fewer than 10 games.
- Use each answer's `read` sentence, and keep its meaning.
- Say that the lines are the closing lines and name the source the tool gives.
- Past results describe this season so far. They are not a prediction and not advice. Do not tell anyone to bet a trend, and do not suggest a stake.
- For tonight's numbers on a game, our current pick and the market price, use the tonight or game skill. Those are free for today's free game and open every game with a LazyEdge plan.
