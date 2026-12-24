# Local Deep Research

[Local Deep Research](https://github.com/LearningCircuit/local-deep-research) is an AI research assistant. You ask a question, and it searches the web and sources such as arXiv, PubMed and GitHub, reads the results with your AI model, and writes a report with citations. This template runs the official image, version 2.1.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on, so research keeps running after you close the tab.
- **One volume:** 1 GB at `/data`, for each user's encrypted database, the reports and the logs.

It asks for nothing at launch. Your model and its API key go in **Settings** after you register, and stay in your own encrypted database.

## Monthly cost

About $6.85 in Ashburn (`iad`): $6.70 for the Machine and $0.15 for the volume. Model calls and paid search engines are billed by their providers.

## First sign-in

1. Open `https://<app>.fly.dev/auth/register` right after the deploy and create your account. Until you close sign-up, anyone who opens the URL can register.
2. Close sign-up: `fly secrets set LDR_APP_ALLOW_REGISTRATIONS=false -a <app>`. The Machine restarts, and the register page then refuses everyone.
3. In **Settings**, pick your model provider and add its API key, then pick the search engines.
4. Ask your first question.

## Known limits

- **Each account's data is encrypted with its password.** A lost password can't be reset: the account's research is gone with it.
- **One Machine only.** The data is in SQLite files on one volume, so a second Machine would be a separate site.
- **1 GB was measured without research running.** With 10 signed-in visitors at once, about 360 MB stayed free. If long research runs out of memory, run `fly scale memory 2048 -a <app>`.
- **5 sign-in tries in 15 minutes from each address.** `LDR_SERVER_TRUSTED_PROXY_COUNT = "2"` in `fly.toml` makes Local Deep Research count each visitor's own address.
- Not tested: a research run (it needs a model API key), and local embedding models.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 1 min 25 s |

The first account registered and signed in, a wrong password was refused, and pages redirected visitors who weren't signed in. After `LDR_APP_ALLOW_REGISTRATIONS=false`, a new registration was sent to the sign-in page and made no account. The account and a saved setting survived a restart, a redeploy and an upgrade from 2.0.8. At `shared-cpu-1x` with 1 GB, 10 signed-in visitors at once on the home page for a minute got 925 pages with no errors, and 367 MB stayed free.

On Dec 24, one address entered wrong passwords until it was refused. The right password still worked from another address, and a faked address header didn't get around the limit.

The logo is [`src/local_deep_research/web/static/favicon.png`](https://github.com/LearningCircuit/local-deep-research/blob/f1037dc686ac4e5e43f0bf0ab558cca9071ca646/src/local_deep_research/web/static/favicon.png) from the Local Deep Research repo.
