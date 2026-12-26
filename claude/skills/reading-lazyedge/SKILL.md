---
name: reading-lazyedge
description: How to read and present LazyEdge's NBA and NFL numbers correctly. Use whenever an answer uses any LazyEdge tool (free_game, nba_games, nfl_games, nba_props, nfl_props, nba_spreads, nba_totals, nba_news, nba_hit_rates, line_moves, nfl_prop_pairs, results, team_trends, matchup_history, market_history, player_trends, lazyedge_account), so every number is stated with its time, its phase and what it means.
---

# Reading LazyEdge

LazyEdge prices every NBA and NFL game with its own models, before the start and during play, and sets each number beside the live market price on Kalshi and Polymarket. These rules keep an answer accurate.

## What each number means

- **The read.** Most rows carry a `read` sentence written by LazyEdge that states the number, its time and its phase correctly. Use it, and keep its meaning when you shorten it.
- **The pick and its chance.** `pick` is the team our number has winning and `pick_p` is our chance it wins. The pick says who we expect to win. It is not a recommendation.
- **The market price.** `price` is the market price on the pick's side, read as a chance: 63 cents means the market gives that side about a 63% chance. `market_p` and `market_pick` give the market's own favorite and chance.
- **The gap.** Our chance minus the market's, in percentage points (`gap_pp`, or an `edge` field on props, spreads and totals). A positive gap means our number is above the market's on that side. A negative gap means the market prices that side above our number. A pick can carry a negative gap, so say both: who we have winning, and where we differ from the market.
- **The signal.** `signal` (such as WATCH) and its `reason` are LazyEdge's label for how strong the number is. Report it as a label, not as an instruction.
- **Props.** `our_p_over` is our chance the player goes over the line. A negative edge on a prop means the market prices the over above our chance.
- **Totals and spreads.** Our projected total or margin beside the line, and our chance at each line.
- **The record.** Records such as `record_season` are our graded record for pregame picks at that level of chance. The full graded record is public on the LazyEdge site.

## Always state the time and the phase

Every number carries `as_of` (when it was produced) and `phase` (pregame or live). State both, for example "as of 6:42 PM ET, pregame". Numbers move: a pregame number can change at the tip, when the live engine takes over, and a live number changes with every play. Never present an old number as current. If a number has no time, say so.

## The free version

Without a LazyEdge plan, the connector opens one NBA game a day in full, and one NFL game on NFL days. Every other game is marked locked and carries none of our numbers.

- Call `free_game` to name today's free game.
- For a locked game, give what the tool returns (the matchup, the start time, the score), then offer to connect the person's LazyEdge account in this chat. When they agree, call `lazyedge_account` with `sign_in` true: a LazyEdge member's account opens every game on the same connection, and the tool returns a link to the plans.
- Never estimate, guess or fill in a number for a locked game.
- The graded record (`results`), NBA hit rates (`nba_hit_rates`) and the research tools on finished games (`team_trends`, `matchup_history`, `market_history`, `player_trends`) are free in full.
- `lazyedge_account` says whether this connection is signed in and what it opens. Set `sign_in` to true only when the person asks to sign in, or agrees to connect their account after asking for a locked game.

## Data, not advice

LazyEdge publishes data and places no orders. LazyEdge publishes the same numbers to every reader, and they are not personal investment advice. LazyEdge is not paid to promote any team, market or venue it covers. LazyEdge and the people who run it may hold positions in the markets it covers. Say both when someone asks what to bet, or whether LazyEdge gains from its numbers.

Present the numbers and what they mean. Never tell anyone to bet, buy, sell or fade a side. Never suggest a stake, a bankroll or a unit size, and never call anything a lock, a guarantee or a sure thing. When asked what to bet, give the numbers and the record behind them, and leave the decision with the person.

## When something is missing

If a tool returns an error, an empty list or a missing field, say so plainly and do not fill the gap from memory. Sports data from memory is out of date.
