# Planka

[Planka](https://planka.app) is a kanban board for teams, with projects, boards, lists and cards that update live for everyone. This template runs the official image of the Community edition, version 2.3.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on. It has no volume.
- **One Managed Postgres cluster** on the Developer plan, for boards, cards and users.
- **One private Tigris bucket** for attachments, avatars and board backgrounds.
- **Two generated secrets:** `DEFAULT_ADMIN_PASSWORD` for the admin, and `SECRET_KEY`, which signs sessions.

Destroying the app leaves the Postgres cluster and the bucket, which keep costing money until you destroy them too.

## Monthly cost

About $7.69 in Ashburn (`iad`): $3.69 for the Machine and $4 for Postgres. Tigris is free up to 5 GB, then $0.02 per GB. Outbound data is extra.

## First sign-in

1. Save the password that the launch shows. You can read it again with `fly ssh console -a <app> -C "printenv DEFAULT_ADMIN_PASSWORD"`.
2. Open `https://<app>.fly.dev` and sign in with the admin email you gave, or as `admin`.
3. Accept the terms. Planka asks each person once. The text is Planka's own sample, and [you can replace it](https://docs.planka.cloud/docs/configuration/customizing-end-user-terms/).
4. Create a project and a board. Add people under **Administration > Users**. There is no sign-up page.

## License

The Community edition is under the [Planka Community License](https://github.com/plankanban/planka/blob/v2.3.1/LICENSES/PLANKA%20Community%20License%20EN.md), which is source-available. It allows personal use, use inside your own organization, and free access for non-profits. Selling Planka as a service, or using it to work with people outside your organization in a paid relationship, needs a commercial license. Planka's [license guide](https://github.com/plankanban/planka/blob/v2.3.1/LICENSES/PLANKA%20License%20Guide%20EN.md) has examples.

## Known limits

- **Change the admin's password with a secret,** not in Planka: `fly secrets set DEFAULT_ADMIN_PASSWORD=<new password> -a <app>`. Planka sets the admin from the app's settings at each start, and locks that user in its own pages.
- **No email.** Set Planka's SMTP settings to send notifications by email.
- **The layout for phones and tablets, calendar views and single sign-on are in Planka Pro,** not in this edition.
- **One Machine only.** A second one wouldn't get the first one's live updates.
- Not tested: a custom domain, email, notifications and the Trello import.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too. That covers the boards. The bucket's files have no backup.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Planka changes its database when the new version starts, and the old image doesn't undo that.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `BASE_URL` in `fly.toml` to the new address and deploy. Live updates only work at that address.

## Troubleshooting

- **The page loads, but nothing updates or saves.** You're on a different address than `BASE_URL`.
- **An attachment's link gives a 401.** Files need a signed-in browser. Send the card's link instead.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 1 min 30 s |

The admin signed in with the password from the launch, by username and by email, and a wrong password was refused. A new card showed up in an open browser without a reload. A project, a board, a moved card and an attachment in the bucket survived a restart and a redeploy, and the attachment was refused without a sign-in. 10 callers at once for 45 seconds gave no errors, with about 285 MB free. The same load with 256 MB left about 35 MB.

The logo is [`client/public/logo512.png`](https://github.com/plankanban/planka/blob/27219fd3635e695b2ec4e2a9d9ed6bec6560370f/client/public/logo512.png) from the Planka repo.
