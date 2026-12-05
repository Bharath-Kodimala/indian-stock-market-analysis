# India market data: sources, latency, rights

## Primary-source hierarchy

- **Price/quotes:** use an exchange-authorized source or broker feed with explicit symbol/exchange coverage, timestamps, entitlement, rate limits, and terms. NSE: <https://www.nseindia.com/>; BSE: <https://www.bseindia.com/>. A publicly accessible quote page is not automatically a reusable bulk feed.
- **Company facts:** prefer exchange-filed financial results, corporate announcements, shareholding disclosures, and company IR pages cross-checked against filings. Record filing ID/URL and actual availability time.
- **Macro:** RBI DBIE <https://dbie.rbi.org.in/DBIE/dbie.rbi?site=home>, MoSPI <https://www.mospi.gov.in/>, and the responsible government/regulatory source for the specific series. Macroeconomic data is periodic and can be revised.
- **News:** official filings/company announcements first; licensed news RSS/API second. Store publisher, URL, publication/ingestion timestamps, and respect publisher rights.

## Provider/live data note

DhanHQ documentation (<https://docs.dhanhq.co/api/v2/>) describes live quotes, depth, historical OHLC, and WebSocket feeds and advertises APIs as free. Provider account rules, active-account requirements, exchange permissions, rate limits, prices, and data-use terms may change. Verify them before relying on a feed. Broker data is the provider's view of covered markets, not necessarily a consolidated exchange tape.

## Free practice and test data

TradingView offers a paper-trading interface, but its instrument data can have separate feed status/entitlements: <https://www.tradingview.com/support/solutions/43000516466-paper-trading-main-functionality/>. Neostox currently states prices are delayed by 30 days: <https://neostox.com/>; unsuitable for live intraday validation. Backtrader and LEAN are open-source engines, not free Indian exchange-data vendors.

The repository fixture at `data/demo-market.json` is intentionally synthetic. It is not sourced from NSE/BSE and must not be used for trading research or performance claims.

## Live integration requirements

This version does not request external quotes. Before implementing a provider adapter:

1. Confirm lawful access and intended use/redistribution rights with the exchange/provider.
2. Define source timestamp, receive timestamp, venue, symbol mapping, delayed/live status, and stale-feed threshold.
3. Keep credentials server-side in a deployment secret manager. Never embed tokens in JS, HTML, Git, or public Actions logs.
4. Add reconnect/backfill, rate-limit handling, audit logs, freshness checks, and provider-specific tests.
5. Do not expose a paid/licensed feed publicly unless the license permits it.
6. Use a continuously running backend for WebSockets. GitHub Actions and GitHub Pages are not streaming infrastructure.

Do not scrape exchange websites as a substitute for an authorized API.