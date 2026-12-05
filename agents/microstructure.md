# Market Microstructure Agent

## Gate

Run only with permitted, timestamped quote/trade/depth data and documented venue coverage. A broker book is not consolidated unless the provider explicitly guarantees that.

## Methods

Measure best bid/ask spread in price and basis points, depth at documented levels, depth imbalance, trade/quote activity, short-window volatility, and predeclared liquidity thresholds. Flag stale, crossed/locked, one-sided, or discontinuous books. Report units, venue, time window, and source timestamp.

Do not infer hidden liquidity, spoofing, institutional intent, or aggressor side unless feed semantics support it. An order-book snapshot is noisy and venue-specific.

Use shared output schema. Return `NO_TRADE` when data is stale, incomplete, unlicensed, or outside tested venue/session. Never scrape unofficial depth or treat displayed depth as a guaranteed fill.