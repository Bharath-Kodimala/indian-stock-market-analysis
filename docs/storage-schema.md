# Storage and Data Lifecycle Schema

## Phase 1

Use versioned JSON/CSV/Parquet for public snapshots and backtest exports. Use SQLite for local reproducible paper/backtest runs. Do not expose SQLite through GitHub Pages or public HTTP.

## Core entities

### Instruments

- `instrument_id`
- `symbol`
- `exchange`
- `isin`
- `instrument_type`
- `name`
- `first_seen`
- `last_seen`
- `active_status`
- `corporate_action_version`

### Market bars

- `bar_id`
- `instrument_id`
- `source`
- `provider`
- `interval`
- `source_timestamp`
- `receive_timestamp`
- `open`, `high`, `low`, `close`
- `volume`, `turnover`
- `adjustment_method`
- `complete_status`
- `quality_status`

### Market ticks

- `tick_id`
- `instrument_id`
- `provider`
- `venue`
- `source_timestamp`
- `receive_timestamp`
- `sequence_number`
- `ltp`
- `bid`, `ask`
- `bid_size`, `ask_size`
- `volume`
- `status`
- `quality_status`

### News and filings

- `event_id`
- `instrument_id` or `company_id`
- `source_tier`
- `publisher`
- `canonical_url`
- `filing_id`
- `event_type`
- `headline`
- `claim_summary`
- `publication_time`
- `ingestion_time`
- `confirmation_status`
- `entity_match_confidence`
- `model_version`

### Agent reports

- `report_id`
- `snapshot_id`
- `run_id`
- `agent_name`
- `instrument_id`
- `horizon`
- `as_of`
- `data_status`
- `stance`
- `confidence`
- `evidence_for`
- `evidence_against`
- `limitations`
- `invalidation_conditions`
- `source_references`
- `created_at`

### Strategy definitions

- `strategy_id`
- `strategy_name`
- `strategy_version`
- `code_commit`
- `parameters`
- `target`
- `horizon`
- `universe_rule`
- `cost_model`
- `fill_model`
- `risk_model`
- `enabled_status`

### Strategy runs

- `run_id`
- `strategy_id`
- `snapshot_id`
- `mode: BACKTEST|PAPER|LIVE_CANDIDATE`
- `start_time`
- `end_time`
- `provider/source`
- `train_start/end`
- `validation_start/end`
- `test_start/end`
- `status`
- `metrics_json`
- `report_url`
- `created_at`

### Signals and decisions

- `signal_id`
- `run_id`
- `instrument_id`
- `decision_time`
- `signal`
- `probability`
- `confidence`
- `agent_report_ids`
- `risk_verdict`
- `proposed_action`
- `reason`
- `invalidation`

### Paper orders and fills

- `paper_order_id`
- `run_id`
- `signal_id`
- `instrument_id`
- `side`
- `quantity`
- `order_type`
- `signal_time`
- `decision_time`
- `order_time`
- `assumed_bid`
- `assumed_ask`
- `simulated_fill_time`
- `simulated_fill_price`
- `fees`
- `slippage`
- `rejection_reason`
- `position_after`
- `realized_pnl`
- `unrealized_pnl`

### Positions and portfolio values

- `position_id`
- `run_id`
- `instrument_id`
- `as_of`
- `quantity`
- `average_cost`
- `mark_price`
- `market_value`
- `realized_pnl`
- `unrealized_pnl`
- `exposure`

### Approvals

- `approval_id`
- `strategy_id`
- `strategy_version`
- `requester`
- `approver`
- `provider`
- `account_alias`
- `symbol_allowlist`
- `quantity_cap`
- `notional_cap`
- `daily_loss_limit`
- `max_positions`
- `approved_at`
- `expires_at`
- `status`
- `kill_switch_version`
- `evidence_hash`

### Weekly reports

- `report_id`
- `period_start`
- `period_end`
- `created_at`
- `source_status`
- `strategy_metrics`
- `paper_metrics`
- `data_gaps`
- `risk_warnings`
- `candidate_methods`
- `approval_requests`
- `mail_status`
- `report_url`

## Data lifecycle

- Raw and normalized records remain separately addressable.
- Corrections create a new version; never silently overwrite source history.
- Deletion is limited to provider-right or privacy requirements.
- Public dashboard data is derived and sanitized.
- Live credentials never enter database source tables.
- Human approval and live order records are append-only after approval.

## Production database

Use PostgreSQL or TimescaleDB when live/paper market-hours data grows beyond local SQLite. Keep an outbox for asynchronous reporting and an audit append log for approvals and order safety events.
