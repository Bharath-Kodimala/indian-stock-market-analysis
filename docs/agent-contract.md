# Multi-agent output contract

All agents analyze one immutable snapshot and return one structured object. Use ISO 8601 timestamps with offset; report times in `Asia/Kolkata`. Allowed stance: `BULLISH`, `BEARISH`, `NEUTRAL`, `NO_TRADE`. `UNAVAILABLE` may be used for a role status, but never as an overall stance.

```json
{
  "agent": "technical",
  "symbol": "NSE:EXAMPLE",
  "stance": "NEUTRAL",
  "horizon": "next 5 trading sessions",
  "snapshot_id": "immutable-data-run-id",
  "as_of_ist": "2026-12-05T15:30:00+05:30",
  "data_status": "END_OF_DAY",
  "inputs": [{"name": "daily OHLCV", "source": "provider", "source_time": "timestamp", "received_time": "timestamp", "status": "OK"}],
  "evidence_for": ["Specific observation with units."],
  "evidence_against": ["Contradictory observation."],
  "confidence": null,
  "limitations": ["Unvalidated on this horizon."],
  "invalidation_conditions": ["Observable condition."],
  "references": ["URL or filing ID"],
  "paper_action": "NONE"
}
```

Confidence is calibrated classification confidence, not probability of profit; use null unless calibration is measured. A paper action is a proposal only. The coordinator preserves disagreement and blocks on data-quality failure or risk veto. Do not return credentials, user/account identifiers, or sensitive tokens.