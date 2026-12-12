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


def fetch_nse_snapshot():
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
            highlow = price.get("intraDayHighLow") if isinstance(price.get("intraDayHighLow"), dict) else {}
            security_dp = payload.get("securityWiseDP") if isinstance(payload.get("securityWiseDP"), dict) else {}
            instruments.append({
                "symbol": symbol,
                "name": info.get("companyName") or symbol,
                "isin": security.get("isin"),
                "last_price": last,
                "previous_close": previous,
                "change": change,
                "change_pct": pct,
                "open": number(price.get("open")),
                "day_high": number(highlow.get("max")),
                "day_low": number(highlow.get("min")),
                "volume": number(security_dp.get("quantityTraded")),
                "source": "NSE public quote-equity page/API",
                "source_url": url,
            })
        except Exception as exc:
            errors.append({"symbol": symbol, "error": str(exc), "source": "NSE"})
        time.sleep(0.35)
    return instruments, errors


def fetch_yahoo_fallback():
    opener = urllib.request.build_opener()
    instruments = []
    errors = []
    for symbol in SYMBOLS:
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.request.quote(symbol)}.NS?range=5d&interval=1d"
        try:
            payload = json.loads(request(url, opener))
            result = (payload.get("chart") or {}).get("result") or []
            if not result:
                raise RuntimeError("Yahoo chart result missing")
            row = result[0]
            meta = row.get("meta") or {}
            closes = (row.get("indicators") or {}).get("quote") or []
            close_values = closes[0].get("close") if closes else None
            last = number(meta.get("regularMarketPrice") or meta.get("previousClose"))
            previous = number(meta.get("chartPreviousClose") or meta.get("previousClose"))
            if last is None:
                raise RuntimeError("Yahoo regularMarketPrice missing")
            change = (last - previous) if previous is not None else None
            pct = ((change / previous) * 100) if change is not None and previous else None
            recent_close = None
            if close_values:
                recent = [value for value in close_values if value is not None]
                if recent:
                    recent_close = number(recent[-1])
            instruments.append({
                "symbol": symbol,
                "name": meta.get("longName") or meta.get("shortName") or symbol,
                "isin": None,
                "last_price": last,
                "previous_close": previous,
                "change": change,
                "change_pct": pct,
                "open": number(meta.get("regularMarketOpen")),
                "day_high": number(meta.get("regularMarketDayHigh")),
                "day_low": number(meta.get("regularMarketDayLow")),
                "volume": number(meta.get("regularMarketVolume")),
                "recent_chart_close": recent_close,
                "source": "Public Yahoo chart fallback (.NS; delayed/unverified)",
                "source_url": url,
            })
        except Exception as exc:
            errors.append({"symbol": symbol, "error": str(exc), "source": "Yahoo fallback"})
        time.sleep(0.25)
    return instruments, errors


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    nse, nse_errors = fetch_nse_snapshot()
    instruments = nse
    errors = nse_errors
    source = "NSE public quote-equity endpoint"
    source_url = "https://www.nseindia.com/"

    if not instruments:
        fallback, fallback_errors = fetch_yahoo_fallback()
        instruments = fallback
        errors = nse_errors + fallback_errors
        source = "Public Yahoo chart fallback for NSE-listed symbols"
        source_url = "https://query1.finance.yahoo.com/"

    now = datetime.now(IST)
    status = "AVAILABLE" if instruments else "UNAVAILABLE"
    snapshot = {
        "mode": "PUBLIC_REAL_MARKET_SNAPSHOT",
        "synthetic": False,
        "data_status": status,
        "timezone": "Asia/Kolkata",
        "as_of_ist": now.isoformat(timespec="seconds"),
        "source": source,
        "source_url": source_url,
        "warning": "Periodic public snapshot. Not guaranteed live, licensed, exchange-complete, or redistributable. Verify before use.",
        "instruments": instruments,
        "errors": errors,
    }
    with OUTPUT.open("w", encoding="utf-8") as handle:
        json.dump(snapshot, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    print(json.dumps({"status": status, "source": source, "symbols": len(instruments), "errors": errors}, ensure_ascii=False))
    if not instruments:
        sys.exit(2)


if __name__ == "__main__":
    main()
