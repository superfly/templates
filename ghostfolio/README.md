# Ghostfolio

[Ghostfolio](https://ghostfol.io) is a wealth tracker for stocks, ETFs, funds and crypto. You record what you buy and sell, and it follows the prices, the performance and the mix of your portfolio. This template runs the official image, version 3.108.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on. It runs two containers: Ghostfolio, and Valkey for its cache and job queue. Only Ghostfolio can reach Valkey. It has no volume.
- **One Managed Postgres cluster** on the Developer plan, for your portfolio and the price history.
- **Two generated secrets:** `ACCESS_TOKEN_SALT` protects the stored sign-in tokens. `JWT_SECRET_KEY` signs the sessions.

Destroying the app leaves the Postgres cluster, which keeps costing money until you destroy it too.

## Monthly cost

About $10.70 in Ashburn (`iad`): $6.70 for the Machine and $4 for Postgres. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/en/register` right after the deploy and create the first account. It becomes the admin. Until you make it, anyone who opens the URL can.
2. Save the security token that Ghostfolio shows once. It takes the place of a username and a password, and nobody can recover it.
3. Under **Admin Control**, turn off **User Signup**. Until you do, anyone who opens the URL can make an account of their own. They can't see your portfolio.
4. Under **Portfolio > Activities**, add a purchase, or choose **Import Activities** and drop in a CSV file. Its first line is `Date,Code,DataSource,Currency,Price,Quantity,Action,Fee,Note`, and `DataSource` is `YAHOO` for a stock or an ETF.

## Known limits

- **No connection to a bank or broker.** You type your activities, import a CSV or JSON file, or send them through the API.
- **Free price sources.** Prices come from Yahoo Finance and CoinGecko, which can be late or refuse requests. For coins, CoinGecko gives one year of history without a key. If you bought a coin earlier, choose its Yahoo entry, such as `BTCUSD`, and the whole history loads.
- **A new holding needs a minute.** Until its price history is in, the performance chart is flat.
- **Keep `ACCESS_TOKEN_SALT`.** With another value, no token works.
- **One Machine only.** The cache and the job queue are in its memory. A restart empties them, and Ghostfolio fills them again.
- Not tested: sign-in with OpenID Connect, the MCP server, an upgrade, and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** run `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID) and wait until `fly mpg backup list <cluster id>` shows it finished. Ghostfolio updates its database when a new version starts.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read the [release notes](https://github.com/ghostfolio/ghostfolio/releases) first.
- **Your own copy:** the Developer plan keeps its daily backup for one day. Ghostfolio exports your activities to a file under **Portfolio > Activities**. For everything, run `fly mpg proxy <cluster id>`, then `pg_dump` on your computer.
- **Add a person:** turn on **User Signup**, let them create their account, and turn it off again. Each account sees only its own portfolio.
- **A lost token:** the admin can make a new one for another person under **Admin Control > Users**. Nobody can do that for the admin, so keep that token in a password manager.
- **Compare with an index:** open the index under **Admin Control > Market Data** and turn on **Include in Benchmark / Markets**. It then shows in **Compare with** on the performance chart.
- **Another currency:** add it under **Admin Control > Market Data**.

## Troubleshooting

- **`No exchange rate has been found` in the log.** The history of a currency is missing. Follow [Ghostfolio's own steps](https://ghostfol.io/en/faq/self-hosting).
- **A holding shows no history.** Open **Admin Control > Job Queue** and read the error of the job for that symbol.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.38 | `iad` | 1 min 49 s |

The logo is [`android-chrome-512x512.png`](https://github.com/ghostfolio/ghostfolio/blob/8c482ee64a1055abbe96dfc8941e60d12dbf2e4a/apps/client/src/assets/android-chrome-512x512.png) from the Ghostfolio repository.
