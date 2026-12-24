# Arize Phoenix

[Arize Phoenix](https://phoenix.arize.com) collects traces from your LLM apps and agents, so you can see each prompt, answer, tool call and cost. It also runs evaluations, keeps datasets and versions your prompts. It takes OpenTelemetry traces and works with OpenAI, Anthropic, LangChain, LlamaIndex and many other libraries. This template runs the official image, version 23.3.0, with its data in SQLite.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on.
- **One volume:** 1 GB at `/data`, for the SQLite database with the traces, datasets and users. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `PHOENIX_SECRET`, which signs the sign-in tokens and encrypts saved provider keys.

It asks for the admin's password. Sign-in is on, and nobody can sign up on their own.

## Monthly cost

About $6.85 in Ashburn (`iad`): $6.70 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/login` and sign in as `admin@localhost` with the password from the deploy.
2. In **Settings**, create an API key.
3. In your app, set `PHOENIX_COLLECTOR_ENDPOINT=https://<app>.fly.dev` and `PHOENIX_API_KEY` to the key, and send traces with Phoenix's OpenTelemetry setup.
4. To add people, invite them from **Settings**, then **Users**.

## Known limits

- **The admin password from the launch counts on the first start only.** After that, change it in Phoenix.
- **Keep `PHOENIX_SECRET`.** With a new one, everyone is signed out, the API keys stop working, and saved provider keys can't be read.
- **1 GB is the size.** 10 senders of 20 spans each sent 16,500 spans in a minute with no errors and about 270 MB free. At 512 MB the Machine didn't pass its health check.
- **Traces over HTTP only.** The OTLP gRPC port (4317) isn't open. Send to `https://<app>.fly.dev/v1/traces`.
- **Usage tracking is off.** Without `PHOENIX_TELEMETRY_ENABLED = "false"` in `[env]`, each page also loads trackers from Reo.dev and Scarf.
- **One Machine only.** The data is in SQLite on one volume. The volume fills with traces: extend it with `fly volumes extend`, or set a retention policy in Phoenix.
- **The license is the Elastic License 2.0.** You may run it for yourself and your company, but not sell it as a hosted service.
- **Sign-in limits are per visitor address.** Each gets about 12 tries a minute. `FORWARDED_ALLOW_IPS` in `fly.toml` lists Fly.io's addresses, so that Phoenix finds the visitor's. If you add a dedicated IPv4 address, add it to the list, or visitors on IPv4 share one limit.
- Not tested: evaluations, and the playground with a real model.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Apps that send traces during the restart can lose a few.
- **Back up:** copy `/data` off with `fly ssh sftp get -R /data` when nobody is using the app. It holds the database with the traces, data sets, prompts and users. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Keep the secret with the backup:** `fly ssh console -a <app> -C "printenv PHOENIX_SECRET"`. Without it, a restored database can't read the saved provider keys.
- **A full volume:** set a retention policy in Phoenix, or run `fly volumes extend <volume id> --size <GB>`.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, then set `PHOENIX_ROOT_URL` in `fly.toml` to the new address and deploy.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 1 min 9 s |

The admin signed in with the password from the launch, a wrong password got 401, and the API refused a request with no sign-in. A dataset and a trace survived a restart, a redeploy and an upgrade from 23.0.0.

On Dec 24, one address entered wrong passwords until it was refused. The right password still worked from another address, and a faked address header didn't get around the limit.

The logo is [`.cursor-plugin/logo.svg`](https://github.com/Arize-ai/phoenix/blob/c6430a4c5c862c5d5e2813394c3dce1c2c90ecaa/.cursor-plugin/logo.svg) from the Phoenix repo, at v23.0.0.
