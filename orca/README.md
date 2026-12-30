# Orca

[Orca](https://orca.dev) is an IDE for coding agents. Each agent works in its own Git worktree and terminal, and you watch and steer them side by side. This template installs Orca's Linux desktop package, v1.4.316, on a Sprite and runs `orca-ide serve`, so you use Orca's browser client at the Sprite's URL.

## What it creates

- **One Sprite** at the default size. `sprite/setup.sh` downloads `orca-ide_1.4.316_amd64.deb` (or `arm64`) from the Orca releases, checks its SHA-512, and installs it with `apt`. It then starts `orca-ide serve` as the Sprite's `http` service, in `/home/sprite/work`, as the `sprite` user, which has `sudo`.
- The package, not Orca's smaller `orca-server-linux` tarball, because only the package has the browser client. `apt` also installs about 180 packages that Orca's desktop app needs, such as GTK, X11 and Xvfb. Orca uses them to run its app under Xvfb for browser panes.
- Orca keeps its data, projects and paired browsers in `~/.orca-data` (`ORCA_USER_DATA_PATH`). `~/.local/bin/orca-ide` sets it for every `orca-ide` command on the Sprite.

The Sprite already has the `claude`, `codex` and `gemini` CLIs.

The Sprite's address is private: only the organization's admins can open it, unless you run `fly sprites config update <name> -o <org> --url-auth sprite --private-access org_users`.

## Monthly cost

About 3 cents for each hour awake while Orca idles, more while an agent works, and about 3 cents a month asleep: Orca and its packages take about 1.6 GB of disk. It sleeps when nobody uses it. Claude, Codex or another model provider bills its own usage.

## First sign-in

Orca has no password. A one-time pairing link signs in one browser.

1. Make a link. On your computer:

   ```sh
   fly sprites exec -o <org> -s <sprite> -- orca-ide pair --address wss://<sprite host>
   ```

   The host is the Sprite's URL without `https://`. Without `--address`, `orca-ide pair` makes no link, because Orca listens only inside the Sprite.
2. Open the link under **Or open it in a browser**. It opens `<sprite url>/web-index.html` and pairs. If Fly.io asks you to sign in first, open the link again after you sign in: the sign-in drops the part of the link that pairs. Later, open that address with no link: the browser stays paired.
3. Choose **Add project**, and add a folder or clone a repository into `work`.
4. Open a terminal in Orca and sign in to your agent: run `claude` or `codex`. Orca's **Add account** works only in the desktop app.

A link works once, and stays valid until it is used, Orca restarts, or you run `orca-ide pair --rotate`. Pair each browser with its own link. The other `orca://` link pairs Orca's desktop app (Settings → Remote Orca Servers → Add Server). To see or remove paired devices, run `orca-ide pair devices` and `orca-ide pair revoke <id>` in the Sprite.

## Known limits

- **The agents run commands on the Sprite.** Anyone with a pairing link, or a paired browser, can do the same: use your agents' accounts, become root with `sudo`, and make new pairing links.
- **The Sprite sleeps when nobody is connected.** Agents and Orca's automations pause while it sleeps, and go on when it wakes. Keep the tab open while an agent works.
- **The browser client has less than the desktop app:** no browser tabs, no plugins, no SSH targets, no file downloads. A desktop app paired to this server has them.
- **A new link is needed for each browser.** A browser that pairs with a used link sees "Orca refused this browser".
- Not tested: a real agent session (the test signed in to no agent), the desktop app and Orca Mobile against this server, the browser panes under Xvfb, `arm64`, an upgrade, a launch from the Fly.io dashboard, and a browser that signs in to Fly.io on the private URL.

## Update and back up

- **Before an update,** run `fly sprites checkpoint create -o <org> -s <sprite>`. It saves the whole disk. `fly sprites checkpoint list -o <org> -s <sprite>` shows its ID, and `fly sprites restore -o <org> -s <sprite> <id>` goes back to it.
- **Update:** copy the setup script from this page into the Sprite as `setup.sh` (`fly sprites console -o <org> -s <sprite>` opens a shell), then run `VERSION=<version> bash setup.sh`. Without `VERSION`, it installs the version in the script. It keeps your projects and paired browsers, but the server restarts, so a pairing link that you haven't used stops working.
- **Back up:** push your branches to Git. Projects are in `~/work`, and Orca's own data is in `~/.orca-data`. To copy a folder to your computer, run `fly sprites file pull -o <org> -s <sprite> -r work ./orca-work`.

## Troubleshooting

- **"Orca refused this browser. Unauthorized."** The link was used, or Orca restarted after you made it. Make a new one. If you didn't open the link yourself, run `orca-ide pair devices` and revoke any device you don't know.
- **The page asks for a pairing URL.** The Fly.io sign-in dropped the part of the link that pairs. Open the link again.
- **`orca-ide serve` keeps restarting.** Read the log in the Sprite: `/.sprite/logs/services/http.log`. A server that fails 6 times in 15 minutes stops; run the setup script again.

## Last tested

| Target | Date | flyctl | Region | Time to healthy |
|---|---|---|---|---|
| Sprite (Sprites 2) | Dec 30, 2026 | v0.5.44 | chosen by Sprites | 4 s to create, then 66 s |
| Sprite (Sprites 1) | Dec 24, 2026 | v0.5.41 | chosen by Sprites | 152 s after the Sprite was created |

On Sprites 2, the web page opened. An update to 1.4.328, run in the Sprite without `PUBLIC_URL` as below, took 30 s and started a new process on 1.4.328 with the same pairing address. A second run took 11 s and started a new process.

With v0.5.41, a second run of the setup script with no inputs took 19 s and kept the address and `~/work`. The rest was tested with v0.5.38. On new Sprites, a visitor with no Fly.io sign-in was sent to the Sprites sign-in page, whose button drops the part of a link after `#`. With the URL public for a few minutes, a pairing link paired a browser, the same link was refused in a second browser, and a link made before a restart was refused after it. The paired browser reconnected after a restart and after a second run of the setup script, and `~/work` was kept. A second run repaired an install that stopped before its last step, and started a server that Orca had stopped after 6 failures. Only ports on 127.0.0.1 listened. The Sprite slept about 15 s after the last command and woke in 1 s. An earlier test on Dec 21, through the Fly.io MCP server, also added a project with `orca-ide repo add` and ran a command as `sprite` in a terminal that Orca started.

The logo is [`resources/icon.png`](https://github.com/stablyai/orca/blob/6523e5ee2db706264e3cd34210a9301a3ff432ea/resources/icon.png) from the Orca repo.
