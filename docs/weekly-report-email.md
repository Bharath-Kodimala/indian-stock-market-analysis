# Weekly Report Email Setup

The Sunday workflow creates a report artifact and may send mail only when SMTP secrets are configured. Email is not an approval mechanism.

## Repository secrets

Add these under repository **Settings → Secrets and variables → Actions**:

- `SMTP_HOST`: SMTP server host
- `SMTP_PORT`: Usually `587` for STARTTLS or `465` for implicit TLS
- `SMTP_USER`: SMTP account username
- `SMTP_PASSWORD`: SMTP account/app password
- `SMTP_FROM_ADDRESS`: Verified sender address
- `SMTP_TO_ADDRESS`: `kodimalabharath@gmail.com`

Do not commit a password or token. Store only secret values. The recipient address is not included in source workflow values in this repository.

## Gmail example

For Gmail, enable 2-Step Verification and create an App Password. Use:

- Host: `smtp.gmail.com`
- Port: `587`
- Encryption: STARTTLS
- User: the Gmail address
- Password: the Gmail App Password
- From: the Gmail address
- To: `SMTP_TO_ADDRESS` secret

Gmail rules and organization policy may differ. Use a provider that supports transactional mail or SMTP if personal Gmail restrictions apply.

## Report delivery behavior

- If secrets are missing, the workflow creates and uploads the report artifact only.
- The workflow creates a GitHub issue for human review.
- Email may request review but cannot approve a change or enable live trading.
- SMTP failure should be visible in workflow logs/artifacts.
- Never put recipient or credential values in public source files or frontend code.

## Approval workflow

A human approver must explicitly review the report and proposed issue/PR. Live trading requires the separate process in `live-approval.md` and an authenticated approval record. A reply to email is not an approval.
