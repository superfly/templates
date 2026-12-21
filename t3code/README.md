# T3 Code

[T3 Code](https://t3.codes) is a web app for coding agents. You start threads in a browser, and Claude Code, Codex or another agent runs them on the server: it reads and changes code, and runs commands. This template runs the official `t3` server, v0.1.17, on a Sprite.

This template is not made or endorsed by T3 Tools, Inc. It installs their official release unchanged. T3 Code and its logo are their trademarks.

## What it creates

- **One Sprite** at the default size. `sprite/setup.sh` downloads `t3` v0.1.17 from the T3 Code releases, checks its SHA-256, and starts `t3 serve` as the Sprite's `http` service, in `/home/sprite/work`. It runs as the `sprite` user, never as root.
- `setup.sh` also runs `sudo t3 browser setup` once, which installs the fonts and libraries for the browser that agents and previews use.
- T3 Code keeps its data, threads and paired browsers in `~/.t3`.

The Sprite already has the `claude` and `codex` CLIs, so the template doesn't install them. You sign in to them from T3 Code.

The Sprite's address is private: only the organization's admins can open it, unless you run `fly sprites config update <name> --private-access org_users`.

## Monthly cost

About 3 cents for each hour awake, and less than a cent a month asleep. It sleeps when nobody uses it. Claude, Codex or another model provider bills its own usage.

## First sign-in

T3 Code has no password. A one-time pairing link signs in one browser.

1. Make a link. On your computer:

   ```sh
   fly sprites exec -s <sprite> -- t3 auth pairing create --ttl 1h --base-url <sprite url>
   ```

   `setup.sh` also prints a link at the end of its first run. Each link works once, within an hour.
2. Open the `Pair URL` in your browser. T3 Code opens on its Welcome page.
3. Choose **Set up** next to Claude or Codex, and sign in. Then add a project from the `work` folder and start a thread.

Pair each new browser or device the same way. A browser that you don't use for 30 days must pair again. To see or revoke paired browsers, open **Settings → Sharing & access**, or run `t3 auth session list` in the Sprite.

## Known limits

- **The agents run commands on the Sprite.** Anyone with a pairing link, or a paired browser, can do the same and use your agents' accounts. Treat a pairing link as a password.
- **The Sprite sleeps when nobody is connected.** Keep the tab open while an agent works. The test didn't check whether a running agent keeps it awake.
- **The T3 Code mobile app, the desktop app and `app.t3.codes` can't reach a private Sprite.** They need an address that answers without a Fly.io sign-in. T3 Connect (`t3 connect`) is one way. This template doesn't set it up, and it wasn't tested.
- **Each start of the server writes a short-lived pairing link to the service log**, `/.sprite/logs/services/http.log`. It expires after 5 minutes.
- **T3 Code sends pseudonymous usage data.** To turn it off, add `--env DO_NOT_TRACK=1` to `sprite-env services create` in `setup.sh` and run it again. The [telemetry page](https://github.com/pingdotgg/t3code/blob/ac042a2c86e9744c5b1122f5c6742488b7a54e1e/docs/user/telemetry.md) lists what it sends.
- Not tested: a real agent answer (the test signed in to no provider), T3 Connect, the mobile app, and an upgrade.

## Troubleshooting

- **The pairing page says the link is invalid.** It was used already or is over an hour old. Make a new one.
- **`t3: command not found` in `fly sprites exec`.** Use the full path, `/home/sprite/.local/bin/t3`.
- **The page doesn't load.** Read the log in the Sprite: `/.sprite/logs/services/http.log`.

## Last tested

| Target | Date | flyctl | Time to healthy |
|---|---|---|---|
| Sprite (Sprites 2) | Dec 21, 2026 | Fly.io MCP, not flyctl | 10 s |

A pairing link signed in headless Chrome through the Sprite's public URL, and the app's WebSocket connected over `wss://`. The same link was refused a second time. The browser stayed signed in, and a project stayed, after a service restart and after a second run of the setup script. The Sprite slept when idle and woke on a request in about 3 seconds.

The logo is [`assets/prod/logo.svg`](https://github.com/pingdotgg/t3code/blob/ac042a2c86e9744c5b1122f5c6742488b7a54e1e/assets/prod/logo.svg) from the T3 Code repo.
