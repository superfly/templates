# HedgeDoc

[HedgeDoc](https://hedgedoc.org) is a Markdown editor in the browser where several people write the same note at once. Notes can be slides, diagrams and plain pages to share by link. This template runs the official image, version 1.12.3.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody uses it and starts again on the next visit.
- **One volume:** 1 GB at `/hedgedoc/public/uploads`, for uploaded images and the SQLite database. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two generated secrets:** `CMD_SESSION_SECRET` signs the sessions. `HEDGEDOC_FIRST_PASSWORD` is the password for the first account, which the first step's command reads.

Sign-up and notes without an account are both off.

## Monthly cost

About $3.84 in Ashburn (`iad`) when it runs all the time: $3.69 for the Machine and $0.15 for the volume. It costs less when the Machine stops. Outbound data is extra.

## First sign-in

1. Save the password that the launch shows. Later, read it with `fly ssh console -a <app> -C "printenv HEDGEDOC_FIRST_PASSWORD"`.
2. Create your account from your terminal, with your own email:
   ```
   fly ssh console -a <app> -C 'sh -c "bin/manage_users --add you@example.com --pass $HEDGEDOC_FIRST_PASSWORD"'
   ```
3. Sign in at `https://<app>.fly.dev` with your email and that password.
4. Add other people the same way, each with a password of their own in place of `$HEDGEDOC_FIRST_PASSWORD`. To let people sign themselves up, set `CMD_ALLOW_EMAIL_REGISTER = "true"` in `fly.toml` and deploy.

## Known limits

- **The database is in the uploads folder,** as `.hedgedoc.sqlite`. HedgeDoc has no setting that moves the uploads folder, and a Machine has one volume. The web server never serves a file whose name starts with a dot, so `/uploads/.hedgedoc.sqlite` gives a 404.
- **All visitors share one sign-in limit.** HedgeDoc allows 10 sign-in attempts per 5 minutes per address, and reads one proxy hop, so behind Fly Proxy every visitor has the same address. After 10 failed sign-ins from anyone, the sign-in page refuses everyone for up to 5 minutes. HedgeDoc 1.12 has no setting for the hop count.
- **One Machine only.** The data is in SQLite on one volume, so a second Machine would be a separate HedgeDoc.
- **512 MB is the size.** It held 10 clients reading a note for 60 seconds, then 10 downloading it for 30 seconds, with 290 MB of 470 MB free. At 256 MB the same load passed with only 39 MB free.
- **HedgeDoc has no admin.** Each account owns its own notes, and accounts are managed with `bin/manage_users`.
- Not tested: an upgrade, live editing by two people at once, and sign-in through other providers.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 42 s |

The steps' command created the account, and it signed in. Sign-up and a new note without an account were refused. A note, an uploaded image and the session survived a restart and a redeploy, and the database stayed hidden. After the test, a comment in `fly.toml` was shortened.

The logo is [`docs/content/images/hedgedoc_logo_black.svg`](https://github.com/hedgedoc/hedgedoc/blob/ff602c1d156a1f714233fc97246ea5d15295240f/docs/content/images/hedgedoc_logo_black.svg) from the HedgeDoc repo.
