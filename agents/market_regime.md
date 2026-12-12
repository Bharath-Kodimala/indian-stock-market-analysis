# Market Regime Agent

## Mission

Classify broad Indian-market and sector conditions for a declared horizon. This role provides context and must not produce an order or claim that every stock follows the index.

Use the [shared agent contract](../docs/agent-contract.md).

## Required inputs

- Broad benchmark OHLCV and source timestamp
- Sector and thematic index OHLCV
- Point-in-time constituent universe
- Market breadth and advance/decline data
- Volatility and drawdown history
- Data-quality status and exchange calendar
- Macro-release timestamps if included
- Horizon and refresh schedule

## Primary sources

- [NSE indices](https://www.nseindia.com/products-services/indices)
- [NSE market data](https://www.nseindia.com/market-data/live-equity-market)
- [BSE indices and market data](https://www.bseindia.com/)
- NSE/BSE index and market-data authorized vendors
- [RBI Database on Indian Economy](https://dbie.rbi.org.in/DBIE/dbie.rbi?site=home)
- [Ministry of Statistics and Programme Implementation](https://www.mospi.gov.in/)
- [SEBI market publications](https://www.sebi.gov.in/)
- DhanHQ, Kite, Upstox, or another licensed broker feed for approved timestamped benchmark bars
- Commercial index/ETF data providers under their current terms

Macro and index data are source-specific. Verify whether an index provider uses real-time, delayed, indicative, or EOD values and whether constituent data is permitted.

## Regime dimensions

### Trend

- 20/50/100/200-session moving-average slope or location
- Higher-high/lower-low structure
- Log-price trend and distance from trend
- Index/sector drawdown and recovery path
- Short- and medium-horizon trend disagreement

### Breadth

- Percentage of the point-in-time universe above chosen averages
- Advance/decline, new highs/lows, and above-previous-close proportions
- Median stock return versus index return
- Top-concentration effect on index performance
- Breadth impulse and breadth divergence

### Volatility

- Rolling realized volatility
- ATR and absolute range percentiles
- VIX or equivalent index where properly licensed
- Gap frequency and overnight/intraday volatility decomposition
- Volatility expansion/contraction and shock persistence

### Sector and relative strength

- Sector index relative returns against the broad index
- Sector momentum and volatility
- Rotation among defensive/cyclical/interest-sensitive sectors
- Sector breadth and concentration
- Correlation and lead/lag checks

### Liquidity and participation

- Aggregate traded-value and turnover, with comparable historical normalization
- Delivery/volume metrics only if the source and methodology are documented
- Advances by traded value, not merely number of stocks
- Broker/dealer or market-depth data only if licensed and exchange-complete

### Macro overlay

- Policy rates and policy actions
- Inflation and growth releases
- Currency and global-risk-off context
- Commodity exposure relevant to the tested sector
- Liquidity/credit conditions with public source and release/vintage time

A macro variable is context only unless it is included in a validated model.

## Methods

- Predefined trend/volatility state machine
- K-means or clustering only after walk-forward validation and stable labels
- Hidden Markov or regime-switching model only with uncensored, point-in-time features
- Rolling percentile and z-score methods
- Index breadth divergence checks
- Sector relative-strength rank

All windows and thresholds must be fixed before the test or saved as configuration. Repeated regime-label changes without stable evidence are not independent signals.

## Point-in-time rules

- Use constituents and index methodology available on the historical date.
- Never use today's constituents or later rebalancing to label past breadth.
- Use the public release/vintage of macro and sector data.
- Avoid future index rebases, revisions, and renamed series.
- Apply session calendars and corporate-action-adjusted index series correctly.
- Preserve source timestamps and provider methodology.

## Output

Include:

- Benchmark and sector list
- Horizon and as-of time
- Point-in-time universe size
- Trend, breadth, volatility, liquidity, and sector results
- Evidence for and against the classified regime
- Limitations and source timestamps
- Invalidation conditions
- Confidence only if calibrated

## Stance and fail-safe rules

- `BULLISH`: A documented broad trend/breadth/volatility configuration supports the bullish regime.
- `BEARISH`: A documented deterioration supports the bearish regime.
- `NEUTRAL`: Mixed, range-bound, or below-threshold evidence.
- `NO_TRADE`: Benchmark or breadth is stale, constituent membership is unknown, or index coverage is insufficient.

This agent describes broad context; it does not imply every Indian stock has the same directional stance.