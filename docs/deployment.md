# Deployment and GitHub Actions

## Current deployment

`index.html` is a static site. `.github/workflows/ci.yml` validates the JSON fixture and Python standard-library tests on pushes and pull requests. `.github/workflows/pages.yml` builds and deploys static files to GitHub Pages on `main` pushes or manual dispatch. The workflow requests Pages enablement; if GitHub rejects that request, open repository **Settings → Pages → Build and deployment → Source: GitHub Actions**, then rerun deployment.

## What Actions can and cannot do

GitHub-hosted Actions run finite jobs. Scheduled workflows are periodic (not guaranteed at an exact minute) and are not a continuous WebSocket process. The static Pages app runs in a visitor's browser and cannot safely hold provider credentials. This repository does not run a live data refresh job because no provider credential/account or data-rights approval was supplied.

## Future authorized feed design

For true streaming, host an always-on backend/worker on a suitable provider that supports persistent WebSockets. Keep credentials in that host's secret manager; validate entitlement, request limits, feed health, and redistribution rights. Publish only permitted sanitized data through an authenticated API or licensed public feed. Add health monitoring and stale-data fail-closed behavior. Use GitHub Actions for tests/build/deploy, not as the quote-stream process.

If only periodic EOD/delayed data is available, label its source timestamp and status in every UI/report. Never label it real-time. Do not enable broker order endpoints in this demo; any future real-order capability would require a separate explicit design, security review, regulatory review, and user confirmation.