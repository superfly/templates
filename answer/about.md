Apache Answer is a question and answer site you host yourself, like a small Stack Overflow. People ask, answer and vote, the asker accepts the answer that worked, and search and tags bring it back the next time. It is open source under the Apache License 2.0.

## What you can do with Apache Answer

- Collect the questions your support team keeps getting on a public site that search engines can read.
- Run a private site for your company, where only signed-in people can read.
- Let regulars help run the site: reputation from votes unlocks rights such as editing.
- Let an AI tool search your questions and answers through the built-in MCP server, with an API key you make.
- Turn on an assistant that answers from your site's posts, with your own API key from OpenAI, Anthropic or Google.

## Hosting Apache Answer on Fly.io

Apache Answer is one Go program with its settings, uploads and SQLite database in one data folder. Its docs suggest SQLite for trying it out and MySQL for actual use, and it can't move a site from one to the other, so decide early.

This template runs Apache Answer on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data folder. It installs itself with the emails and password you type at launch, so no setup page is left open.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Sign in with your admin email and password. Set the site's name under Admin > Advanced > General, and change the time zone from Shanghai under Admin > Appearance > Interface.
2. Choose who can read and join. At first, anyone can. For a private site, turn on "Login required" under Admin > Advanced > Security and turn off "Allow new registrations" under Admin > Advanced > Login.
3. Add a mail server under Admin > Advanced > SMTP. Until then, people who sign up can't confirm their email address, so they can't post.
4. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
5. For a backup, open the site to start the Machine, then run `sqlite3 /data/answer.db ".backup /data/backup.db"` in `fly ssh console`. Copy it off with `fly ssh sftp get /data/backup.db`, and the uploads with `fly ssh sftp get -R /data/uploads`.

## Why run Apache Answer on Fly.io

- **A quiet forum costs only its storage.** The Machine stops when nobody visits, and a stopped Machine isn't billed for CPU or memory.
- **Accounts, posts and uploads are on one Volume, encrypted at rest.** Fly.io snapshots it every day and keeps each snapshot for 5 days.

## Questions

### Can people join without email set up?

Yes. Add each person under Admin > Community > Users, and they can post at once. Or turn off "Require email verification" under Admin > Advanced > Login, and anyone who signs up can post without a check.

### I lost the admin password. How do I get back in?

Open the site to start the Machine, then run `answer passwd -e <admin email>` in `fly ssh console`. Type a new password, then `y`. Changing the secret on Fly.io does nothing after the first start.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, then change Site URL under Admin > Advanced > General. Without that change, links in emails keep the old address.

### Can people sign in with Google or GitHub?

Not with this image as it is. It has a general OAuth2 plugin, under Admin > Plugins, for a provider you set up yourself. Anyone with an account there can then join, even with sign-up closed, unless you fill in "Allowed email domains" under Admin > Advanced > Login. The Google, GitHub and LDAP plugins need an image of your own.

## Links

- [Apache Answer website](https://answer.apache.org)
- [Apache Answer source on GitHub](https://github.com/apache/answer)
- [Apache Answer docs](https://answer.apache.org/docs)
- [Apache Answer plugins](https://answer.apache.org/plugins)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
