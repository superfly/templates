# Evolution API

[Evolution API](https://github.com/evolution-foundation/evolution-api) puts an HTTP API in front of WhatsApp: your code sends messages with a request and gets the replies on a webhook. This template runs the official image, `v2.3.8`.

**Read this first.** Evolution API connects as a linked device, the way WhatsApp Web does. It isn't Meta's official Cloud API. WhatsApp's terms forbid bulk and automated messaging, and WhatsApp can ban a number for it. Use a number you can afford to lose, message people who expect it, and don't send bulk messages.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on. It has no volume: sessions and messages are in Postgres.
- **One Managed Postgres cluster** on the Developer plan.
- **One generated secret:** `AUTHENTICATION_API_KEY`, the key for every request and for the manager.

Destroying the app leaves the Postgres cluster, which keeps costing money until you destroy it too.

## Monthly cost

About $10.70 in Ashburn (`iad`): $6.70 for the Machine and $4 for Postgres. Outbound data is extra.

## First sign-in

1. Save the API key: `fly ssh console -a <app> -C "printenv AUTHENTICATION_API_KEY"`
2. Open `https://<app>.fly.dev/manager`, enter `https://<app>.fly.dev` as the server URL and paste the key.
3. Create an instance, open it and scan its QR code: in WhatsApp on your phone, **Settings > Linked devices > Link a device**.
4. Send a message:

   ```sh
   curl https://<app>.fly.dev/message/sendText/<instance> \
     -H "apikey: <key>" -H "Content-Type: application/json" \
     -d '{"number": "15551234567", "text": "Hello from my API"}'
   ```

## Known limits

- **Your number is at risk.** See the note at the top. Meta's official Cloud API has no such risk, and Evolution API can use it too, with a token from your own Meta app.
- **One Machine only.** Each WhatsApp session can be open in one place.
- **No Redis.** The template turns it off: sessions stay in Postgres and the cache in memory. Add it only for heavy traffic.
- **Media isn't kept.** Without an S3 bucket (`S3_ENABLED` and the other `S3_*` settings), a file sent to you must be fetched from WhatsApp while WhatsApp still has it.
- **Integrations are off at first.** Turn one on in `[env]` in `fly.toml`, then deploy: `CHATWOOT_ENABLED`, `TYPEBOT_ENABLED`, `OPENAI_ENABLED`, `DIFY_ENABLED`, `FLOWISE_ENABLED` or `N8N_ENABLED`, each set to `"true"`.
- **License:** Apache 2.0 with two conditions. Keep the logo and copyright in the manager, and tell the administrators of a product built on it that it uses Evolution API.
- **Version 2.4 needs activation.** From that version, each install must be activated with the makers' license server before its API answers. This template stays on 2.3.
- **Usage data goes to the makers.** Set `TELEMETRY_ENABLED = "false"` in `[env]` to stop it.
- Not tested: a scanned QR code with real messages, the Cloud API, the integrations and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too. The backup holds your WhatsApp sessions, so keep it private.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read the note about version 2.4 above first.
- **Change the API key:** `fly secrets set AUTHENTICATION_API_KEY=<new key>`. The old key stops working at once.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `SERVER_URL` in `fly.toml` to the new address and deploy.

## Troubleshooting

- **`401 Unauthorized`.** The `apikey` header is missing or wrong.
- **The QR code expired.** Open the instance in the manager and get a new one. A code lasts under a minute.
- **An instance stays on `connecting`.** Its QR code was never scanned, or the phone removed the linked device. Scan a new one.
- **The health check fails after you change its path.** Keep the last slash in `/manager/`. Without it, the app answers with a redirect, and the check needs a `200`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.41 | `iad` | 1 min 38 s |

The manager opened with the generated key, and requests without the key were refused. A new instance got its QR code from WhatsApp. The instance and its webhook were still there after a restart. No phone scanned the code, so no message was sent.

The logo is [`public/images/evolution-logo.png`](https://github.com/evolution-foundation/evolution-api/blob/182c255ae351ff31043d7d6b872799b809338c42/public/images/evolution-logo.png) from the Evolution API repo.
