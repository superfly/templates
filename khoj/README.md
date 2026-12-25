# Khoj

[Khoj](https://khoj.dev) is an open source AI second brain. You give it your notes and documents, and it answers questions from them, with the AI model you choose. This template runs the official `khoj-cloud` image, version 2.0.0.

**Khoj is in maintenance mode.** The project fixes bugs and takes few new features. The team's new project is [Pipali](https://pipali.ai).

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on.
- **One Managed Postgres cluster** on the Developer plan, with the `vector` extension on. Your documents, chats and accounts are here.
- **One 1 GB volume** for the two search models that Khoj downloads on the first start. It holds nothing of yours.
- **Two generated secrets:** `KHOJ_ADMIN_PASSWORD`, for the admin panel, and `KHOJ_DJANGO_SECRET_KEY`, which signs the sessions.
- **One settings file,** in `fly.toml`: Khoj's own `gunicorn-config.py` with two more lines at the end, and one more import. They start Khoj with its `--non-interactive` flag, so it reads the model keys from the launch.

Destroying the app leaves the Postgres cluster, which keeps costing money until you destroy it too.

## Monthly cost

About $17.54 in Ashburn (`iad`): $13.39 for the Machine, $0.15 for the volume and $4 for Postgres. Your AI provider bills you separately. Outbound data is extra.

## First sign-in

Khoj has two sign-ins. The admin panel takes your email and the generated password. Khoj itself has no passwords: it uses a code, and the admin panel shows you the link with the code in it.

1. Save the admin password when the launch shows it. To read it later, run `fly ssh console -a <app> -C "printenv KHOJ_ADMIN_PASSWORD"`.
2. Open `https://<app>.fly.dev`, choose **Launch App**, then **Continue with Email**, and enter your email. Khoj says it sent a code, but no email goes out.
3. Within 5 minutes, open `https://<app>.fly.dev/server/admin/` and sign in with your email and the admin password. Open **Users**, tick your user, choose **Get email login URL** and then **Run**. Paste the address it shows into your browser. The link works once.

Then upload a note in the chat and ask about it.

**For another person,** let them do step 2 with their own email, then do step 3 for their user and send them the link.

## Models

Khoj has the usual models of each provider that you gave a key for. Choose one in Khoj under **Settings**.

**To add a provider later,** open the admin panel. Under **Ai model apis**, add a name and your API key. Then add a model under **Chat models**: **Name** is the provider's own name for it, **Model type** is the provider, and **Ai model api** is the key you just added.

**If you launched without a key,** do that, then run `fly apps restart <app>` once. Khoj makes its chat agent when it starts, and only if it has a model, so a template can't do this for you.

**For the Obsidian, Emacs or desktop app,** make a key in Khoj under **Settings**, **API Keys**, and set the app's server address to `https://<app>.fly.dev`.

## Known limits

- **Khoj reads the model keys once,** at the first start. To change a key, open **Ai model apis** in the admin panel. A new `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` or `GEMINI_API_KEY` changes nothing later.
- **Nobody gets in without you.** Anyone can enter an email on the sign-in page, and that makes an empty user. Only an admin can see the link that signs them in. It is also in `fly logs`.
- **Email sign-in opens Khoj to everyone.** With `EMAIL_HOST` or `RESEND_API_KEY` set, Khoj emails the code to any address, and each person who signs in uses your model key.
- **Automations need email.** Khoj [sends their results by email](https://docs.khoj.dev/features/automations).
- **Automations can wait after a restart.** Khoj keeps a lock from before the restart for up to 12 hours. To clear it, delete `schedule_leader` under **Process locks** in the admin panel, then wait 20 minutes.
- **Web search needs a key.** Serper is the one in the launch form. Khoj also reads `EXA_API_KEY` and `FIRECRAWL_API_KEY`.
- **Running code is off.** It needs [a sandbox](https://docs.khoj.dev/features/code_execution), which this template leaves out.
- **2 GB is the smallest size.** Khoj uses about 1.3 GB while idle. Ten people searching 150 notes at once had no errors and left about 680 MB free.
- **Usage data goes to the Khoj project.** Khoj sends [anonymous usage data](https://docs.khoj.dev/miscellaneous/telemetry), never your content. Set `KHOJ_TELEMETRY_DISABLE = "True"` under `[env]` in `fly.toml` to stop it.
- Not tested: a real model's answers, email, automations, voice and the Obsidian, Emacs and desktop apps.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Khoj changes its database when the new version starts, and the old image doesn't undo that, so read the [release notes](https://github.com/khoj-ai/khoj/releases) first. Also compare `gunicorn-config.py` in `fly.toml` with the new version's own file, and keep `post_fork`.
- **Change the admin password** in the admin panel. A new `KHOJ_ADMIN_PASSWORD` changes nothing after the first start.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `KHOJ_DOMAIN` in `fly.toml` to the domain, without `https://`, and deploy.

## Troubleshooting

- **A chat message disappears and no answer comes.** Khoj started without a model, so it has no agent yet. Add one, as in [Models](#models).
- **"No valid OTPs found for the selected users".** The code is older than 5 minutes or used. Enter your email on the sign-in page again.
- **The logs say "Start Khoj with --anonymous-mode".** Khoj prints this when email and Google sign-in are off. Sign-in still works.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 2 min 57 s |

A visitor with no account got no chats, search or admin panel, and a wrong password and a guessed code were refused. With model keys from the launch, the models and the chat agent were there on the first start, and the first message went to the provider with no restart. Without a key, a model added in the admin panel and one restart did the same. The admin signed in and opened the sign-in link, which worked once. A note went in, a search found it, and an answer came back with the note as its source, from a stand-in for the model provider. The account, the note and the chat were still there after a restart and after a redeploy. Khoj sent a web search to Serper with the key from the launch form.

The logo is [`khoj.svg`](https://github.com/khoj-ai/khoj/blob/df727c9994dabfe12139b5bbcb55bf05280306e9/src/khoj/interface/web/assets/icons/khoj.svg) from the Khoj repo, with its React attributes removed.
