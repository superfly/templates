# Apache Answer

[Apache Answer](https://answer.apache.org) is a question and answer site for a community or a team: questions, answers, votes, tags, reputation and badges, like a small Stack Overflow. This template runs the official image, version 2.0.3.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody visits and starts again on the next visit.
- **One volume:** 1 GB at `/data`, for the SQLite database, the settings and the uploaded files.

It asks for three values: the admin email, a contact email that visitors can see, and the admin password. Leave the password empty to get a generated one. The launch installs Answer with these values, so there is no setup page.

## Monthly cost

About $3.84 in Ashburn (`iad`) if it stays on: $3.69 for the Machine and $0.15 for the volume. While it is stopped, you pay only for the volume and for the Machine's own disk, about $0.17 a month together ([Fly.io prices](https://docs.fly.io/about/pricing)).

## First sign-in

1. Save the admin password from the deploy.
2. Open `https://<app>.fly.dev/users/login` and sign in with the admin email.
3. Open **Admin** to name the site, and to choose who can sign up.

## Known limits

- **New users can't post until they verify their email, and email is off.** Anyone can sign up, but Answer sends the verification email only after you add an SMTP server in **Admin > Advanced > SMTP**. Until then, change a new user's status to active in **Admin > Users**, or turn off sign-up in **Admin > Advanced > Login**.
- **512 MB is the smallest size.** At 256 MB the first start took more than 4 minutes and never finished installing.
- **One Machine only.** The data is in SQLite on one volume, so a second Machine would be a separate site.
- **The launch values are used once.** Answer reads the emails and the password only at the first start. Change them later in the site, not in the Fly.io secrets.
- **SQLite, not MySQL.** Answer's docs suggest SQLite for trying it out and MySQL for actual use, and it can't move a site from one to the other. For a large site, decide early.
- Not tested: email, plugins, an upgrade, and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** open the site to start the Machine, then run `sqlite3 /data/answer.db ".backup /data/backup.db"` in `fly ssh console`. Copy it off with `fly ssh sftp get /data/backup.db`, and the uploads with `fly ssh sftp get -R /data/uploads`. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Lost admin password:** open the site to start the Machine, then run `answer passwd -e <admin email>` in `fly ssh console`. Type a new password, then `y`.
- **Time zone:** it starts as Shanghai. Change it under **Admin > Appearance > Interface**.
- **Private site:** turn on **Login required** under **Admin > Advanced > Security**, and turn off **Allow new registrations** under **Admin > Advanced > Login**.
- **Sign-in with your own OAuth2 provider:** set up the plugin under **Admin > Plugins**. Anyone with an account at that provider can then join, even with sign-up closed, unless you fill in **Allowed email domains** under **Admin > Advanced > Login**.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then change **Site URL** under **Admin > Advanced > General**, or links in emails keep the old address.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 20 s |

The admin signed in with the launch password, and a wrong password was refused. A question posted by the admin stayed after a restart and a redeploy. A visitor with no account couldn't post, and a new sign-up couldn't post before verifying the email. At 512 MB, 10 visitors at once reading a question page for a minute got 1,344 pages with no errors, and 213 MB stayed free.

The logo is [`static/img/head-icon.png`](https://github.com/apache/answer-website/blob/d57e9771e425e59508e66257ce90a66829f14725/static/img/head-icon.png) from the Apache Answer website repo. Apache, Apache Answer and the Apache Answer logo are either registered trademarks or trademarks of the [Apache Software Foundation](https://www.apache.org) in the United States and/or other countries.
