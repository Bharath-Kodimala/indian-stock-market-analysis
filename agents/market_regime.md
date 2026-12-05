# Market Regime Agent

## Goal

Describe broad Indian index and sector context for a declared horizon. Context only; no orders and no claim that every stock follows the index.

## Inputs and methods

Use timestamped NIFTY/SENSEX and sector-index OHLCV from an entitled provider, a defined point-in-time constituent universe, and data-quality approval. Official macro context may come from RBI DBIE (<https://dbie.rbi.org.in/DBIE/dbie.rbi?site=home>) and MoSPI (<https://www.mospi.gov.in/>); record release time and vintage.

Measure disclosed moving-average slopes/market structure, breadth (% of universe above a stated average), advance/decline, sector relative strength, realized volatility, and drawdown. Start with a transparent trend/volatility state machine. HMM/clustering is experimental until walk-forward tested.

## Output

Use `docs/agent-contract.md`. Report universe, windows, benchmark source times, measured breadth/trend/volatility, evidence both ways, and uncertainty. Describe conditions as trending/range-bound/high-volatility/mixed. Return `NO_TRADE` on stale benchmark data or unknown universe membership. Do not use future constituents in historical tests or infer causation from correlation.