import json
import os
import re
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

IST = timezone(timedelta(hours=5, minutes=30))
ROOT = Path(__file__).resolve().parents[1]
APPROVAL_DIR = ROOT / "data" / "approvals"


def load_json(relative):
    path = ROOT / relative
    if not path.exists():
        return {}
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def main():
    owner = os.getenv("APPROVAL_OWNER", "")
    actor = os.getenv("APPROVAL_ACTOR", "")
    comment = os.getenv("APPROVAL_COMMENT", "").strip()
    issue_number = os.getenv("APPROVAL_ISSUE_NUMBER", "")
    issue_url = os.getenv("APPROVAL_ISSUE_URL", "")
    comment_url = os.getenv("APPROVAL_COMMENT_URL", "")
    commit_sha = os.getenv("APPROVAL_COMMIT_SHA", "").strip()

    if owner and actor.lower() != owner.lower():
        print(json.dumps({"status": "rejected", "reason": "Actor is not repository owner"}))
        sys.exit(2)
    if issue_number != "1":
        print(json.dumps({"status": "rejected", "reason": "Only Issue 1 is a review approval issue"}))
        sys.exit(2)

    match = re.match(r"^/(approve|reject)\b\s*$", comment, re.IGNORECASE)
    if not match:
        print(json.dumps({"status": "ignored", "reason": "Comment did not contain an exact approval command"}))
        return

    decision = match.group(1).lower()
    report = load_json("data/weekly-reports/latest.json")
    backtests = load_json("data/backtest-results.json")
    now = datetime.now(IST)
    report_id = report.get("report_id")

    record = {
        "decision": decision,
        "scope": "research_review_only",
        "created_at_ist": now.isoformat(timespec="seconds"),
        "approved_by": actor,
        "report_id": report_id,
        "backtest_run_id": backtests.get("run_id"),
        "commit_sha": commit_sha,
        "issue_number": 1,
        "issue_url": issue_url,
        "comment_url": comment_url,
        "comment": comment,
        "live_enabled": False,
        "approval_required": True,
        "expires_at_ist": None,
        "limits": None,
    }

    APPROVAL_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = now.strftime("%Y%m%d-%H%M%S")
    record_name = f"{report_id or 'no-report'}-{decision}-{timestamp}.json"
    record_path = APPROVAL_DIR / record_name
    with record_path.open("w", encoding="utf-8") as handle:
        json.dump(record, handle, ensure_ascii=False, indent=2)
        handle.write("\n")

    latest = dict(record)
    (APPROVAL_DIR / "latest.json").write_text(json.dumps(latest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(json.dumps({"status": "recorded", "decision": decision, "record": str(record_path.relative_to(ROOT))}))


if __main__ == "__main__":
    main()
