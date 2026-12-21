# Orca

[Orca](https://orca.dev) is an IDE for coding agents. Each agent works in its own Git worktree and terminal, and you watch and steer them side by side. This template installs Orca's Linux desktop package, v1.4.316, on a Sprite and runs `orca-ide serve`, so you use Orca's browser client at the Sprite's URL.

## What it creates

- **One Sprite** at the default size. `sprite/setup.sh` downloads `orca-ide_1.4.316_amd64.deb` (or `arm64`) from the Orca releases, checks its SHA-512, and installs it with `apt`. It then starts `orca-ide serve` as the Sprite's `http` service, in `/home/sprite/work`, as the `sprite` user, never as root.
- The package, not Orca's smaller `orca-server-linux` tarball, because only the package has the browser client. `apt` also installs about 180 packages that Orca's desktop app needs, such as GTK, X11 and Xvfb. Orca uses them to run its app under Xvfb for browser panes.
- Orca keeps its data, projects and paired browsers in `~/.orca-data` (`ORCA_USER_DATA_PATH`). `~/.local/bin/orca-ide` sets it for every `orca-ide` command on the Sprite.

The Sprite already has the `claude`, `codex` and `gemini` CLIs.

The Sprite's address is private: only the organization's admins can open it, unless you run `fly sprites config update <name> --private-access org_users`.

## Monthly cost

About 3 cents for each hour awake, and less than a cent a month asleep. It sleeps when nobody uses it. Claude, Codex or another model provider bills its own usage.

## First sign-in

Orca has no password. A one-time pairing link signs in one browser.

1. Make a link. On your computer:

   ```sh
   fly sprites exec -s <sprite> -- orca-ide pair --address wss://<sprite host>
   ```

   The host is the Sprite's URL without `https://`. Without `--address`, the link points at the Sprite's private network address, which no browser can reach.
2. Open the link under **Or open it in a browser**. It opens `<sprite url>/web-index.html` and pairs. Later, open that address with no link: the browser stays paired.
3. Choose **Add project**, and add a folder or clone a repository into `work`.
4. Open a terminal in Orca and sign in to your agent: run `claude` or `codex`. Orca's **Add account** works only in the desktop app.

A link works once, and stays valid until it is used or you run `orca-ide pair --rotate`. Pair each browser with its own link. The other `orca://` link pairs Orca's desktop app (Settings → Remote Orca Servers → Add Server). To see or remove paired devices, run `orca-ide pair devices` and `orca-ide pair revoke <id>` in the Sprite.

## Known limits

- **The agents run commands on the Sprite.** Anyone with a pairing link, or a paired browser, can do the same and use your agents' accounts.
- **The Sprite sleeps when nobody is connected.** Agents and Orca's automations pause while it sleeps, and go on when it wakes. Keep the tab open while an agent works.
- **The browser client has less than the desktop app:** no browser tabs, no plugins, no SSH targets, no file downloads. A desktop app paired to this server has them.
- **A new link is needed for each browser.** A browser that pairs with a used link sees "Orca refused this browser".
- Not tested: a real agent session (the test signed in to no agent), the desktop app and Orca Mobile against this server, the browser panes under Xvfb, `arm64`, and an upgrade.

## Troubleshooting

- **"Orca refused this browser. Unauthorized."** The link was used already. Make a new one.
- **The page loads, but never connects.** The link was made without `--address wss://<sprite host>`. Make a new one with it.
- **`orca-ide serve` keeps restarting.** Read the log in the Sprite: `/.sprite/logs/services/http.log`. A server that fails 6 times in 15 minutes stops; run the setup script again.

## Last tested

| Target | Date | flyctl | Time to healthy |
|---|---|---|---|
| Sprite (Sprites 2) | Dec 21, 2026 | Fly.io MCP, not flyctl | 41 s |

A pairing link opened the browser client in headless Chrome through the Sprite's public URL, and its WebSockets connected over `wss://`. The same link was refused a second time. A project added with `orca-ide repo add` showed in the sidebar, and a terminal that Orca started ran a command as `sprite`. The paired browser reconnected, with the project, after a service restart and after a second run of the setup script. The Sprite slept when idle and woke on a request in about 3 seconds, with the server and a terminal still running.

The logo is [`resources/icon.png`](https://github.com/stablyai/orca/blob/6523e5ee2db706264e3cd34210a9301a3ff432ea/resources/icon.png) from the Orca repo.
