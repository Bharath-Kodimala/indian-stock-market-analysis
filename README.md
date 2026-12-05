# Indian Stock Market Analysis

A public, static demo dashboard and research playbook for Indian equities. Includes role-based analysis instructions, a local-only simulated paper ledger, data-quality safeguards, and GitHub Actions for tests and GitHub Pages deployment.

> **Current mode: DEMO / SYNTHETIC DATA / PAPER ONLY.** The quotes in this repository are fabricated test fixtures, not NSE/BSE prices. The role cards are illustrative rule outputs, not live research or investment recommendations. No broker connection or real order placement exists.

## What works now

- Dashboard at `index.html`: market summary, symbol selection, synthetic quote table, illustrative role outputs, and paper-only buy/sell ledger saved in browser `localStorage`.
- Agent instructions under `agents/`; source/access caveats under `docs/`.
- JSON and paper-ledger validation with Python standard library tests.
- CI workflow on pushes and pull requests.
- GitHub Pages deployment workflow on changes to `main` and manual dispatch.

## Run locally

No packages or API keys are needed. From the repository root, run any static server, for example:

```bash
python -m http.server 8000
```

Open `http://localhost:8000`. Opening `index.html` directly may prevent the browser from loading JSON due to browser file-origin rules. Reset the paper account with **Reset paper account**; this clears only this browser's local storage.

## GitHub Pages

The deployment workflow requests Pages enablement and deploys the static site. If GitHub does not allow the workflow token to enable it, open repository **Settings → Pages**, set build and deployment source to **GitHub Actions**, then rerun **Actions → Deploy Pages**. Open the published Pages URL shown in the workflow deployment. Pages publishes this demo publicly; it does not host a streaming service or keep a server running.

## Data and real-time limitations

The checked-in JSON is deliberately synthetic. GitHub Actions is a CI/deployment system; scheduled jobs are periodic and are not a real-time WebSocket service. A real feed requires an exchange-authorized vendor or a broker API account with the right market-data entitlement and use rights. See [data source and live-feed notes](docs/data-sources.md). Do not place API tokens in browser code or commit them. This version does not fetch live market prices and does not send broker orders.

To add a provider later, implement a server-side adapter in a separately hosted service, validate provider terms, protect credentials in the host's secret manager, and publish only permitted data to the UI. For a paper-only workflow, keep the order ledger separate from the provider's order endpoints. Never put trading credentials in GitHub Pages.

## Strategy validation

See [testing guide](docs/testing.md). Any future model must use point-in-time data, chronological walk-forward testing, costs/slippage, and an untouched out-of-sample period. Demo fixture results are not strategy-performance evidence.

## Folder map

- `agents/` — prompts, methods, output rules, and failure handling by role.
- `docs/` — architecture, data sources, deployment, testing, and safety.
- `data/demo-market.json` — synthetic fixtures with explicit demo labels.
- `tests/` — standard-library validation tests.
- `.github/workflows/` — CI and static Pages deployment.

## Disclaimer

Educational software only; not financial, investment, tax, or legal advice. Market data may be delayed or unavailable in future provider integrations. Paper fills cannot reproduce queue priority, market impact, or live execution. You are responsible for provider terms, regulatory requirements, and independent verification.