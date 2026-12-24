# code-server

[code-server](https://coder.com/docs/code-server) is VS Code in a browser, running on a server. It has the editor, the extensions and a terminal on that server. This template runs v4.151.0, on a Sprite or on a Machine.

## Which target

| | Sprite (recommended) | Machine |
|---|---|---|
| Good for | One person, on a full Linux computer | One person, from the official image |
| When nobody uses it | Sleeps, and wakes when you open the page | Stops, and starts again when you open the page |
| Address | Private: only the organization's admins can open it, unless you run `fly sprites config update <name> --url-auth sprite --private-access org_users` | Public, behind the password page |
| Size | The Sprite's default: 8 GB of memory | `shared-cpu-1x` with 1 GB |

## What it creates

- **Sprite:** one Sprite at the default size. `sprite/setup.sh` downloads the same version from the code-server releases and starts it as a service. Your files are in `/home/sprite`.
- **Machine:** one `shared-cpu-1x` with 1 GB, from the official image. A 1 GB volume at `/home/coder` holds your files, the extensions and the settings.

It asks for one value: the password. Leave it empty to get a generated one.

## Monthly cost

- **Sprite:** about 3 cents for each hour awake, and less than a cent a month asleep.
- **Machine:** about $6.85 in Ashburn (`iad`) if it stays on: $6.70 for the Machine and $0.15 for the volume. It stops when nobody is connected, and a stopped Machine costs only the volume.

## First sign-in

1. Save the password from the deploy.
2. Open the app's URL and sign in. Your home folder opens in the editor.
3. Open a terminal with **Ctrl+`**.

## Known limits

- **The Machine fits one person.** Its shared CPU slows down under heavy work: with two editors and their terminals busy at the same time, pages took more than 10 seconds and the health check failed until the work ended. For builds, scale to a larger Machine with `fly scale vm shared-cpu-2x -a <app>`, or use the Sprite.
- **512 MB is too small.** One editor with a terminal ran the Machine out of memory.
- **Wrong passwords can block your sign-in.** code-server allows 2 wrong passwords a minute, plus 12 an hour, for the whole server, not for each visitor. A stranger's guesses use them up for you too.
- **On a Machine, only `/home/coder` is kept.** Packages installed with `sudo apt` are gone after a deploy. Install tools in your home folder, or use the Sprite, which keeps its whole disk.
- **On the Sprite, the password is set on the first run only.** To change it, edit `~/.config/code-server/settings.env` in the Sprite and run the setup script again.
- Not tested: an upgrade to a later version.

## Troubleshooting

- **The sign-in page says "Login rate limited!"** Too many wrong passwords were tried, by anyone. Wait a minute.
- **The Sprite's page doesn't load.** Read the log in the Sprite: `/.sprite/logs/services/http.log`.

## Last tested

| Target | Date | flyctl | Region | Time to healthy |
|---|---|---|---|---|
| Machine | Dec 18, 2026 | v0.5.38 | `iad` | 30 s |
| Sprite (Sprites 1) | Dec 18, 2026 | v0.5.38 | chosen by Sprites | 19 s |

On both targets, the right password opened the editor and a terminal in a browser, and a wrong one was refused. A file and an installed extension stayed after a restart and a redeploy (on the Sprite, a second run of the setup script).

The logo is [`src/browser/media/pwa-icon-512.png`](https://github.com/coder/code-server/blob/65ea9ef6762a592e3cf1bf0d5ca810d8d86b86f4/src/browser/media/pwa-icon-512.png) from the code-server repo.
