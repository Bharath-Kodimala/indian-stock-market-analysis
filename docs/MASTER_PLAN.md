# Indian Market Analysis — Master Implementation Plan

**Plan date:** 12 December 2026
**Status:** Approved for phased implementation
**First execution policy:** Hybrid threshold
**Human approval requirement:** No live broker order may be placed until an explicit approval record exists.
**Email target:** Store as the GitHub Secret `SMTP_TO_ADDRESS`; do not publish the address in repository files.

## Objective

Build an auditable Indian-equities research and paper-trading platform that:

1. Reads real, timestamped market data from one or more permitted sources.
2. Separates public snapshots, licensed live feeds, EOD data, and synthetic demo data.
3. Runs several independent analyst roles and a risk gate.
4. Tests at least five strategies with historical, walk-forward, and paper-market evidence.
5. Stores immutable signals, decisions, fills, performance, assumptions, and model versions.
6. Publishes a static dashboard with source/status/time details.
7. Sends a weekly mail/report only after all required checks pass.
8. Finds weekly research/model candidates but requires human approval before merge or deployment.
9. Never enables live trading through public frontend or GitHub Pages code.

## Architecture

```text
Provider adapters
  NSE/BSE public snapshot | NSE/BSE licensed vendor | Dhan | Kite | Upstox | future providers
                |
                v
Normalization and data quality
  source-time | receive-time | venue | symbol | status | adjustment | freshness
                |
                v
Durable event store / database
  ticks | bars | filings | news | macro | signals | decisions | paper fills | live approvals
                |
       +--------+--------+
       |                 |
       v                 v
Market/agent service    Strategy runner
       |                 |
       v                 v
Coordinator + Risk      Five paper strategies
       |                 |
       +--------+--------+
                |
                v
Paper execution ledger + evaluation + weekly report
                |
                v
GitHub Pages dashboard + email/approval queue
```

## Infrastructure split

### GitHub Pages

Use only for public static UI and non-secret data:

- Public snapshot status and source links
- Strategy leaderboard
- Paper P&L and drawdown summaries
- Agent report summaries
- Weekly report links
- Approval status, no live-order controls

### GitHub Actions

Use for finite jobs:

- Public snapshot refresh
- Historical data refresh
- Walk-forward backtests
- Validation and CI
- Weekly report generation
- Static dashboard deployment
- Research candidate collection and pull-request preparation

GitHub Actions must not be the real-time engine. Scheduled runs are not continuous or guaranteed-exact.

### Hosted backend required for real-time operations

Use an always-on backend for:

- Persistent WebSocket connections
- Intraday bar assembly
- Tick-by-tick paper fills
- Provider reconnect/backfill
- Market-hours scheduling
- Database writes
- Live approval queue
- Broker order routing, when separately enabled

Initial deployment options:

- AWS, Azure, GCP, DigitalOcean, Railway, Render, or Fly.io
- Python FastAPI/async service plus PostgreSQL/TimescaleDB
- Redis for stream queues and recent snapshots
- Docker container with health checks
- Secret manager for provider/broker credentials

## Real-time data plan

### Source tiers

1. Authorized NSE/BSE or licensed exchange/vendor feed
2. Eligible Dhan, Kite, or Upstox account feed
3. Approved broker-independent market-data provider
4. Public NSE snapshot
5. Public Yahoo fallback: clearly marked delayed/unverified

### Provider adapters

Build provider-independent interfaces:

- `connect()`
- `subscribe(symbols, modes)`
- `unsubscribe()`
- `normalize_tick()`
- `normalize_bar()`
- `health()`
- `backfill()`
- `disconnect()`

Initial adapters:

- `NSEPublicAdapter`
- `YahooPublicFallbackAdapter`
- `DhanAdapter`
- `KiteAdapter`
- `UpstoxAdapter`
- `VendorAdapter`

Provider credentials live in server secret storage. GitHub Pages and repository workflows must never contain them.

### Normalized fields

Every market record must preserve:

- `symbol`
- `exchange`
- `isin`
- `instrument_type`
- `source`
- `provider`
- `venue`
- `source_timestamp`
- `receive_timestamp`
- `sequence_number`
- `ltp_or_close`
- `bid`, `ask`, and depth when available
- `volume`, `turnover`
- `status: LIVE|DELAYED|EOD|UNKNOWN|STALE`
- `corporate_action_version`
- `adjustment_method`
- `data_quality_status`

A provider is live only when entitlement, source timestamps, and freshness checks confirm it.

## Data storage plan

### Phase 1: Versioned files and SQLite

Current static/public projects may use:

- Versioned JSON snapshots
- CSV/Parquet historical exports
- SQLite for local paper and backtest runs

SQLite must not be used as a public live transaction database.

### Production: PostgreSQL/TimescaleDB

Recommended tables:

