# Web-Check

[Web-Check](https://web-check.xyz) shows what the internet can see about a website: its DNS records, SSL certificate, headers, open ports, trackers, server location and about 30 other things, on one page. This template runs the official image, version 2.4.10, on a private Machine that only your Fly.io organization can reach.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on, with **no public address**. You open it through `fly proxy` from your computer.
- **No volume and no secrets.** Web-Check keeps no results.

## Why it's private

Web-Check has no login, and it opens any address you give it. In the test, a copy with a public address also opened another app on the organization's private network, by its `.internal` name. Anyone who found the URL could have done the same. The `API_BLOCKED_HOSTS` setting checks only the address that someone enters, not where that page redirects, so it isn't enough. This template has no public address.

## Monthly cost

About $13.39 in Ashburn (`iad`), for the Machine. There is no volume.

## First sign-in

You need [flyctl](https://docs.fly.io/flyctl/install) on your computer.

1. Open the tunnel and leave it running: `fly proxy 3000 -a <app>`. If port 3000 is busy on your computer, use another, such as `fly proxy 13000:3000 -a <app>`, and open that port.
2. Open `http://localhost:3000`, enter a domain and wait about 30 seconds.

Anyone in your Fly.io organization can open it the same way.

## Which checks need a key

Everything works without a key except three things:

| Check | Secret to set | Where the key comes from |
|---|---|---|
| Quality (Google Lighthouse scores) | `GOOGLE_CLOUD_API_KEY` | [Google Cloud](https://cloud.google.com/api-gateway/docs/authenticate-api-keys), free |
| Shodan (known services on the server) | `SHODAN_API_KEY` | [Shodan](https://account.shodan.io), free account |
| Threats (malware and phishing lists) | `GOOGLE_CLOUD_API_KEY` and `CLOUDMERSIVE_API_KEY` | Google Cloud and [Cloudmersive](https://account.cloudmersive.com) |

Set them with `fly secrets set <NAME>=<key> -a <app>`. The Machine restarts with them.

## Known limits

- **Some checks fail on some sites.** In the test, the tech stack check worked for GitHub and Wikipedia and failed for two other sites, and the TLS connection check timed out on two of three. Select the retry button on that card, or read the rest.
- **One scan at a time is best.** Two of the checks start a browser. Three screenshots and three tech stack checks at once gave the three screenshots, and all three tech stack checks failed.
- **2 GB is the size.** At `shared-cpu-1x` with 1 GB, one scan worked, but ten browser checks at once all timed out and left 112 MB free.
- **Outside services see what you check.** Several cards ask public services, such as SSL Labs and the Internet Archive, about the domain. The page also loads icons from other sites.
- **Check only sites you may check.** The ports card tries common ports on the server.
- Not tested: the checks that need a key, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. There is nothing to back up.
- **Turn checks off:** list them in `API_DISABLED_CHECKS` under `[env]` in `fly.toml`, such as `API_DISABLED_CHECKS = "ports,trace-route"`, and deploy.
- **Use it from a script:** with the tunnel open, `curl 'http://localhost:3000/api/ssl?url=example.com'` gives one check as JSON, and `/api?url=example.com` gives all of them. Apps in the same organization call `http://<app>.internal:3000`.

## Troubleshooting

- **`localhost:3000` doesn't answer.** Check that `fly proxy` still runs. If it says the port is in use, run `fly proxy 13000:3000 -a <app>` and open `http://localhost:13000`.
- **Many cards time out.** Another scan is running, or the Machine has less than 2 GB.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 32 s |

Full scans of two sites through `fly proxy` finished in 25 and 27 seconds, with screenshots, and a scan from the web page worked after a restart and a redeploy. The app had no IP address.

The logo is [`.github/web-check-logo.png`](https://github.com/lissy93/web-check/blob/e1c4b2ad422d71507737df0526b4bc72be16da33/.github/web-check-logo.png) from the Web-Check repo.
