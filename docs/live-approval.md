# Live Order Human Approval Policy

Status: **No live broker order is enabled by this repository.**

## Objective

Keep live trading behind an explicit, auditable human approval while allowing paper and historical testing to operate automatically.

## Web approval workflow

The public [Human Review page](../approval.html) is not itself an approval authority. It links to GitHub Issue #1 and shows the latest weekly report and fixed replay evidence.

To approve or reject the current research/report/process state:

1. Open the Human Review page.
2. Review the report and source evidence.
3. Open GitHub Issue #1.
4. Sign in as the repository owner.
5. Comment exactly `/approve` or `/reject`.

The `Owner Human Approval Review` workflow only accepts comments on Issue #1 when the comment author is the repository owner. It writes an immutable JSON record under `data/approvals/` and comments confirmation back to the issue.

Approval is review-only. It does not create a live-order approval, expire a live limit, unlock a broker, or place an order.

## Approval states

- `PAPER_ONLY`: Default. No real order interface is callable.
- `CANDIDATE`: Paper evidence meets a review threshold but human approval is pending.
- `APPROVED_LIMITED`: An identified strategy/account/symbol/limit/expiry has been approved.
- `REVOKED`: Approval is cancelled immediately.
- `EXPIRED`: Approval may not be used after expiry.
- `RESEARCH_APPROVED`: Owner approved report/process changes only.
- `RESEARCH_REJECTED`: Owner rejected report/process changes.

## Required approval record

Use an immutable record with:

- Approver identity and confirmation method
- Requested strategy version or review scope
- Account/provider identifier if/when live approval is requested
- Symbol list and allowed instruments
- Maximum quantity or notional
- Daily loss limit
- Maximum open-position count
- Maximum per-symbol exposure
- Approved date/time and expiry
- Source commit SHA
- Backtest/paper evidence link
- Risk report hash
- Kill-switch confirmation
- Whether `live_enabled` is true

The current web workflow records `live_enabled: false` and `scope: research_review_only`.

## Automatic promotion blockers

A live candidate cannot be promoted if:

- It has not passed the predeclared paper period.
- It has no untouched out-of-sample result.
- Data is stale or from an unsupported provider.
- The risk verdict is `VETO` or `WARN` without an approved exception.
- A source/model/strategy/cost assumption changed after evaluation.
- No kill switch is tested.
- A human approval record is missing, expired, or revoked.
- Any live order endpoint is exposed in public frontend code.

## Live order control

Before live enablement, implementation must provide:

- Default-off feature flag
- Separate read-only and order-placement credentials
- Enforced account allowlist
- Symbol allowlist
- Quantity/notional limit
- Price/order-type allowlist
- Daily-loss circuit breaker
- Stale-data circuit breaker
- Provider reconnect circuit breaker
- Emergency close/kill switch
- Dual confirmation for the first live enablement
- Full order and reconciliation audit log

## Revocation

Immediate stop conditions include:

- User revocation
- Approval expiry
- Broker/provider outage
- Stale data
- Data-quality `FAIL`
- Risk `VETO`
- Daily loss or exposure breach
- Unexpected process restart or configuration mismatch
- Manual kill-switch activation

## Email and approval workflow

Email may request approval but is never a sufficient approval mechanism. A request must link to an authenticated review interface. Replying by email must not create an order or change an approval state.
