# Hoppscotch

[Hoppscotch](https://hoppscotch.com) is an open source API client, like Postman, that runs in the browser. This template runs the official all-in-one image, version 2026.11.1: the app, its admin dashboard and its API on one address.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on. It holds no data.
- **A Managed Postgres cluster** on the Developer plan, for accounts, workspaces, collections and settings. It has a backup each day, kept for 1 day.
- **Two generated secrets:** `DATA_ENCRYPTION_KEY`, which encrypts the sign-in settings in the database, and `WEBAPP_SERVER_SIGNING_SECRET`, which signs what the desktop app downloads.
- **An HTTPS address:** the app is at `/`, the admin dashboard at `/admin` and the API at `/backend`.

Other apps in your organization can reach these ports on the private network:

- **80:** Hoppscotch itself.
- **8080:** its API. The public address has it too, at `/backend`.
- **3200:** the download server for the desktop app. The public address has it too, at `/desktop-app-server`.

## Monthly cost

About $10.70 in Ashburn (`iad`): $6.70 for the Machine and $4.00 for Postgres. Outbound data is extra, and so is an email service.

## First sign-in

Hoppscotch has no passwords. People sign in with a link in an email, or with GitHub, Google or Microsoft. Have the SMTP details of an email service or an OAuth app ready.

1. **Open `https://<app>.fly.dev/admin` right after the deploy.** Until the first person signs in, anyone who opens the page can change these settings.
2. Choose **Start Onboarding**, then **SMTP**, **OAuth** or both.
   - **SMTP:** the URL looks like `smtps://<user>:<password>@smtp.example.com:465`, or `smtp://…:587`. Add the address that emails come from.
   - **OAuth:** make the app on GitHub, Google or Microsoft, with the callback address `https://<app>.fly.dev/backend/v1/auth/github/callback` (or `google`, or `microsoft`).
3. Save. Hoppscotch restarts itself, which takes about half a minute.
4. Sign in on the same page. **The first person who signs in is the admin,** and the setup page then closes.

Anyone with the address can send requests without an account. Their work stays in their own browser until they sign in.

## Known limits

- **A browser can't call every API.** When a request fails with a CORS error, use Hoppscotch's [browser extension, Agent or proxy](https://docs.hoppscotch.io/documentation/features/interceptor). The default proxy is a public server that Hoppscotch runs, so don't send secrets through it.
- **Anyone who can sign in gets an account.** With email turned on, that is anyone with an email address. They see only the workspaces they are invited to.
- **Keep `DATA_ENCRYPTION_KEY`.** Without it, Hoppscotch can't read its sign-in settings from the database.
- **1 GB is the size.** Hoppscotch uses about 560 MB when idle, so 512 MB is too small.
- **Hoppscotch limits each IP address** to 100 calls to its own server in 10 seconds. A large office behind one address can reach that. The requests you send to other APIs don't count.
- **Some features need the paid Enterprise Edition,** such as SAML sign-in and audit logs. See [pricing](https://hoppscotch.com/pricing).
- Not tested: OAuth sign-in, the desktop app, mock servers, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished.
- **Update:** read the [release notes](https://github.com/hoppscotch/hoppscotch/releases), change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Each deploy runs Hoppscotch's migration (`pnpm exec prisma migrate deploy`) before the new version starts. When you change the version, check that its [install guide](https://docs.hoppscotch.io/documentation/self-host/community-edition/install-and-build) still names that command.
- **Your own copy:** people can export a collection as a file from the app, and `fly mpg proxy <cluster id>` opens the database for `pg_dump`.
- **Change the sign-in settings later:** in the admin dashboard, under **Settings**. Hoppscotch restarts to apply them.
- **Use a custom domain:** add it with `fly certs add`, then change every `https://<app>.fly.dev` in `[env]` in `fly.toml`, and the callback address in your OAuth app.

## Troubleshooting

- **The page can't connect for a short time after you save a setting.** Hoppscotch stops itself to apply it, and the `[[restart]]` rule in `fly.toml` starts it again.
- **No sign-in email arrives.** Check the SMTP URL and the sender's address. `fly logs` shows the mail server's answer. Until the first person signs in, **Setup Authentication** on the sign-in page opens the settings again.
- **`Database migration not found`** in the logs. The release command didn't run. Run `fly deploy` again and read its output.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 88 s |

The setup took an SMTP server, and Hoppscotch restarted itself and came back in 27 seconds. The first person signed in with the link from the email and became the admin, and a second setup was refused. A collection and a team survived a restart and a redeploy. Ten callers at once got no errors except that rate limit. The mail server was a private test server, not a real email service.

The logo is [`icon.png`](https://github.com/hoppscotch/hoppscotch/blob/2026.11.1/packages/hoppscotch-common/public/icon.png) from Hoppscotch's repo.
