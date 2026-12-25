# LobeHub

[LobeHub](https://lobehub.com) is an AI workspace: chat with models from many providers, build agents, and give them your files. This template runs the official image, version 2.3.11.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on. It has no volume.
- **One Managed Postgres cluster** on the Developer plan, with the `vector` extension, for accounts, chats, agents and knowledge bases.
- **One private Tigris bucket** for uploaded files.
- **Two generated secrets:** `KEY_VAULTS_SECRET`, which encrypts the provider keys that people save, and `AUTH_SECRET`, which signs sessions.

It asks who can sign up, and takes an optional signing key and an optional OpenAI key.

Destroying the app leaves Postgres and the bucket, which keep costing money until you destroy them too.

## Monthly cost

About $17.39 in Ashburn (`iad`): $13.39 for the Machine and $4 for Postgres. Tigris is free up to 5 GB, then $0.02 per GB. Outbound data and your AI provider's bill are extra.

## First sign-in

1. Open `https://<app>.fly.dev/signup` and create your account with the email address you entered at launch. LobeHub refuses every other address.
2. Add a model: open Settings, then the provider list, and paste an API key. Skip this if you entered an OpenAI key at launch.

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
- **The CPUs are shared,** so under steady heavy use their burst time runs out and requests slow down. For a dedicated CPU, run `fly scale vm performance-1x --vm-memory 2048 -a <app>`, $33.00 a month for the Machine instead of $13.39. Put the same size in `fly.toml`, or the next deploy changes it back.
- **Search matches whole words and parts of words,** with no stemming or typo help. LobeHub's better search needs an extension that Managed Postgres doesn't have, so the template sets `FTS_SEARCH_PROVIDER = "pg_like"`.
- **Agent runs stop when you close the tab.** Runs that continue on the server need LobeHub's separate gateway service, and scheduled tasks need an Upstash QStash token in `QSTASH_TOKEN`. This template has neither.
- **LobeHub's marketplace mostly doesn't load.** Its market service refuses self-hosted servers ([issue 20736](https://github.com/lobehub/lobehub/issues/20736)). The lists of agents and skills, the pages of MCP servers and the agents offered at the first sign-in fail to load: choose **Skip for now** there. Adding your own works: **Custom** for an MCP server, and **Import skill** for a skill from GitHub.
- **Apps that need a sign-in, such as Atlassian and Basecamp, don't connect.** LobeHub needs Redis for them, and this template has none.
- **No email.** Nobody can reset a forgotten password until you add the `SMTP_` settings.
- **LobeHub is source-available, not open source.** Its license lets you run it, also for a business. You need a commercial license to distribute your own changed version.
- **One Machine only** in this template.
- Not tested: a real AI provider, image generation, sign-in through other services, the desktop and phone apps, an MCP server that needs a sign-in, and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update,** run `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. LobeHub changes its database when it starts, and the old image doesn't undo that.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Take a version without `canary` in its name.
- **After an update,** check that LobeHub still reads `DATABASE_POOL_MAX`. The setting comes from its [config source](https://github.com/lobehub/lobehub/blob/v2.3.11/packages/app-config/src/db.ts), not its docs. LobeHub opens four groups of connections, and `4` keeps them at 16 or fewer. Without it they can pass the 20 that the Developer plan promises.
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

`DATABASE_POOL_MAX` was added on Dec 25, 2026, after that test. On new launches with it, 26 clients at once read, wrote messages and added files with no errors, and slowed down once the shared CPUs ran out of burst time. On `performance-1x` they didn't.

The logo is [`icon-512x512.png`](https://github.com/lobehub/lobehub/blob/68e251a273367b66c8de6479949b3c544a7a7c5e/public/app-icons/icon-512x512.png) from the LobeHub repo.
