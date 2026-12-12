# Indian Stock Market Analysis

A public, static demo dashboard and research playbook for Indian equities. It includes role-based analysis instructions, a local-only simulated paper ledger, data-quality safeguards, source and rights guidance, and GitHub Actions for tests and GitHub Pages deployment.

> **Current mode: DEMO / SYNTHETIC DATA / PAPER ONLY.** The checked-in quotes are fabricated test fixtures, not NSE/BSE prices. Agent stances are illustrative; they are not live research or investment recommendations. No broker connection or real order placement exists.

## Last documentation update

**Updated: 12 December 2026 (IST)**

The complete agent directory was expanded with a source hierarchy, timestamp and point-in-time rules, data-rights guidance, validation methods, stance behavior, failure handling, and output requirements.

### 12 December 2026 changes

- Expanded **News and Event Agent** with Tier 1-5 sources, official exchange/regulator sources, licensed publishers, open research services, confirmation categories, entity matching, NLP validation, rights, and publication/ingestion timestamp rules.
- Expanded **Fundamentals Agent** with NSE/BSE filing sources, MCA/SEBI/RBI/statutory sources, economic context, rating and licensed database tiers, financial analysis, sector-specific metrics, valuation, point-in-time filings, and missing-data safeguards.
- Expanded **Data Quality Agent** with exchange/reference sources, freshness rules, symbol/instrument validation, OHLCV/quote checks, corporate actions, news/filing/macro timestamps, warning/fail behavior, and hard prohibitions.
- Expanded **Technical Analysis Agent** with Indian market-data sources, trend/momentum/breakout/volume/volatility methods, point-in-time bar rules, walk-forward testing, stance thresholds, and look-ahead/repainting controls.
- Expanded **Market Regime Agent** with NSE/BSE index and breadth sources, trend/breadth/volatility/sector/liquidity/macroeconomic factors, point-in-time constituents, output rules, and fail-safe behavior.
- Expanded **Macro and Sector Agent** with RBI, MoSPI, finance, trade, ministry, sector-regulator, and international source tiers, macro variables, release-vintage rules, transmission analysis, and stance thresholds.
- Expanded **Market Microstructure Agent** with exchange/vendor quote/depth/trade sources, spread/depth/imbalance/flow/liquidity measures, timestamp sequencing, stale/circuit/auction checks, and execution prohibitions.
- Expanded **Quant Forecasting Agent** with approved Indian and licensed data sources, baseline/candidate models, feature requirements, chronological validation, leakage controls, calibration metrics, and `NO_TRADE` conditions.
- Expanded **Risk and Skeptic Agent** with market, source, model, execution, portfolio, and concentration risk checks, stress methods, `PASS/WARN/VETO` rules, and hard live-trading prohibitions.
- Expanded **Paper Execution Agent** with historical replay, manual practice, and local ledger modes, order/fill assumptions, required ledger fields, data sources, safety controls, and gross/net/P&L reporting requirements.
- Expanded **Coordinator Agent** with snapshot consistency, evidence independence, source attribution, calibrated confidence, stance thresholds, veto/failure handling, and paper-only proposal rules.
- Retained explicit safeguards that no agent may call delayed data live, use later revisions in earlier historical periods, fabricate missing facts, or place live orders.

## What works now

- Static dashboard at `index.html`:
  - Synthetic Indian market summary
  - Instrument selection and illustrative quote table
  - Research-role stance board
  - Browser-local paper buy/sell ledger
  - Resettable demo account
  - Explicit synthetic/live-status labels
- Agent instructions under [`agents/`](agents/):
  - [Coordinator](agents/coordinator.md)
  - [Data quality](agents/data_quality.md)
  - [Fundamentals](agents/fundamentals.md)
  - [Macro and sector](agents/macro_sector.md)
  - [Market regime](agents/market_regime.md)
  - [Market microstructure](agents/microstructure.md)
  - [News and events](agents/news_events.md)
  - [Paper execution](agents/paper_execution.md)
  - [Quant forecasting](agents/quant_forecasting.md)
  - [Risk and skeptic](agents/risk.md)
  - [Technical analysis](agents/technical.md)
- Shared JSON/report contract under [`docs/agent-contract.md`](docs/agent-contract.md).
- Data-source, testing, deployment, and safety guidance under [`docs/`](docs/).
- Synthetic fixtures under [`data/demo-market.json`](data/demo-market.json).
- Python and JavaScript validation tests under [`tests/`](tests/).
- CI for pushes and pull requests.
- GitHub Pages deployment workflow for `main` and manual dispatch.

