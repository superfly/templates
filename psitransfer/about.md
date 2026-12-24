PsiTransfer sends files by link, like WeTransfer, from a server of your own. You drop files in a browser, choose how long they stay, and share one download link. The person who gets it needs no account. It is made for files too big for email, and is open source under a BSD license.

## What you can do with PsiTransfer

- Send many files behind one link. The recipient takes one file, or all of them as a zip or tar.gz.
- Let files expire after a time you choose, from 1 hour to 8 weeks.
- Make a one-time upload: PsiTransfer deletes each file after its first download.
- Give a client the upload password, so they can send you files the same way.

## Hosting PsiTransfer on Fly.io

PsiTransfer is one Node.js process with no accounts and no database. It keeps each file in one folder, next to a small text file with its name and expiry setting. Without an upload password, anyone who opens the page can upload. A download needs only the link, unless the sender sets a password.

This template runs PsiTransfer on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the files. Uploads need a password, which you choose at launch. The launch generates another one for the admin page.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it. Open the app before you run `fly ssh`, which needs a running Machine.

1. Enter the upload password on the app's page and send a test file.
2. Open `/admin` to see each upload with its size, expiry and last download. `fly ssh console -C "printenv PSITRANSFER_ADMIN_PASS"` prints its password.
3. To change the upload password, run `fly secrets set PSITRANSFER_UPLOAD_PASS=<new password>`. Make it long: PsiTransfer doesn't limit guesses.
4. To make the Volume bigger, run `fly volumes extend <volume id> -s <size in GB>` (`fly volumes list` shows the ID). A Volume can't shrink.
5. To back up the uploads, run `fly ssh sftp get -R /data/files`. Fly.io also snapshots the Volume every day and keeps each snapshot for 5 days, so a deleted file can stay in one that long.
6. To update, do step 5 first. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run PsiTransfer on Fly.io

- **A link works when your laptop is closed.** The next visit starts the Machine.
- **Between transfers, you pay only for storage.** A stopped Machine isn't billed for CPU or memory.
- **Files travel over HTTPS and rest on an encrypted disk.** PsiTransfer doesn't encrypt files itself. The Volume does, at rest.

## Questions

### How big can a file be?

By default, only the free space on the Volume limits it. To limit each file, add a size in bytes to `[env]` in `fly.toml`, such as `PSITRANSFER_MAX_FILE_SIZE = "2000000000"`, and deploy. `PSITRANSFER_MAX_BUCKET_SIZE` limits a whole upload.

### Does a download password encrypt the files?

No. It hides the page that lists them. A direct link to a file works without the password, and anyone who can open a shell on the server can read the files. Encrypt sensitive files before you upload them.

### When are expired files deleted?

PsiTransfer looks for them once a minute, but only while the Machine runs. If a visit to an expired link starts the Machine, the file still downloads for about a minute. To delete on time, set `auto_stop_machines` to `off` in `fly.toml` and deploy. A one-time file that nobody downloads goes after 75 days.

### Can I delete an upload early?

Not from the admin page, which only lists uploads. Copy the upload's SID from there and run `fly ssh console -C "rm -r /data/files/<SID>"`. The files are gone at once, but the link shows their names until the Machine restarts.

### Does an upload resume after a lost connection?

Yes, while the page stays open. If you close or reload it, the upload starts again.

## Links

- [PsiTransfer source on GitHub](https://github.com/psi-4ward/psitransfer)
- [PsiTransfer docs](https://github.com/psi-4ward/psitransfer/tree/master/docs)
- [PsiTransfer settings and their defaults](https://github.com/psi-4ward/psitransfer/blob/master/config.js)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
- [Manage a Volume](https://docs.fly.io/volumes/volume-manage)
