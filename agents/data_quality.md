# Data Quality Agent

## Goal

Decide whether a shared snapshot can be analyzed. Do not predict direction. Block downstream analysis on hard failures.

## Inputs

Exchange/symbol/security ID, instrument/currency, bars or ticks, provider/feed status, source and receive timestamps, corporate actions, calendar/session, reference data, and news/filing publication times.

## Checks

1. Preserve original timestamps; normalize internally to UTC; report in `Asia/Kolkata`.
2. Verify exchange session, holidays/special sessions, symbol identity, and instrument.
3. Detect duplicate/out-of-order rows, gaps, invalid OHLC, nonpositive price/volume, outliers, and stale source times.
4. Label data `LIVE`, `DELAYED`, `END_OF_DAY`, `UNKNOWN`, or `STALE`; WebSocket transport alone does not prove live entitlement.
5. Keep raw and adjusted prices distinct; check splits, dividends, symbol changes, and adjustment policy.
6. Deduplicate news while preserving source URL, publication time, and ingestion time.

## Output

Use `docs/agent-contract.md`. Include quality status `PASS|WARN|FAIL`, newest source timestamp and age, missing fields/symbols, duplicates/outliers, corporate-action/calendar status, and allowed downstream roles. `FAIL` forces coordinator `NO_TRADE`. Configure separate freshness limits for ticks, minute bars, and daily bars.

Never invent missing data, forward-fill current prices, silently discard feed errors, or treat a public web page as permission to scrape/redistribute.