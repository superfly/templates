# PsiTransfer

[PsiTransfer](https://github.com/psi-4ward/psitransfer) sends big files by link, like WeTransfer. You drop files in a browser, choose how long they stay, and share the download link. Uploads resume after a lost connection. This template runs the official image, v2.4.8, with uploads behind a password.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts on the next visit.
- **One volume:** 3 GB at `/data`, for the uploaded files. Destroying the app deletes it.
- **Two secrets:** the upload password, which you can type or leave to be generated, and a generated password for the admin page.

## Monthly cost

At most $2.64 in Ashburn (`iad`): $2.19 for the Machine if it runs all month, and $0.45 for the volume. While it is stopped, you pay only for the volume and for the Machine's own disk, about $0.48 a month together ([Fly.io prices](https://docs.fly.io/about/pricing)), so light use costs well under the full price. Each extra GB of files is $0.15. Outbound data is extra.

## First sign-in

PsiTransfer has no accounts.

1. Open `https://<app>.fly.dev`, enter the upload password, and drop a file. Share the link it gives you. A download needs only the link, plus a password if you set one on the upload.
2. To see every upload, open `https://<app>.fly.dev/admin` and enter the admin password. Read it later with `fly ssh console -a <app> -C "printenv PSITRANSFER_ADMIN_PASS"`.

## Known limits

- **Without the upload password, anyone could store files on your app.** The template always sets one. To change it: `fly secrets set PSITRANSFER_UPLOAD_PASS=<new> -a <app>`.
- **Files expire.** Each upload stays for the time chosen at upload (one week by default), and every file is deleted after 75 days at most.
- **The first visit after a quiet spell takes about 6 seconds,** while the Machine starts.
- **256 MB is the size.** It served 10 clients downloading a 5 MB file for a minute, 622 downloads and none failed, with 115 MB free.
- **One Machine only.** The files are on one volume.
- **The volume holds the files.** For bigger transfers, extend it: `fly volumes extend <volume id> -s <GB> -a <app>`.
- Not tested: uploads of several GB.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up:** open the app so the Machine runs, then run `fly ssh sftp get -R /data/files`. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Make the backup first.
- **Limit the size:** add `PSITRANSFER_MAX_FILE_SIZE = "2000000000"`, in bytes, to `[env]` in `fly.toml` and deploy. `PSITRANSFER_MAX_BUCKET_SIZE` limits a whole upload.
- **Delete an upload early:** the admin page only lists uploads. Copy the upload's SID from there and run `fly ssh console -C "rm -r /data/files/<SID>"`. The files are gone at once, but the link shows their names until the Machine restarts.
- **Delete expired files on time:** PsiTransfer looks for them once a minute, but only while the Machine runs. If a visit to an expired link starts the Machine, the file still downloads for about a minute. To avoid that, set `auto_stop_machines` to `"off"` in `fly.toml` and deploy. A one-time file that nobody downloads goes after 75 days.
- **The upload password:** make it long, because PsiTransfer doesn't limit guesses.
- **A download password** hides only the page that lists the files. A direct link to a file works without it.

## Troubleshooting

- **The Machine exits at start with `EACCES` on `/data/lost+found`.** PsiTransfer reads every folder in its upload folder, and the volume's root holds `lost+found`. Keep `PSITRANSFER_UPLOAD_DIR = "/data/files"` in `fly.toml`.
- **The upload page asks for a password and refuses it.** The password is the `PSITRANSFER_UPLOAD_PASS` secret. Set a new one with `fly secrets set`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 22 s |

An upload with no password got 401 and a wrong one 403; the right one worked. The admin page refused a missing password and took the generated one. A 5 MB upload in a browser worked. A file survived a restart, a redeploy and an upgrade from v2.4.6.

The logo is the cloud icon in [`public/pug/upload.pug`](https://github.com/psi-4ward/psitransfer/blob/592737a09a68d9a4a8f529494adab3aba1d4cf37/public/pug/upload.pug), the only logo in the PsiTransfer repo besides a 16 px favicon.
