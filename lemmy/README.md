# Lemmy

[Lemmy](https://join-lemmy.org) is a forum and link site that you run yourself: communities, posts, votes and threaded comments, connected to other servers through the fediverse. This template runs Lemmy 0.19.22 from the official images.

## What it creates

- **One Machine:** `shared-cpu-2x` with 1 GB, always on, with five containers: `lemmy` (the server), `lemmy-ui` (the website), `pictrs` (images), `postgres` (the database) and `nginx`. Only nginx takes requests from outside. The others listen on `127.0.0.1`.
- **One volume:** 5 GB at `/var/lib/postgresql`, for the database (`data` in it) and the images (`pictrs`). It grows by 5 GB each time it is 80% full, up to 100 GB. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two generated secrets:** `POSTGRES_PASSWORD`, for the database, and `PICTRS_API_KEY`, which lets Lemmy delete images.
- **One secret for email,** `LEMMY_EMAIL`, empty until you connect a mail server.

nginx sends browsers to the website, and apps and other servers to Lemmy, with the routes from Lemmy's own Docker setup. At each start it also writes Lemmy's settings file, `lemmy/config.hjson` on the volume, from this template and the secrets:

```hjson
{
  hostname: "${LEMMY_HOSTNAME}"
  bind: "127.0.0.1"
  database: {
    uri: "postgresql://lemmy:${POSTGRES_PASSWORD}@127.0.0.1:5432/lemmy"
    pool_size: 5
  }
  pictrs: {
    url: "http://127.0.0.1:8080/"
    api_key: "${PICTRS_API_KEY}"
  }
  ${LEMMY_EMAIL}
}
```

Both files are `files` entries of the `nginx` container in `containers.json`, in base64.

Destroying the app deletes the volume, with all posts and images.

## Monthly cost

About $8.14 in Ashburn (`iad`): $7.39 for the Machine and $0.75 for the volume. Outbound data is extra.

## First sign-in

1. **Decide on the address.** Names look like `@you@<app>.fly.dev` and `!books@<app>.fly.dev`, and Lemmy can't change that part later. For your own domain, follow [Your own domain](#your-own-domain) before you make an account.
2. Open `https://<app>.fly.dev/setup` right away. The first person there becomes the admin.
3. Pick a username and a password. The email address is optional.
4. Name the site and choose **Create**. Leave **Registration Mode** on **Require registration application**. New people then answer a question and wait for you. Their answers are behind the clipboard at the top of the page. **Close Registration** keeps everyone out.
5. Choose **Create Community**, and make the first post.

To read a community on another server, search for its full name, such as `!technology@lemmy.world`, open it and choose **Subscribe**.

## Your own domain

Do this before you make the first account.

1. Run `fly certs add <domain> -a <app>` and add the DNS records that it shows.
2. After a dashboard launch, run `fly config save -a <app>` in an empty folder.
3. In `fly.toml`, change `LEMMY_HOSTNAME` and `LEMMY_UI_LEMMY_EXTERNAL_HOST` under `[env]` to `<domain>`, then run `fly deploy`.

## Email

Lemmy works without email, but then nobody gets a link to reset a password. To send email, put your mail server's settings in one secret, and the app restarts with them:

```sh
fly secrets set -a <app> LEMMY_EMAIL='email: {
  smtp_server: "smtp.example.com:587"
  smtp_login: "<login>"
  smtp_password: "<password>"
  smtp_from_address: "lemmy@example.com"
  tls_type: "starttls"
}'
```

For a server on port 465, `tls_type` is `"tls"`. A mistake in this text stops Lemmy until you set it again. `fly logs -a <app>` then says `Failed to load settings file`, with the line. To turn email off, run `fly secrets set -a <app> LEMMY_EMAIL=""`.

## Known limits

- **The address is fixed.** Other servers know every person, community and post by it.
- **Keep `POSTGRES_PASSWORD` as it is.** Postgres reads it at the first start only, so with a new value Lemmy can't connect.
- **Memory sets the number of database connections.** The Reports page alone takes up to 180 MB in Postgres for a moment. Add memory before you raise `pool_size`.
- **The size fits a small community.** With 24 visitors reading and searching without a pause, and an admin on the Reports page, no request failed, most answers took about 0.24 seconds, and 259 MB of memory stayed free.
- **Subscriptions fill the volume.** Lemmy saves the posts and comments of each community that someone here follows, and small previews of linked pages.
- **Posts reach other servers in up to half a minute.** Lemmy looks for new ones to send every 30 seconds.
- **One Machine only.** The database is on its volume. A deploy or a restart stops Lemmy for about 10 seconds.
- Not tested: a certificate for a custom domain, email with `starttls`, servers that run other software than Lemmy, phone apps, and an upgrade to a new version.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, with the containers in its `machine_config` line, and the commands below read it.
- **Back up before an update:** run `fly volumes snapshots create <volume id>` (`fly volumes list -a <app>` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Your own copy of the database:** run `fly ssh console -a <app> --container postgres -C "pg_dump -U lemmy -Fc -f /var/lib/postgresql/lemmy.dump lemmy"`, then `fly ssh sftp get -a <app> --container postgres /var/lib/postgresql/lemmy.dump`. The keys that prove your accounts to other servers are in it, so a server without its database can't come back under the same address.
- **Your own copy of the images:** run `fly ssh sftp get -a <app> --container postgres -R /var/lib/postgresql/pictrs pictrs`.
- **Update:** read the [release notes](https://github.com/LemmyNet/lemmy/releases) first. Give `lemmy` and `lemmy-ui` the same version: change the version and its `@sha256` digest in the `image` line of `fly.toml`, and in the `lemmy-ui` container in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Then run `fly deploy`. A new tag with the old digest deploys the old version. Lemmy changes its database at the first start.
- **Stay on Postgres 17.** A new major version of Postgres can't read the old files. Smaller updates, such as 17.13, are fine.
- **More memory:** change `memory` in `fly.toml`, then run `fly deploy`.

## Troubleshooting

- **A subscription stays on Subscribe Pending.** Two servers that have just met lose their first messages to each other. Unsubscribe, wait two minutes, and subscribe again. With a server that has never heard of yours, it can take two tries.
- **A community from another server is empty.** Lemmy fetches its newest posts only. New ones arrive after you subscribe.
- **You lost the admin password.** Run this with your username and a new password:

  ```sh
  fly ssh console -a <app> --container postgres -C "psql -U lemmy -c \"update local_user set password_encrypted = crypt('<new password>', gen_salt('bf', 12)) from person where person.id = local_user.person_id and person.local and person.name = '<username>'\""
  ```

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 42 s |

Tested with two Lemmy servers: a person on one subscribed to a community on the other, and a post with a picture, a comment, votes and a delete each went across in 30 seconds or less. A new person's application waited for the admin. After a restart and a deploy, the posts and a picture were the same, and Postgres had shut down cleanly. When one Postgres process was killed, Lemmy went on without a failed request. A copy of the database was restored on a computer. After the one email command, a password reset link arrived through a mail server that asks for a password, on port 465 with TLS and on port 587 without it, and the link worked.

The logo is [`favicon.svg`](https://github.com/LemmyNet/lemmy-ui/blob/0.19.22/src/assets/icons/favicon.svg) from the lemmy-ui repository. It is by Andy Cuccaro, under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.
