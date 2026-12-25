# Contributing a template

One pull request adds one template: a folder, tested by you or your coding agent until CI exists. This page covers how to choose an app, how to write its folder, how to test it, how to hand the work to a coding agent, and what the pull request must include. The format itself is in [FORMAT.md](FORMAT.md).

## Choose an app

Choosing is your call. Look for an app that meets most of these:

1. **People want it.** Use numbers where they exist, such as GitHub stars or Docker Hub pulls. A popular app with no template on Fly.io is the best case.
2. **It has an official public image,** from the app's makers, with version tags. An image that someone else builds can disappear or fall behind.
3. **It runs on one Machine,** or one Machine for each process, with its data in Postgres, Redis, a bucket or one volume. An app that needs a cluster of its own, or several services that talk to each other, is a poor fit.
4. **Its license lets anyone run it themselves.** Read the license, and check that the image holds no paid-only code. Chatwoot, for example, has a `-ce` image without its enterprise folder.
5. **The first admin is safe.** Best: the app takes the admin from a setting, such as Open WebUI's `WEBUI_ADMIN_EMAIL` and `WEBUI_ADMIN_PASSWORD`. Next best: the first visitor creates the admin, and the template's first step says "do it now". A fixed default login, such as Umami's, needs a step to change it at once.
6. **It reads its settings from environment variables,** so the template needs no config file.
7. **It is small and cheap,** a few dollars a month on the smallest Machine that holds it.

## Write the folder

```
<id>/
  fly-template.toml
  README.md
  about.md            optional for now
  logo.svg            or logo.png
  fly.toml            only with a Machine target
  sprite/setup.sh     only with a Sprite target
```

The folder's name is the template's ID: lowercase letters, digits and hyphens. Nothing else goes in the folder: no Dockerfile, no start script and no notes from your research. If the app truly can't run from its public image without a file, explain why in the pull request.

### `fly.toml`

Start from the app's own Docker docs, then follow the [rules in FORMAT.md](FORMAT.md#rules-for-a-template). In short:

- Pin the image by digest. `docker buildx imagetools inspect <image>:<tag>` prints it on the `Digest:` line.
- For a Docker official image, write the full name, such as `docker.io/library/mysql:8.4.13@sha256:…`.
- Leave out `app` and `primary_region`.
- Add a health check that passes only when the app really works, if the app has one.
- Set `auto_stop_machines = "off"` for anything that must stay up: schedules, webhooks, monitors, chat bots, live chat.
- Use the smallest `[[vm]]` that holds a light load (see the checklist below).
- A comment in `fly.toml` explains a setting that a reader would otherwise remove, such as `UPTIME_KUMA_DB_TYPE = "sqlite"`. Leave out comments that repeat the setting.

### `fly-template.toml`

Write it by [FORMAT.md](FORMAT.md). Copy a template close to yours: `uptime-kuma` (nothing but a volume), `n8n` (Postgres), `open-webui` (inputs and a Sprite), `outline` (Postgres, Redis and a bucket).

### `README.md`

Use these sections, in this order. Add a section only when the app needs one. Keep each one short, and write for someone who has never used the app.

1. **A title and one paragraph:** what the app is, with a link, and the image's version.
2. **What it creates:** Machines and their size, volumes, services, generated secrets, and what destroying the app leaves behind.
3. **Monthly cost,** in Ashburn (`iad`), with the parts.
4. **First sign-in:** what the user does right after the deploy.
5. **Known limits:** what you found in the test, and what you didn't test.
6. **Troubleshooting:** each problem you hit, as the symptom first, then the cause and the fix.
7. **Last tested:** a table with the date, the flyctl version, the region and the time to healthy, then one line on what you checked. If the template changed after the test, one line on what changed.
8. **The logo's source,** as a link to the file at a fixed commit.

### `about.md`

