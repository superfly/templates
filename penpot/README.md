# Penpot

[Penpot](https://penpot.app) is an open source design and prototyping tool, like Figma, that runs in the browser. This template runs the official images, version 2.20.0, with their own database and file storage.

## What it creates

- **One Machine:** `shared-cpu-4x` with 4 GB, always on. It runs four containers: `frontend` for the web page, `backend` for the API, `exporter` for exports made on the server, and `valkey` for live updates. It holds no data.
- **A Managed Postgres cluster** on the Developer plan, for accounts, teams and designs. It has a backup each day, kept for 1 day.
- **A private Tigris bucket,** for images, fonts and thumbnails. Penpot reads them from the bucket and sends them to the visitor.
- **One generated secret:** `PENPOT_SECRET_KEY`, which protects sign-ins and invitation links. Keep the same key when you update.
- **An HTTPS address** for the app.

## Monthly cost

About $30.79 in Ashburn (`iad`): $26.79 for the Machine and $4.00 for Postgres. The files you store and outbound data are extra.

## First sign-in

1. Open `https://<app>.fly.dev/#/auth/register` and create your account. You are signed in right away, with no email to confirm.
2. **Close sign-up.** Until you do, anyone with the address can make an account. They can't see your files.

   ```
   fly secrets set PENPOT_FLAGS='disable-registration disable-email-verification disable-smtp disable-admin-console enable-prepl-server' -a <app>
   ```

3. **Invite your team:** name a team on the welcome screen, or later in the menu at the top left. Then open **Invitations** in that menu and invite people by email address. This copy sends no email, so use the copy button beside each name and send the link yourself. A new person can make an account with that link while sign-up is closed.

To make an account for someone, run this. It asks for an email address, a name and a password, and shows the password as you type:

```
fly ssh console -a <app> --container backend -C "python3 /opt/penpot/backend/manage.py create-profile"
```

## Optional settings

`PENPOT_FLAGS` is one list that turns features on and off. `fly secrets set` replaces the whole list, so keep the flags you still need. The [configuration page](https://help.penpot.app/technical-guide/configuration/) has all of them.

- **Email,** for invitations and password resets. Set the password and the flags, then the mail server. `fly machine list -a <app>` shows the machine ID.

  ```
  fly secrets set PENPOT_SMTP_PASSWORD=<password> PENPOT_FLAGS='enable-smtp disable-registration disable-email-verification disable-admin-console enable-prepl-server' -a <app>
  fly machine update <machine id> -a <app> --env PENPOT_SMTP_HOST=<host> --env PENPOT_SMTP_PORT=587 --env PENPOT_SMTP_TLS=true --env PENPOT_SMTP_USERNAME=<user> --env PENPOT_SMTP_DEFAULT_FROM=<address>
  ```

- **Sign-in with Google, GitHub, GitLab or your own provider:** the configuration page has the flags and values. Set the values with `fly machine update --env`, as for email. People in your Fly.io organization can read a value set this way.
- **Webhooks and API tokens:** add `enable-webhooks` and `enable-access-tokens` to `PENPOT_FLAGS`.
- **No welcome questions:** add `disable-onboarding` to `PENPOT_FLAGS`.

## Known limits

- **One Machine only.** A deploy, a restart or a new flag stops the app for about 45 seconds.
- **4 GB on four shared CPUs is the size.** With 3 GB, two exports on the server used all the memory and the app stopped answering. With two CPUs, those exports timed out.
- **Most exports run in the visitor's browser.** The server makes them only for someone who picks the older SVG view, and that takes 5 to 20 seconds.
- **Without email, nobody can reset their own password.** Set a new one with the command under Troubleshooting.
- **Left out:** the MCP server for AI agents and the admin console. Each one is another container.
- Not tested: email, single sign-on, plugins, a large team at the same time, and an upgrade.

## Update and back up

- **After a dashboard launch, change the app with `fly machine update`.** `fly deploy` also needs the template's `containers.json`, which isn't public yet, and `fly config save` doesn't write it. `fly machine list -a <app>` shows the machine ID. The commands below keep every setting they don't name.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished.
- **Update:** read the [update notes](https://help.penpot.app/technical-guide/getting-started/docker/#update-penpot), and go up in small steps. All three Penpot containers must have the same version, so run the three commands one after the other. Each one restarts the app, which takes about 35 seconds. Penpot updates its database when it starts.

  ```
  fly machine update <machine id> -a <app> --container exporter --image docker.io/penpotapp/exporter:<version>
  fly machine update <machine id> -a <app> --container backend --image docker.io/penpotapp/backend:<version>
  fly machine update <machine id> -a <app> --container frontend --image docker.io/penpotapp/frontend:<version>
  ```

- **Your own copy:** `fly mpg proxy <cluster id>` opens the database for `pg_dump`. The images are in the bucket, which `fly storage dashboard <bucket>` opens. A person can also download a file from its menu as `.penpot`.
- **Use a custom domain:** run `fly certs add <domain> -a <app>` and point its DNS at the app. Then run `fly machine update <machine id> -a <app> --env PENPOT_PUBLIC_URI=https://<domain>`.

## Troubleshooting

- **Someone lost their password.** Set a new one. The command asks for the email address and the new password:

  ```
  fly ssh console -a <app> --container backend -C "python3 /opt/penpot/backend/manage.py update-profile"
  ```

- **You can't sign in, or images don't load.** `PENPOT_PUBLIC_URI` must be the exact address in the browser, with `https://`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.38 | `iad` | 85 s |

A person signed up, made a file, drew a board and a rectangle, and added an image that loads from the private bucket. PNG, SVG and PDF exports worked in the browser, and PNG and PDF exports worked on the server, three times each. A second person joined the team with a copied invitation link while sign-up was closed, and a new account with no link was refused. The two account commands made an account and changed its password. The three update commands ran with the same version, and a setting from `--env` reached each container. The file and the image survived a restart and a redeploy.

The logo is [`favicon.svg`](https://github.com/penpot/penpot/blob/2.20.0/frontend/resources/images/favicon.svg) from Penpot's repo, on a white square.
