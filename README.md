# Indian Stock Market Analysis

A public static dashboard and research playbook for Indian equities. It includes a periodically refreshed public NSE quote snapshot, 11 detailed role specifications, a browser-local synthetic paper ledger, CI, and GitHub Pages deployment.

> **Real panel:** public NSE snapshot data, periodically refreshed by GitHub Actions. **Not guaranteed live, licensed, exchange-complete, or redistributable.**
>
> **Paper panel:** synthetic fixture prices with an illustrative local 0.10% fee. No broker connection or real order placement exists.

## Latest updates

**Updated: 12 December 2026 (IST)**

- Added a public NSE snapshot watchlist for RELIANCE, TCS, HDFCBANK, INFY, and ICICIBANK.
- Added `scripts/update_real_market.py` to fetch public NSE `quote-equity` responses.
- Added `data/real-market.json` as the checked-in snapshot and fail-safe status file.
- Added `.github/workflows/real-data.yml` to refresh the snapshot approximately every 30 minutes on Indian market weekdays.
- Updated `.github/workflows/pages.yml` to redeploy Pages periodically and on pushes/main/manual runs.
- Updated CI to validate both demo and real snapshot JSON plus JavaScript and Python tests.
- Separated real snapshot values from synthetic demo watchlist and paper-trade fills in the dashboard.
- Real snapshot failures display `UNAVAILABLE`; demo/synthetic values are never substituted into the real-price panel.
- Expanded the agent documentation between 12 December 2026 and this update, including source tiers, point-in-time rules, validation, risk, and paper-execution controls.

## What works now

- Static dashboard at `index.html`:
  - Public NSE snapshot table
  - Refresh/as-of/status warning
  - Separate synthetic demo watchlist
  - Browser-local paper buy/sell ledger
  - Research-role stance board
  - Resettable demo account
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
- Shared contract under [`docs/agent-contract.md`](docs/agent-contract.md).
- Source and refresh policy under [`docs/data-sources.md`](docs/data-sources.md).
- Testing guide under [`docs/testing.md`](docs/testing.md).
- Deployment guide under [`docs/deployment.md`](docs/deployment.md).
- Synthetic fixtures under [`data/demo-market.json`](data/demo-market.json).
- Public snapshot under [`data/real-market.json`](data/real-market.json).
- Standard-library validation tests under [`tests/`](tests/).
- GitHub Actions workflows under [`.github/workflows/`](.github/workflows/).

## Real snapshot behavior

The snapshot updater requests public NSE quote pages for the configured symbols. It records:

- Source and source URL
- Symbol, company name, ISIN where returned
- Last price and previous close
- Change and percentage change
- Open/high/low/volume fields where available
- Refresh time in IST
- Per-symbol errors
- Overall `AVAILABLE` or `UNAVAILABLE` status

GitHub Actions scheduled jobs are periodic, not exact, continuous, or guaranteed. The public NSE endpoint can reject automated requests or change formats. On failure, the real panel displays unavailable and the demo panel remains unaffected.

## Paper trading

The paper ledger uses synthetic demo instruments: `DEMO-A`, `DEMO-B`, `DEMO-C`, and `DEMO-D`. It never substitutes the public NSE snapshot into a fill.

- Initial cash: ₹100,000
- Fee: 0.10% illustrative fee
- Storage: browser `localStorage`
- Fills: synthetic and simplified
- Broker connection: none
- Live order endpoint: none

Clear browser site data to reset the account.

## GitHub Actions

| Workflow | Trigger | Purpose |
|---|---|---|
| CI | Push, pull request, manual | Validate JSON, JavaScript, tests |
| Deploy Pages | Push, schedule, manual | Build/deploy static dashboard |
| Refresh Public NSE Snapshot | Schedule every 30 minutes weekdays, manual | Fetch and commit public NSE snapshot |

GitHub Pages is static and cannot maintain a WebSocket or store broker credentials. True live streaming would require a separately hosted server-side adapter and an authorized provider/feed.

## Run locally

```bash
python -m http.server 8000
```

Open `http://localhost:8000`. Opening `index.html` directly can block browser JSON fetches due to file-origin rules.

To run a snapshot refresh locally:

```bash
NSE_SYMBOLS=RELIANCE,TCS,HDFCBANK,INFY,ICICIBANK python scripts/update_real_market.py
```

The local updater requires outbound NSE access and does not place orders.

## GitHub Pages

1. Open **Settings → Pages**.
2. Set **Source** to **GitHub Actions**.
3. Run or wait for **Deploy Pages**.
4. Open the published URL from the deployment step.

## Data and rights limitations

Public webpage access does not imply free bulk-data rights or redistribution permission. Verify the current NSE/BSE and provider terms before production use.

Before connecting a licensed live feed:

- Confirm coverage and entitlement.
- Keep credentials server-side.
- Preserve source and receive timestamps.
- Label live/delayed/EOD/unknown status precisely.
- Add reconnect, backfill, stale-feed, and source-identity checks.
- Do not publish licensed depth or full article text without rights.

See [data source and live-feed notes](docs/data-sources.md).

## Validation

CI validates:

- Demo JSON structure and synthetic labels
- Real snapshot JSON structure and source/status fields
- JavaScript syntax
- Paper-ledger safety guards
- JSON instrument prices and synthetic/demo separation

Future strategy models must use chronological point-in-time testing, walk-forward splits, costs/slippage, and untouched out-of-sample periods.

## Disclaimer

Educational software only. Not financial, investment, tax, or legal advice. Public snapshots may be delayed, unavailable, or partial. Paper fills do not reproduce live execution. Users are responsible for provider terms, regulatory requirements, data rights, and independent verification.