Optional for now. If you write one, follow [FORMAT.md](FORMAT.md#aboutmd), write for someone deciding whether to run the app, and check each claim in the app's own docs at the version the template runs.

### The logo

Take it from the app's own repo or website. Use SVG where one exists, else a PNG of at least 256 px. Download it into a new, empty folder first. An SVG must hold no `<script>`, no `on…` attributes, and no links to outside files, in `href` or `url(…)`. Check that it shows on a white page.

## Test it by hand

Until CI exists, you or your coding agent do each launch step with flyctl. Test in your own organization and destroy everything within an hour. Name the app `<id>-test-<4 random letters>`. Keep the output of the commands below out of shared logs: several of them print passwords.

### What each field means in commands

| In `fly-template.toml` | By hand |
|---|---|
| The app | Copy the folder outside the repo, such as `cp -R <id> /tmp/<app>`, and run every command below in the copy. `fly apps create <app> --org <org>`. Add `app = "<app>"` and `primary_region = "<region>"` to the copy's `fly.toml`. |
| A public service in `fly.toml` | After `fly apps create`: `fly ips allocate-v4 --shared -a <app>` and `fly ips allocate-v6 -a <app>`. |
| `ipv4 = "dedicated"` | `fly ips allocate-v4 --yes -a <app>` in place of `--shared`. |
| `postgres = "<plan>"` | `fly mpg create --name <app>-db --org <org> --region <region> --plan <plan>`, then `fly mpg attach <cluster id> -a <app>`. Attach sets `DATABASE_URL` (another name with `--variable-name NAME`) and prints `postgresql://<user>:<password>@<host>/<database>`. In a terminal, attach asks for a user and a database: take the defaults. Pick a region from `fly platform regions` that has Managed Postgres. |
| `postgres.extensions` | Before the first deploy, for each one: `fly mpg databases extensions enable <name> --cluster <cluster id> --database <database>` |
| `${postgres.url}` | The URL that attach printed. On a plan above Developer, if its host starts with `pgbouncer.`, use the cluster's `direct.` host. |
| `${postgres.host}`, `.port`, `.user`, `.password`, `.database` | The parts of the URL that attach printed. The port is `5432`. |
| `redis = "<plan>"` | `fly redis create --name <app>-redis --org <org> --region <region> --plan "<plan>" --disable-eviction --enable-prodpack=false --no-replicas`, with the plan's name from `fly redis plans`, such as `"Fixed 250MB"` or `"Pay-as-you-go"`. On a fixed plan, add `--enable-auto-upgrade=false`. With `eviction = true`, use `--enable-eviction` in its place. |
| `${redis.url}` | The `redis://` URL that create printed. |
| `storage = "tigris"` | `fly storage create --name <app>-files -a <app> --yes`. It sets `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`, `AWS_ENDPOINT_URL_S3` and `BUCKET_NAME` on the app. |
| Names the template doesn't use | Attach and storage create also set names of their own. Unset each one that the template doesn't name (`fly secrets unset --stage -a <app> NAME`). |
| `${storage.bucket}`, `.endpoint`, `.region`, `.access_key_id`, `.secret_access_key` | `${storage.bucket}` is `BUCKET_NAME`, `.endpoint` is `AWS_ENDPOINT_URL_S3`, `.region` is `AWS_REGION`, and the key is `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`, as create printed them. Set them again under the names the template uses. A name that create already set needs nothing more. |
| `${random:N}` | `openssl rand -base64 64 \| tr -dc A-Za-z0-9 \| head -c N` |
| `${hex:N}` | `openssl rand -hex N` |
| `${rsa_pem:2048}` | `{ printf 'NAME="""'; openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:2048 && echo '"""'; } \| fly secrets import --stage -a <app>` |
| `${rsa_jwks:2048}` | `node -e 'const c=require("crypto"),k=c.generateKeyPairSync("rsa",{modulusLength:2048}).privateKey.export({format:"jwk"});console.log("NAME="+JSON.stringify({keys:[{...k,use:"sig",alg:"RS256",kid:c.randomBytes(8).toString("hex")}]}))' \| fly secrets import --stage -a <app>` |
| `${vapid.private_key}`, `${vapid.public_key}` | `node -e 'const k=require("crypto").generateKeyPairSync("ec",{namedCurve:"P-256"}).privateKey.export({format:"jwk"}),b=s=>Buffer.from(s,"base64url"),p=Buffer.concat([Buffer.from([4]),b(k.x),b(k.y)]).toString("base64url");console.log("PRIVATE_NAME="+k.d+"\nPUBLIC_NAME="+p)' \| fly secrets import --stage -a <app>` |
| `[secret_files]` | Set each one to its text in Base64, with the values filled in: `printf 'NAME=%s\n' "$(printf '%s' '<text>' \| base64 \| tr -d '\n')" \| fly secrets import --stage -a <app>` |
| `${app.url}`, `${app.host}`, `${app.name}` | `https://<app>.fly.dev`, `<app>.fly.dev`, `<app>` |
| `${org.slug}` in a step | `<org>` |
| `[secrets]` and `[inputs]` | `fly secrets set --stage -a <app> NAME=value …`, or one `NAME=value` per line into `fly secrets import --stage -a <app>`. Give each input the value a user would type. Use a placeholder API key unless the test needs a real answer. For a real one, use `fly secrets import` from a file only you can read, and revoke the key after. |
| `[env]` | Add each line, with its value filled in, to `[env]` in the copy of `fly.toml`. |
| `ha = false`, the default | `fly deploy -a <app> --ha=false`. With `ha = true`, `--ha=true`. |
| `[[steps]]` | Do each one, with the values filled in. |
| `${secrets.NAME}` in a step | Read it with `fly ssh console -a <app> -C "printenv NAME"`. |
| `[targets.sprite]` | `fly sprites create <name> -o <org> --skip-console`, then `fly sprites url <name> -o <org>` for its address, then `fly sprites exec -o <org> -s <name> --file sprite/setup.sh:/home/sprite/setup.sh -e PUBLIC_URL=<address> -e NAME=value … -- bash /home/sprite/setup.sh` |

Run the steps in the table's order, all in one region, and time them from the first command. Then check `fly.toml` with `fly config validate --strict -c fly.toml` in the copy.

### The checklist

1. **Healthy:** `fly checks list -a <app>` shows every check passing.
2. **First sign-in works,** by the template's steps.
3. **A restart keeps the data:** make something in the app, run `fly apps restart <app>`, and check that it is still there.
4. **A redeploy keeps the data:** run `fly deploy` again and check the same.
5. **Time to healthy,** from the first command to the first passing check. With no health check, time it to the first answer, through `fly proxy` when the app has no public address.
6. **The smallest size that holds:** put a load on a page or webhook that does the app's real work, such as `ab -c 10 -t 60 https://<app>.fly.dev/<path>`. For a monitor or a bot, add its real work, such as 30 monitors. Try the next smaller size with `fly scale memory <MB> -a <app>`; the next `fly deploy` sets the size from `fly.toml` again. A size passes when no request fails with a 5xx or a timeout (an app's own 429 is fine) and every check stays passing. Read the free memory with `fly ssh console -a <app> -C "grep MemAvailable /proc/meminfo"`. A size that fails makes `fly scale memory` wait about 5 minutes and end with an error, and that error is the result. Use the smallest one that passes with room to spare.
7. **Monthly cost,** from [Fly.io's prices](https://docs.fly.io/about/pricing) for the Machines, volumes and services, always on, in `iad`.
8. **Everything is destroyed:** `fly apps destroy <app> --yes`, `fly mpg destroy <cluster id> --yes`, `fly redis destroy <app>-redis --yes`, `fly storage destroy <app>-files --yes` and `fly sprites destroy <name> -o <org> --yes`. Then check that `fly apps list`, `fly mpg list --org <org>`, `fly redis list`, `fly storage list` and `fly sprites list -o <org>` show none of them. Destroying the app alone leaves the services on your bill.
9. **Every file `fly.toml` names is in the folder:** each `[[files]]` `local_path` and the `machine_config` file is a bare name of a file next to `fly.toml`, and `[build]` holds only `image`. The dashboard sends those files' contents with the config, so a path outside the folder fails its deploy ([rule 10](FORMAT.md#rules-for-a-template)).

`fly deploy` stops a `release_command` after 5 minutes. If it can take more than 3 minutes on a first launch, set a longer `release_command_timeout`, such as `"20m"`, in `[deploy]` in `fly.toml`.

For an app with limits per visitor address, fail a sign-in and read the address it logs. Behind Fly.io's proxy, `X-Forwarded-For` is `<visitor>, <Fly.io edge>` and `Fly-Client-IP` is the visitor; if the app logs another address, the README says that visitors share its limits.

Test a Sprite target on Sprites 2, which new customers get. Test it on Sprites 1 too if the script must work there. An organization creates one kind, so name the kind you tested in the README's "Last tested" table. `fly tokens create sprites` with `--sprite` fails on a Sprites 1 organization and says so. The two come with different versions of Node and Python, so the script [pins the one it needs](FORMAT.md#targets).

On a Sprite, healthy is the setup script's ready line; the address is private, so check the app from inside with `fly sprites exec -o <org> -s <name> -- curl -s http://127.0.0.1:<port>/`; a restart is `fly sprites exec -o <org> -s <name> -- sprite-env services restart <service>`; a redeploy is a second run of the setup script; and the size is the default. On Sprites 2, `fly tokens create sprites -o <org> --sprite <name>=proxy` prints a token that opens only that address. Send it as `Authorization: Bearer <token>`.

### An image for a Sprite

An app that takes long to install can launch on a Sprite from an image: one compressed, read-only file with the app already installed. `setup.sh` downloads the file, checks its SHA-256, mounts it and starts the app. If any step fails, `setup.sh` installs the app, so the launch is slower but doesn't fail. `open-webui/sprite/setup.sh` is the example.

The files that build an image are in `sprite-images/`, not in the template's folder:

| File | What it does |
|---|---|
| `<id>.sh` | Runs on a new Sprite with the version in `VERSION`, and writes the image to `$OUT/app.sqfs`. The template's `sprite/` folder is beside it. |
| `<id>.licenses.toml` | The license, or a link to its text, for each package that doesn't include its own. |
| `<id>.allow` | Files that look like they hold a secret but are public, such as an example key in a package. |

To build and publish an image:

```sh
sprite-images/build.sh open-webui 0.14.3 <org>
```

You need to be signed in with `fly`, and have the AWS CLI, [uv](https://docs.astral.sh/uv) and a key for the `fly-template-images` bucket in `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`. The command creates a Sprite, runs only the install, scans the image for secrets, uploads it, prints its SHA-256 and destroys the Sprite. It takes about 3 minutes. The key never goes to the Sprite, which gets a signed URL for that one upload.

- **Nothing from a first start goes in an image:** no database, key, password or setting. Every Sprite would get the same one.
- **The user's data stays outside it,** in a normal folder. Use the app's own settings to move each folder it writes to.
- **Read the license of everything in it.** An image gives out copies. The build stops at a license that `notices.py` doesn't know. Leave out what Fly.io may not give out, and have `setup.sh` install it at the launch, as Open WebUI's does with `av`.
- **A published image never changes.** To build one again, give it a new version, such as `0.14.3-2`.

Then put the version and the SHA-256 in `setup.sh`, and test the launch on Sprites 1 and on Sprites 2: once with the image, and once with a wrong SHA-256, so the install runs too. Test an update from the version before it as well.

### A new version of a template

Do the same test, and also upgrade a running copy of the old version to the new one. Take a snapshot or a backup first, because upgrades change the database. Check that the data is kept and that the size still holds: Hermes Agent v1.0.4 needed twice the memory of v0.23.3.

## With a coding agent

A coding agent can write the folder, run the test and draft the pull request. Give it a clone of this repo and a prompt like this one, then read the diff and the test report before the pull request goes ready:

```text
Add a template for <app> to this repo. First read CONTRIBUTING.md, FORMAT.md
and two template folders that are already here.

Write the folder by CONTRIBUTING.md, then test it by "Test it by hand" on every
target the template has, in the organization <org>, with only what this repo
says. When the guide is not enough, do the smallest thing that works and write
down what you added or guessed. Keep the spend under $<limit>.

Open the pull request as a draft, with the test report that CONTRIBUTING.md
asks for. Then tell me every place where the guide was wrong, unclear or
missing a step, with the smallest text fix.
```

Send those guide fixes as their own pull request.

## The pull request

Add the folder. In the description, give a short test report:

- the date, `fly version`, and the region
- the time to healthy and the monthly cost
- each item of the checklist, with its result
- what you didn't test, and anything you changed after the test

Leave out passwords, keys, email addresses, app and organization names, IDs, hostnames and IP addresses.
