# T3 Code

[T3 Code](https://t3.codes) is a web app for coding agents. You start threads in a browser, and Claude Code, Codex or another agent runs them on the server: it reads and changes code, and runs commands. This template runs the official `t3` server, v0.1.17, on a Sprite.

This template is unofficial: it is not affiliated with, endorsed by or maintained by T3 Tools, Inc. It installs their official release unchanged. T3 Code and its logo are their trademarks.

## What it creates

- **One Sprite** at the default size. `sprite/setup.sh` downloads `t3` v0.1.17 from the T3 Code releases, checks its SHA-256, and starts `t3 serve` as the Sprite's `http` service, in `/home/sprite/work`, as the `sprite` user.
- `setup.sh` also runs `sudo t3 browser setup` once, which installs the fonts and libraries for the browser that agents and previews use.
- T3 Code keeps its data, threads and paired browsers in `~/.t3`.

The Sprite already has the `claude` and `codex` CLIs, so the template doesn't install them. You sign in to them from T3 Code.

The Sprite's address is private: only the organization's admins can open it, unless you run `fly sprites config update <name> -o <org> --url-auth sprite --private-access org_users`.

## Monthly cost

About 3 cents for each hour awake, and less than a cent a month asleep. It sleeps when nobody uses it. Claude, Codex or another model provider bills its own usage.

## First sign-in

T3 Code has no password. A one-time pairing link signs in one browser.

1. Make a link. On your computer:

   ```sh
   fly sprites exec -o <org> -s <sprite> -- t3 auth pairing create --ttl 1h --base-url <sprite url>
   ```

   `setup.sh` also prints a link at the end of each run. Each link works once, within an hour.
2. Open the `Pair URL` in your browser. T3 Code opens on its Welcome page.
3. Choose **Set up** next to Claude or Codex, and sign in. Then add a project from the `work` folder and start a thread.

Pair each new browser or device the same way. A browser that you don't use for 30 days must pair again. To see or revoke paired browsers, open **Settings → Sharing & access**, or run `t3 auth session list` in the Sprite.

## Known limits

- **The agents run commands on the Sprite** as `sprite`, which has passwordless `sudo`. Anyone with a pairing link, or a paired browser, can do the same, make more pairing links and use your agents' accounts. Treat a pairing link as a password.
- **The Sprite sleeps when nobody is connected.** Keep the tab open while an agent works. The test didn't check whether a running agent keeps it awake.
- **The T3 Code mobile app, the desktop app and `app.t3.codes` can't reach a private Sprite.** They need an address that answers without a Fly.io sign-in. T3 Connect (`t3 connect`) is one way. This template doesn't set it up, and it wasn't tested.
- **Each start of the server writes a short-lived pairing link to the service log**, `/.sprite/logs/services/http.log`: two for each run of `setup.sh`, and one for each restart. `sprite-env services restart http` prints it too. Each expires after 5 minutes.
- **T3 Code sends pseudonymous usage data.** To turn it off, add `--env DO_NOT_TRACK=1` to `sprite-env services create` in `setup.sh` and run it again. The [telemetry page](https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/docs/user/telemetry.md) lists what it sends.
- Not tested: a real agent answer (the test signed in to no provider), a browser sign-in through the private URL with a Fly.io sign-in, `arm64`, T3 Connect, the mobile app, and an upgrade.

## Update and back up

- **Before an update,** run `fly sprites checkpoint create -o <org> -s <sprite>`. It saves the whole disk. `fly sprites checkpoint list -o <org> -s <sprite>` shows its ID, and `fly sprites restore -o <org> -s <sprite> <id>` goes back to it.
- **Update:** copy the setup script from this page into the Sprite as `setup.sh` (`fly sprites console -o <org> -s <sprite>` opens a shell), then run `VERSION=<version> bash setup.sh`. Without `VERSION`, it installs the version in the script. It keeps your threads, projects and paired browsers.
- **Back up:** push your branches to Git. Projects are in `~/work`, and threads are in `~/.t3`. To copy a folder to your computer, run `fly sprites file pull -o <org> -s <sprite> -r work ./t3-work`.

## Troubleshooting

- **The pairing page says the link is invalid.** It was used already or is over an hour old. Make a new one.
- **`t3: command not found` in `fly sprites exec`.** Use the full path, `/home/sprite/.local/bin/t3`.
- **The page doesn't load.** Read the log in the Sprite: `/.sprite/logs/services/http.log`.

## Last tested

| Target | Date | flyctl | Region | Time to healthy |
|---|---|---|---|---|
| Sprite (Sprites 2) | Dec 30, 2026 | v0.5.44 | chosen by Sprites | 29 s, 4 s of it to create |
| Sprite (Sprites 1) | Dec 24, 2026 | v0.5.38 | chosen by Sprites | 71 s, of which `setup.sh` took 60 s |

The link from the first step signed in once and was refused a second time. Without a Fly.io sign-in, the Sprite's URL sent every request to the sign-in page. The session and a file in `work` stayed after a service restart and after a second run of `setup.sh`, which took 21 s. The `--url-auth sprite --private-access org_users` command changed the access, and the same command with `admins` set it back.

An earlier test on Dec 21, on Sprites 2 through the Fly.io MCP server, signed in headless Chrome through the Sprite's public URL, and the app's WebSocket connected over `wss://`. The Sprite slept when idle and woke on a request in about 3 seconds.

The logo is [`assets/prod/logo.svg`](https://github.com/pingdotgg/t3code/blob/7d83e0cad934e53da313b1e4e410695d9706669d/assets/prod/logo.svg) from the T3 Code repo.
