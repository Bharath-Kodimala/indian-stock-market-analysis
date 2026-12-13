# Indian Market Weekly Strategy Report

**Generated:** 2026-12-13T13:11:55+05:30 (IST)

## Status

This report is research-only. The repository is paper-only until a separate, explicit human approval record is configured.

## Public real snapshot

- Status: `AVAILABLE`
- Source: Public Yahoo chart fallback for NSE-listed symbols
- Refresh: 2026-12-12T21:47:29+05:30
- Warning: Periodic public snapshot. Not guaranteed live, licensed, exchange-complete, or redistributable. Verify before use.
- Instruments loaded: 5
- Source errors: 5

## Five historical strategy tests

- Status: `AVAILABLE`
- Source: Public Yahoo chart .NS historical fallback
- Period: 2021-12-13 to 2026-12-11
- Universe: RELIANCE, TCS, HDFCBANK, INFY, ICICIBANK
- Fill model: next-daily-close
- Fee per position turnover: 0.100%
- Validation note: initial implementation: fixed in-sample replay without tuning; not an untouched test

| Strategy | Net return | Annualized | Max drawdown | Trades | Win rate |
|---|---:|---:|---:|---:|---:|
| buy_hold | 15.32% | 2.95% | 29.06% | 5 | 49.99% |
| sma_20_50 | -15.41% | -3.36% | 21.09% | 149 | 49.75% |
| rsi_14 | 7.09% | 1.41% | 20.50% | 157 | 49.90% |
| breakout_55 | -9.20% | -1.95% | 14.31% | 112 | 50.29% |
| momentum_20_5 | -57.40% | -15.98% | 58.85% | 915 | 50.14% |
## Risk and approval gate

- Live order code: disabled
- Paper trading: browser-local demo or future server-side paper engine
- Human approval: required for every live candidate
- No strategy result is sufficient alone for live promotion
- A future live candidate must pass source, risk, paper, cost, and drawdown gates

## Candidate change queue

- Add true chronological train/validation/test split
- Add corporate-action-adjusted five-year bars
- Add spread/slippage/liquidity estimates
- Add one market-hours paper replay
- Add a sector/regime breakdown
- Open a pull request or issue for every agent/workflow/model change

## Required actions

1. Review this report and source-status evidence.
2. Approve or reject each proposed model/process change.
3. Do not enable live trading from this report alone.
4. Review the workflow and commit history before deployment.

## Source links

- Backtest data: `Public Yahoo chart .NS historical fallback`
- Real snapshot source: https://query1.finance.yahoo.com/
