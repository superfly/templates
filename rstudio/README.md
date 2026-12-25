# RStudio Server

[RStudio Server](https://posit.co/products/open-source/rstudio/) is the RStudio editor for R, in a browser. This template runs the Rocker Project's image, `rocker/rstudio`, with R 4.6.2 and RStudio 2026.12.1. Pandoc and Quarto are in it.

## What it creates

- **One Machine:** `shared-cpu-4x` with 2 GB. It stops when nobody uses it and starts again on the next visit.
- **One volume** at `/home/rstudio`, for your files, your settings, your R session and the packages that you install. It starts at 3 GB and grows by itself, up to 30 GB. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `PASSWORD`, for the user `rstudio`.

`USERID` in `fly.toml` makes the image give the home folder to that user at each start. `R_LIBS` and `rsession.conf` put new packages on the volume.

## Monthly cost

About $15.23 in Ashburn (`iad`) if it runs all month: $14.78 for the Machine and $0.45 for the volume. While it is stopped, only the volume costs. Outbound data is extra. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) allows volumes of up to 5 GB, and this one grows in steps of 3 GB.

## First sign-in

1. Copy the password from the deploy's steps. You can read it later with `fly ssh console -a <app> -C "printenv PASSWORD"`. The command needs [flyctl](https://docs.fly.io/flyctl/install) on your computer.
2. Open `https://<app>.fly.dev` and sign in as `rstudio`.
3. Install what you need in the console, for example `install.packages("tidyverse")`. Packages come ready-built from Posit's package manager, so most need no compiling.

## Known limits

- **RStudio doesn't limit wrong passwords.** Each wrong try takes a few seconds, and there is no lockout. Anyone who signs in can run code on the server, so keep the long generated password, or choose one as long.
- **One user, one session.** When you sign in from a second browser, the first one is disconnected. This template has one account. For a team, deploy one app for each person, or look at Posit Workbench, which is paid.
- **No root.** You can't run `sudo` or `apt`. Some packages need system libraries that this image doesn't have, such as `ragg`, `RPostgres` and `sf`. A larger Rocker image has them. See the next section.
- **Work stops when the Machine stops.** With no tab open, the Machine stops after two to five minutes, also in the middle of a long run. Keep the tab open, or set `auto_stop_machines = "off"` in `fly.toml` and deploy.
- **Your variables come back, with one exception.** RStudio saves the session a minute after you close the tab. A stop before that, or a deploy while a tab is open, gives it about a second, which is enough for small data only. Close the tab two minutes before you deploy, and save results that took hours with `saveRDS()`.
- **Sign in again after each stop.** The key that signs the cookies is new at each start.
- **PDF reports need a larger Rocker image.** Web pages, Word files and Quarto pages work on this one. For PDF, change the image as below, then run `tinytex::install_tinytex()` once.
- **2 GB of memory.** R keeps data in memory. A session with 640 MB of numbers worked, and so did its return after a stop.
- **Shared CPUs.** They run at full speed for some minutes and then slow down until they rest. For hours of computing, use `performance-1x`.
- Not tested: GitHub sign-in from RStudio, Posit's AI assistant, and a custom domain.

## Use a larger Rocker image

Replace the `image` line in `fly.toml` with one of these and run `fly deploy`. Your files and packages stay.

| Image | What it adds |
|---|---|
| `docker.io/rocker/tidyverse:4.6.2@sha256:0a6ad792329a5ad9fad2f0292100ce79d276ed1de75c635c9b34b653dcf17e97` | tidyverse, devtools, R Markdown, Arrow and the database packages |
| `docker.io/rocker/geospatial:4.6.2@sha256:ab90a092c2390d3e236ad323ca125564a122401c2bc7efcea0dfab096309646b` | All of that, plus `sf`, `terra`, `stars` and other map packages |

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **After an update from R 4.6 to 4.7,** rebuild your packages once in the console: `update.packages(ask = FALSE, checkBuilt = TRUE)`.
- **Back up:** the daily snapshots hold everything. `fly volumes snapshots create <volume id>` makes one now. To copy your files out, select them in RStudio's **Files** pane and choose **More > Export**.
- **Change the password:** run `fly secrets set -a <app> PASSWORD=<new password>`.
- **More memory:** change `memory` under `[[vm]]` in `fly.toml`, then run `fly deploy`.

## Troubleshooting

- **"cannot open shared object file" when a package loads.** It needs a system library. Use a larger Rocker image.
- **"Restoring R session" stays for a while.** RStudio is loading your packages and data from the volume. A session with much data needs up to a minute.
- **The session doesn't open at all.** Your last session may need more memory than the Machine has. Rename the saved sessions and sign in again: `fly ssh console -a <app> -C "mv /home/rstudio/.local/share/rstudio/sessions /home/rstudio/old-sessions"`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 52 s |

Tested with R 4.6.2: sign-in in a browser, tidyverse from CRAN (37 s), an R Markdown report as a web page and a Word file, a Quarto page, and a Shiny app opened from RStudio. Packages, files and variables came back after a restart, a deploy, an idle stop and a change to the `rocker/geospatial` image, where `ragg`, `RPostgres`, `sf` and a PDF report also worked. An idle tab kept the Machine running. Without a sign-in, files, sessions, uploads and the Shiny app all refused. After six wrong passwords in a row, the right one still worked at once.

The logo is [`Posit-Product_rst-server-favicon.svg`](https://github.com/rstudio/rstudio/blob/830deacc29ca1135d4465fa796ac046bf4f63092/src/gwt/www/images/Posit-Product_rst-server-favicon.svg) from the RStudio repository.
