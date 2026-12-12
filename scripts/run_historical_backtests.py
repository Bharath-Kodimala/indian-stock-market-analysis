import json
import math
import sys
import urllib.request
from datetime import datetime, timezone, timedelta
from pathlib import Path

IST = timezone(timedelta(hours=5, minutes=30))
ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data" / "backtest-results.json"
SYMBOLS = [item.strip().upper() for item in __import__("os").getenv("NSE_SYMBOLS", "RELIANCE,TCS,HDFCBANK,INFY,ICICIBANK").split(",") if item.strip()] 
FEE_RATE = 0.001


def request(url, timeout=25):
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (compatible; Indian-Market-Research/1.0)",
        "Accept": "application/json,text/plain,*/*",
    })
    with urllib.request.urlopen(req, timeout=timeout) as response:
        if response.status != 200:
            raise RuntimeError(f"HTTP {response.status} for {url}")
        return json.loads(response.read())


def fetch_prices(symbol):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.request.quote(symbol)}.NS?range=5y&interval=1d"
    payload = request(url)
    result = (payload.get("chart") or {}).get("result") or []
    if not result:
        raise RuntimeError("No chart result")
    row = result[0]
    timestamps = row.get("timestamp") or []
    closes = ((row.get("indicators") or {}).get("quote") or [{}])[0].get("close") or []
    bars = []
    for timestamp, close in zip(timestamps, closes):
        if close is not None:
            bars.append({"date": datetime.fromtimestamp(timestamp, IST).strftime("%Y-%m-%d"), "close": float(close)})
    if len(bars) < 260:
        raise RuntimeError("Insufficient history")
    return bars


def align_closes(symbol_bars):
    date_maps = {symbol: {bar["date"]: bar["close"] for bar in bars} for symbol, bars in symbol_bars.items()}
    common_dates = sorted(set.intersection(*(set(data.keys()) for data in date_maps.values())))
    series = []
    for date in common_dates:
        row = {"date": date}
        for symbol in symbol_bars:
            row[symbol] = date_maps[symbol][date]
        series.append(row)
    return series


def sma(values, period):
    if len(values) < period:
        return None
    return sum(values[-period:]) / period


def rsi(values, period=14):
    if len(values) <= period:
        return 50.0
    gains = []
    losses = []
    for previous, current in zip(values[-period-1:-1], values[-period:]):
        change = current - previous
        gains.append(max(change, 0.0))
        losses.append(max(-change, 0.0))
    average_gain = sum(gains) / period
    average_loss = sum(losses) / period
    if average_loss == 0:
        return 100.0
    rs = average_gain / average_loss
    return 100.0 - (100.0 / (1.0 + rs))


def max_drawdown(equity_curve):
    peak = equity_curve[0] if equity_curve else 1.0
    drawdown = 0.0
    for value in equity_curve:
        peak = max(peak, value)
        drawdown = max(drawdown, (peak - value) / peak)
    return drawdown


def strategy_positions(strategy, closes):
    positions = [0.0] * len(closes)
    previous = 0.0
    for index in range(len(closes)):
        values = closes[:index + 1]
        if strategy == "buy_hold":
            position = 1.0
        elif strategy == "sma_20_50":
            fast = sma(values, 20)
            slow = sma(values, 50)
            position = 1.0 if fast is not None and slow is not None and fast > slow else 0.0
        elif strategy == "rsi_14":
            level = rsi(values, 14)
            if level < 30:
                position = 1.0
            elif level > 70:
                position = 0.0
            else:
                position = previous
        elif strategy == "breakout_55":
            if len(values) > 55:
                if values[-1] > max(values[-56:-1]):
                    position = 1.0
                elif len(values) > 20 and values[-1] < min(values[-21:-1]):
                    position = 0.0
                else:
                    position = previous
            else:
                position = 0.0
        elif strategy == "momentum_20_5":
            if len(values) >= 21:
                momentum20 = values[-1] / values[-21] - 1.0
                momentum5 = values[-1] / values[-6] - 1.0 if len(values) >= 6 else 0.0
                position = 1.0 if momentum20 > 0 and momentum5 > 0 else 0.0
            else:
                position = 0.0
        else:
            position = 0.0
        positions[index] = position
        previous = position
    return positions


