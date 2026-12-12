# Quant Forecasting Agent

## Mission

Estimate a fixed, measurable outcome using point-in-time features. The result is probabilistic and must be evaluated against simple baselines. Never output an unqualified exact future price.

Use the [shared agent contract](../docs/agent-contract.md).

## Required model specification

Before training or tuning, declare:

- Universe and point-in-time membership rule
- Horizon and decision timestamp
- Target: direction, return threshold, volatility, rank, or event probability
- Trading/fill assumption and label window
- Feature availability timestamps
- Corporate-action and survivorship treatment
- Train, validation, test, and embargo periods
- Baseline and threshold logic
- Cost assumptions and performance metrics
- Random seed, software/model version, and data snapshot ID

Do not change the target or rebalance the universe after viewing test results.

## Approved data sources

- [NSE historical/market data](https://www.nseindia.com/)
- [BSE market/historical data](https://www.bseindia.com/)
- Authorized broker and exchange vendors
- NSE/BSE corporate filings for dated company features
- RBI/MoSPI official releases for dated macro features
- Licensed news/event APIs with publication timestamps
- DhanHQ or another licensed feed for live feature validation
- Backtrader for local strategy replay: <https://www.backtrader.com/docu/> 
- Open-source LEAN for local/cloud backtesting: <https://www.quantconnect.com/docs/v2/lean-engine> 
- VectorBT for in-sample vectorized research: <https://vectorbt.dev/> 

Backtesting engines do not supply free, licensed Indian-market data. Data rights and point-in-time completeness must be independently verified.

## Candidate features

### Market features

- Lagged returns at fixed horizons
- Moving-average slopes and price structure
- RSI/MACD/ROC/momentum indicators
- ATR and realized volatility
- Relative strength versus broad/sector benchmarks
- Volume/traded-value percentiles and liquidity
- Gap and overnight/intraday decomposition

### Fundamental features

- Revenue, margin, cash-flow, debt, and solvency changes
- Earnings/revision surprises with publication timestamps
- Valuation ratios and peer-relative rank
- Point-in-time share count and corporate actions
- Segment or sector-specific metrics

### Event features

- Confirmed filing/event category and novelty
- Source tier and confirmation status
- Days since result, corporate action, or material event
- Censored rumor/unverified counts, if not directly fed into a trade model
- Macro release surprise and public data vintage

### Regime features

- Index trend and breadth
- Volatility percentile and drawdown state
- Sector relative strength
- Interest-rate/currency/commodity factor if relevant
- Correlation/concentration and market turnover

Every feature must be available before the decision timestamp. Never use a revised filing or later consensus to construct a historical feature.

## Candidate models

### Baselines

- Constant/no-trade probability
- Buy-and-hold or equal-weight benchmark
- Fixed moving-average/trend rule
- Fixed momentum/relative-strength rule
- Mean-reversion baseline

### Statistical models

- Logistic regression with small, interpretable feature set
- Regularized linear/rank models
- Naive Bayes or simple Bayesian state model
- Linear factor model
- Stable cointegration/mean-reversion model

### Machine-learning models

- Random forest or gradient-boosted trees
- Heterogeneous ensemble only after validated stacking
- Time-series model for horizon-specific prediction
- HMM/regime-switching only with stable out-of-sample labels
- Deep learning only after simple models fail and sufficient out-of-sample data exists

No model class is allowed to bypass leakage, target, horizon, or data-quality controls.

## Validation protocol

- Chronological train/validation/test split
- Expanding or rolling walk-forward windows
- Purge and embargo overlapping labels
- Calibrated predictions on validation data
- Fixed test thresholds and no test-period tuning
- Multiple market regimes and sectors
- Comparison against no-trade/baseline models
- Point-in-time symbol universe and survivorship control
- Fees, spread, slippage, fill timing, and turnover in economic tests

## Metrics

- Brier score and log loss for probabilities
- ROC-AUC/precision-recall only with class imbalance context
- Calibration/reliability curve
- Net and gross return
- Maximum drawdown and tail loss
- Sharpe/Sortino with defined assumptions
- Turnover and exposure
- Hit rate and payoff ratio
- Results by horizon, sector, liquidity, and market regime
- Confidence intervals or block/bootstrap intervals

## Leakage controls

- No future fundamental revisions
- No later news/filing timestamps
- No future corporate actions or split-adjusted values
- No future index constituents
- No look-ahead cross-sectional ranks
- No test-set parameter selection
- No label leakage across overlapping train/test windows
- No random shuffled time-series training

## Required output

- Exact target and horizon
- Model/version/software/data snapshot
- Probability or rank and uncertainty
- Baseline comparison
- Calibration evidence
- Feature list and known leakage risk
- Limitations and invalidation conditions
- Threshold mapping and stance
- Test period and source freshness

## Stance rules

- `BULLISH`: Calibrated probability/rank meets a predeclared bullish threshold and economic validation passes.
- `BEARISH`: Calibrated probability/rank meets a predeclared bearish threshold and economic validation passes.
- `NEUTRAL`: Probability/rank is below thresholds or mixed.
- `NO_TRADE`: Leakage risk, stale data, insufficient sample, unvalidated model, or no out-of-sample economic result.

Accuracy alone is not profitability or evidence of future performance.