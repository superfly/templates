# PsiTransfer

[PsiTransfer](https://github.com/psi-4ward/psitransfer) sends big files by link, like WeTransfer. You drop files in a browser, choose how long they stay, and share the download link. Uploads resume after a lost connection. This template runs the official image, v2.4.8, with uploads behind a password.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts on the next visit.
- **One volume:** 3 GB at `/data`, for the uploaded files. Destroying the app deletes it.
- **Two secrets:** the upload password, which you can type or leave to be generated, and a generated password for the admin page.

## Monthly cost

At most $2.64 in Ashburn (`iad`): $2.19 for the Machine if it runs all month, and $0.45 for the volume. A stopped Machine costs nothing, so light use costs well under that. Each extra GB of files is $0.15. Outbound data is extra.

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

## Troubleshooting

- **The Machine exits at start with `EACCES` on `/data/lost+found`.** PsiTransfer reads every folder in its upload folder, and the volume's root holds `lost+found`. Keep `PSITRANSFER_UPLOAD_DIR = "/data/files"` in `fly.toml`.
- **The upload page asks for a password and refuses it.** The password is the `PSITRANSFER_UPLOAD_PASS` secret. Set a new one with `fly secrets set`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 22 s |

An upload with no password got 401 and a wrong one 403; the right one worked. The admin page refused a missing password and took the generated one. A 5 MB upload in a browser worked. A file survived a restart, a redeploy and an upgrade from v2.4.6.

The logo is the cloud icon in [`public/pug/upload.pug`](https://github.com/psi-4ward/psitransfer/blob/592737a09a68d9a4a8f529494adab3aba1d4cf37/public/pug/upload.pug), the only logo in the PsiTransfer repo besides a 16 px favicon.
