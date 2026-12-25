# LobeHub

[LobeHub](https://lobehub.com) is an AI workspace: chat with models from many providers, build agents, and give them your files. This template runs the official image, version 2.3.11.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on. It has no volume.
- **One Managed Postgres cluster** on the Developer plan, with the `vector` extension, for accounts, chats, agents and knowledge bases.
- **One private Tigris bucket** for uploaded files.
- **One Upstash Redis database** on the pay-as-you-go plan, for the sign-in to connected apps and for messages that wait while an agent works.
- **Two generated secrets:** `KEY_VAULTS_SECRET`, which encrypts the provider keys that people save, and `AUTH_SECRET`, which signs sessions.

It asks who can sign up, and takes an optional signing key and an optional OpenAI key.

Destroying the app leaves Postgres, Redis and the bucket, which keep costing money until you destroy them too.

## Monthly cost

About $17.39 in Ashburn (`iad`): $13.39 for the Machine and $4 for Postgres. Redis costs $0.20 per 100,000 commands. LobeHub sends none while nobody uses it, and 31 busy clients sent about 2,200 in half a minute. Tigris is free up to 5 GB, then $0.02 per GB. Outbound data and your AI provider's bill are extra.

## First sign-in

1. Open `https://<app>.fly.dev/signup` and create your account with the email address you entered at launch. LobeHub refuses every other address.
2. Start a chat. New chats use OpenAI's `gpt-6.1-terra`, and it answers right away if you entered an OpenAI key at launch.
3. For another provider, open Settings, then the provider list, and paste its API key. Then choose one of its models in the chat box, and under **Settings > Service model** for small jobs such as chat titles. To change the start model for everyone, change `DEFAULT_AGENT_CONFIG` and `SYSTEM_AGENT` in `fly.toml` and deploy.

To let more people in, add their addresses, or a whole domain, separated by commas:

```
fly secrets set AUTH_ALLOWED_EMAILS=you@example.com,example.org -a <app>
```

## Turn on knowledge bases and image generation

LobeHub signs these jobs with an RSA key, `JWKS_KEY`. Chat and file uploads work without it. If you left the signing key empty at launch:

1. Open [LobeHub's authentication settings](https://lobehub.com/docs/self-hosting/environment-variables/auth), find `JWKS_KEY` and choose Generate. Your browser makes the key.
2. Set it, between single quotes:

   ```
   fly secrets set JWKS_KEY='{"keys":[...]}' -a <app>
   ```

Keep the key private: anyone who has it can sign in as any user. A knowledge base also needs an embedding model. LobeHub uses OpenAI's `text-embedding-3-small` unless you set another one in `DEFAULT_FILES_CONFIG`.

## Known limits

- **An OpenAI key set at launch is shared.** Everybody who can sign up uses it, and you pay the bill.
- **2 GB is the smallest size.** With 1 GB, three 2 MB documents added at once ended the server with `JavaScript heap out of memory`.
- **The CPUs are shared,** so after a few minutes of heavy use without a pause, their burst time runs out. In a test with 31 clients that never paused, answers then took up to 24 seconds, a few requests failed, and the health check failed for about 15 seconds, so the site can be offline for a moment. Five people at a normal pace had no errors, even then. For a dedicated CPU, run `fly scale vm performance-1x --vm-memory 2048 -a <app>`, $33.00 a month for the Machine instead of $13.39. Put the same size in `fly.toml`, or the next deploy changes it back.
- **Search matches whole words and parts of words,** with no stemming or typo help. LobeHub's better search needs an extension that Managed Postgres doesn't have, so the template sets `FTS_SEARCH_PROVIDER = "pg_like"`.
- **Agent runs stop when you close the tab.** Runs that continue on the server need LobeHub's separate gateway service, and scheduled tasks need an Upstash QStash token in `QSTASH_TOKEN`. This template has neither.
- **LobeHub's marketplace mostly doesn't load.** Its market service refuses self-hosted servers ([issue 20736](https://github.com/lobehub/lobehub/issues/20736)). The lists of agents and skills, the pages of MCP servers and the agents offered at the first sign-in fail to load: choose **Skip for now** there. Adding your own works: **Custom** for an MCP server, and **Import skill** for a skill from GitHub.
- **Some apps need settings from you first.** Atlassian and Basecamp open their own sign-in page. Linear stays off until you set LobeHub's environment variables for it.
- **No email.** Nobody can reset a forgotten password until you add the `SMTP_` settings.
- **LobeHub is source-available, not open source.** Its license lets you run it, also for a business. You need a commercial license to distribute your own changed version.
- **One Machine only** in this template.
- Not tested: a real AI provider, image generation, sign-in through other services, the desktop and phone apps, an MCP server that needs a sign-in, and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update,** run `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. LobeHub changes its database when it starts, and the old image doesn't undo that.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Take a version without `canary` in its name.
- **After an update,** check that LobeHub still reads `DATABASE_POOL_MAX`. The setting comes from its [config source](https://github.com/lobehub/lobehub/blob/v2.3.11/packages/app-config/src/db.ts), not its docs. LobeHub has six groups of connections, so `3` allows 18 at most. The Developer plan promises 20, and without the setting LobeHub could open 60.
- **Keep copies of your own:** the Developer plan keeps its daily backup for one day. Tigris keeps the files, and has no backup in this template.
- **Never change `KEY_VAULTS_SECRET`.** Saved provider keys can't be read without it. Keep a copy: `fly ssh console -a <app> -C "/bin/node -p process.env.KEY_VAULTS_SECRET"`.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, change `APP_URL` in `fly.toml` and deploy.

## Troubleshooting

- **A file stays at "processing" in a knowledge base, and the logs say `JWKS_KEY environment variable is not set`.** Set the key as above, then start the file again.
- **`EMAIL_NOT_ALLOWED` at sign-up.** The address isn't in `AUTH_ALLOWED_EMAILS`.
- **`InvalidProviderAPIKey` in a chat.** The model's provider has no key, or a wrong one.
- **Uploads fail in the browser.** `S3_ENABLE_PATH_STYLE = "1"` must stay in `[env]`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.41 | `iad` | 1 min 33 s |

The listed address made an account, and another address was refused. Without a signing key, a chat streamed its answer, and a file went straight to the bucket and downloaded unchanged. After the `JWKS_KEY` command, a knowledge base read the file and a search found it. With 2 GB, three 2 MB documents added at once finished in 46 seconds. The account, the files and the knowledge base survived a restart and redeploys. The AI provider was a stand-in for OpenAI's API.

The start model, Redis and `DATABASE_POOL_MAX` were added on Dec 25, 2026, after that test. On a new launch with them, healthy in 1 min 53 s, the first message got its answer with nothing chosen, and a file was read for a knowledge base. 31 clients at once read, wrote messages and added files with no errors. The chat and the files survived a restart (21 seconds) and a redeploy.

The logo is [`icon-512x512.png`](https://github.com/lobehub/lobehub/blob/68e251a273367b66c8de6479949b3c544a7a7c5e/public/app-icons/icon-512x512.png) from the LobeHub repo.
