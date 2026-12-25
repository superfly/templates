# LibreChat

[LibreChat](https://www.librechat.ai) is a chat site for AI models that you run yourself. It works with OpenAI, Anthropic, Google, OpenRouter and any provider with an OpenAI-style API. This template runs LibreChat v0.8.9 with its own MongoDB 8.0 and Meilisearch 1.35, as three containers in one Machine. All three images come from the apps' makers or Docker's official images.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB and 512 MB of swap, always on.
- **One volume:** 3 GB at `/data/db`, for accounts, chats and the search index. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One private Tigris bucket,** for the images and files that people upload.
- **Seven generated secrets:** `CREDS_KEY` and `CREDS_IV`, which encrypt the API keys that people save, `JWT_SECRET` and `JWT_REFRESH_SECRET` for sign-ins, `MEILI_MASTER_KEY` for the search index, and two for MongoDB: `MONGO_URI`, with the password that LibreChat uses, and `MONGO_INITDB_ROOT_PASSWORD`. MongoDB asks for a password on every connection, and nothing outside the Machine can reach it. Two more secrets hold plain settings: `ALLOW_REGISTRATION`, so that you can close sign-ups with one command, and `GLIBC_TUNABLES`, a memory setting of MongoDB's own image.

It asks for four API keys: OpenRouter, OpenAI, Anthropic and Google. All are optional.

Destroying the app also destroys the volume. The bucket stays: delete it with `fly storage destroy <bucket>`.

## Monthly cost

About $7.15 in Ashburn (`iad`): $6.70 for the Machine and $0.45 for the volume. Files in the bucket and outbound data are extra, and the AI provider bills its own usage.

## First sign-in

1. Open `https://<app>.fly.dev/register` right after the deploy and create your account. The first account is the admin.
2. Close sign-ups: `fly secrets set ALLOW_REGISTRATION=false -a <app>`. Until you do, anyone who opens the site can make an account and use the keys you gave. The command needs [flyctl](https://docs.fly.io/flyctl/install) on your computer, and it restarts the site.
3. Choose a model at the top of the chat. When you gave no key for a provider, LibreChat asks each person for their own.

## Known limits

- **Each deploy takes the site down for about a minute,** because the databases restart with LibreChat.
- **One Machine only.** A second one would be a separate, empty LibreChat.
- **No email.** Password resets, email verification and invites need a mail service: see LibreChat's [email settings](https://www.librechat.ai/docs/configuration/authentication/email).
- **No file search.** Searching long documents (RAG) needs LibreChat's RAG API and a vector database, which this template leaves out. Images still work, and so do files that the model reads directly.
- **No code interpreter.** It needs a service of its own.
- **1 GB fits a small group.** Making a user with the script below, during a chat, slowed the site enough to fail one health check. For a team, use 2 GB, about $13.17 a month.
- **Never change `CREDS_KEY` or `CREDS_IV`.** The API keys that people saved become unreadable.
- **Never change `MONGO_URI` or `MONGO_INITDB_ROOT_PASSWORD`.** MongoDB reads them on its first start only, so a new one locks LibreChat out.
- Not tested: an answer from a real model, real mail, a custom domain, and an upgrade of LibreChat or MongoDB.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Add people after sign-ups close:** run `fly ssh console -a <app>`, then `cd /app && npm run create-user`. It asks for the email, name and password. `npm run reset-password` sets a new password.
- **Add or change an API key:** run `fly secrets set OPENROUTER_KEY=<key>`, or `OPENAI_API_KEY`, `ANTHROPIC_API_KEY` or `GOOGLE_KEY`. The value `user_provided` makes each person add their own.
- **Snapshot before an update:** run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update LibreChat:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Update Meilisearch:** change the version and the digest on its `image` line in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch, and run `fly deploy`. Meilisearch updates the search index by itself.
- **Back up:** run `fly ssh console --container mongodb`, then `mongodump --uri="$MONGO_URI" --archive=/data/db/librechat.archive --gzip`. Copy it off with `fly ssh sftp get /data/db/librechat.archive`, and delete it from the volume. Uploaded files are in the bucket.
- **Other providers:** LibreChat's settings file, `librechat.yaml`, is the `librechat` container's `raw_value`, in base64. It is in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Read it with `fly ssh console -C "cat /app/librechat.yaml"`, change it by LibreChat's [guide](https://www.librechat.ai/docs/configuration/librechat_yaml), put the new base64 text in `raw_value`, and deploy. Keep `fileStrategy: s3`, or uploads disappear at the next deploy.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then set `DOMAIN_CLIENT` and `DOMAIN_SERVER` in `fly.toml` to `https://<domain>` and deploy.

## Troubleshooting

- **The log says `RAG API is either not running or not reachable`.** That is normal here: see Known limits.
- **A new chat isn't in the search results.** The index can be some seconds behind. Chats that you import show up after the next restart.
- **`npm run create-user` can't find `package.json`.** Run `cd /app` first.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 2 min |

The first account was the admin and the second was not. Chats, an uploaded image and the search index survived a restart and a redeploy, and a sign-up was refused after sign-ups closed. An update of Meilisearch from 1.35.1 to 1.60.2 kept the search index. MongoDB refused connections without the password, and nothing answered on its port from another Machine in the organization.

The logo is [`logo.svg`](https://github.com/LibreChat-AI/LibreChat/blob/d4e85d2205c78413ee27d631d7e3b7313556f21d/client/public/assets/logo.svg) from the LibreChat repo.
