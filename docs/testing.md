# Strategy and paper-trading validation

## Define the experiment

Before looking at test results, state market (start with NSE cash equities), point-in-time universe, target, horizon, signal decision time, expected fill time, and benchmark. Example target: probability next-session close-to-close return is positive. Do not mix intraday, swing, and options results.

## Data controls

- Preserve source and receive times; use only data available at the simulated decision time.
- Use point-in-time filings/news and macro vintages; do not use later revisions early.
- Handle splits, dividends, symbol changes, delisted names, holidays, and incomplete bars.
- Do not use future constituents for historical universe membership.

## Evaluation protocol

1. Compare no-trade, buy-and-hold, and a simple trend/momentum baseline.
2. Split data chronologically; run expanding/rolling walk-forward evaluation, never random shuffle.
3. Tune only in train/validation windows. Preserve an untouched final test period. Purge overlapping labels if necessary.
4. Simulate conservative next-available fills. Include spread, slippage, brokerage/statutory charges as applicable, liquidity/partial-fill limits, and corporate actions.
5. Report net return, maximum drawdown, turnover, exposure, sample size, period-by-period results, and Sharpe/Sortino only with assumptions. For probabilities report Brier score/log loss and calibration.
6. Version input snapshots, features, code, parameters, and results. Repeated tuning on the test set invalidates it.

Accuracy or a profitable backtest alone does not establish future performance. Paper fills do not reproduce queue priority, market impact, outages, or live execution. The checked-in synthetic fixture is for UI tests only, not for backtesting.