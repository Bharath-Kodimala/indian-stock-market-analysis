# Indian Stock Market Analysis

A public static dashboard and research playbook for Indian equities. It includes a periodically refreshed public real-market snapshot, 11 detailed role specifications, five historical strategy tests, a browser-local synthetic paper ledger, CI, GitHub Pages, weekly report generation, and Sunday human-review workflows.

> **Real panel:** NSE public endpoint first, with a public Yahoo `.NS` fallback if NSE is blocked. Delayed/unverified public data; not guaranteed live or licensed.
>
> **Paper panel:** synthetic fixture prices with an illustrative local 0.10% fee. No broker connection or real order placement exists.
>
> **Live policy:** hybrid threshold. Paper and historical tests are automatic. Live trading remains disabled until a separate, explicit human approval record is configured.

## Master plan

Read [docs/MASTER_PLAN.md](docs/MASTER_PLAN.md) for the complete architecture and implementation sequence.

Supporting controls:

- [Storage and data lifecycle](docs/storage-schema.md)
- [Live human approval policy](docs/live-approval.md)
- [Weekly email setup](docs/weekly-report-email.md)
- [Agent contract](docs/agent-contract.md)
- [Data source and rights](docs/data-sources.md)
- [Testing and paper validation](docs/testing.md)
- [Deployment and live-feed limits](docs/deployment.md)

## Latest implementation updates

**Updated: 12 December 2026 (IST)**

- Added a master plan with five implementation phases.
- Added an approval policy that prevents live orders by default.
- Added a data lifecycle and PostgreSQL/TimescaleDB-ready storage plan.
- Added five historical strategy implementations:
  1. Buy-and-hold
  2. 20/50 moving-average trend
  3. 14-period RSI mean reversion
  4. 55-day breakout
  5. 20-day/5-day momentum filter
- Added `scripts/run_historical_backtests.py` for reproducible fixed replay.
- Added strategy unit tests and initial backtest status JSON.
- Added a weekly report generator and Sunday human-review workflow.
- Added SMTP setup guidance for `kodimalabharath@gmail.com` using repository secrets.
- Added public NSE/Yahoo real snapshot fallback and separate synthetic demo/paper data.

## What works now

- Static dashboard at `index.html`:
  - Public real snapshot table
  - Source/refreshed/as-of/status warning
  - Separate synthetic demo watchlist
  - Browser-local paper buy/sell ledger
  - Research-role stance board
- Agent instructions under [`agents/`](agents/).
- Five fixed historical strategy definitions in [`scripts/run_historical_backtests.py`](scripts/run_historical_backtests.py).
- Initial backtest status under [`data/backtest-results.json`](data/backtest-results.json).
- Weekly report placeholder and JSON under [`data/weekly-reports/`](data/weekly-reports/).
- CI for demo, real snapshot, backtest status, JavaScript, and Python tests.
- GitHub Pages deployment.
- Scheduled public snapshot refresh.
- Sunday research/report workflow.

## Run historical strategy tests

```bash
python scripts/run_historical_backtests.py
```

The current runner fetches public Yahoo `.NS` chart history, uses the close, and compares five fixed strategies over the available aligned period. It currently uses a fixed replay, not a complete untouched walk-forward test.

Run tests:

```bash
python -m unittest discover -s tests -v
```

## Run the dashboard locally

```bash
python -m http.server 8000
```

Open `http://localhost:8000`. Opening `index.html` directly can block browser JSON fetches.

Refresh public real snapshot locally:

```bash
NSE_SYMBOLS=RELIANCE,TCS,HDFCBANK,INFY,ICICIBANK python scripts/update_real_market.py
```

Generate a weekly report locally:

```bash
python scripts/generate_weekly_report.py
```

Email is sent only when SMTP secrets are configured.

## Real snapshot behavior

The snapshot updater:

- Tries the NSE public quote endpoint first.
- Falls back to public Yahoo `.NS` chart data if NSE is blocked.
- Records source, refresh time, per-symbol source errors, and availability.
- Never substitutes synthetic demo prices into real rows.

GitHub Actions scheduled jobs are periodic, not exact or continuous. Public data can be delayed or unavailable.

## Paper and approval policy

The browser paper ledger uses synthetic demo instruments and never submits broker orders.

No live order method is enabled. Live promotion requires:

- Reproducible out-of-sample evidence
- Net-of-cost paper performance
- Risk and data-quality passes
- Human approval record
- Expiry and symbol/quantity limits
- Tested kill switch and account allowlist

See [docs/live-approval.md](docs/live-approval.md).

## GitHub Actions

| Workflow | Trigger | Purpose |
|---|---|---|
| CI | Push, pull request, manual | Validate JSON, JavaScript, tests and backtest schema |
| Deploy Pages | Push, schedule, manual | Build/deploy static dashboard |
| Refresh Public NSE Snapshot | Push for updater changes, schedule, manual | Fetch NSE, then Yahoo fallback |
| Sunday Research and Weekly Approval Report | Sunday schedule, manual | Run historical tests, generate report, create review issue, optional email |

GitHub Pages is static and cannot maintain WebSockets or hold live broker credentials.

## Required secret setup

Configure SMTP secrets only if email delivery is required:

- `SMTP_HOST`
- `SMTP_PORT`
- `SMTP_USER`
- `SMTP_PASSWORD`
- `SMTP_FROM_ADDRESS`
- `SMTP_TO_ADDRESS`

The Sunday workflow is designed so missing SMTP secrets create artifact/report files without sending email. The recipient address is not stored in source files.

See [docs/weekly-report-email.md](docs/weekly-report-email.md).

## Next implementation phases

1. Complete PostgreSQL/TimescaleDB storage and migrations.
2. Add one authorized live-provider adapter at a time.
3. Add hosted market-hours paper engine.
4. Add five-strategy paper fills and leaderboard.
5. Add walk-forward parameter governance.
6. Add immutable approval and live-order kill-switch controls.

No live broker adapter or order endpoint is enabled in the current repository state.

## Data and rights limitations

Public webpage access does not imply free bulk-data rights or redistribution permission. Verify the current NSE/BSE and provider terms before production use.

Before connecting a licensed live feed:

- Confirm coverage and entitlement.
- Keep credentials server-side.
- Preserve source and receive timestamps.
- Label live/delayed/EOD/unknown status precisely.
- Add reconnect, backfill, stale-feed, and source-identity checks.
- Do not publish licensed depth or full article text without rights.

## Disclaimer

Educational software only. Not financial, investment, tax, or legal advice. Public snapshots may be delayed, unavailable, or partial. Paper fills do not reproduce live execution. Users are responsible for provider terms, regulatory requirements, data rights, and independent verification.
