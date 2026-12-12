# Live Order Human Approval Policy

Status: **No live broker order is enabled by this repository.**

## Objective

Keep live trading behind an explicit, auditable, expiring human approval while allowing paper and historical testing to operate automatically.

## Approval states

- `PAPER_ONLY`: Default state. No real order interface is callable.
- `CANDIDATE`: Paper evidence meets a review threshold but human approval is pending.
- `APPROVED_LIMITED`: An identified strategy, account, symbol, quantity cap, and expiry have been approved.
- `REVOKED`: Approval is cancelled immediately.
- `EXPIRED`: Approval may not be used after its expiry timestamp.

## Required approval record

Use an immutable record with:

- Approval ID
- Approver identity and confirmation method
- Requested strategy version
- Account/provider identifier (store only a non-secret alias)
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

## Automatic promotion blockers

A live candidate cannot be promoted if:

- It has not passed the predeclared paper period.
- It has no untouched out-of-sample result.
- Data is stale or from an unsupported provider.
- The risk verdict is `VETO` or `WARN` without an approved exception.
- A source, model, strategy, or cost assumption changed after evaluation.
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
- Price and order-type allowlist
- Daily-loss circuit breaker
- Stale-data circuit breaker
- Provider reconnect circuit breaker
- Emergency close/kill switch
- Dual confirmation for the first live enablement
- Full order and reconciliation audit log

## Revocation

One of the following must immediately stop live order creation:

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
