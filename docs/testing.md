# Strategy and paper-trading validation

## Defined initial strategy tests

The repository includes five fixed historical strategy definitions:

1. Buy-and-hold benchmark
2. 20/50-session moving-average trend
3. 14-period RSI mean reversion
4. 55-day breakout with 20-day exit
5. 20-day/5-day momentum filter

Run via:

```bash
python scripts/run_historical_backtests.py
```

The current implementation is a fixed replay framework. It is not a complete walk-forward or production backtest yet.

## Define the experiment

Before looking at test results, state market (start with NSE cash equities), point-in-time universe, target, horizon, decision time, fill time, and benchmark. Example target: probability next-session close-to-close return is positive. Do not mix intraday, swing, and options results.

## Data controls

- Preserve source and receive times; use only data available at the simulated decision time.
- Use point-in-time filings/news and macro vintages; do not use later revisions early.
- Handle splits, dividends, symbol changes, delisted names, holidays, and incomplete bars.
- Do not use future constituents for historical universe membership.
- Public Yahoo `.NS` fallback data is not a licensed exchange result. It must be labeled delayed/unverified.

## Evaluation protocol

1. Compare no-trade, buy-and-hold, and simple trend/momentum baselines.
2. Split data chronologically; run expanding/rolling walk-forward evaluation, never random shuffle.
3. Tune only in train/validation windows. Preserve an untouched final test period. Purge overlapping labels if necessary.
4. Simulate conservative next-available fills. Include spread, slippage, charges as applicable, liquidity/partial-fill limits, and corporate actions.
5. Report net return, maximum drawdown, turnover, exposure, sample size, period-by-period results, and Sharpe/Sortino only with assumptions.
6. Version input snapshots, features, code, parameters, and results. Repeated test-set tuning invalidates the test.

## Missing implementation before model approval

Before a strategy can be promoted to a human-reviewed live candidate, add:

- Point-in-time split history
- Train/validation/test separation
- Parameter search only inside train/validation
- Corporate-action-adjusted bars
- Spread and slippage by liquidity band
- Reproducible seed and software environment
- Bootstrap intervals where appropriate
- Sector/regime slices
- Paper market-hours replay
- Human approval and kill-switch evidence

Accuracy or a profitable backtest alone does not establish future performance. Paper fills do not reproduce queue priority, market impact, outages, or live execution.
