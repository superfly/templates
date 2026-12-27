# Reactive Resume

[Reactive Resume](https://rxresu.me) is a free, open source resume builder: templates, PDF and Word export, public links and a job application tracker. This template runs the official image, version 6.1.3, the web app and its API together.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on. It holds no data.
- **A Managed Postgres cluster** on the Developer plan, for accounts, resumes and applications. It has a backup each day, kept for 1 day.
- **A private Tigris bucket,** for photos and other uploads. The app reads them from the bucket and sends them to the visitor.
- **Two generated secrets:** `AUTH_SECRET` protects sign-ins, and changing it signs everyone out. `ENCRYPTION_SECRET` protects the AI keys that people save, and changing it makes those keys unreadable.
- **An HTTPS address** for the app, the API and the public resumes.

## Monthly cost

About $10.70 in Ashburn (`iad`): $6.70 for the Machine and $4.00 for Postgres. The files you store and outbound data are extra. The health check writes one small file to the bucket each minute, about $0.20 a month at most.

## First sign-in

1. Open `https://<app>.fly.dev/auth/register` and create your account. You are signed in right away.
2. **Close sign-up:** `fly secrets set FLAG_DISABLE_SIGNUPS=true -a <app>`. Until then, anyone with the address can make an account. They can't see your resumes. Leave it open if you run this for a class or a team.
3. Import a file, or choose **Try a sample**. **Download PDF** is at the top right of the editor.

To add someone later, open sign-up again with `fly secrets unset FLAG_DISABLE_SIGNUPS -a <app>`. There is no admin account: each person sees only their own documents.

## Optional settings

Set these with `fly secrets set`. The [settings page](https://docs.rxresu.me/self-hosting/environment-variables) lists all of them.

- **Email,** for password resets, address changes and passkeys: set `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS` and `SMTP_FROM`. **Without email, nobody can reset a lost password.**
- **Sign-in with Google, GitHub or your own provider:** set its client ID and secret, such as `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET`. The [single sign-on page](https://docs.rxresu.me/self-hosting/sso) has the callback addresses.
- **AI:** each person can add a key in **Settings**, under **AI**. To give everyone one key instead, set `AI_PROVIDER`, `AI_MODEL` and `AI_API_KEY`.
- **Resumes with no account:** set `FLAG_ENABLE_GUEST_LOGIN=true`. A guest loses the work when they sign out.

## Known limits

- **One Machine only.** A deploy or a restart stops the app for about 15 seconds. For more Machines, it needs Redis (`REDIS_URL`).
- **1 GB is the size,** and the project asks for it. The app uses about 400 MB when idle, and about 520 MB while it made PDFs under load.
- **PDF downloads have a limit** of a few each minute for one resume, which the app sets. After that, it answers 429 for a short time.
- Not tested: email, Google or GitHub sign-in, AI, custom domains for users, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished.
- **Update:** read the [release notes](https://github.com/reactive-resume/reactive-resume/releases), change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. The app updates its database when it starts.
- **Your own copy:** `fly mpg proxy <cluster id>` opens the database for `pg_dump`. Each person can also download all their data in **Settings**. The files are in the bucket, which `fly storage dashboard <bucket>` opens.
- **Use a custom domain:** add it with `fly certs add`, then change `APP_URL` in `[env]` in `fly.toml` and run `fly deploy`.

## Troubleshooting

- **You go back to the sign-in page after each sign-in.** `APP_URL` must be the exact address in the browser, with `https://`.
- **The health check fails.** Open `https://<app>.fly.dev/api/health`. It shows if the database or the bucket is the problem.
- **The app stops right after a start.** Read `fly logs`. If a database update failed, the app exits and the log has the reason.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.38 | `iad` | 55 s |

A person signed up, opened the sample resume, replaced its photo, and downloaded it as PDF and Word. A visitor with no account opened the published resume and saw the photo. The resume and the photo survived a restart and a redeploy. A second person could sign up until sign-up was closed, and then a new account was refused. A private resume with no sign-in got 401.

The logo is [`pwa-512x512.png`](https://github.com/reactive-resume/reactive-resume/blob/v6.1.3/apps/web/public/pwa-512x512.png) from Reactive Resume's repo.