def run_strategy(strategy, series, symbols):
    equity = 1.0
    equity_curve = [equity]
    trades = 0
    wins = 0
    losses = 0
    previous_positions = {symbol: 0.0 for symbol in symbols}

    for index in range(1, len(series)):
        portfolio_return = 0.0
        portfolio_cost = 0.0
        previous_row = series[index - 1]
        current_row = series[index]

        for symbol in symbols:
            closes = [row[symbol] for row in series[:index]]
            positions = strategy_positions(strategy, closes)
            position = positions[-1]
            previous_position = previous_positions[symbol]
            turnover = abs(position - previous_position)
            portfolio_cost += turnover * FEE_RATE
            previous_positions[symbol] = position

            symbol_return = current_row[symbol] / previous_row[symbol] - 1.0
            contribution = position * symbol_return
            portfolio_return += contribution / len(symbols)

            if position and symbol_return > 0:
                wins += 1
            elif position and symbol_return < 0:
                losses += 1
            if turnover > 0:
                trades += 1

        equity *= 1.0 + portfolio_return - portfolio_cost
        equity_curve.append(equity)

    elapsed = max(len(equity_curve) - 1, 1)
    annualized = equity ** (252.0 / elapsed) - 1.0
    return {
        "strategy": strategy,
        "terminal_value": round(100000.0 * equity, 2),
        "net_return_pct": round((equity - 1.0) * 100.0, 4),
        "annualized_return_pct": round(annualized * 100.0, 4),
        "max_drawdown_pct": round(max_drawdown(equity_curve) * 100.0, 4),
        "trades": trades,
        "winning_symbol_days": wins,
        "losing_symbol_days": losses,
        "win_rate_pct": round(wins * 100.0 / (wins + losses), 4) if wins + losses else 0.0,
        "cost_model_pct_per_turnover": FEE_RATE * 100.0,
        "fill_model": "next-daily-close",
    }


def main():
    try:
        symbol_bars = {}
        source_errors = []
        for symbol in SYMBOLS:
            try:
                symbol_bars[symbol] = fetch_prices(symbol)
            except Exception as exc:
                source_errors.append({"symbol": symbol, "error": str(exc), "source": "Yahoo public chart fallback"})
        if len(symbol_bars) < 2:
            raise RuntimeError("Insufficient symbols")

        series = align_closes(symbol_bars)
        if len(series) < 260:
            raise RuntimeError("Insufficient aligned history")

        symbols = list(symbol_bars.keys())
        strategy_names = ["buy_hold", "sma_20_50", "rsi_14", "breakout_55", "momentum_20_5"]
        results = [run_strategy(strategy, series, symbols) for strategy in strategy_names]
        result = {
            "run_id": datetime.now(IST).strftime("%Y%m%d-%H%M%S"),
            "as_of_ist": datetime.now(IST).isoformat(timespec="seconds"),
            "status": "AVAILABLE",
            "source": "Public Yahoo chart .NS historical fallback",
            "source_warning": "Public/unverified/delayed data; not an authorized exchange feed.",
            "universe": symbols,
            "start_date": series[0]["date"],
            "end_date": series[-1]["date"],
            "initial_cash": 100000.0,
            "fee_rate_per_turnover": FEE_RATE,
            "fill_model": "next-daily-close",
            "walk_forward": "initial implementation: fixed in-sample replay without tuning; not an untouched test",
            "source_errors": source_errors,
            "results": results,
        }
    except Exception as exc:
        result = {
            "run_id": datetime.now(IST).strftime("%Y%m%d-%H%M%S"),
            "as_of_ist": datetime.now(IST).isoformat(timespec="seconds"),
            "status": "UNAVAILABLE",
            "source": "Public Yahoo chart .NS historical fallback",
            "source_warning": "Public/unverified/delayed data; not an authorized exchange feed.",
            "universe": SYMBOLS,
            "initial_cash": 100000.0,
            "fee_rate_per_turnover": FEE_RATE,
            "fill_model": "next-daily-close",
            "walk_forward": "initial implementation: unavailable",
            "source_errors": [{"symbol": "*", "error": str(exc), "source": "Yahoo public chart"}],
            "results": [],
        }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8") as handle:
        json.dump(result, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    print(json.dumps({"status": result["status"], "source": result["source"], "strategies": len(result["results"])}, ensure_ascii=False))


if __name__ == "__main__":
    main()
