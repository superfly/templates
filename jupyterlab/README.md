# JupyterLab

[JupyterLab](https://jupyter.org) runs Python notebooks in the browser: code, charts and notes in one file, with a terminal and a file browser. On a Machine, this template runs the Jupyter project's `scipy-notebook` image of Dec 15, 2026, with JupyterLab 4.7.0, NumPy, pandas, SciPy, Matplotlib and scikit-learn. On a Sprite, it installs JupyterLab 4.7.0 with NumPy, pandas, SciPy and Matplotlib.

## What it creates

**On a Sprite:** one Sprite that runs JupyterLab as a service. Its notebooks are in `~/jupyter`, and everything on the Sprite is kept, including packages you install.

**On a Machine:**

- **One Machine:** `shared-cpu-1x` with 1 GB. It stops when nobody uses it and starts again on the next visit.
- **One volume:** 1 GB at `/home/jovyan/work`, the `work` folder in JupyterLab. Fly.io takes a snapshot each day and keeps it for 5 days.

Both get one secret from the inputs: `JUPYTER_TOKEN`, the password for JupyterLab. A token is generated when you leave it empty.

## Monthly cost

- **Sprite:** about 3 cents for each hour awake, and less than a cent a month asleep.
- **Machine:** about $6.85 in Ashburn (`iad`) when it runs all the time: $6.70 for the Machine and $0.15 for the volume. It costs less when the Machine stops. Outbound data is extra.

## First sign-in

1. Save the token that the launch shows. On a Machine, read it later with `fly ssh console -a <app> -C "printenv JUPYTER_TOKEN"`.
2. Open `https://<app>.fly.dev/lab` (on a Sprite, its own address) and enter the token.
3. Keep your notebooks and data in the `work` folder. On a Machine, files anywhere else are lost at the next deploy.

## Known limits

- **The token is the only lock.** Anyone with it can run any code on the Machine or the Sprite, and read its files.
- **A stopped Machine loses its running kernels.** Variables in memory are gone, so run the notebook again. Saved files stay.
- **Keep the tab open while a long cell runs.** The Sprite sleeps, and the Machine stops, when nobody is connected.
- **On a Machine, `pip install` lasts until the next deploy.** Packages live in the image. Put a `%pip install` cell at the top of the notebook, or use a Sprite, which keeps them.
- **1 GB is the Machine's size.** A notebook that made a 2-million-row pandas table, wrote it as a 190 MB CSV and read it back ran at 1 GB and at 512 MB, with 10 clients listing files at the same time. At 512 MB, a larger dataset doesn't fit, because pandas keeps it in memory. Change `memory` in `fly.toml` for big data.
- **The Machine image is about 3 GB,** so the first deploy takes about a minute and a half.
- Not tested: an upgrade on a Machine, extensions, and GPU work.

## Update and back up

- **After a dashboard launch of a Machine,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot a Machine's volume before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update a Machine:** change the date tag and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. The `work` folder stays. Packages that you installed don't.
- **Update a Sprite:** first run `fly sprites checkpoint create -o <org> -s <sprite>`, which saves the whole disk. Then copy the setup script from this page into the Sprite as `setup.sh` (`fly sprites console -o <org> -s <sprite>` opens a shell), then run `VERSION=<version> bash setup.sh`. Without `VERSION`, it installs the version in the script. It keeps the notebooks and the token. It makes JupyterLab's Python environment again, so install the packages that you added again.
- **Back up:** keep the `work` folder in Git, or download it. On a Machine, the volume's daily snapshots, kept 5 days, are a second copy. On a Sprite, `fly sprites file pull -o <org> -s <sprite> -r jupyter ./jupyter` copies the notebooks to your computer.
- **Change the token:** on a Machine, run `fly secrets set JUPYTER_TOKEN=<new token> -a <app>`. On a Sprite, edit `~/.jupyter/settings.env`, then run `sprite-env services restart http`.
- **Let your organization in, on a Sprite:** run `fly sprites config update <sprite> -o <org> --url-auth sprite --private-access org_users`. Everyone uses the same token.

## Last tested

| Date | flyctl | Target | Region | Time to healthy |
|---|---|---|---|---|
| Dec 30, 2026 | v0.5.44 | Sprite (Sprites 2) | chosen by Sprites | 17 s, 2 s of it to create |
| Dec 17, 2026 | v0.5.37 | Machine | `iad` | 1 min 21 s |
| Dec 17, 2026 | v0.5.37 | Sprite | | 17 s |

On Sprites 2, the API refused a request without the token and answered with it. A second run took 9 s and started a new process. An update to 4.6.7 and back to 4.7.0 each started a new process on the right version.

Without the token and with a wrong one, the API answered 403. With it, a notebook ran pandas code and saved its file. The notebook survived a restart and a redeploy on both targets.

The logo is [`docs/source/_static/logo-rectangle.svg`](https://github.com/jupyterlab/jupyterlab/blob/33c8f8ecafe4547341202bfa709f92a209dd9c28/docs/source/_static/logo-rectangle.svg) from the JupyterLab repo. Jupyter® and the Jupyter logos are trademarks or registered trademarks of LF Charities.
