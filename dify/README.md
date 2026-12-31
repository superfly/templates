# Dify

[Dify](https://dify.ai) is a platform for building AI apps, chatbots and workflows in the browser. This template runs Dify 1.21.1 with its plugin service and code sandbox, as nine containers in one Machine, with Managed Postgres.

## What it creates

- **One Machine:** `shared-cpu-4x` with 4 GB and 1 GB of swap, always on. Its containers are nginx in front, Dify's web page, API, worker, scheduler, plugin service and code sandbox, a proxy for outgoing requests, and Valkey for the queue.
- **One Managed Postgres cluster** on the `dev-256` plan. It holds your apps, the plugin list and the search index for your documents, which uses the `vector` extension.
- **One volume:** 10 GB at `/var/lib/dify`, for uploaded files, installed plugins and the queue of background jobs, so a restart loses no waiting job. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Generated secrets,** such as `INIT_PASSWORD`, which the first page asks for. The mail settings are secrets too, and wait for your mail server. See [Email](#email). Only nginx listens on the public address, and Valkey has a password.
- **One open port on the private network:** other apps in your Fly.io organization can reach the code sandbox's API on port 8194. It runs code only for a caller with the generated key, and it refuses Dify's default key.

Destroying the app also destroys the volume. The database is separate: `fly mpg destroy <cluster id>`.

## Monthly cost

About $32.29 in Ashburn (`iad`): $26.79 for the Machine, $4.00 for Postgres and $1.50 for the volume. Outbound data and your model provider's tokens are extra.

## First sign-in

1. Copy the setup password from the first step. `fly ssh console -a <app> --container api -C "printenv INIT_PASSWORD"` also shows it.
2. Open `https://<app>.fly.dev/install`, paste it, and make the admin account. Nobody can make it without that password.
3. In **Integrations > Model Provider**, install a provider and paste its API key.

## What the code sandbox can do

Code steps and templates run Python or JavaScript in Dify's sandbox. The containers of a Machine share one network, so the template takes the network away from that code.

| Code in a workflow | |
|---|---|
| Work with text, numbers, dates and JSON | Yes |
| Use most of Python's standard library, and Jinja | Yes |
| Open a network connection, to the internet, your private network or the other containers | No |
| Read Dify's files or settings, or start a program | No |
| Start threads, or use `asyncio` or `requests` | No |
| Run for more than 15 seconds | No |

To call a web service, use an **HTTP Request** step. It goes through Dify's proxy, which refuses private addresses.

The list of allowed system calls is `ALLOWED_SYSCALLS` on the `sandbox` container. Don't remove it: with Dify's default list, code in any workflow can reach the other containers and the private network of your Fly.io organization. This list also allows `clone3` (435). Dify's default leaves it out, and 12 of 600 Python runs then failed at random in a load test. With it, none did.

**Plugins aren't in the sandbox.** A plugin is a program that runs next to Dify, so install only the ones that you trust. Dify refuses plugins without a Marketplace signature.

## Email

Invitations and password resets need a mail server. This command connects yours and restarts Dify, which takes a minute or two:

```sh
fly secrets set -a <app> MAIL_TYPE=smtp MAIL_DEFAULT_SEND_FROM=dify@example.com SMTP_SERVER=smtp.example.com SMTP_USERNAME=<user name> SMTP_PASSWORD=<password>
```

It uses port 465. For port 587, add `SMTP_PORT=587 SMTP_OPPORTUNISTIC_TLS=true`.

## Optional settings

- **The nginx and proxy settings** are in `containers.json` as base64 text, in `raw_value`. `echo '<text>' | base64 -d` shows a file.
- **Every other setting** is in Dify's [list of variables](https://docs.dify.ai/en/self-host/configuration/environments). A setting under `[env]` reaches all containers. A secret reaches only the containers that list it.

## Known limits

- **One Machine only.** A deploy stops Dify for a minute or two. Soon after a launch or a busy hour it can take 8 minutes, because the shared CPU has used up its credit.
- **Dify and its plugin service share one database.** Dify's own setup uses two, but the database user of a Managed Postgres cluster can't create a second one. Their tables have different names.
- **Dify's new Agent preview is off.** It needs three more services, and one of them gives a model a Linux shell. The Agent under **More basic app types** is there.
- Not tested: a paid model, agents, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. For the files, run `fly volumes snapshots create <volume id>` (`fly volumes list -a <app>` shows the ID).
- **Update:** read the [release notes](https://github.com/langgenius/dify/releases). Change the version and its `@sha256` digest for `web`, `api`, `worker` and `beat` together, and for `plugins` and `sandbox` when the release's `docker-compose.yaml` names a new one. They are in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Then run `fly deploy`. Dify updates its database when it starts.

- **Your own domain:** run `fly certs add <domain> -a <app>` and point its DNS at the app. Then set the new address, replace `<app>.fly.dev` with the domain under `[env]` in `fly.toml`, and run `fly deploy`:

  ```
  U=https://<domain>; fly secrets set --stage CONSOLE_API_URL=$U CONSOLE_WEB_URL=$U SERVICE_API_URL=$U APP_API_URL=$U APP_WEB_URL=$U -a <app>
  ```

## Troubleshooting

- **"operation not permitted" in a Code step.** The code opened a network connection or started a program. Use an HTTP Request step.
- **An HTTP Request step fails for a private address.** The proxy refuses it on purpose.
- **Dify doesn't answer after a deploy.** The API updates its database first. `fly logs -a <app>` shows its progress.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 2 min 2 s |

The setup page refused a wrong password and took the generated one. Python, JavaScript, template and HTTP Request steps ran, and code could not reach the other containers, the database, the private network or the internet. A Marketplace plugin, a document in the search index and a published API worked, with a mock server as the model, and they were still there after a redeploy. With the command under Email, a password reset and an invitation reached a test mail server on ports 465 and 587. Ten callers at once for 20 seconds got no errors and left 1.5 GB of memory free.

The logo is [`favicon.svg`](https://github.com/langgenius/dify/blob/1.21.1/packages/dify-ui-docs/public/favicon.svg) from Dify's repo. Dify is a trademark of LangGenius, Inc. This template is not affiliated with or endorsed by Dify.