- `instruments`
- `corporate_actions`
- `market_ticks`
- `market_bars`
- `provider_health`
- `news_events`
- `fundamental_filings`
- `macro_observations`
- `agent_reports`
- `strategy_definitions`
- `strategy_runs`
- `signals`
- `paper_orders`
- `paper_fills`
- `paper_positions`
- `approval_requests`
- `approval_decisions`
- `weekly_reports`
- `model_candidates`
- `experiments`

Store raw provider records and normalized records separately. Never overwrite an earlier snapshot when correcting data.

### Retention

- Ticks: 30-90 days hot, then compressed or archive according to provider rights
- Bars: 10+ years according to licensing
- Agent reports/signals: all decisions and source references
- Paper trades: permanent audit history
- Approved/rejected live candidates: permanent audit history

## Agent operating model

Each role uses the shared contract in `docs/agent-contract.md`.

### Existing role agents

- Data Quality
- Market Regime
- Technical
- Fundamentals
- News and Events
- Macro and Sector
- Market Microstructure
- Quant Forecasting
- Risk and Skeptic
- Coordinator
- Paper Execution

### Future execution agents

- Broker Adapter Agent: read-only provider status and account state initially
- Order Safety Agent: validates order type, lot, symbol, risk, rate limits, and approval
- Human Approval Agent: manages approval, expiry, and audit trail
- Performance Attribution Agent: decomposes P&L by strategy, sector, regime, cost, and timing
- Model Governance Agent: rejects leakage, unstable features, and missing evidence

No agent can bypass Data Quality or Risk.

## Strategy test suite

Create one runner and five distinct strategies. Run every strategy against the same universe, period, costs, and split so results remain comparable.

### 1. Buy-and-hold benchmark

- Equal or configured weight
- Rebalanced only according to the defined rule
- No predictive signal

### 2. Trend-following moving average

- Predefined fast/slow sessions
- Complete daily close and corporate actions
- Next-session or next-bar fill

### 3. RSI mean reversion

- Fixed RSI period and thresholds
- Volatility/liquidity filter
- Contradictory trend filter
- Invalidation rule

### 4. 20/55-day breakout

- Confirmed close breakout
- ATR-based stop and position size
- Volume/liquidity confirmation
- Expiry and re-entry rules

### 5. Multi-factor ensemble

- Momentum, quality, volatility, liquidity, and relative strength
- Rank-based or calibrated probabilities
- Correlation checks
- Simple equal weighting first

Optional later strategies:

- Sector rotation
- Event-driven filing/news strategy
- Cross-sectional return strategy
- Statistical arbitrage after sufficient liquidity and data quality

## Historical test protocol

### Universe

- Start with a liquid NSE cash-equity universe.
- Preserve point-in-time constituents and remove survivorship bias.
- Maintain separate index, benchmark, and universe definitions.

### Target and horizon

- Begin with next-session close-to-close return direction.
- Add fixed five-session return and next-bar intraday targets only after daily testing.
- Never mix target horizons in one result table.

### Validation

- Chronological train/validation/test split
- Expanding or rolling walk-forward windows
- Purged/embargoed overlapping labels
- Fixed predeclared parameters
- Untouched test periods
- Unadjusted, adjusted, and corporate-action sensitivity

### Costs

- Brokerage or fee assumption
- Exchange/statutory charges if available
- Spread and slippage
- Partial fills
- Market impact for larger quantities
- Taxes as applicable
- Turnover and timing

### Metrics

- Net/gross return
- CAGR or daily-annualized return with method stated
- Maximum drawdown
- Volatility
- Sharpe/Sortino
- Calmar
- Win rate and payoff ratio
- Turnover and exposure
- VaR/expected shortfall only with disclosed assumptions
- Probability calibration for predictive models
- Sector/regime breakdown
- Out-of-sample stability

## Paper trading plan

### Historical replay

- Replay one strategy at a time with conservative next available fills.
- Store signal, decision, proposed order, assumed fill, and outcome.
- Re-run from a clean snapshot to prove reproducibility.

### Daily market-hours paper testing

Run on the hosted backend:

- 09:00—load universe and provider health
- 09:15—start the market-hours engine
- Every bar—run Data Quality and strategy rules
- Signal—create paper order only if Risk passes
- Fill—use a conservative paper fill model, never real account depth as guaranteed
- Every 15 minutes—snapshot P&L, exposure, stale data, and agent reports
- 15:45—close orders or carry positions according to strategy rule
- Post-close—store final fill, P&L, and model metadata

### Paper ledger

Store:

- Strategy/run/snapshot IDs
- Instrument and exchange
- Signal/decision/order/fill times
- Side, quantity, order type, assumed bid/ask, fill price
- Fee/slippage/cost assumptions
- Rejection reasons
- Position and cash
- Realized/unrealized P&L
- Agent reports and risk verdict

## Real-time implementation stages

### Phase 1 — Snapshot and historical foundation

- Complete public snapshot adapter
- Add fallback quality monitoring
- Add SQLite/PostgreSQL schema
- Add five backtest strategies
- Add dashboard strategy-run view
- Add CI fixtures and tests

### Phase 2 — Hosted live-data backend

