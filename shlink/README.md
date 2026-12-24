# Shlink

[Shlink](https://shlink.io) makes short links on your own domain, counts their visits, and has a REST API. You manage links in the official web client at [app.shlink.io](https://app.shlink.io), which runs in your browser and talks to your server directly. This template runs the official image, version 5.2.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB, always on.
- **One volume:** 1 GB at `/etc/shlink/data`, for the SQLite database. Fly.io takes a snapshot each day and keeps it for 5 days.
- **A generated secret:** `INITIAL_API_KEY`, the first API key. Every API call needs a key.
- **The visitor's address from `Fly-Client-IP`,** a header that Fly.io sets and a visitor can't fake. Shlink has no setting for it, so `fly.toml` puts `ip-address.global.php` in place of Shlink's own file.
- **Short links** use `<app>.fly.dev`. For your own domain, add a certificate with `fly certs add <domain> -a <app>` and set `DEFAULT_DOMAIN`.

## Monthly cost

About $2.34 in Ashburn (`iad`): $2.19 for the Machine and $0.15 for the volume.

## First sign-in

1. Save the API key that the launch shows.
2. Open [app.shlink.io](https://app.shlink.io), choose **Add a server**, and enter `https://<app>.fly.dev` and the API key.
3. Create a short link. Visits show under its stats.

## Known limits

- **No country or city for visits** until you set `GEOLITE_LICENSE_KEY`, a free key from MaxMind.
- **Visitor addresses are anonymized:** Shlink keeps only the first 3 parts of an IPv4 address.
- **Compare `ip-address.global.php` before an upgrade.** It is Shlink's own file with one line changed, `headers_to_inspect`. If `config/autoload/ip-address.global.php` changed in the new version, copy it and change that line again.
- **One Machine only.** The database is SQLite on one volume.
- Not tested: a custom domain, GeoLite and an upgrade.

## Troubleshooting

- **The web client can't connect.** Use the full address with `https://`, and check the key with `curl -H "X-Api-Key: <key>" https://<app>.fly.dev/rest/v3/short-urls`.
- **Lost the API key.** Make a new one with `fly ssh console -a <app> -C "bin/cli api-key:generate"`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 30 s |

The API answered 401 with no key or a wrong key, and the generated key made a short link that redirected with 302. Shlink recorded the visitor's own address, also when the visitor sent a fake one in `CF-Connecting-IP`, `X-Forwarded-For`, `Forwarded`, `True-Client-IP`, `X-Real-IP` or `Fly-Client-IP`. The link and its visits survived a restart and a redeploy. 25 redirects a second for 60 seconds, all 302 and all counted, left 81 MB of 210 MB free. The API answered the web client's CORS check.

The logo is [`public/favicon.svg`](https://github.com/shlinkio/shlink.io/blob/f4052b25023e019a16eb0fd75283c58d0152ed6a/public/favicon.svg) from the shlink.io site repo.
