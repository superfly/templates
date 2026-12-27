# Passbolt

[Passbolt](https://www.passbolt.com) is an open source password manager for teams. Each person has their own key, and each password is encrypted for the people who may see it. This template runs Passbolt Community Edition 5.19.0 and its own MariaDB 10.11 database, as two containers in one Machine.

Passbolt and the Passbolt logo are registered trademarks of Passbolt S.A. This template is not affiliated with Passbolt S.A.

## What it creates

- **One Machine:** `shared-cpu-2x` with 1 GB and 512 MB of swap, always on.
- **One volume:** 3 GB at `/etc/passbolt/jwt`, for the database (`mysql`), the server's OpenPGP key and the keys for the phone apps. Passbolt makes the keys on its first start. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Three generated secrets:** `DB_PASSWORD`, `DB_ROOT_PASSWORD` and `SECURITY_SALT`. A fourth one, `LOG_ERROR_URL`, isn't a password: it sends Passbolt's errors to `fly logs`.

MariaDB listens only inside the Machine. On the private network, other apps in your organization can reach Passbolt on port 8080, and also on port 4433: the same sign-in page over HTTPS, with a certificate that the image makes. Port 4433 isn't on the public address.

Destroying the app also destroys the volume.

## Monthly cost

About $7.84 in Ashburn (`iad`): $7.39 for the Machine and $0.45 for the volume. Outbound data is extra.

## First sign-in

1. Make your admin account, with your own email and name. The command needs [flyctl](https://docs.fly.io/flyctl/install) on your computer. It prints a link, which works for 10 days:

   ```
   fly ssh console -a <app> --container passbolt -C "/usr/share/php/passbolt/bin/cake passbolt register_user -r admin -u you@example.com -f First -l Last"
   ```

2. Open the link. Passbolt asks you to add its [browser extension](https://www.passbolt.com/downloads), which it needs.
3. Choose a passphrase, and save the recovery kit that Passbolt downloads. You need both to sign in on another device. **Nobody can reset a lost passphrase or a lost recovery kit.**

If you will use your own domain, set it up now, before you add people. See **Your own domain** below.

## Add your team

Passbolt sends each new person a link by email, so set up email first: open **Organisation Settings > Email Server**, enter your mail server, and choose **Send test email**. Then add people under **Users & Groups**.

**Without email, a person that you add in the app gets no link,** and Passbolt doesn't show it to you. Until email works, add people with the command, and send each one their link yourself:

```
fly ssh console -a <app> --container passbolt -C "/usr/share/php/passbolt/bin/cake passbolt register_user -r user -u bob@example.com -f Bob -l Reed"
```

An invitation that waits in the queue goes out after you save the email settings.

## Known limits

- **One Machine only.** A deploy or a restart stops Passbolt for about 10 seconds, and people sign in again after it.
- **Sign-up is closed.** Only an admin can add people. To let your company's email domain in, use **Organisation Settings > Self Registration**.
- **Single sign-on, LDAP, tags and the activity log** are in Passbolt's paid editions. The settings menu shows them with a star.
- **Never change `DB_PASSWORD` or `DB_ROOT_PASSWORD`.** MariaDB reads them on its first start only, so a new one locks Passbolt out.
- **1 GB is enough for a team.** Fifteen visitors who loaded pages without a pause got no errors, with more than half of the memory free.
- Not tested: the phone and desktop apps, two-factor sign-in, a real mail provider, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up:** make a copy of the database, then copy it off with the server's two key files. You need all three. The passwords in the copy stay encrypted for their owners. Remove `passbolt.sql` from the volume afterward.

  ```
  fly ssh console -a <app> --container mariadb -C "sh -c 'mariadb-dump -u passbolt -p\"\$MARIADB_PASSWORD\" passbolt > /etc/passbolt/jwt/passbolt.sql'"
  fly ssh sftp get /etc/passbolt/jwt/passbolt.sql -a <app>
  fly ssh sftp get /etc/passbolt/jwt/serverkey.asc -a <app>
  fly ssh sftp get /etc/passbolt/jwt/serverkey_private.asc -a <app>
  ```

- **Restore:** remove the old key files from `/etc/passbolt/jwt`, and put the three files there with `fly ssh sftp put`. Load the database, then restart with `fly machine restart <machine id> -a <app>` (`fly machine list -a <app>` shows the ID). Keep the same address, because each browser extension knows its server by it.

  ```
  fly ssh console -a <app> --container mariadb -C "sh -c 'mariadb -u passbolt -p\"\$MARIADB_PASSWORD\" passbolt < /etc/passbolt/jwt/passbolt.sql'"
  ```

- **Update:** back up first. Change the version and its `@sha256` digest on the `image` line in `fly.toml`, and keep the tag's `-ce-openshift` ending. For `mariadb`, change them in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Then run `fly deploy`. Passbolt updates its database when it starts. A new tag with the old digest deploys the old version.
- **Your own domain:** run `fly certs add <domain> -a <app>` and point its DNS at the app. Set `APP_FULL_BASE_URL` under `[env]` in `fly.toml` to `https://<domain>`, and run `fly deploy`. People who already use the old address need a recovery link and their recovery kit.

## Troubleshooting

- **Someone has a new computer.** They open Passbolt there and ask for a recovery email. Without email, this prints the link. They also need their recovery kit and passphrase.

  ```
  fly ssh console -a <app> --container passbolt -C "/usr/share/php/passbolt/bin/cake passbolt recover_user -c -u bob@example.com"
  ```

- **`cake passbolt healthcheck` shows FAIL lines about the server key.** A new shell doesn't have the settings that Passbolt makes at its start. This form loads them first:

  ```
  fly ssh console -a <app> --container passbolt -C "bash -c '. /etc/environment 2>/dev/null; /usr/share/php/passbolt/bin/cake passbolt healthcheck'"
  ```

- **Every page asks for the browser extension.** Add it, then reload the page.
- **Passbolt can't find its key after a change to `containers.json`.** The `passbolt` container must keep `"user": "33:0"`. Group 0 owns the volume, and Passbolt needs it to open its keys.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 31 s |

Tested with Passbolt's own browser extension: the admin's setup, a second person added by command, a shared password that the second person could read, and an invitation through a test mail server. The keys and the passwords survived a restart and a deploy. After the database and the keys were deleted, the backup brought both back. Passbolt's own health check found no errors. With the database stopped, Passbolt's errors showed in `fly logs`.

The image is Passbolt's official one for OpenShift. It is the one that can keep its keys on a Fly.io volume.

The logo is [`icon-without-badge.svg`](https://github.com/passbolt/passbolt_styleguide/blob/5658f0f842a75445756b3a501c964c1bf1d17ff5/src/img/logo/icon-without-badge.svg) from Passbolt's style guide.
