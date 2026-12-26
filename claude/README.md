# LazyEdge for Claude

LazyEdge prices every NBA and NFL game with its own model, before the start and during play, and sets each number beside the live market price. Every pregame call is graded in public at https://lazyedge.net/results.

This plugin connects Claude to LazyEdge's remote server at `https://api.lazyedge.net/v1/mcp?via=plugin` and adds six skills:

- **tonight:** tonight's NBA and NFL slate in one brief, with each game's start time, our winner and chance, the market price beside it, the biggest disagreements and the late injury news.
- **game:** one game end to end, with the spread and total, the player props, the injury news and the live numbers once it starts.
- **props:** player props, with our projection and chance at each line beside the market's.
- **results:** how the picks graded, night by night for the NBA and week by week for the NFL.
- **research:** finished games, with team trends against the closing spread and total, head to head, the market's own record and player splits.
- **reading-lazyedge:** what each number means and how fresh it is.

## Install

In Claude Code:

```
/plugin marketplace add Web3kaneco/lazyedge-mcp
/plugin install lazyedge@lazyedge
```

Then ask in plain language, or run a skill by name, such as `/lazyedge:tonight` or `/lazyedge:research Celtics`.

## What is free

One NBA game a day, and one NFL game on NFL days, in full, with no account. The graded record, NBA hit rates and the research tools are free in full. Asking Claude to connect a LazyEdge account in the chat opens every game for LazyEdge members.

## Not advice, and what we hold

LazyEdge publishes the same numbers to every reader, and they are not personal investment advice. LazyEdge is not paid to promote any team, market or venue it covers. LazyEdge and the people who run it may hold positions in the markets it covers.

## Read only

Every tool only reads. LazyEdge places no bets or trades, holds no one's money and publishes data, not advice. Every number is a probability from a model, with the time it was produced.

Support: support@lazyedge.net. Privacy: https://lazyedge.net/privacy. Terms: https://lazyedge.net/terms.
