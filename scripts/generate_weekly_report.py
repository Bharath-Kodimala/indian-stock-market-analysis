import json
import os
import smtplib
import ssl
from email.message import EmailMessage
from datetime import datetime, timezone, timedelta
from pathlib import Path

IST = timezone(timedelta(hours=5, minutes=30))
ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = ROOT / "data" / "weekly-reports"


def load_json(relative):
    path = ROOT / relative
    if not path.exists():
        return {"status": "UNAVAILABLE", "error": f"Missing {relative}"}
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def main():
    backtests = load_json("data/backtest-results.json")
    real = load_json("data/real-market.json")
    now = datetime.now(IST)

    lines = [
        "# Indian Market Weekly Strategy Report",
        "",
        f"**Generated:** {now.isoformat(timespec='seconds')} (IST)",
        "",
        "## Status",
        "",
        "This report is research-only. The repository is paper-only until a separate, explicit human approval record is configured.",
        "",
        "## Public real snapshot",
        "",
        f"- Status: `{real.get('data_status', 'UNAVAILABLE')}`",
        f"- Source: {real.get('source', 'Unavailable')}",
        f"- Refresh: {real.get('as_of_ist', 'Unavailable')}",
        f"- Warning: {real.get('warning', 'No source warning recorded')}",
        f"- Instruments loaded: {len(real.get('instruments', []))}",
        f"- Source errors: {len(real.get('errors', []))}",
        "",
        "## Five historical strategy tests",
        "",
        f"- Status: `{backtests.get('status', 'UNAVAILABLE')}`",
        f"- Source: {backtests.get('source', 'Unavailable')}",
        f"- Period: {backtests.get('start_date', 'Unavailable')} to {backtests.get('end_date', 'Unavailable')}",
        f"- Universe: {', '.join(backtests.get('universe', [])) or 'Unavailable'}",
        f"- Fill model: {backtests.get('fill_model', 'Unavailable')}",
        f"- Fee per position turnover: {float(backtests.get('fee_rate_per_turnover', 0.0)) * 100:.3f}%",
        f"- Validation note: {backtests.get('walk_forward', 'Unavailable')}",
        "",
    ]

    results = backtests.get("results", [])
    if results:
        lines.extend(["| Strategy | Net return | Annualized | Max drawdown | Trades | Win rate |", "|---|---:|---:|---:|---:|---:|"])
        for result in results:
            lines.append(
                f"| {result['strategy']} | {result['net_return_pct']:.2f}% | "
                f"{result['annualized_return_pct']:.2f}% | {result['max_drawdown_pct']:.2f}% | "
                f"{result['trades']} | {result['win_rate_pct']:.2f}% |"
            )
    else:
        lines.extend(["No completed strategy results were available.", ""])

    lines.extend([
        "## Risk and approval gate", "",
        "- Live order code: disabled",
        "- Paper trading: browser-local demo or future server-side paper engine",
        "- Human approval: required for every live candidate",
        "- No strategy result is sufficient alone for live promotion",
        "- A future live candidate must pass source, risk, paper, cost, and drawdown gates", "",
        "## Candidate change queue", "",
        "- Add true chronological train/validation/test split",
        "- Add corporate-action-adjusted five-year bars",
        "- Add spread/slippage/liquidity estimates",
        "- Add one market-hours paper replay",
        "- Add a sector/regime breakdown",
        "- Open a pull request or issue for every agent/workflow/model change", "",
        "## Required actions", "",
        "1. Review this report and source-status evidence.",
        "2. Approve or reject each proposed model/process change.",
        "3. Do not enable live trading from this report alone.",
        "4. Review the workflow and commit history before deployment.", "",
        "## Source links", "",
        f"- Backtest data: `{backtests.get('source', 'Unavailable')}`",
        f"- Real snapshot source: {real.get('source_url', 'Unavailable')}", "",
    ])

    markdown = "\n".join(lines)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "latest.md").write_text(markdown, encoding="utf-8")

    report_json = {
        "report_id": now.strftime("%Y%m%d-%H%M%S"),
        "generated_at_ist": now.isoformat(timespec="seconds"),
        "real_snapshot": real,
        "backtests": backtests,
        "live_enabled": False,
        "approval_required": True,
    }
    (REPORT_DIR / "latest.json").write_text(json.dumps(report_json, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    smtp_host = os.getenv("SMTP_HOST", "").strip()
    smtp_port_text = os.getenv("SMTP_PORT", "587").strip()
    smtp_port = int(smtp_port_text) if smtp_port_text.isdigit() else 587
    smtp_user = os.getenv("SMTP_USER", "").strip()
    smtp_password = os.getenv("SMTP_PASSWORD", "")
    smtp_to = os.getenv("SMTP_TO_ADDRESS", "").strip()
    smtp_from = os.getenv("SMTP_FROM_ADDRESS", smtp_user).strip()

    if smtp_host and smtp_user and smtp_password and smtp_to and smtp_from:
        message = EmailMessage()
        message["Subject"] = "Indian Market Weekly Strategy Report - approval required"
        message["From"] = smtp_from
        message["To"] = smtp_to
        message.set_content(markdown)
        context = ssl.create_default_context()
        if smtp_port == 465:
            with smtplib.SMTP_SSL(smtp_host, smtp_port, context=context, timeout=30) as smtp:
                smtp.login(smtp_user, smtp_password)
                smtp.send_message(message)
        else:
            with smtplib.SMTP(smtp_host, smtp_port, timeout=30) as smtp:
                smtp.ehlo()
                smtp.starttls(context=context)
                smtp.ehlo()
                smtp.login(smtp_user, smtp_password)
                smtp.send_message(message)
        print(json.dumps({"mail": "sent", "report": "latest.md"}))
    else:
        print(json.dumps({"mail": "not_configured", "report": "latest.md", "artifact": "data/weekly-reports/latest.md"}))


if __name__ == "__main__":
    main()
