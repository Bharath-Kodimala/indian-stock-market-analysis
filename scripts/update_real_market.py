import json
import os
import sys
import time
from datetime import datetime, timezone, timedelta
from pathlib import Path

import urllib.request

IST = timezone(timedelta(hours=5, minutes=30))
SYMBOLS = [item.strip().upper() for item in os.getenv("NSE_SYMBOLS", "RELIANCE,TCS,HDFCBANK,INFY,ICICIBANK").split(",") if item.strip()]
ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data" / "real-market.json"


def request(url, opener, timeout=20):
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (compatible; Indian-Market-Demo/1.0)",
        "Accept": "application/json,text/plain,*/*",
        "Accept-Language": "en-IN,en;q=0.9",
        "Referer": "https://www.nseindia.com/",
    })
    with opener.open(req, timeout=timeout) as response:
        if response.status != 200:
            raise RuntimeError(f"HTTP {response.status} for {url}")
        return response.read()


def number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def fetch_snapshot():
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor())
    request("https://www.nseindia.com/", opener)

    instruments = []
    errors = []
    for symbol in SYMBOLS:
        url = f"https://www.nseindia.com/api/quote-equity?symbol={urllib.request.quote(symbol)}"
        try:
            payload = json.loads(request(url, opener))
            info = payload.get("info") or {}
            price = payload.get("priceInfo") or {}
            security = payload.get("securityInfo") or {}
            last = number(price.get("lastPrice"))
            previous = number(price.get("previousClose") or price.get("close") or price.get("pClose"))
            change = number(price.get("change"))
            pct = number(price.get("pChange"))
            if last is None:
                raise RuntimeError("Missing lastPrice")
            if pct is None and previous:
                pct = ((last - previous) / previous) * 100
            instruments.append({
                "symbol": symbol,
                "name": info.get("companyName") or symbol,
                "isin": security.get("isin"),
                "last_price": last,
                "previous_close": previous,
                "change": change,
                "change_pct": pct,
                "open": number(price.get("open")),
                "day_high": number(price.get("intraDayHighLow", {}).get("max") if isinstance(price.get("intraDayHighLow"), dict) else None),
                "day_low": number(price.get("intraDayHighLow", {}).get("min") if isinstance(price.get("intraDayHighLow"), dict) else None),
                "volume": number(payload.get("securityWiseDP", {}).get("quantityTraded") if isinstance(payload.get("securityWiseDP"), dict) else None),
                "source": "NSE public quote-equity page/API",
                "source_url": url,
            })
        except Exception as exc:
            errors.append({"symbol": symbol, "error": str(exc)})
        time.sleep(0.35)

    now = datetime.now(IST)
    status = "AVAILABLE" if instruments else "UNAVAILABLE"
    return {
        "mode": "PUBLIC_NSE_SNAPSHOT",
        "synthetic": False,
        "data_status": status,
        "timezone": "Asia/Kolkata",
        "as_of_ist": now.isoformat(timespec="seconds"),
        "source": "NSE public quote-equity endpoint",
        "source_url": "https://www.nseindia.com/",
        "warning": "Periodic public snapshot. Not guaranteed live, licensed, exchange-complete, or redistributable. Verify before use.",
        "instruments": instruments,
        "errors": errors,
    }


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    snapshot = fetch_snapshot()
    with OUTPUT.open("w", encoding="utf-8") as handle:
        json.dump(snapshot, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    print(json.dumps({"status": snapshot["data_status"], "symbols": len(snapshot["instruments"]), "errors": snapshot["errors"]}, ensure_ascii=False))
    if not snapshot["instruments"]:
        sys.exit(2)


if __name__ == "__main__":
    main()
