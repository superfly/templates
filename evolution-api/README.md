# Evolution API

[Evolution API](https://github.com/evolution-foundation/evolution-api) puts an HTTP API in front of WhatsApp: your code sends messages with a request and gets the replies on a webhook. This template runs the official image, `v2.3.8`.

There are two ways to connect a number:

- **Meta's official WhatsApp Cloud API,** for a business number. You bring a Meta business account and an access token, and Meta bills you for messages.
- **WhatsApp Web, with a QR code,** for a spare number. It isn't an official API. WhatsApp's terms forbid bulk and automated messaging this way, and WhatsApp can ban the number. Message only people who expect it.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on.
- **One volume:** 1 GB at `/evolution/instances`, for the encryption keys of each WhatsApp session. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One Managed Postgres cluster** on the Developer plan, for the instances, each session's login, messages and settings.
- **Two generated secrets:** `AUTHENTICATION_API_KEY`, the key for every request and for the manager, and `WA_BUSINESS_TOKEN_WEBHOOK`, the verify token for Meta's webhook.

Destroying the app deletes the volume. It leaves the Postgres cluster, which keeps costing money until you destroy it too.

## Monthly cost

About $10.85 in Ashburn (`iad`): $6.70 for the Machine, $0.15 for the volume and $4 for Postgres. Outbound data is extra.

## First sign-in

1. Save the API key: `fly ssh console -a <app> -C "printenv AUTHENTICATION_API_KEY"`
2. Open `https://<app>.fly.dev/manager`, enter `https://<app>.fly.dev` as the server URL and paste the key.
3. Connect a number in one of the two ways below.
4. Send a message:

   ```sh
   curl https://<app>.fly.dev/message/sendText/<instance> \
     -H "apikey: <key>" -H "Content-Type: application/json" \
     -d '{"number": "15551234567", "text": "Hello from my API"}'
   ```

### A business number, with the Cloud API

1. In [Meta's developer dashboard](https://developers.facebook.com/docs/whatsapp/cloud-api/get-started), create an app with WhatsApp. Note the phone number ID and the WhatsApp Business Account ID, and make a permanent access token.
2. Copy your verify token for the webhook: `fly ssh console -a <app> -C "printenv WA_BUSINESS_TOKEN_WEBHOOK"`.
3. Create the instance in the manager, as a WhatsApp Cloud API one, or with a request. `number` is the phone number ID, not the phone number:

   ```sh
   curl https://<app>.fly.dev/instance/create \
     -H "apikey: <key>" -H "Content-Type: application/json" \
     -d '{"instanceName": "shop", "integration": "WHATSAPP-BUSINESS", "number": "<phone number ID>", "businessId": "<business account ID>", "token": "<access token>"}'
   ```

4. In Meta's dashboard, set the webhook to `https://<app>.fly.dev/webhook/meta` with your verify token, and subscribe to `messages`.

### A spare number, with a QR code

Create an instance of the type Baileys in the manager and open it. In WhatsApp on your phone, choose **Settings > Linked devices > Link a device** and scan the code.

## Known limits

- **A number linked by QR code can be banned.** See the top of this page. Meta's Cloud API has its own [messaging rules](https://business.whatsapp.com/policy).
- **Groups need a QR code number.** Evolution API doesn't offer them through the Cloud API.
- **Webhooks from Meta aren't checked for a signature** by Evolution API. Anyone who knows your phone number ID could post a false incoming message to `/webhook/meta`.
- **One Machine only.** The session keys are on one volume, and each WhatsApp session can be open in one place.
- **No Redis.** The template turns it off, so session keys are files on the volume and the cache is in memory.
- **Media isn't kept.** Without an S3 bucket (`S3_ENABLED` and the other `S3_*` settings), a file sent to you must be fetched from WhatsApp while WhatsApp still has it.
- **Integrations are off at first.** Turn one on in `[env]` in `fly.toml`, then deploy: `CHATWOOT_ENABLED`, `TYPEBOT_ENABLED`, `OPENAI_ENABLED`, `DIFY_ENABLED`, `FLOWISE_ENABLED` or `N8N_ENABLED`, each set to `"true"`.
- **License:** Apache 2.0 with two conditions. Keep the logo and copyright in the manager, and tell the administrators of a product built on it that it uses Evolution API.
- **Version 2.4 needs activation.** From that version, each install must be activated with the makers' license server before its API answers. This template stays on 2.3.
- **No usage data goes to the makers.** Evolution API sends some by default, and the template turns that off with `TELEMETRY_ENABLED = "false"`.
- **Not tested with a linked phone.** The volume and the database outlive a restart and a deploy, but nobody has checked that a linked number stays connected through one. Also not tested: real messages, a real Meta account, the integrations and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too. The backup holds your WhatsApp logins, so keep it private.
- **Snapshot the volume too:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A session needs its login from Postgres and its keys from the volume.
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
| Dec 25, 2026 | v0.5.41 | `iad` | 1 min 29 s |

The manager opened with the generated key, and requests without the key were refused. A QR code instance got its code from WhatsApp. A Cloud API instance was made, its webhook answered Meta's check with the generated token and refused the default one, and a message with a false token reached Meta and was refused. The QR code instance, its webhook and a file written to the volume were still there after a restart and a redeploy. No phone scanned the code, and no real Meta account was used, so no message was delivered.

The logo is [`public/images/evolution-logo.png`](https://github.com/evolution-foundation/evolution-api/blob/182c255ae351ff31043d7d6b872799b809338c42/public/images/evolution-logo.png) from the Evolution API repo.