- Deploy a private backend
- Add provider adapter interface
- Add Dhan/Kite/Upstox adapters after credentials and legal checks
- Add reconnect/backfill and health monitoring
- Add PostgreSQL/TimescaleDB storage
- Add intraday bar engine
- Add source/sequence/freshness quality gates

### Phase 3 — Paper market-hours engine

- Schedule daily Indian market sessions
- Run five strategies concurrently
- Create paper-only orders and fills
- Publish dashboard reports
- Test over several market cycles and regimes

### Phase 4 — Weekly reporting and learning loop

- Generate weekly strategy/report artifacts
- Email summary through configured SMTP secrets
- Archive raw/summary data
- Add candidate strategy discovery queue
- Open review PR/issue for human approval

### Phase 5 — Candidate live system

- Map paper strategy to a read-only broker account adapter
- Implement approval records and expiry
- Add order safety limits, circuit breakers, and kill switch
- Require dual confirmation for initial live enablement
- Start only with the smallest supported notional and paper-approved symbols
- No autonomous real order placement

## Hybrid threshold policy

Live candidate promotion requires all of:

- Minimum paper period defined before testing
- Positive out-of-sample paper result net of costs
- Maximum drawdown and tail-risk limits passed
- Data-health pass across at least one market month
- Risk veto clear
- Human approval recorded with approver, time, strategy version, account, and limits
- Live provider adapter entitlement confirmed
- Kill switch and emergency close tested

No `BULLISH`/`BEARISH` output is sufficient on its own.

## Weekly report

Send a Sunday or end-of-week report containing:

- Current snapshot/source/freshness status
- Five strategy results net of costs
- Paper P&L and drawdown
- Signal count and fill count
- Data gaps and rejected orders
- Agent disagreement summary
- Risk warnings
- New candidate methods and why they may help
- Changes proposed for next week
- Approvals required
- Git commit/PR links
- Test and CI status

Email delivery prerequisites:

- SMTP host/port/TLS credentials
- `SMTP_TO_ADDRESS` secret
- Optional `SMTP_FROM_ADDRESS` secret
- Weekly report secret not published
- Email failure stored and alerted, no silent fallback

## Sunday self-update loop

A Sunday workflow may:

1. Re-run historical walk-forward tests.
2. Re-run five paper baselines.
3. Compare all registered strategy versions.
4. Run data/agent/repository validation.
5. Generate a candidate changelog.
6. Propose new methods as configuration or PR changes.
7. Open a review issue/PR.
8. Generate the weekly report.
9. Email the report and approval request.

It may not:

- Merge a PR without approval.
- Enable a live order method.
- Install unreviewed dependencies or credentials.
- Change risk limits silently.
- Replace the test period or source data.
- Modify agent instructions or workflows beyond a reviewed PR.

## Dashboard additions

- Live/EOD/source status cards
- Provider health timeline
- Five-strategy leaderboard
- Daily paper P&L
- Cumulative P&L and benchmark comparison
- Drawdown chart
- Agent stance and disagreement board
- Signal-to-fill audit table
- Rejected-order reasons
- Upcoming/last weekly report
- Pending approval list
- Model/data/workflow version metadata
- Daily and weekly downloads

## Repository structure

```text
src/
  providers/
  market/
  agents/
  strategies/
  backtest/
  paper/
  approvals/
  reporting/
scripts/
  update_real_market.py
data/
  demo-market.json
  real-market.json
  historical/
  reports/
  snapshots/
backups/
tests/
.github/workflows/
  ci.yml
  pages.yml
  real-data.yml
  weekly-report.yml
  sunday-research.yml
docs/
  MASTER_PLAN.md
  agent-contract.md
  data-sources.md
  deployment.md
  testing.md
  live-approval.md
```

## Initial delivery phases

### Phase A — Now

- Add this plan
- Add data-storage schema
- Add five backtest definitions
- Add real snapshot validation
- Add dashboard real/paper separation
- Add Sunday/weekly workflow templates

### Phase B — Data foundation

- Add backend service skeleton
- Add provider adapter interface
- Add database migrations
- Add historical data loader
- Add data-quality tests

### Phase C — Strategy engine

- Implement five strategy definitions
- Implement walk-forward runner
- Implement paper fill simulator
- Add leaderboard and report views

### Phase D — Real-time paper engine

- Add one authorized live provider adapter
- Add intraday bar assembly and paper fills
- Run daily market-hours paper testing
- Collect multi-week evidence

### Phase E — Human approval/live gate

- Add approval request/decision records
- Add live broker interface behind feature flags
- Add kill switch, limits, and emergency controls
- Require explicit approver action

## Immediate success criteria

Before proceeding to a live provider:

- Public snapshot mode and source are always visible.
- CI passes with no synthetic/real data mixing.
- Five strategies run against an unchanged historical dataset.
- Walk-forward results are reproducible.
- Paper ledger records every signal and fill.
- Sunday workflow produces a review artifact, not a silent code change.
- Weekly report is sent or saved as a fallback artifact.
- Human approval has an immutable audit record.
- Live order code is disabled by default.