# OneDev

[OneDev](https://onedev.io) is a Git server with issues, pull requests, code search, CI/CD and package registries in one app. It keeps its data, its embedded database and the Git repositories in one folder. This template runs version 17.2.12.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB. It stops when nobody uses it and starts again on the next visit.
- **One volume:** 1 GB at `/opt/onedev`, for the app, the database and the repositories. At start, the image copies OneDev there from its own files. Fly.io takes a snapshot each day and keeps it for 5 days. Grow it with `fly volumes extend` when the repositories need more room.
- **Two secrets from the launch form,** `initial_email` and `initial_password`. At its first start, OneDev reads them with `initial_user` and `initial_server_url` from `[env]`, creates the admin and saves the app's address, so it never shows its open setup page.

## Monthly cost

About $13.54 in Ashburn (`iad`) when it runs all the time: $13.39 for the Machine and $0.15 for the volume. It costs less when the Machine stops. Outbound data is extra.

## First sign-in

1. Save the admin password from the launch. It shows once.
2. Open the app's address and sign in as `admin`.
3. Create a project, then push to it over HTTPS: `git push https://<your app>/<project> main`, with `admin` and the password, or an access token from **My Access Tokens**.

## Known limits

- **CI/CD jobs need an agent elsewhere.** The Machine can't run Docker, so OneDev's built-in executors don't work on Fly. Connect a OneDev agent on a machine that has Docker, and add a remote executor for it.
- **Git over HTTPS only.** SSH isn't exposed.
- **A cold start takes about 40 seconds.** After the Machine stops, the first visit waits for it to start, and OneDev answers 404 for about 20 seconds while it loads.
- **Changing the `initial_` settings later does nothing.** OneDev reads them only before the admin exists. Change the password and the address in OneDev.
- **2 GB on 2 shared CPUs is the size.** On `shared-cpu-1x` with 1 GB, the first start passed, but after a restart OneDev was still loading 6 minutes later. On 2 GB, about 800 MB stayed free.
- **One Machine only.** The embedded database is on one volume.
- Not tested: a CI job with an agent, email, packages and an upgrade.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 60 s |

The admin existed with the launch password at the first start, a wrong password got 401, and the server URL was the app's address. A project created over the REST API took a push over HTTPS, and an anonymous clone was refused. The repository survived a restart, which took 38 s to answer again, and a redeploy. After those, the volume held 204 MB.

The logo is [`server-core/src/main/java/io/onedev/server/web/asset/icon/logo.svg`](https://github.com/theonedev/onedev/blob/6ec8d5afb69db50863aa521f57baafc64badd368/server-core/src/main/java/io/onedev/server/web/asset/icon/logo.svg) from the OneDev repo.
