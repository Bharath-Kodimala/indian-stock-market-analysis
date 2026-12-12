# Indian Stock Market Analysis

A public static dashboard and research playbook for Indian equities. It includes public real-market snapshots, 11 role specifications, five historical strategies, browser-local paper trading, CI, GitHub Pages, weekly reports, owner-authenticated web review, and Sunday human-review workflows.

> **Real panel:** NSE public endpoint first, public Yahoo `.NS` fallback if NSE is blocked. Delayed/unverified data; not guaranteed live or licensed.
>
> **Paper panel:** synthetic fixture prices. No broker connection or real order placement.
>
> **Live policy:** paper/historical tests are automatic. Live trading remains disabled until a separate explicit human approval record is configured.

## Master plan

- [Master implementation plan](docs/MASTER_PLAN.md)
- [Storage and data lifecycle](docs/storage-schema.md)
- [Live human approval policy](docs/live-approval.md)
- [Weekly email setup](docs/weekly-report-email.md)
- [Agent contract](docs/agent-contract.md)
- [Data sources and rights](docs/data-sources.md)
- [Testing and paper validation](docs/testing.md)
- [Deployment and live-feed limits](docs/deployment.md)

## Web human review

Open [approval.html](approval.html) to review the latest report and backtest evidence.

Approval is not a public button-only action:

1. Open [GitHub Issue #1](https://github.com/Bharath-Kodimala/indian-stock-market-analysis/issues/1).
2. Sign in as repository owner.
3. Comment exactly `/approve` or `/reject`.
4. The `Owner Human Approval Review` workflow writes an immutable JSON record under `data/approvals/` and confirms in the issue.

This review scope covers research/report/process changes only. It does not unlock live broker orders.

## Latest implementation updates

**Updated: 12 December 2026 (IST)**

- Added master architecture and storage/approval design.
- Added five historical strategy implementations and a fixed replay dashboard.
- Added weekly report generation and Sunday review workflow.
- Added owner-only GitHub Issue comment approval workflow.
- Added public NSE/Yahoo real snapshot fallback and separate synthetic paper data.
- Added `/approve` and `/reject` web review controls without email.

## What works now

- [Dashboard](index.html): real snapshot table, five fixed replay strategies, demo/paper ledger, and approval link.
- [Human review page](approval.html): report summary, strategy evidence, copyable commands, and Issue #1 link.
- [Agent instructions](agents/): 11 role specifications.
- [Historical runner](scripts/run_historical_backtests.py).
- [Approval processor](scripts/process_approval.py).
- [Weekly report generator](scripts/generate_weekly_report.py).
- [Backtest results](data/backtest-results.json).
- [Latest weekly report](data/weekly-reports/latest.md).
- [Approval records](data/approvals/latest.json).

## Run locally

```bash
python -m http.server 8000
python scripts/run_historical_backtests.py
python scripts/generate_weekly_report.py
python -m unittest discover -s tests -v
```

Open `http://localhost:8000/approval.html` for the human review page.

## GitHub Actions

| Workflow | Trigger | Purpose |
|---|---|---|
| CI | Push, pull request, manual | Validate JSON, JavaScript, approval, Python tests |
| Deploy Pages | Push, schedule, manual | Build/deploy dashboard and review page |
| Refresh Public NSE Snapshot | Push, schedule, manual | Fetch NSE, then Yahoo fallback |
| Sunday Research and Weekly Approval Report | Sunday schedule, manual | Run strategies, generate report, open review issue |
| Owner Human Approval Review | Issue #1 comment | Record owner approve/reject decision |

## Required secret setup

Optional SMTP secrets:

- `SMTP_HOST`
- `SMTP_PORT`
- `SMTP_USER`
- `SMTP_PASSWORD`
- `SMTP_FROM_ADDRESS`
- `SMTP_TO_ADDRESS`

Missing SMTP secrets create report artifacts without sending email. Email is not an approval mechanism.

## Human approval behavior

Only repository-owner comments on Issue #1 trigger the approval workflow.

- `/approve` writes an `approve` review record.
- `/reject` writes a `reject` review record.
- The record includes report ID, backtest run ID, commit SHA, issue/comment URLs, timestamp, and approver.
- `live_enabled` remains `false`.
- No broker API or live order endpoint is enabled.

## Disclaimer

Educational software only. Not financial, investment, tax, or legal advice. Public snapshots may be delayed or unavailable. Paper fills do not reproduce live execution. Users are responsible for provider terms, regulatory requirements, data rights, and independent verification.
