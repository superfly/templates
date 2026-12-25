# Kan

[Kan](https://kan.bn) is an open source kanban app, like Trello: boards, lists and cards that a team moves from "To do" to "Done". This template runs the official image, version 0.9.0, the web app and its API together.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on. It holds no data.
- **A Managed Postgres cluster** on the Developer plan, for boards, cards and accounts. It has a backup each day, kept for 1 day.
- **A private Tigris bucket,** for attached files and profile pictures. Kan gives each viewer a link that expires.
- **One generated secret:** `BETTER_AUTH_SECRET`, which protects sign-ins and stored tokens. Changing it signs everyone out.
- **An HTTPS address** for the app and the API. Other apps in your Fly.io organization can also reach the API on port 4000, over the private network. Your data needs a sign-in there too.

## Monthly cost

About $10.70 in Ashburn (`iad`): $6.70 for the Machine and $4.00 for Postgres. The files you store and outbound data are extra.

## First sign-in

1. Open `https://<app>.fly.dev/signup` and create your account with an email address and a password. No email is sent.
2. Name your workspace. You are its admin.
3. Open **Members**, choose **Invite**, then **Create invite link**, and send the link to your team. A member sees only the boards they are added to: open a board's options, choose **Board members**, then **Add member**.
4. **Close sign-up when everyone is in:** `fly secrets set NEXT_PUBLIC_DISABLE_SIGN_UP=true -a <app>`. Until then, anyone with the address can make an account and a workspace of their own. They can't see your boards.

To add someone later, open sign-up again with `fly secrets unset NEXT_PUBLIC_DISABLE_SIGN_UP -a <app>`. While it is closed, an invite link works only for people who have an account. To keep it open for your company only, set `BETTER_AUTH_ALLOWED_DOMAINS=example.com` instead.

## Optional settings

Set these with `fly secrets set`. Kan's [configuration page](https://docs.kan.bn/self-hosting/configuration) lists all of them.

- **Email,** for password resets, invites and mentions: set `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD` and `EMAIL_FROM`. Then remove `NEXT_PUBLIC_DISABLE_EMAIL` from `[env]` in `fly.toml` and run `fly deploy`. **Without email, nobody can reset a lost password.**
- **Sign-in with Google, GitHub or another provider:** set its client ID and secret, such as `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET`. The callback address is `https://<app>.fly.dev/api/auth/callback/google`.
- **Trello import:** make a free API key in Trello's [Power-Up admin](https://trello.com/power-ups/admin), and set `TRELLO_APP_API_KEY` and `TRELLO_APP_SECRET`. Then connect Trello in **Settings**, under **Integrations**.

## Known limits

- **One Machine only.** A deploy or a restart stops Kan for a few seconds. For more Machines, Kan needs Redis (`REDIS_URL`) to share its rate limits.
- **1 GB is the size.** Kan uses about 420 MB when idle, so 512 MB leaves little room. Ten callers that loaded a board at once got no errors and left about 470 MB free.
- **An attached file can be 50 MB at most.** The largest file tested was 12 MB.
- **The image has no shell,** so `fly ssh console` can't open one.
- Not tested: email, Google or GitHub sign-in, the Trello import, the MCP server, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished.
- **Update:** read the [release notes](https://github.com/kanbn/kan/releases), change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Kan updates its database when it starts (`RUN_MIGRATIONS`).
- **Your own copy:** `fly mpg proxy <cluster id>` opens the database for `pg_dump`. The files are in the bucket, which `fly storage dashboard <bucket>` opens.
- **Use a custom domain:** add it with `fly certs add`, then change `NEXT_PUBLIC_BASE_URL` in `[env]` in `fly.toml` and run `fly deploy`.

## Troubleshooting

- **`Failed to create user`.** Sign-up is closed, or the email's domain isn't on your list.
- **You go back to the sign-in page after each sign-in.** `NEXT_PUBLIC_BASE_URL` must be the exact address in the browser, with `https://`.
- **Kan stops right after a start.** Read `fly logs`. If the database update failed, Kan doesn't start, and your data stays as it was before the failed step.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 29 s |

A person signed up, named a workspace and made a board and a card. An attached image and a profile picture loaded from the private bucket. A second person joined with an invite link. All of it survived a restart and a redeploy. With sign-up closed, a new account was refused, and a request with no sign-in got 401.

The logo is [`icon-512.png`](https://github.com/kanbn/kan/blob/v0.9.0/apps/web/public/icon-512.png) from Kan's repo.
