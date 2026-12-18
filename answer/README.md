# Apache Answer

[Apache Answer](https://answer.apache.org) is a question and answer site for a community or a team: questions, answers, votes, tags, reputation and badges, like a small Stack Overflow. This template runs the official image, version 2.0.3.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody visits and starts again on the next visit.
- **One volume:** 1 GB at `/data`, for the SQLite database, the settings and the uploaded files.

It asks for three values: the admin email, a contact email that visitors can see, and the admin password. Leave the password empty to get a generated one. The launch installs Answer with these values, so there is no setup page.

## Monthly cost

About $3.84 in Ashburn (`iad`) if it stays on: $3.69 for the Machine and $0.15 for the volume. A stopped Machine costs only the volume.

## First sign-in

1. Save the admin password from the deploy.
2. Open `https://<app>.fly.dev/users/login` and sign in with the admin email.
3. Open **Admin** to name the site, and to choose who can sign up.

## Known limits

- **New users can't post until they verify their email, and email is off.** Anyone can sign up, but Answer sends the verification email only after you add an SMTP server in **Admin > Advanced > SMTP**. Until then, change a new user's status to active in **Admin > Users**, or turn off sign-up in **Admin > Advanced > Login**.
- **512 MB is the smallest size.** At 256 MB the first start took more than 4 minutes and never finished installing.
- **One Machine only.** The data is in SQLite on one volume, so a second Machine would be a separate site.
- **The launch values are used once.** Answer reads the emails and the password only at the first start. Change them later in the site, not in the Fly.io secrets.
- Not tested: email, plugins, an upgrade, and a custom domain.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 20 s |

The admin signed in with the launch password, and a wrong password was refused. A question posted by the admin stayed after a restart and a redeploy. A visitor with no account couldn't post, and a new sign-up couldn't post before verifying the email. At 512 MB, 10 visitors at once reading a question page for a minute got 1,344 pages with no errors, and 213 MB stayed free.

The logo is the mark from [`docs/img/logo.svg`](https://github.com/apache/answer/blob/6744295fa888e0621fc9f9a8ace04f1a4daf8554/docs/img/logo.svg) in the Answer repo, cropped to a square.
