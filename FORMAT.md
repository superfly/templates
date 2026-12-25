# The template format

A template is a folder. `fly-template.toml` and `README.md` are always in it, `about.md` is optional for now, and the other files come only with their target:

- `fly-template.toml`: what happens once, at the first launch. It says what to create (Postgres, Redis, a bucket), what to generate (keys, passwords), what to ask the user, and what to tell the user at the end. It also holds the details for the gallery page.
- `README.md`: what the user reads on the template's page.
- `about.md`, if the template has one: the page's copy for someone deciding whether to run the app. See [`about.md`](#aboutmd).
- `fly.toml`, with a Machine target: how the app runs on a Machine. It is an ordinary [app configuration](https://docs.fly.io/reference/configuration), and `fly deploy` reads it as it reads any other.
- `sprite/setup.sh`, with a Sprite target: the script that installs the app on a Sprite.

A Sprite-only template has no `fly.toml`.

This page is the spec for `fly-template.toml`, `format = 1`, and for `about.md`.

Nothing reads `fly-template.toml` yet. The plan is that Fly.io's side reads it: it creates the app and its services, makes the generated values, sets the secrets and deploys. Until then, a person does each step by hand with flyctl, as [CONTRIBUTING.md](CONTRIBUTING.md) shows.

## An example

n8n's `fly-template.toml`:

```toml
format = 1

name = "n8n"
summary = "Workflow automation across your apps and APIs, with code steps and AI agents"
category = "self-hosted"
logo = "logo.svg"
website = "https://n8n.io"
source = "https://github.com/n8n-io/n8n"

postgres = "dev-256"

[[steps]]
title = "Create your owner account"
text = "Do this now. Until you do, anyone who opens the URL can."
link = "${app.url}"
link_text = "Create account"

[secrets]
N8N_ENCRYPTION_KEY = "${random:32}"
DB_POSTGRESDB_PASSWORD = "${postgres.password}"

[env]
DB_POSTGRESDB_HOST = "${postgres.host}"
DB_POSTGRESDB_PORT = "${postgres.port}"
DB_POSTGRESDB_DATABASE = "${postgres.database}"
DB_POSTGRESDB_USER = "${postgres.user}"
N8N_EDITOR_BASE_URL = "${app.url}"
N8N_WEBHOOK_URL = "${app.url}"

[targets]
recommended = "machine"

[targets.machine]
why = "Schedules and webhooks need n8n to keep running."
```

## Fields

| Field | Type | Required | What it does | Example |
|---|---|---|---|---|
| `format` | integer | yes | The version of this spec. A tool stops on a version newer than it knows. | `1` |
| `name` | string | yes | The app's name as people know it, for the gallery. | `"Uptime Kuma"` |
| `summary` | string | yes | One line, at most 80 characters, for the gallery card, the page's meta description and the agent catalog. Say what the app is in the words people search for, such as "team wiki" or "password manager", and what it does for them. Leave out the app's name, which the page already shows, and words any app could claim, such as "powerful" or "simple". | `"A password manager server that works with the Bitwarden apps"` |
| `category` | string | yes | One of `agents` (an AI agent that acts for you: it runs tasks and uses tools on its own), `ai` (any other app built around AI models: chat, models, MCP servers, notebooks, labeling, tracing), `data` (a database, or an app to query, browse or edit databases), `self-hosted` (every other app). | `"self-hosted"` |
| `logo` | string | yes | A file in the folder: SVG, or PNG of at least 256 px. | `"logo.svg"` |
| `website` | string | yes | The app's own website. | `"https://n8n.io"` |
| `source` | string | yes | The app's source code. | `"https://github.com/n8n-io/n8n"` |
| `ha` | boolean | no | `true` gives two Machines for each process. Default `false`: one Machine for each process. | `true` |
| `postgres` | string or table | no | A Managed Postgres cluster. See [Services](#services). | `"dev-256"` |
| `redis` | string or table | no | An Upstash Redis database. See [Services](#services). | `"fixed-250mb"` |
| `storage` | string | no | A private bucket. The one value is `"tigris"`. | `"tigris"` |
| `ipv4` | string | no | The app's public IPv4 address: `"shared"` (the default, free) or `"dedicated"` ($2 a month). See [Addresses](#addresses). | `"dedicated"` |
| `[secrets]` | table of strings | no | App secrets, set before the first deploy. Never written to a file. | `KEY = "${random:32}"` |
| `[secret_files]` | table of strings | no | Secrets that `fly.toml` writes to a file. See [Secret files](#secret-files). | `TOKEN_FILE = '{"token":"${secrets.TOKEN}"}'` |
| `[env]` | table of strings | no | Settings added to `[env]` in the app's `fly.toml` at launch, once their values are filled in. The user can see and change them. | `URL = "${app.url}"` |
| `[inputs.NAME]` | table | no | A value the user types at launch. See [Inputs](#inputs). | |
| `[[steps]]` | list of tables | no | What the user does when the launch ends, in order. See [Steps](#steps). | |
| `[targets]` | table | yes | Where the template runs. See [Targets](#targets). | |

The folder's name is the template's ID: lowercase letters, digits and hyphens, such as `uptime-kuma`. It becomes the page `/templates/<id>`. `deploy` is reserved, because `/templates/<id>/deploy` is the deploy page.

An unknown field, an unknown value or a newer `format` stops the launch with an error, before anything is created.

## Services

Each service is created at the launch, in the app's region, before the first deploy.

A service sets no secret on the app by itself. Name every value the app reads, such as `DATABASE_URL = "${postgres.url}"`.

### `postgres`

The short form names a plan. The table form adds extensions.

```toml
postgres = "dev-256"
postgres = { plan = "dev-256", extensions = ["vector", "pg_stat_statements"] }
```

| Key | Type | Required | What it does |
|---|---|---|---|
| `plan` | string | yes | A plan key from `fly mpg plans`: `dev-256` (Developer, $4 a month), `basic`, `starter`, `launch`, `scale` and so on. |
| `extensions` | list of strings | no | Extensions turned on before the first deploy. Use it when the app's own database user can't turn one on. |

### `redis`

The short form names a plan. The table form also sets eviction.

```toml
redis = "fixed-250mb"
redis = { plan = "pay-as-you-go", eviction = false }
```

| Key | Type | Required | What it does |
|---|---|---|---|
| `plan` | string | no | A plan from `fly redis plans`, in lowercase with hyphens: `fixed-250mb`, `fixed-1gb`, `pay-as-you-go` and so on. Default `fixed-250mb`. |
| `eviction` | boolean | no | Whether Redis may drop keys when it is full. Default `false`, because a dropped key can be a lost job. |

Pick the plan by measuring. Pay-as-you-go costs $0.20 per 100,000 commands. An app that polls Redis while idle costs more on it than on the $10 fixed plan: Outline sent about 11 commands a second, about $60 a month. An app that sends almost none costs less: Libredesk sent none while idle.

### `storage`

`storage = "tigris"` creates a private Tigris bucket. Use it when more than one Machine needs the same files, or when the app has no volume.

## Addresses

When `fly.toml` has a public service (`[http_service]` or `[[services]]`), the launch gives the app an IPv6 address and a shared IPv4 address, both free. `fly deploy` alone doesn't add them when `fly.toml` has a `[[services]]` block.

The shared IPv4 address carries HTTP, and TLS with the `tls` handler, such as SMTP on port 465. UDP and raw TCP, such as a game server, need `ipv4 = "dedicated"`: the app gets a dedicated IPv4 address in place of the shared one, since `<app>.fly.dev` points to the shared one while both exist. Put its $2 a month in the README's cost.

## Several images

Most apps need one image, plus Postgres, Redis or a bucket from [Services](#services). When an app also needs an image of its own, such as a worker or a database that Fly.io doesn't run, it goes in the same Machine as a container. The containers are listed in `containers.json`, which `fly.toml` names. Ghost runs MySQL this way.

In `fly.toml`:

```toml
container = "web"                     # the container that runs the image from [build]
machine_config = "containers.json"
```

In `containers.json`:

```json
{
  "containers": [
    { "name": "web", "image": ".",
      "restart": { "policy": "always" },
      "secrets": [{ "env_var": "DATABASE_URL", "name": "DATABASE_URL" }] },
    { "name": "worker", "image": "docker.io/example/worker:1.2.3@sha256:…",
      "restart": { "policy": "always" },
      "secrets": [{ "env_var": "DATABASE_URL", "name": "DATABASE_URL" }] }
  ]
}
```

- **A container gets only the secrets it lists.** With no `secrets` list it gets none. `[env]` reaches every container.
- **`[[files]]` in `fly.toml` doesn't reach a container,** and nothing warns. Put the file in the container's own `files`, such as `"files": [{ "guest_path": "/etc/app.conf", "raw_value": "…" }]`, with its contents in Base64.
- **Every container has `"restart": { "policy": "always" }`,** the main one too. Without it, a container stays stopped when its program ends normally, and after 10 failed restarts. The health check asks only the main container, so nobody sees that a worker or a queue is gone.
- **The containers share the Machine's network and its volume.** They reach each other at `127.0.0.1`, and each one sees the volume at the `[[mounts]]` destination.
- **A container that keeps data has a `stop` setting,** such as `{ "signal": "SIGTERM", "timeout": "20s" }`. Without it, the database is cut off when the Machine stops.
- **A container that keeps data means one Machine.** A second Machine would start with its own empty copy, so the template can't set `ha = true`.
- **Image names are written in full,** such as `docker.io/library/mysql:8.4.13@sha256:…`. flyctl refuses a short name with a digest.
- **An image's own `ENV` wins over the container's `env`.** Docker does the opposite.
- **A file in a container's `files` makes every folder above it owned by root,** `/tmp` included. An app that runs as another user can't write there any more, so mount the file in a folder that the app only reads. `[[files]]` in `fly.toml` leaves the folders as they are.
- **No Compose.** `[build.compose]` drops named volumes and never sets a container's secrets.

An app that needs more than one Machine and a database that Fly.io doesn't run needs a second app. This format doesn't describe one yet.

## Values

A value in `[secrets]`, `[env]` or a step can hold text and these placeholders. The list is closed: anything else is an error.

| Placeholder | Gives | Secret |
|---|---|---|
| `${random:N}` | N random letters and digits | yes |
| `${hex:N}` | N random bytes, as 2N hex characters | yes |
| `${rsa_pem:2048}` | A new RSA private key, as PKCS#8 PEM text that starts with `-----BEGIN PRIVATE KEY-----`. Also `3072` and `4096` | yes |
| `${rsa_jwks:2048}` | A new RSA private key for RS256, as a JWKS on one line: `{"keys":[{…}]}`. Also `3072` and `4096` | yes |
| `${vapid.private_key}`, `${vapid.public_key}` | The two halves of a new Web Push key pair, called VAPID keys: P-256, in base64url with no padding | yes |
| `${app.name}` | The app's name | no |
| `${app.host}` | `<name>.fly.dev` | no |
| `${app.url}` | `https://<name>.fly.dev` | no |
| `${org.slug}` | The slug of the organization that the template was deployed to. In a step only | no |
| `${postgres.url}` | The full connection URL, with the password | yes |
| `${postgres.host}`, `${postgres.port}`, `${postgres.user}`, `${postgres.database}` | One part of it | no |
| `${postgres.password}` | The password | yes |
| `${redis.url}` | The full Redis URL, with the password | yes |
| `${storage.bucket}`, `${storage.endpoint}`, `${storage.region}` | The bucket's name, its S3 endpoint and its region | no |
| `${storage.access_key_id}`, `${storage.secret_access_key}` | The bucket's key | yes |
| `${secrets.NAME}` | The value of a secret or an input called NAME. In a step's `copy` or `text` only | yes |
| `${inputs.NAME}` | The value of an input called NAME. In a step's `copy` or `text` only | yes |

- **A secret value goes only in `[secrets]`.** A value marked "Secret: yes" is an error in `[env]`. `[env]` ends up in `fly.toml`, and the deployment's record keeps that text.
- **A key is a secret's whole value.** The `rsa_*` and `vapid.*` placeholders go in `[secrets]` only, with no text around them. The launch makes them right before it sets the secrets, and no step can show one: a step's `copy` that names one gives the command that reads it. Many apps make their own keys on the volume at the first start, so check that before you add one.
- **Use both VAPID halves.** They come from one pair, and the public half goes in `[secrets]` too.
- **On a Sprite,** `${app.url}` and `${app.host}` give the Sprite's address, the same as `PUBLIC_URL`.
- **Text around a placeholder is allowed.** Libredesk's admin password must hold an uppercase letter, a lowercase letter, a digit and a symbol, so it is `"Ld1-${random:24}"`.
- **Postgres means the direct address,** never a connection pooler. Some apps hold a session lock or prepare their queries, which a pooler breaks.
- **`${secrets.NAME}` shows a value once.** A Fly.io secret can't be read back, so a step is the only place where the user sees a generated value, once, when the launch ends. After that, a `copy` that is only the secret shows the command that reads it: `fly ssh console -a <app> -C "printenv NAME"`. Inside other text, the step shows `<NAME>` in its place. Name a secret that the user needs to sign in, and nothing else.

### Secret files

Some apps read a secret from a file. `[secret_files]` holds the file's text, and `[[files]]` in `fly.toml` says where the file goes. InfluxDB reads its first admin token from a JSON file:

```toml
[secrets]
INFLUXDB3_AUTH_TOKEN = "apiv3_${random:64}"

[secret_files]
ADMIN_TOKEN_FILE = '{"token":"${secrets.INFLUXDB3_AUTH_TOKEN}","name":"_admin"}'
```

```toml
# fly.toml
[[files]]
  guest_path = "/etc/influxdb3/admin-token.json"
  secret_name = "ADMIN_TOKEN_FILE"
```

Each entry becomes an app secret that holds the text in Base64, because a Machine expects that when a file comes from a secret. The text can hold `${secrets.NAME}` and no other placeholder. NAME is a value in `[secrets]` made of text, `${random:N}` and `${hex:N}`, so an input or a key can't go in a file. A step can't name a secret file: name the secret inside it.

## Inputs

An input is a value that only the user has, such as an API key or the admin's email. Each one becomes an app secret with the input's name, so what the user types never lands in `fly.toml`.

```toml
[inputs.WEBUI_ADMIN_PASSWORD]
label = "Admin password"
type = "password"
required = true
default = "${random:24}"
max_bytes = 72
help = "Anyone with it can read your chats and use your API key."

[inputs.OPENAI_API_BASE_URL]
label = "AI provider"
type = "select"
options = [
  { label = "OpenAI", value = "https://api.openai.com/v1" },
  { label = "OpenRouter", value = "https://openrouter.ai/api/v1" },
]
default = "https://api.openai.com/v1"
```

| Key | Type | Required | What it does |
|---|---|---|---|
| `label` | string | yes | What the form shows. |
| `type` | string | yes | `text`, `email`, `password` or `select`. |
| `required` | boolean | no | Default `false`. The launch stops, before it creates anything, when a required input has no value. |
| `default` | string | no | Used when the user leaves the input empty. Plain text, `${random:N}` or `${hex:N}`, with text around it if the app needs one, such as `"Oo1-${random:24}"` for a password rule. To show a generated one to the user, name it in a step's `copy`. For `select`, one of the option values. |
| `options` | list of tables | for `select` | Each has a `label` that the user sees and a `value` that the app gets. |
| `max_bytes` | integer | for `password` | The longest value the app accepts. The launch refuses a longer one. Open WebUI starts with no admin when the password is over 72 bytes, and the first stranger to sign up becomes the admin. |
| `help` | string | no | One or two lines under the input. |
| `link` | string | no | The page where the user gets the value, such as the provider's API keys page. The form shows it beside the label. |
| `link_text` | string | with `link` | The link's text. Name the provider, since it also shows away from the input: `"Get an OpenRouter key"`, not `"Get a key"`. |

Not covered yet: inputs that go together, such as the two or three values of one sign-in provider, a choice between services (such as Managed Postgres or Postgres in the app's own Machine), and a link to a blueprint.

## Targets

A template runs on a Machine, on a Sprite, or on either. List only the targets that were tested, and recommend one.

```toml
[targets]
recommended = "machine"

[targets.machine]
why = "Stays on, so a group can use it at any time and scheduled automations run."

[targets.sprite]
why = "For one person: it sleeps when nobody uses it, and wakes in about 3 seconds."
setup = "sprite/setup.sh"
auto_idle = true
```

| Key | Type | Required | What it does |
|---|---|---|---|
| `recommended` | string | yes | `machine` or `sprite`. It must be one of the listed targets. |
| `machine.why` | string | yes, with a Machine | One line for the gallery: why a Machine fits. `fly.toml` holds the rest. |
| `sprite.why` | string | yes, with a Sprite | One line: why a Sprite fits. |
| `sprite.setup` | string | yes, with a Sprite | A script in the folder that installs the app on a plain Sprite and starts it as a service. |
| `sprite.auto_idle` | boolean | no | Default `true`: the Sprite sleeps when nobody uses it. |
| `sprite.require_sprites_2` | boolean | no | Default `false`. `true` stops the deploy before it makes the Sprite unless the organization makes new Sprites on Sprites 2. Set it when the template can't work on Sprites 1. |

Which target fits:

| Target | For | Examples |
|---|---|---|
| Machine | Anything that must stay up or serve the public | Monitors, chat bots, webhook receivers, sites, analytics, apps with Postgres or a second process |
| Sprite | A tool for one person, who opens it, uses it and leaves | A personal chat site or agent used from a browser |

The setup script gets each input as an environment variable, and `PUBLIC_URL`, the Sprite's address. It makes its own generated values and keeps them in the Sprite. A second run with a new version upgrades the app in place. `open-webui/sprite/setup.sh` is the example.

On Sprites 2, `sprite-env services create` with unchanged arguments leaves the old process running. Run `sleep 2` after it, then `sprite-env services restart <service>`. A restart during the create is refused with `sprite_operation_in_progress` and still exits 0. If the app reports its version, the ready check compares it with the version the script installed. `relate/sprite/setup.sh` does all of this. Otherwise, the ready check passes only when the process on the app's port started during this run, as `new_process` in `marimo/sprite/setup.sh` checks.

The script pins the Node or Python version that the app needs, and doesn't use the Sprite's own. In December 2026, Sprites 2, which new customers get, comes with Node 26 and Python 3.14, and Sprites 1 with Node 24 and Python 3.13. For Python, use `uv`, such as `uv venv --python 3.13`. For Node, download the version from [nodejs.org](https://nodejs.org/dist/) into the app's folder.

If the install is slow, the script can start the app from a prebuilt image and install it only when the image can't be used. See [An image for a Sprite](CONTRIBUTING.md#an-image-for-a-sprite).

## Steps

Steps tell the user what to do when the launch ends: create the admin, save a password, open the app. The deployment's page shows them in order, numbered when there are two or more. Hermes Agent's:

```toml
[[steps]]
title = "Connect from your terminal"
text = "Leave this running."
copy = "fly proxy 9119 -a ${app.name}"

[[steps]]
title = "Save your password"
copy = "${secrets.HERMES_DASHBOARD_BASIC_AUTH_PASSWORD}"

[[steps]]
title = "Sign in as admin"
text = "Hermes takes about two minutes to start."
link = "http://localhost:9119"
link_text = "Open Hermes Agent"
```

| Key | Type | Required | What it does |
|---|---|---|---|
| `title` | string | yes | What to do, in a few words. |
| `text` | string | no | One line under the title. |
| `copy` | string | no | A command or a value, in a box with a copy button. |
| `link` | string | no | The URL that the step's button opens. |
| `link_text` | string | with `link` | The button's text, such as `"Create account"`. |

A step has `copy` or `link`, not both. Both can hold `${app.name}`, `${app.host}`, `${app.url}` and `${org.slug}`, and so can `text`. A `copy` and a `text` can also hold `${secrets.NAME}` and `${inputs.NAME}`, alone or inside other text. Write a `text` that is true with and without the values, because a later visit shows `<NAME>` in their place.

**A value inside a command on the Machine.** When a command on the Machine needs a secret or an input, write it as `$NAME` and let the Machine fill it in. HedgeDoc's step makes the first account with a generated password:

```toml
copy = "fly ssh console -a ${app.name} -C 'sh -c \"bin/manage_users --add you@example.com --pass $HEDGEDOC_FIRST_PASSWORD\"'"
```

Every secret and input is an environment variable on the Machine, so the command itself never holds the value, and neither does the user's shell history. The single quotes keep the user's own shell from reading `$NAME`, and `sh -c` reads it on the Machine. For a value that only the user has, add an [input](#inputs) and use its name the same way. With several containers, the command runs in the one that `fly.toml` names in `container`, and that container must list the secret. This works only for a command that runs on the Machine, in an image that has a shell.

**A value inside any other command.** For a command that runs on the user's computer, or in an image with no shell, put `${secrets.NAME}` or `${inputs.NAME}` in it. Browserless's step takes a first screenshot with the generated token:

```toml
copy = "curl '${app.url}/screenshot?token=${secrets.TOKEN}' …"
```

The page fills in the value once, right after the launch, so the user copies a command that is ready to run. The command then holds the value, and so does the user's shell history. A value goes into a command only when it is letters, digits and `_@%+=:,./-`, because a shell reads other characters as more than text. If a user types a password with a space or a quote in it, the command shows `<NAME>` in its place. A `${random:N}` or `${hex:N}` value always fits.

## `about.md`

`about.md` is the template page's marketing copy. It draws in a person who is looking for the app or for an alternative to a hosted service, answers the questions they search for, and leads them to the Deploy button. The README stays the deploy notes: setup, updates, backups, limits and the test record. The page shows the name, summary, cost and services from the catalog, so `about.md` doesn't repeat them. `n8n/about.md` is the example.

A template may have an `about.md`, and every rule below applies when it does. Templates without one get it in a later pass.

It starts with the lead, which has no heading of its own, then has these headings in this order, with the template's `name` in place of `<Name>`:

| Heading | What goes under it |
|---|---|
| None: the lead | The win for the reader in one sentence, then what the app is and why people pick it, in the words they search for ("a self-hosted alternative to Zapier"). Then one sentence on what this template gives them. The first mention of the app's name links to its website. |
| `## What you can do with <Name>` | 4 to 6 uses, as a list, each with a bold lead-in that names the benefit. |
| `## <Name> compared with other tools` | The 2 to 4 tools people weigh it against, hosted and self-hosted, each under a `### <Name> vs <Tool>` heading: one real difference and when to pick which. |
| `## <Hosted plan> or self-hosting` | Only when the app's makers sell a hosted plan, such as `## n8n Cloud or self-hosting`. What each gives, with a link to their pricing page. |
| `## Hosting <Name> on Fly.io` | What the template sets up so the reader has nothing to configure: the Machine or Sprite, its database or Volume, its address and its secrets. |
| `## Why run <Name> on Fly.io` | 3 to 5 reasons that hold for this app, at least one of them not true of every app. |
| `## After you deploy` | The 2 to 4 first steps that show how quick the start is, then one line that the deploy notes below, the README, cover updates and backups. |
| `## Questions` | 5 to 8 questions people search for: is it free, what does it cost to self-host, the alternatives, moving from the hosted version, their own domain, whether their data is safe. Each is a `###` heading that ends in `?`, with the answer in two or three sentences under it. The cost question, `### How much does it cost to …?`, starts its answer with `{cost}`. |
| `## Deploy <Name> on Fly.io` | A short close: what happens when the reader chooses Deploy, and what they do first. |
| `## Links` | The app's website, source and docs, the hosted plan's pricing page if there is one, and the Fly.io docs that apply. |

- **1,000 to 1,500 words,** counting headings and link text, not URLs.
- **No price and no list of services or sizes.** The page shows those from the catalog, so they stay right when the template changes. Link a vendor's pricing page instead of typing its prices.
- **The cost answer starts with `{cost}`.** The page puts the template's cost from the catalog in its place: about what a Machine costs a month in Ashburn (`iad`), with what is extra, and what a Sprite costs for each hour it is awake. After it, say what the cost covers and what else is billed, such as a model provider, without repeating it.
- **No secrets and no placeholders** such as `${app.url}`. `{cost}` is the one exception.
- **Steps, caveats and test numbers go in the README.** Its `## Update and back up` section holds the steps for updates, backups, keys and lost passwords, so nothing is lost when a page moves to v2. The page keeps one command at most, for a custom domain.
- **True, and easy to check.** No invented feature, wrong price or claim a reader could disprove in a minute on the app's site, a rival's site or [docs.fly.io](https://docs.fly.io). Compare tools fairly: say when the other one is the better pick.
- **Plain words.** Say what the app does for the reader, not words that any app could claim, such as "powerful" or "seamless".

A v1 page, with the six headings `What you can do with <Name>`, `Hosting <Name> on Fly.io`, `After you deploy`, `Why run <Name> on Fly.io`, `Questions` and `Links`, 3 to 5 questions and 400 to 700 words, stays valid until its template gets a v2 page.

## Rules for a template

1. **The image is public and pinned by digest:** `image = "louislam/uptime-kuma:2.5.13@sha256:…"`. That includes every image in `containers.json`.
2. **`fly.toml` has no `app` and no `primary_region`.** The launch adds both.
3. **One Machine for each process,** unless the template sets `ha = true`.
4. **The first admin is made only through a setting that the app supports,** such as Open WebUI's `WEBUI_ADMIN_EMAIL`. Never with a script: a script depends on the app's internals, and a new version can break it. If the app has no such setting, a step tells the user to create the admin, or change the default login, right away.
5. **Every `password` input has `max_bytes`.**
6. **Anything secret goes in `[secrets]`,** never in `[env]` or in `fly.toml`.
7. **Generated values are made once, at the first launch, and kept.** No later deploy, upgrade or redeploy makes a new one. Apps such as n8n and Metabase encrypt saved data with them.
8. **The folder holds only what the template needs:** `fly.toml`, `fly-template.toml`, `README.md`, the logo, `about.md` if it has one, `containers.json` if the app has several images, and the Sprite's setup script if it has one. A file that `fly.toml` reads, such as one in `[[files]]`, is allowed when the app can't run from its public image without it.
9. **The README is for users up to `## Last tested`.** The template page shows the README above that heading and nothing below it. "Last tested" and the logo's source come last, and nothing a user needs goes after them. The page does read one thing there: its "First deploy" time is the first time in the table's top row. So the top row is the recommended target's, and its time cell starts with the total, such as "70 s, 4 s of it to create".
10. **A file that `fly.toml` names sits in the folder itself.** Each `[[files]]` `local_path` and the `machine_config` file is a bare name, such as `local_path = "settings.js"`, with no `/` or `..`. The dashboard deploys with no copy of the folder: it sends each file's contents with the config, as the `[[files]]` entry's `raw_value` and as `machine_config` JSON. `[build]` holds only `image`, because nothing is built.
