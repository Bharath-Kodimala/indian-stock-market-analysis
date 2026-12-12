# Indian Stock Market Analysis

A public static dashboard and research playbook for Indian equities. It includes a periodically refreshed public real-market snapshot, 11 detailed role specifications, five historical strategy tests, a browser-local synthetic paper ledger, CI, GitHub Pages, weekly report generation, owner-authenticated web review, and Sunday human-review workflows.

> **Real panel:** NSE public endpoint first, with a public Yahoo `.NS` fallback if NSE is blocked. Delayed/unverified public data; not guaranteed live or licensed.
>
> **Paper panel:** synthetic fixture prices with an illustrative local 0.10% fee. No broker connection or real order placement exists.
>
> **Live policy:** hybrid threshold. Paper and historical tests are automatic. Live trading remains disabled until a separate, explicit human approval record is configured.

## Master plan

Read [docs/MASTER_PLAN.md](docs/MASTER_PLAN.md) for the architecture and implementation sequence.

Supporting controls:

- [Storage and data lifecycle](docs/storage-schema.md)
- [Live human approval policy](docs/live-approval.md)
- [Weekly email setup](docs/weekly-report-email.md)
- [Agent contract](docs/agent-contract.md)
- [Data source and rights](docs/data-sources.md)
- [Testing and paper validation](docs/testing.md)
- [Deployment and live-feed limits](docs/deployment.md)

## Web human review

Open [approval.html](approval.html) for the human review page. It shows the latest weekly report and fixed replay evidence. Approval is not a public click-only action:

1. Open [GitHub Issue #1](https://github.com/Bharath-Kodimala/indian-stock-market-analysis/issues/1).
2. Sign in as the repository owner.
3. Comment exactly `/approve` or `/reject`.
4. The approval workflow writes an immutable JSON record under `data/approvals/` and comments confirmation on the issue.

The `/approve` review scope is research/report/process changes only. It does not unlock live broker orders.

## Latest implementation updates

**Updated: 12 December 2026 (IST)**

- Added master plan and storage/approval design.
- Added five historical strategy implementations:
  1. Buy-and-hold
  2. 20/50 moving-average trend
  3. 14-period RSI mean reversion
  4. 55-day breakout
  5. 20-day/5-day momentum filter
- Added fixed replay results and dashboard display.
- Added weekly report and Sunday review automation.
- Added owner-only GitHub Issue comment approval workflow.
- Added public NSE/Yahoo snapshot fallback.
- Added SMTP setup guidance for optional email delivery.

## What works now

- Static dashboard at `index.html`:
  - Public real snapshot table
  - Five-strategy fixed replay table
  - Separate synthetic demo watchlist
  - Browser-local paper buy/sell ledger
  - Human approval link
- Static [human review page](approval.html).
- Agent instructions under [`agents/`](agents/).
- Fixed replay script at [`scripts/run_historical_backtests.py`](scripts/run_historical_backtests.py).
- Approval processor at [`scripts/process_approval.py`](scripts/process_approval.py).
- Backtest and weekly report JSON under [`data/`](data/).
- CI, Pages, real snapshot, Sunday report, and approval workflows under [`.github/workflows/`](.github/workflows/).

## Run historical strategy tests

```bash
python scripts/run_historical_backtests.py
```

Run repository tests:

```bash
python -m unittest discover -s tests -v
```

The current runner is a fixed replay, not a complete untouched walk-forward test.

## Run the dashboard locally

```bash
python -m http.server 8000
```

Open `http://localhost:8000`. Opening `index.html` directly can block browser JSON fetches.

## Human approval behavior

Only repository-owner comments on Issue #1 trigger the approval workflow.

- `/approve` writes an `approve` review record.
- `/reject` writes a `reject` review record.
- The record includes report ID, backtest run ID, commit SHA, issue/comment URLs, timestamp, and approver.
- `live_enabled` remains `false`.
- The workflow never places a live order.

## GitHub Actions

| Workflow | Trigger | Purpose |
|---|---|---|
| CI | Push, pull request, manual | Validate JSON, JavaScript, approval, Python tests |
| Deploy Pages | Push, schedule, manual | Build/deploy static dashboard |
| Refresh Public NSE Snapshot | Push for updater changes, schedule, manual | Fetch NSE, then Yahoo fallback |
| Sunday Research and Weekly Approval Report | Sunday schedule, manual | Run historical tests, create report and review issue |
| Owner Human Approval Review | Issue #1 comment | Record owner approve/reject decision |

## Required secret setup

Optional SMTP secrets:

- `SMTP_HOST`
- `SMTP_PORT`
- `SMTP_USER`
- `SMTP_PASSWORD`
- `SMTP_FROM_ADDRESS`
- `SMTP_TO_ADDRESS`

Missing SMTP secrets create report artifacts without sending email.

## Next implementation phases

1. Add PostgreSQL/TimescaleDB migrations.
2. Add an authorized live-provider adapter behind a private backend.
3. Add hosted market-hours paper engine.
4. Add five-strategy paper fills and leaderboard.
5. Add walk-forward parameter governance.
6. Add immutable live approval, limits, expiry, and kill switch controls.

No live broker adapter or order endpoint is enabled in the current repository.

## Data and rights limitations

Public webpage access does not imply free bulk-data rights or redistribution permission. Verify the current NSE/BSE and provider terms before production use.

## Disclaimer

Educational software only. Not financial, investment, tax, or legal advice. Public snapshots may be delayed, unavailable, or partial. Paper fills do not reproduce live execution. Users are responsible for provider terms, regulatory requirements, data rights, and independent verification.
