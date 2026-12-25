# wger

[wger](https://wger.de) is an open source fitness tracker: workout routines, a training log, meal plans, body weight, measurements and progress photos. This template runs the official image, version 2.7.0, and its own Postgres 18 database.

## What it creates

- **One Machine:** `shared-cpu-2x` with 1 GB and 512 MB of swap, always on. It runs three containers: `wger` (the app), `postgres` and `nginx` (serves the pictures and the styles, which wger doesn't do by itself).
- **One volume:** 3 GB at `/var/lib/postgresql`, for the database and your photos. It grows by itself, up to 20 GB. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Secrets:** `SECRET_KEY` (signs sessions) and `POSTGRES_PASSWORD` are generated. `SITE_URL` and `CSRF_TRUSTED_ORIGINS` hold the app's address. `EMAIL_HOST_PASSWORD` has no real value until you add a mail server.
- **One settings file** for nginx, in base64 in `containers.json`. It gives wger the visitor's real address from Fly Proxy, so that the limit on wrong passwords can't be tricked, and marks the cookies as Secure.

wger runs as root in its container, because a new volume belongs to root.

## Monthly cost

About $7.84 in Ashburn (`iad`): $7.39 for the Machine and $0.45 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/en/user/password/change` and sign in as `admin` with the password `adminadmin`.
2. Set your own password at once. Everybody knows the first one.
3. Under your user's **Preferences**, set your units, your time zone and your email address.

## Add other people

Sign-up is off. To let people join, set `ALLOW_REGISTRATION = "True"` in `fly.toml` and run `fly deploy`. Set it back when everybody has an account. People don't see each other's training, but the `admin` account can open everybody's routines, weights, meal plans and session notes, as a trainer in a gym would. Tell people that before they join.

## Foods and exercise pictures

wger starts with 872 exercises, but with no foods and no exercise pictures. The commands below need [flyctl](https://docs.fly.io/flyctl/install) on your computer. You need the foods only for meal plans. This loads about 177,000 of them from wger.de in about 6 minutes:

```
fly scale vm performance-1x --vm-memory 4096 -a <app>
fly ssh console -a <app> --container wger -C "sh -c 'cd /home/wger/src && wger load-online-fixtures'"
fly scale vm shared-cpu-2x --vm-memory 1024 -a <app>
```

The larger Machine is for this job only, and costs a few cents. With the normal size, the job runs out of memory. Run it once, before you add foods of your own, because it writes over foods that have the same number.

For the exercise pictures, which take about 5 minutes:

```
fly ssh console -a <app> --container wger -C "sh -c 'cd /home/wger/src && python3 manage.py download-exercise-images'"
```

## Email

wger sends password resets and address confirmations by email. Without a mail server, nothing goes out. Add these lines under `[env]` in `fly.toml`, with your provider's details:

```
ENABLE_EMAIL = "True"
EMAIL_HOST = "smtp.example.com"
EMAIL_PORT = "587"
EMAIL_HOST_USER = "user"
FROM_EMAIL = "wger <wger@example.com>"
```

Then set the password and deploy:

```
fly secrets set --stage EMAIL_HOST_PASSWORD=<password>
fly deploy
```

## Known limits

- **The wger phone app doesn't work with this template.** Since version 2.7, it needs one more service (PowerSync) and a key pair that a template can't make. Use wger in your phone's browser.
- **New exercises and foods don't arrive by themselves.** wger does that with Celery and Redis, which this template leaves out. Run `python3 manage.py sync-exercises` in the same way as above.
- **Photo links are not protected.** Somebody who has the exact link to a photo can open it without signing in. The links are long and random.
- **A restart takes the site down for about 45 seconds,** and a deploy for about 70.
- **One Machine only.** A second one would start with its own empty database.
- Not tested: a real mail provider, a custom domain, gym management with trainers and restoring a snapshot.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up the database:** this saves it on your computer.

  ```
  fly ssh console --container postgres -C "pg_dump -U wger wger" > wger.sql
  ```

- **Back up the photos:** this copies your uploads and the exercise pictures.

  ```
  fly ssh console --container wger -C "tar -cz -C /var/lib/postgresql/wger media" > media.tar.gz
  ```

- **Update wger:** back up first. Change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. wger updates its database when it starts.
- **Update Postgres:** change its `image` line in `containers.json`, and stay on version 18. After a dashboard launch, the containers are in the `machine_config` line of `fly.toml`.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then run `fly secrets set SITE_URL=https://<domain> CSRF_TRUSTED_ORIGINS=https://<domain>`.

## Troubleshooting

- **The right password doesn't work.** After ten wrong tries, wger refuses your address for 30 minutes.
- **A food search finds nothing.** The foods aren't loaded yet. See "Foods and exercise pictures".
- **"Killed" while the foods load.** The Machine is too small. Scale it up first, as above.
- **Nobody can sign up.** Sign-up is off. See "Add other people".

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 2 min 14 s |

The admin signed in with the first password and changed it, and the first one stopped working. A routine, a body weight, a meal plan and a photo were saved, and were still there after a restart and a new deploy. Sign-up was off. With sign-up on, a second person couldn't see the admin's routine, weight, meals or photos. The admin could open a member's routine, weight, meal plan and session note, and another member couldn't. After ten wrong passwords, wger refused the right one too, also when each try came with a different faked address. All the foods and exercise pictures loaded with the commands above, and food searches took about half a second. A test mailbox got the password reset and the address confirmation. An update from wger 2.6.0 kept the data and the photo. Both backup commands worked. 10 people at once searched foods and opened pages for 30 seconds, with half of the answers in 0.26 seconds or less.

wger allows 120 food searches a minute for each person.

The logo is [`logo-512.png`](https://github.com/wger-project/wger/blob/2.7/wger/core/static/images/logos/logo-512.png) from the wger repo.
