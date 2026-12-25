# MLflow

[MLflow™](https://mlflow.org) tracks machine learning experiments: the parameters, metrics and files of each run, and a registry for the models you keep. It also records traces from LLM apps and agents. This template runs the official `full` image, version 3.18.2, with MLflow's own sign-in on.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on.
- **One volume:** 1 GB at `/data`, for the SQLite databases (runs and users) and the run files. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One config file:** `basic_auth.ini`, which puts the user database on the volume.
- **One generated secret:** `MLFLOW_FLASK_SERVER_SECRET_KEY`, which signs the sign-in forms.

It asks for the password of the user `admin`.

## Monthly cost

About $6.85 in Ashburn (`iad`): $6.70 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open the app's URL. Your browser asks for a user name and password: `admin` and the password from the deploy.
2. In your training code, set `MLFLOW_TRACKING_URI=https://<app>.fly.dev`, `MLFLOW_TRACKING_USERNAME=admin` and `MLFLOW_TRACKING_PASSWORD`, then log runs as usual.
3. To add people, create users at `https://<app>.fly.dev/signup` while signed in as `admin`. Nobody can sign up on their own.

## Known limits

- **Requests are slow under load.** MLflow checks the password on every request, which takes about half a second of CPU. One script gets about 2 writes a second; 10 at once got time-outs. Log metrics in batches (`mlflow.log_metrics`, `log_batch`) rather than one by one.
- **Background jobs are off** (`MLFLOW_SERVER_ENABLE_JOB_EXECUTION = "false"`). They run LLM judges and online scoring in extra processes, and with them on, 1 GB ran out of memory at start. Turning them on needs a bigger Machine, which this template didn't test.
- **The admin password from the launch counts on the first start only.** After that, change it with MLflow's update-password API.
- **1 GB is the size.** Without the background jobs, it had at least 100 MB free under load.
- **One Machine only.** The data is in SQLite on one volume. Run files go on the same volume: extend it with `fly volumes extend` for large models.
- Not tested: an upgrade, the model registry, traces and large artifacts.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Do it when no training job is logging.
- **Back up:** copy `/data` off with `fly ssh sftp get -R /data` when nobody is using the app. It holds the runs (`mlflow.db`), the users (`basic_auth.db`) and the model files. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **A full volume:** `fly volumes extend <volume id> --size <GB>`.
- **Hide experiments from other users:** `default_permission = READ` in `basic_auth.ini` lets every signed-in user read all of them. Change it to `NO_PERMISSIONS` and run `fly deploy`. After a dashboard launch, the file's text is the `raw_value` under `[[files]]` in the saved `fly.toml`.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, then add it to `MLFLOW_SERVER_ALLOWED_HOSTS` in `fly.toml` and deploy.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.37 | `iad` | 49 s |

`admin` with the password from the launch could use the API, and a request with no password or a wrong one got 401, including the sign-up page. An experiment, a run and its metric survived a restart and a redeploy.

The logo is [`docs/static/images/logos/mlflow-logo.svg`](https://github.com/mlflow/mlflow/blob/505a58edbaab055505e6073590ec854d10555ffc/docs/static/images/logos/mlflow-logo.svg) from the MLflow repo, at v3.18.2. MLflow is a trademark of LF Projects, LLC.
