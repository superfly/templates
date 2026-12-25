# Ente

[Ente](https://ente.com) backs up photos and videos from phones and computers, and encrypts them on the device before they leave it. This template runs the official server and web apps, as published on December 14 and 23, 2026, with your own database and storage bucket.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on, with two containers. `museum` is Ente's server. `web` has the web apps.
- **One Managed Postgres cluster** on the Developer plan, for accounts, albums and encrypted keys.
- **One private Tigris bucket** for the encrypted photos. Phones and browsers send photos straight to it, with links that the server signs.
- **Three generated keys:** `ENTE_KEY_ENCRYPTION`, `ENTE_KEY_HASH` and `ENTE_JWT_SECRET`.
- **Two secrets that aren't secret.** `ENTE_API_ORIGIN` is the server's address. It is a secret because the web image has a value of its own that `[env]` can't replace. `ENTE_SMTP_PASSWORD` holds the word `unset` until you add email.

| Address | What it is |
|---|---|
| `https://<app>.fly.dev` | Ente Photos in the browser |
| `https://<app>.fly.dev:8080` | The server, for the phone and desktop apps |
| `https://<app>.fly.dev:3001` | Passkeys |
| `https://<app>.fly.dev:3002` | Albums that you share with a link |
| `https://<app>.fly.dev:3004` | Albums on a TV |

Other apps in your organization can also reach port 2112, which shows the server's request counts without a password, and ports 3003, 3005, 3006, 3008, 3009 and 3010, the web image's other apps.

Destroying the app leaves Postgres and the bucket, which keep costing money until you destroy them too.

## Monthly cost

About $7.69 in Ashburn (`iad`): $3.69 for the Machine and $4 for Postgres. Tigris is free up to 5 GB, then $0.02 per GB, so 100 GB of photos adds $1.90.

## First sign-in

1. Open `https://<app>.fly.dev`, choose **Signup**, and type your email and a password. The first account is the admin.
2. Ente asks for a six-digit code. Without email set up, the code is in the log. Open `https://fly.io/apps/<app>/monitoring`, or run `fly logs -a <app> --no-tail | grep "Verification code"`.
3. Save the recovery key somewhere safe. If you lose both the password and this key, nobody can open your photos, you included.
4. On the page with Ente's plans, choose **Continue with 10 GB plan**. The paid plans belong to Ente's own service and don't work here. [Give an account more room](#people-and-storage) instead.
5. On a phone or in the desktop app, tap the first screen seven times. Type `https://<app>.fly.dev:8080` as the server endpoint, save it, and sign in.

## People and storage

- **Add a person.** They sign up at the same address. Without email set up, only you see their code, in the log, so nobody gets in without you. Send them the code.
- **Turn off new sign-ups.** Add `ENTE_INTERNAL_DISABLE_REGISTRATION = "true"` under `[env]` in `fly.toml` and run `fly deploy`. A new person then sees "Something went wrong". Existing accounts work as before. Do this once you turn on email, because then anyone who opens the address can sign up.
- **Give an account more room.** Each account starts with 10 GB. Install the [Ente CLI](https://ente.com/help/cli/install) and sign in as the admin, then set the new size:

  ```sh
  ente account login --account home --app photos --host https://<app>.fly.dev:8080
  ente admin user update-subscription person@example.com --storage 500GB --account home
  ```

- **Remove a person:** `ente admin user delete person@example.com --account home`. If the CLI says that the login is too old, sign in again.
- **Turn on email.** Add `ENTE_SMTP_HOST`, `ENTE_SMTP_PORT`, `ENTE_SMTP_USERNAME` and `ENTE_SMTP_EMAIL`, the sender's address, under `[env]` in `fly.toml`. Run `fly secrets set --stage ENTE_SMTP_PASSWORD=<password>`, then `fly deploy`. Codes then go to each person by email and not to the log.

## Known limits

- **Five requests at a time.** Ente's server can open far more database connections than the Developer plan allows, and then requests fail. The `concurrency` block on port 8080 in `fly.toml` makes the rest wait their turn. Photos don't count, because they go straight to the bucket. With a larger Postgres plan you can raise it.
- **The apps need port 8080.** A network that lets only normal web traffic through, as in some offices, blocks it.
- **Keep `ENTE_S3_USE_PATH_STYLE_URLS`.** Without it, the bucket refuses uploads from a browser.
- **One copy of each photo,** in your bucket. Ente's own service [keeps copies in more than one cloud](https://ente.com/reliability/). See the backups below.
- Not tested: the phone apps, signing in with a passkey, Ente Auth, a mail service that needs a password, a custom domain, and a library of many thousands of photos.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Copy your photos off:** in the desktop app, open **Settings > Export data**, or run `ente photos export <folder> --account home`. This gives you the original files, decrypted, in a folder for each album. Each person does this for their own account. It is the one backup that needs neither the server nor a key.
- **Back up the server:** run `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day. The photos in the bucket can't be opened without this database.
- **Keep the three generated keys** in a password manager. Read each one with `fly ssh console -a <app> --container museum -C "printenv ENTE_KEY_ENCRYPTION"`, and the same for the other two.
- **Update:** make a backup first. Ente has no version numbers for the server. The [server](https://github.com/ente/ente/pkgs/container/server) and [web](https://github.com/ente/ente/pkgs/container/web) images are named after commits. Change the server in the `image` line of `fly.toml` and the web apps in `machine_config`, each with its `@sha256` digest, because a new name with the old digest deploys the old version. Then run `fly deploy`.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Change the address in every `ENTE_APPS_*` and `ENTE_WEBAUTHN_*` line of `fly.toml`, run `fly secrets set --stage ENTE_API_ORIGIN=https://<domain>:8080`, then `fly deploy`. Passkeys belong to the old address, so remove them first. Set the new server endpoint in each app.

## Troubleshooting

- **"Something went wrong" at sign-up.** New sign-ups are off, or the web app can't reach the server. Open `https://<app>.fly.dev:8080/ping`. It must answer `pong`.
- **No code in the log.** The log keeps only the last lines. Choose **Resend code** and look again. With email set up, the code isn't in the log.
- **The app never becomes healthy after a change.** A container that lists a secret in `machine_config` doesn't start until that secret exists. Compare the list with `fly secrets list`.
- **Uploads stop with a message about storage.** The account has reached its 10 GB. See [People and storage](#people-and-storage).

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 16 s |

Photos went in from the browser and from Ente's desktop app for Mac, and came out of an export byte for byte the same, also after an update from the November images. Two people backed up 75 photos each at the same time in 25 seconds, and other requests kept working. A shared album, a link for people without an account, saving a passkey, the TV page and a sign-up code by email worked.

The logo is [`desktop/build/icon.png`](https://github.com/ente/ente/blob/2796c2d31610a9d1bb43a9b1207a10f62275363c/desktop/build/icon.png) from the Ente repo.
