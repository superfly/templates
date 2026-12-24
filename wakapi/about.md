Wakapi shows how long you code, by project, language, editor and computer. It is a self-hosted server that works with the editor plugins of WakaTime, a coding time tracker. It is open source under the MIT license, for developers who want to keep their coding history themselves.

## What you can do with Wakapi

- See which projects and languages took your week, in charts by day.
- Track time from VS Code, JetBrains IDEs, Vim and the other editors with a WakaTime plugin.
- Put a badge with your coding time in a GitHub README, once you allow public access to that data.
- Import your history from WakaTime, or send your activity to both at once.

## Hosting Wakapi on Fly.io

Wakapi is one Go program with a SQLite database. Editors send it activity all day with your API key. A password salt is mixed into every password, so changing it locks everyone out.

This template runs Wakapi on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database. The launch sets its address and generates the salt once, as a secret.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open `https://<app>.fly.dev/signup` and create your account right away. The first account is the admin.
2. Close sign-up with `fly secrets set WAKAPI_ALLOW_SIGNUP=false -a <app>`. To let someone in later, make an invite link in Wakapi's settings. It works once, for one day. Anyone with an account can make one, unless you set `WAKAPI_INVITE_CODES=false`.
3. Install the WakaTime plugin in your editor. In `~/.wakatime.cfg`, under `[settings]`, set `api_url = https://<app>.fly.dev/api` and `api_key` to the key from Wakapi's settings.
4. To back up, get `download_heartbeats.py` from Wakapi's repository, run `pip install requests tqdm`, then `python3 download_heartbeats.py --url https://<app>.fly.dev/api --api_key <key>`. It saves one account's activity as a CSV file, without settings. Loading it back needs `upload_heartbeats.py` and a higher `WAKAPI_HEARTBEAT_MAX_AGE`. The Volume's daily snapshots cover the whole database, kept for 5 days unless you raise it, up to 60.
5. An update changes the database and can't be undone. First run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run Wakapi on Fly.io

- **It is up whenever you code.** The Machine stays on, so activity arrives as you work, from every computer you use.
- **Your work history stays on your own disk.** File and project names can say a lot about a client. Here they are on a Volume encrypted at rest, and Wakapi keeps them with no time limit.

## Questions

### What does the plugin send from my editor?

File paths, project and branch names, libraries you import, the language, editor and operating system, your computer's name and time zone, line counts, cursor position and times. If you use AI tools, it also sends token counts, prompt lengths, session IDs and your plan's name. WakaTime says its plugins never send file contents. To hide file names, set `hide_file_names = true` in `~/.wakatime.cfg`.

### What happens when I work offline?

The plugin keeps your activity and sends it when you're online again, but Wakapi refuses activity more than 7 days old. After a longer trip, set `WAKAPI_HEARTBEAT_MAX_AGE = "720h"` under `[env]` in `fly.toml` and deploy before you reconnect.

### Why does sign-in say "Too Many Requests"?

Wakapi allows 10 sign-in attempts a minute and 5 sign-ups an hour, and here it counts all visitors together. Wait and try again.

### Can it email me reports or a password reset?

Only after you set up a mail server with Wakapi's `WAKAPI_MAIL_*` settings. Until then, a forgotten password can't be reset.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then set `WAKAPI_PUBLIC_URL` in `fly.toml` to the new address and deploy, so invite links use it. Editors can keep the old `api_url`.

## Links

- [Wakapi website](https://wakapi.dev)
- [Wakapi source on GitHub](https://github.com/muety/wakapi)
- [Download script for your activity](https://github.com/muety/wakapi/blob/master/scripts/download_heartbeats.py)
- [WakaTime plugins](https://wakatime.com/plugins)
- [What WakaTime plugins send](https://wakatime.com/faq)
- [Volume snapshots](https://docs.fly.io/volumes/snapshots)
