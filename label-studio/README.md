# Label Studio

[Label Studio](https://labelstud.io) is a tool for labeling data: text, images, audio, video and time series. Teams use it to make training and test data for AI models, and to review a model's answers. This template runs the official image, version 1.23.2, with its data in SQLite.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 1 GB at `/label-studio/data`, for the SQLite database, the uploaded files and the exports. Fly.io takes a snapshot each day and keeps it for 5 days.

It asks for the admin's email and password. Sign-up without an invite link is off.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/user/login` and sign in with the admin email and password from the deploy.
2. Create a project, choose a labeling template, and import your data.
3. To add people, copy the invite link from the **Organization** page and send it to them. Without the link, sign-up is refused.

## Known limits

- **It is slow with many people at once.** The image runs Label Studio's built-in web server. 10 people saving labels at once got about 4 answers a second. 10 people at once loading 50 tasks each made the health check fail for a while, though every request got an answer.
- **512 MB is the size.** 10 people saving labels for a minute gave no errors, with about 185 MB free. 1 GB was no faster: the limit is the CPU, not the memory.
- **The admin from the launch is made on the first start only.** After that, change the password in Label Studio's account settings.
- **One Machine only.** The data is in SQLite on one volume.
- **Large files fill the volume.** Uploaded images, audio and video go on the 1 GB volume. Extend it with `fly volumes extend`, or connect cloud storage in the project's settings.
- Not tested: an upgrade, cloud storage, and machine learning backends.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** copy `/label-studio/data` off with `fly ssh sftp get -R /label-studio/data` when nobody is using the app. It holds the database, the uploaded files and the exports. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **A full volume:** `fly volumes extend <volume id> --size <GB>`. For large sets of images, audio or video, connect cloud storage in the project's settings instead.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, then set `LABEL_STUDIO_HOST` and `CSRF_TRUSTED_ORIGINS` in `fly.toml` to the new address and deploy.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 1 min 40 s |

The admin signed in with the email and password from the launch, a wrong password was refused, and a stranger's sign-up got 403. A project with 50 tasks survived a restart and a redeploy.

The logo is [`docs/themes/v2/source/images/favicon.svg`](https://github.com/HumanSignal/label-studio/blob/df96d79183156e556d91825d15fa7721f1145e1a/docs/themes/v2/source/images/favicon.svg) from the Label Studio repo, at 1.23.2.
