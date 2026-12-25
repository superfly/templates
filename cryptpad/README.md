# CryptPad

[CryptPad](https://cryptpad.org) is an office suite where the browser encrypts everything before it reaches the server: rich text, Kanban boards, forms, code, slides and a drive. This template runs the official image, version 2026.10.2.

## What it creates

- **One Machine:** `shared-cpu-2x` with 1 GB, always on.
- **One volume:** 3 GB at `/cryptpad/data`, for accounts, documents, uploaded files and the settings from the admin panel. It grows by 3 GB each time it is 80% full, up to 50 GB. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two addresses on one hostname:** the site on `https://<app>.fly.dev`, and CryptPad's sandbox on `https://<app>.fly.dev:8443`. CryptPad draws its pages in the sandbox, so a bug there can't reach the keys in the main address. Fly.io holds the TLS certificate for both.

CryptPad's two settings files, `config.js` and `infra.js`, are in `fly.toml`. They start from CryptPad's own examples and hold no secret.

Destroying the app deletes the volume, with all accounts and documents.

## Monthly cost

About $7.84 in Ashburn (`iad`): $7.39 for the Machine and $0.45 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/register/` and create your account. **Save the password.** It encrypts your documents, and nobody can reset it, the admin included.
2. Make yourself the admin. In **Settings**, under **Account**, copy your **Public Signing Key**, and run this with the key between the quotes. The command needs [flyctl](https://docs.fly.io/flyctl/install) on your computer:

   ```sh
   fly secrets set CRYPTPAD_ADMIN_KEYS='[you@<app>.fly.dev/...=]' -a <app>
   ```

   The key is public, so it is safe to paste. Separate several keys with commas. The app restarts, and **Administration** appears in the menu behind your avatar.
3. In **Administration**, under **User directory**, turn on **Close registration**. Until you do, anyone can make an account. For each new person, make an invitation link on the same page. It works once.
4. Fill in the rest of the admin's settings:
   - **General:** the **Admin contact email**, for people who report a problem.
   - **Support:** choose **Initialize help-desk on this instance**, so that people can send you encrypted messages.
   - **Terms and privacy:** if registration stays open, link your own pages, as in [Guests, terms and privacy](#guests-terms-and-privacy).
5. Open `https://<app>.fly.dev/checkup/`. CryptPad tests its own setup there, and all tests pass when steps 2 to 4 are done.

## Sheets, Documents and Presentations

These three apps are Euro-Office editors that CryptPad doesn't ship in its image. To add them, run:

```sh
fly secrets set CPAD_INSTALL_OFFICE=yes -a <app>
```

This accepts the license of the Euro-Office editors, the [AGPL-3.0 with added terms on notices and trademarks](https://github.com/Euro-Office/web-apps/blob/bb9c00005be95f9ecbd596936d2973cc2b7efc7d/LICENSE). CryptPad then downloads about 1 GB at every start, so each deploy or restart takes the site away for 3 to 4 minutes. `fly secrets unset CPAD_INSTALL_OFFICE -a <app>` turns them off again.

## Guests, terms and privacy

Anyone can make a document without an account, also when registration is closed. To allow only people with an account, and to link your terms and your privacy policy, add this to `fly.toml` and run `fly deploy`:

```toml
[[files]]
  guest_path = "/cryptpad/customize/application_config.js"
  raw_value = """
(() => {
const factory = (AppConfig) => {
    AppConfig.disableAnonymousPadCreation = true;
    AppConfig.terms = 'https://example.com/terms';
    AppConfig.privacy = 'https://example.com/privacy';
    return AppConfig;
};
if (typeof(module) !== 'undefined' && module.exports) {
    module.exports = factory(require('../www/common/application_config_internal.js'));
} else {
    define(['/common/application_config_internal.js'], factory);
}
})();
"""
```

Leave out the lines that you don't need. Guests can still open and edit a document that somebody shares with them.

## Known limits

- **Port 8443 must be open for your visitors.** On a network that blocks it, documents stay on the loading page.
- **A lost password is lost.** The documents of that account can't be read again, by anyone.
- **Each account holds 50 MB.** Change it in **Administration**, under **User storage**.
- **Guests' documents stay on the volume.** CryptPad tells guests that theirs expire after 90 days, but its cleanup is off unless you turn it on.
- **CryptPad reports to its makers** at each start and once a day: the version, the address and the contact email. Turn it off in **Administration**, under **Network**.
- **The size fits a team.** With 40 people typing in 10 documents and six readers loading pages for 35 seconds, nothing failed, a change reached the others in about 0.1 seconds, and 242 MB of memory stayed free.
- **One Machine only.** The documents are on its volume. A deploy or a restart stops CryptPad for about 7 seconds.
- Not tested: a certificate for a custom domain, Safari, two-factor sign-in, and an upgrade to a new version.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update,** run `fly volumes snapshots create <volume id>` (`fly volumes list -a <app>` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** read the [release notes](https://github.com/cryptpad/cryptpad/releases) first. Change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** run `fly ssh console -a <app> -C "tar czf /tmp/cryptpad.tgz -C /cryptpad data"`, then `fly ssh sftp get -a <app> /tmp/cryptpad.tgz`. The documents in it are encrypted, and only people with their passwords or links can read them.
- **Your own domain:** run `fly certs add <domain> -a <app>` and add the DNS records that it shows. In `fly.toml`, change `CPAD_MAIN_DOMAIN` to `https://<domain>` and `CPAD_SANDBOX_DOMAIN` to `https://<domain>:8443`, then run `fly deploy`. Do it before you share links, because old links keep the old address.
- **HTTPS only:** `fly.toml` sends browsers the `Strict-Transport-Security` header, so they use HTTPS for this address for two years. CryptPad has no setting of its own for it.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 27 s |

An account in Chrome and a guest in Firefox edited one document at the same time, and both saw the same text. CryptPad's own checkup page passed all 53 tests in Chrome after the first steps. With registration closed, a stranger could not make an account, and an invitation link worked once. The document, the accounts and the settings were the same after a restart and a deploy. A sheet opened and calculated with the office editors on. The server's files could not be read from outside.

The logo is [`CryptPad_logo.svg`](https://github.com/cryptpad/cryptpad/blob/2026.10.2/customize.dist/CryptPad_logo.svg) from the CryptPad repository.