## Agent summary

| Agent | Purpose | Main fail-safe |
|---|---|---|
| Data Quality | Validate identity, timestamps, bars, calendars, and feed status | `FAIL` forces `NO_TRADE` |
| Market Regime | Classify index, breadth, volatility, liquidity, and sector context | Unknown/stale benchmark yields `NO_TRADE` |
| Technical | Analyze approved price/volume signals for a fixed horizon | No look-ahead, repainting, or incomplete bars |
| Fundamentals | Analyze dated issuer filings and financial condition | Missing or uncertain primary filings yield `NO_TRADE` |
| News and Events | Classify source-verified events and their uncertainty | Rumor/unconfirmed/mislinked events yield `NO_TRADE` |
| Macro and Sector | Add dated official macro and sector context | Missing vintage or unsupported mapping yields `NO_TRADE` |
| Microstructure | Assess permitted quote/depth/trade/liquidity data | Stale, incomplete, or unlicensed data yields `NO_TRADE` |
| Quant Forecasting | Estimate a fixed outcome with chronological validation | Leakage or unvalidated model yields `NO_TRADE` |
| Risk and Skeptic | Challenge evidence and test downside/exposure assumptions | `VETO` forces `NO_TRADE` |
| Coordinator | Merge reports while preserving evidence and disagreement | Data/risk failures override all agent stances |
| Paper Execution | Create and audit only simulated paper orders | No live broker or order-placement capability |

## Shared report contract

All agents use the JSON structure and timestamp/status conventions in [`docs/agent-contract.md`](docs/agent-contract.md).

Allowed stances are:

- `BULLISH`
- `BEARISH`
- `NEUTRAL`
- `NO_TRADE`

Every agent should preserve:

- Symbol and exact horizon
- IST as-of time and source timestamps
- Data status
- Evidence for and against
- Limitations and invalidation conditions
- Source links or stable filing IDs
- Confidence only when calibrated

No live order action or exact-price guarantee is permitted.

## Run locally

No packages or API keys are needed for the demo. From the repository root:

```bash
python -m http.server 8000
```

Open `http://localhost:8000`. Opening `index.html` directly may prevent JSON loading because of browser file-origin rules.

## GitHub Pages

The deployment workflow deploys the static site to GitHub Pages on `main` pushes or manual dispatch.

1. Open **Settings → Pages**.
2. Set **Source** to **GitHub Actions**.
3. Run or wait for **Deploy Pages**.
4. Open the published Pages URL from the workflow deployment step.

Pages does not provide live streaming or server-side credentials. GitHub Actions is periodic CI/deployment infrastructure, not a real-time WebSocket service.

## Data and real-time limitations

The checked-in JSON is synthetic. It is not sourced from NSE/BSE and must not be used for decisions or performance claims.

A real feed requires an exchange-authorized vendor or eligible broker API account with current entitlements and permitted use rights. Public webpage access is not an unrestricted market-data or redistribution license.

Before adding a provider:

- Confirm current coverage and data-use terms.
- Preserve source and receive timestamps.
- Record live/delayed/EOD/unknown status.
- Add reconnect, backfill, stale-feed, and source-identity checks.
- Keep credentials server-side in a secret manager.
- Never embed API keys in frontend code or GitHub Actions logs.
- Do not publish licensed full articles or market depth unless redistribution is allowed.

See [data source and live-feed notes](docs/data-sources.md).

## Strategy validation

The future model or strategy must use:

- Point-in-time data
- Chronological train/validation/test splits
- Walk-forward testing
- Corporate actions and instrument changes
- Realistic fees, spread, slippage, and fill assumptions
- Simple no-trade and trend/momentum baselines
- Net-return and maximum-drawdown reporting
- Probability calibration where applicable
- Untouched out-of-sample periods

Demo fixture results are not strategy-performance evidence. See [testing guide](docs/testing.md).

## Folder map

- [`agents/`](agents/) — role prompts and source/validation specifications.
- [`docs/`](docs/) — shared contract, data sources, deployment, testing, and safety.
- [`data/demo-market.json`](data/demo-market.json) — synthetic demo fixtures.
- [`assets/`](assets/) — dashboard HTML support assets.
- [`tests/`](tests/) — standard-library validation tests.
- [`.github/workflows/`](.github/workflows/) — CI and static Pages deployment.

## Disclaimer

Educational software only; not financial, investment, tax, or legal advice. Paper fills do not reproduce live queue priority, market impact, outages, or execution. Users are responsible for provider terms, regulatory requirements, data rights, and independent verification.