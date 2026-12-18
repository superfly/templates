# linkding

[linkding](https://linkding.link) is a bookmark manager that you run yourself. You save links with tags and notes, search them, and add them from the browser extension or a bookmarklet. This template runs the official image, version 1.47.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody uses it and starts again on the next visit.
- **One volume:** 1 GB at `/etc/linkding/data`, for the SQLite database, favicons and previews. Fly.io takes a snapshot each day and keeps it for 5 days.
- **No generated secrets.** linkding makes its own signing key on the volume at its first start.

It asks for the admin's username and password.

## Monthly cost

At most $3.84 in Ashburn (`iad`): $3.69 for the Machine if it never stops, and $0.15 for the volume. A Machine that is stopped costs nothing for its CPU and memory, so light use costs less.

## First sign-in

1. Open the app's URL and sign in with the admin username and password from the deploy.
2. Select **Add bookmark**, or install the browser extension from **Settings** > **Integrations**.
3. Sign-up is off. To add people, open the admin panel at `/admin` and select **Users**.

## Known limits

- **The admin settings count on the first start only.** If the user already exists, linkding doesn't change it. Change the password in **Settings** after that.
- **512 MB is the size.** At 256 MB the first sign-in took 21 seconds and the Machine stopped answering its health check. At 512 MB, 10 people at once loading the bookmark list for a minute had no errors, with 190 MB free.
- **The first visit after a stop takes a few seconds,** while the Machine starts.
- **One Machine only.** The data is in SQLite on one volume.
- **No HTML snapshots.** This image has no browser. The `-plus` image adds one, and needs more memory.
- **Not on a Sprite.** A Sprite's address is private, and the browser extension and the bookmarklet need a public one.
- Not tested: an upgrade, and the browser extension.

## Troubleshooting

- **Sign-in fails with "CSRF verification failed".** `LD_CSRF_TRUSTED_ORIGINS` in `[env]` doesn't match the address in the browser. Set it to `https://<app>.fly.dev`, or add your own domain after a comma.
- **The first sign-in hangs, and the health check fails.** The Machine has 256 MB. Keep 512 MB.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 46 s |

The admin signed in with the username and password from the launch, and a wrong password was refused. A bookmark survived a restart and a redeploy.

The logo is [`assets/logo.svg`](https://github.com/sissbruecker/linkding/blob/24b5ad6cc9bde497b5d1b1e86aed5a2fb7d25c2f/assets/logo.svg) from the linkding repo.
