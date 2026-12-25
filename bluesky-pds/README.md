# Bluesky PDS

[Bluesky PDS](https://atproto.com) is the server that holds a Bluesky account: its posts, pictures, follows and keys. PDS stands for Personal Data Server. With your own, you use Bluesky as usual, from an account that lives on your server. This template runs the official image, version 0.4.7001.

**You need a domain of your own for your handle.** The server itself works on its `fly.dev` address, but a handle such as `you.<app>.fly.dev` doesn't resolve, so Bluesky shows it as Invalid Handle until you change it to your domain.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on. Bluesky recommends this size for 1 to 20 people.
- **One volume:** 10 GB at `/pds`, for the accounts, posts, pictures and videos. Destroying the app destroys the volume and every account on it.
- **Three generated secrets:** `PDS_ADMIN_PASSWORD` for the admin commands, `PDS_JWT_SECRET` for sign-ins, and `PDS_PLC_ROTATION_KEY_K256_PRIVATE_KEY_HEX`, the key that controls the identity of each account.
- **Connections to Bluesky's services,** set in `fly.toml`: `plc.directory` is the public directory of accounts, `bsky.network` passes your posts to the network, `api.bsky.app` gives you feeds and search, and `mod.bsky.app` takes reports.

## Monthly cost

About $8.20 in Ashburn (`iad`): $6.70 for the Machine and $1.50 for the 10 GB volume. Each extra GB is $0.15. Outbound data is extra.

## First sign-in

1. Install [flyctl](https://docs.fly.io/flyctl/install) and get an invite code: `fly ssh console -a <app> -C "goat pds admin create-invites"`. Each code works once.
2. In [Bluesky](https://bsky.app), choose **Create account**, change the hosting provider to **Custom**, and enter `https://<app>.fly.dev` and the code. Choose any handle for now, 3 to 18 characters before the first dot.
3. In Bluesky, open **Settings > Account > Handle**, choose **I have my own domain**, and add the DNS record it shows. [Bluesky's guide](https://bsky.social/about/blog/4-28-2023-domain-handle-tutorial) has pictures.
4. Save the identity key in a password manager: `fly ssh console -a <app> -C "printenv PDS_PLC_ROTATION_KEY_K256_PRIVATE_KEY_HEX"`. Without it, you can't move the accounts if the server is lost.

On every other device, choose **Custom** and the same address when you sign in.

## Known limits

- **The address is permanent.** Each account's public record points to `https://<app>.fly.dev`. Changing `PDS_HOSTNAME` after the first account breaks the accounts on it until each record is changed too.
- **An account can't be fully erased.** Creating one writes an entry in the public directory, and other servers copy your posts.
- **Several people can share one domain,** as `ana.example.com` and `ben.example.com`, with one DNS record for each handle. Only names that work without a record of their own need `PDS_HOSTNAME` set to `example.com` before the first account, with DNS records and certificates for `example.com` and `*.example.com`. See [custom domains](https://docs.fly.io/networking/custom-domain).
- **No email until you add a mail server.** Bluesky can't confirm your address or send a password reset without it.
- **A restored snapshot is behind the network,** and new posts can then fail to show up. [Bluesky explains the repair](https://github.com/bluesky-social/pds#fixing-a-relay-desync), which needs `sqlite3`. The image doesn't include it.
- **Moving an existing account is risky.** Bluesky warns that a mistake can lock you out for good. Read [the migration guide](https://atproto.com/guides/account-migration) first, and try it with an account you can lose.
- **One Machine only.** The data is SQLite files on one volume.
- Not tested: the live Bluesky network, sign-up inside the Bluesky app, email, moving an account, and a custom domain for the server.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. The versions are on [the package page](https://github.com/bluesky-social/pds/pkgs/container/pds).
- **Back up:** `fly ssh sftp get -R /pds` copies the whole server to your computer, at a quiet moment, because it copies the files while they are in use. Fly.io also takes a snapshot every day and keeps each one for 5 days. Keep the identity key from the first sign-in with the copy.
- **More room:** `fly volumes extend <volume id> -s <size in GB>`. A Volume can grow but not shrink.
- **Add email:** `fly secrets set PDS_EMAIL_SMTP_URL="smtps://<user>:<password>@<server>:465/" PDS_EMAIL_FROM_ADDRESS="<address>" -a <app>`.
- **See the accounts:** `fly ssh console -a <app> -C "goat pds admin account list"`.
- **Reset a password:** `fly ssh console -a <app> -C "goat pds admin account reset-password <did>"` prints a new one. The list above shows each account's DID, which starts with `did:plc:`.

## Troubleshooting

- **Invalid Handle on your profile.** The handle is still the one under `fly.dev`, or the DNS record of your domain is missing. Check it with `dig TXT _atproto.<your domain>`.
- **"Not a supported handle domain" at sign-up.** A new account can't start with your own domain. Sign up with a name under the server's address, then change it.
- **Too many requests.** The limits are per visitor address. `PDS_TRUSTED_PROXIES` in `fly.toml` lists Fly.io's addresses, so that the server sees the visitor and not the proxy. Keep that line.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.38 | `iad` | 34 s |

The test used a private copy of the account directory and didn't connect to the Bluesky network, so no public account was made. An invite code worked once, and sign-up without one was refused. A post with a picture went in, came back, and showed up on the event stream that the network reads. A domain became a handle only after it named the account, checked with a file on the domain in place of the DNS record. The accounts and posts stayed after a restart, which took 16 seconds, and a redeploy. 2,000 requests from 10 clients worked, with 622 MB available. An upgrade from 0.4.5069 kept the account and the post in Docker, not on Fly.io.

The logo is [`bskyembed/assets/logo.svg`](https://github.com/bluesky-social/social-app/blob/1a0db34dc9761b17fb1e55f0efedaeef07a184f8/bskyembed/assets/logo.svg) from Bluesky's app repo.
