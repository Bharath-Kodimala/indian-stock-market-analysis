# India market data: sources, latency, rights

## Current dashboard implementation

The dashboard has two separate data areas:

1. **Demo fixtures:** synthetic values used only for UI and paper-trading simulation. Demo fills do not use the real snapshot.
2. **Public real snapshot:** a periodically refreshed watchlist for RELIANCE, TCS, HDFCBANK, INFY, and ICICIBANK. The snapshot is stored as `data/real-market.json`.

The real snapshot is not guaranteed live, licensed, exchange-complete, or redistributable. The page records the source, refresh time, and warning. Refresh failures produce `UNAVAILABLE`; the page never substitutes demo values into the real-price panel.

## Primary-source hierarchy

- **NSE public quote pages/endpoints:** preferred source for educational NSE symbol snapshots. Publicly accessible pages are not automatically reusable bulk feeds or licensed real-time products.
- **Public Yahoo chart fallback:** if GitHub Actions receives HTTP 403 or an NSE fetch failure, `.NS` Yahoo chart values may be used. This is explicitly labeled delayed/unverified and is not an NSE, broker, or exchange-authorized feed.
- **Company facts:** NSE/BSE-filed financial results, corporate announcements, shareholding disclosures, and company IR pages.
- **Macro:** RBI DBIE, MoSPI, and the responsible government/regulatory source.
- **News:** official filings/company announcements first; licensed news RSS/API second.

## Refresh schedule

The `Refresh Public NSE Snapshot` workflow runs approximately every 30 minutes on weekdays between 09:00 and 15:30 IST. GitHub scheduled workflows are not guaranteed to run exactly on time or if repository Activity is disabled.

The workflow first attempts the NSE public endpoint. If NSE is unavailable or returns 403, it attempts Yahoo public chart data for `.NS` symbols. The result is labeled by source and records errors from both sources. No live value is simulated.

The Pages workflow redeploys the static page on pushes/main/manual runs and on the periodic schedule. GitHub Pages is static and does not maintain a WebSocket connection.

## Public data limitations

- Public endpoints can block automated runners, change schema, require browser/session handling, or return partial/stale data.
- GitHub Actions IP addresses may receive HTTP 403 or anti-bot challenges.
- Yahoo fallback values may be delayed and must not be presented as official NSE prices.
- NSE terms, Yahoo terms, and data rights must be checked before publication or redistribution.
- Public snapshots are not exchange-complete and must not be described as the official tape.

No API credentials are stored for this implementation. The updater does not place orders or access an account.

## Provider/live data note

DhanHQ, Kite, and Upstox have live quote APIs but require account/provider entitlements and credentials. Their data and terms may change. A broker feed is the provider's covered market view, not necessarily a consolidated exchange tape.

Use a continuously hosted server-side adapter for true streaming. GitHub Pages cannot securely hold broker credentials or sustain WebSockets.

## Free practice and test data

TradingView Paper Trading is useful for manual practice but has separate feed status/entitlements. Neostox may use delayed prices. Backtrader and LEAN are engines, not licensed Indian exchange-data vendors.

## Live integration requirements

Before enabling a broker/live adapter:

1. Confirm lawful access and intended use/redistribution rights.
2. Define source timestamp, receive timestamp, venue, symbol mapping, and live/delayed/EOD status.
3. Keep credentials server-side in a deployment secret manager.
4. Add reconnect, backfill, stale-feed, rate-limit, and audit controls.
5. Do not expose licensed depth or trade data publicly unless allowed.
6. Use a continuously running backend for WebSockets.

Do not bypass robots, login controls, anti-bot controls, or provider terms.