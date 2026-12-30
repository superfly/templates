# marimo

[marimo](https://marimo.io) is a reactive Python notebook. When you change a cell, the cells that use its values run again, and each notebook is saved as a plain `.py` file that also runs as a script or a web app. This template installs version 0.26.1 on a Sprite.

## Why a Sprite

marimo's image starts it with no password, so a Machine would need its own start command, and this repo's templates don't change an image's start command. A notebook also runs any Python you write and installs packages as you import them. A Sprite keeps its whole disk, so those packages last, and it sleeps when nobody uses it.

## What it creates

One Sprite that runs marimo as the service `http`. The notebooks are in `~/notebooks`, and marimo itself is a `uv` tool in `~/.local`. The setup script asks for the password and keeps it in `~/.config/marimo/password`, readable only by the Sprite's user. Only your organization's admins can open the Sprite's address, and marimo asks for its own password too.

## Monthly cost

A few cents for each hour awake, and less than a cent a month asleep. Idle with one notebook open, marimo used about 85 MB of memory.

## First sign-in

1. Open the Sprite's address.
2. Sign in with the password from the launch.
3. Create a notebook in the file list, or open one.

## Known limits

- **One password for everyone.** Anyone with it can run any code on the Sprite.
- Not tested: an upgrade, a Sprite that slept and woke, and installing a package from a notebook.

## Update and back up

- **Before an update,** run `fly sprites checkpoint create -o <org> -s <sprite>`. It saves the whole disk. `fly sprites checkpoint list -o <org> -s <sprite>` shows its ID, and `fly sprites restore -o <org> -s <sprite> <id>` goes back to it.
- **Update:** copy the setup script from this page into the Sprite as `setup.sh` (`fly sprites console -o <org> -s <sprite>` opens a shell), then run `VERSION=<version> bash setup.sh`. Without `VERSION`, it installs the version in the script. It keeps the notebooks and the password. It makes marimo's Python environment again, so install the packages that you added again.
- **Back up:** keep `~/notebooks` in a Git repository, or copy it to your computer with `fly sprites file pull -o <org> -s <sprite> -r notebooks ./notebooks`.
- **Change the password:** write the new one to `~/.config/marimo/password` on the Sprite, then run `sprite-env services restart http`.
- **Let your organization in:** run `fly sprites config update <sprite> -o <org> --url-auth sprite --private-access org_users`. Before that, only the organization's admins can open the address.

## Troubleshooting

- **The page doesn't load.** On the Sprite, `sprite-env services list` shows the service and its state, and the log is in `/.sprite/logs/services/http.log`.

## Last tested

| Date | flyctl | Target | Region | Time to healthy |
|---|---|---|---|---|
| Dec 30, 2026 | v0.5.44 | Sprite (Sprites 2) | chosen by Sprites | 2 s to create, then 8 s |
| Dec 18, 2026 | v0.5.38 | Sprite | | 12 s |

On Sprites 2, the sign-in page let in the right password and refused a wrong one. A second run of the setup script took 6 s and started a new process. An update to 0.26.0 and back to 0.26.1 each started a new process.

The page sent visitors to the sign-in page until they signed in, and refused a wrong password. A notebook in `~/notebooks` opened in the editor and its cell printed its result. After the setup script ran again without the password, the same password still signed in and the notebook still ran.

The logo is [`docs/_static/marimo-logotype-thick.svg`](https://github.com/marimo-team/marimo/blob/9fcf34d611ce4dcd3bac728fdef514499f0e1fe0/docs/_static/marimo-logotype-thick.svg) from the marimo repo.
