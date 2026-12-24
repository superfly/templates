LibreSpeed is a speed test you host yourself. It measures download, upload, ping and jitter in the browser, between the person who runs it and your own server, with nothing to install. People use it to check the route to the place their apps run, which a public speed test doesn't show. It is open source under the LGPL.

## What you can do with LibreSpeed

- Send the link to a customer who says your app is slow, and see their speed to your region.
- Compare office Wi-Fi with a phone connection, or a VPN with no VPN.
- Run the stability test at `/stability.html` for up to 5 minutes to chart ping and count failed requests, then export a CSV.
- Show the visitor their IP address and internet provider, looked up in a file on the server.
- Put your own name on it with `TITLE`, or switch to the newer look with `USE_NEW_DESIGN`.

## Hosting LibreSpeed on Fly.io

LibreSpeed is a small PHP app on Apache, with the test itself in JavaScript in the visitor's browser. It needs no database unless you want to keep results. What it does need is bandwidth: a test sends and receives as much as the connection allows for several seconds.

This template runs LibreSpeed on one VM that stops when nobody uses it, which Fly.io calls a Machine, with no disk of its own. The next visit starts it again, so the first page takes a moment to load.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app and select Start. There is no account to make.
2. Share the URL only with people who need it. LibreSpeed has no sign-in, so anyone with the link can run a test, and each test adds to the outbound data Fly.io bills.
3. To change the look, add settings such as `TITLE = "Office speed test"` or `USE_NEW_DESIGN = "true"` under `[env]` in `fly.toml`, then run `fly deploy`.
4. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. Unless you keep results, there is nothing to back up first.

## Why run LibreSpeed on Fly.io

- **Test the region your apps use.** Launch it where they run, and the result covers the path your users take.
- **Idle between tests.** A speed test is used now and then, and a stopped Machine isn't billed for CPU or memory.
- **A link anyone can open.** The app has an HTTPS address from the first deploy, so a customer in another city can run the test from a browser.

## Questions

### What does the result measure?

The path from the browser to the nearest Fly.io edge server, and from there to the region your Machine runs in. Someone far from that region sees a higher ping.

### Why is it different from other speed tests?

Most of them pick a server close to you. This one always uses yours, so distance and the route to that region count too. A slower result can still mean your local connection is fine.

### Can I test more than one region?

Yes. Launch one app in each region and open them in turn.

### Are results saved?

No, telemetry is off, although the app's Privacy link says it's on. To keep results:

1. Run `fly secrets set PASSWORD=<password> OBFUSCATION_SALT=0x$(openssl rand -hex 4)`. Use only letters and numbers in the password. Do this first, because the image's default password is `password`.
2. Under `[env]`, set `TELEMETRY = "true"`, `ENABLE_ID_OBFUSCATION = "true"` so nobody can open results by counting up from 1, `REDACT_IP_ADDRESSES = "true"` to leave out visitors' addresses, and `GDPR_EMAIL` to the contact for the privacy notice.
3. Create a disk, a Volume, with `fly volumes create speedtest_data -r <region>`, in the region `fly status` shows. Under `[[mounts]]`, set `source = "speedtest_data"` and `destination = "/database"`, then run `fly deploy`.

The results are then at `/results/stats.php`.

### How do I use my own domain?

Run `fly certs add <domain>` and point its DNS at the app. LibreSpeed has no address setting to change.

## Links

- [LibreSpeed website](https://librespeed.org)
- [LibreSpeed source on GitHub](https://github.com/librespeed/speedtest)
- [Docker settings](https://github.com/librespeed/speedtest/blob/master/doc_docker.md)
- [Add a Volume to an app](https://docs.fly.io/launch/volume-storage)
- [Fly.io regions](https://docs.fly.io/reference/regions)
