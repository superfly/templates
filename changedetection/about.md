changedetection.io watches web pages and tells you when they change. It checks each page on a schedule, keeps every changed version and shows you what was added and removed. People use it to follow prices, job posts, software releases and government notices. It is open source under the Apache 2.0 license.

## What you can do with changedetection.io

- Hear when a product is back in stock or its price drops, if the page's metadata lists them.
- Watch one part of a page, picked with a CSS or XPath filter.
- Get an alert only when a word you choose appears.
- Watch a JSON API or a PDF file.
- Have a model from OpenAI, Anthropic or Google summarize changes, with your own API key.

## Hosting changedetection.io on Fly.io

changedetection.io is one Python program with its own scheduler. It needs no database: the settings, the watches and the saved versions are files in one folder. It checks each page every 3 hours until you set another time. It keeps all versions by default, so limit the history in Settings before the folder grows too large.

This template runs changedetection.io on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for that folder. It fetches pages as plain HTML and doesn't run a browser.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open Settings and set a long password right away: wrong guesses cost only a 10-second wait. Until you do, anyone who opens the address can change your watches and read the API key. If you waited, also select Regenerate API key on the API tab, because the old key still works after you set a password. So does the RSS link, and the app can't renew it.
2. On the home page, delete the two example watches and add your own page.
3. Open Notifications, add a service such as Slack, Telegram or Discord, and send a test. Email needs your own mail server.
4. A new version can rewrite the saved files. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
5. Fly.io snapshots the Volume daily and keeps each snapshot for 5 days. For your own copy, open Backups in Settings, create a backup and download the zip. Keep it private: it holds the API key, any AI key and your notification addresses. Restore brings back watches and groups, not settings.

## Why run changedetection.io on Fly.io

- **Checks run while your computer is off.** The Machine stays on for the scheduler.
- **A feed reader can follow your changes.** A hosted reader can subscribe to the app's RSS feed.
- **Your notification tokens are on an encrypted disk.** Your Slack, Telegram and mail settings contain tokens and passwords, and their Volume is encrypted at rest.

## Questions

### Can it watch pages that need JavaScript?

Not as launched. They need a separate Chrome service, such as [sockpuppetbrowser](https://github.com/dgtlmoon/sockpuppetbrowser), and its address in `PLAYWRIGHT_DRIVER_URL`. Browser Steps, the Visual Selector and screenshots need it too.

### Why did I get no alert?

Check that the notification service's test arrives. The first check of a page only saves a version to compare with, so no alert comes before the page changes.

### Can several people have their own accounts?

No. There is one password and no user names, so everyone edits the same watches.

### What if I forget the password?

In `fly ssh console`, run `touch /datastore/removepassword.lock`, then run `fly apps restart <app>` on your computer. That removes the password, so open Settings and set a new one at once.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, set `BASE_URL` in `fly.toml` to the new address and run `fly deploy`. The `{{diff_url}}` link you can put in alerts keeps the old address until you do.

## Links

- [changedetection.io website](https://changedetection.io)
- [changedetection.io source on GitHub](https://github.com/dgtlmoon/changedetection.io)
- [changedetection.io wiki](https://github.com/dgtlmoon/changedetection.io/wiki)
- [Notification services (Apprise)](https://github.com/caronc/apprise/wiki)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
