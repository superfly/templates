# ONLYOFFICE Docs

[ONLYOFFICE Docs](https://www.onlyoffice.com) edits Word, Excel, PowerPoint and PDF files in the browser, with several people in one file. It keeps no files itself, so you connect it to an app that does, such as Nextcloud. This template runs the official image of the free Community edition, version 10.0.0.1.

## What it creates

- **One Machine:** `shared-cpu-4x` with 2 GB, always on. The image runs the document server, the file converter and nginx. The Community edition has no database, no message queue and no Redis.
- **One 3 GB volume** at `/var/lib/onlyoffice`. It holds working copies of open files, and any changed file that ONLYOFFICE couldn't send back. Your documents stay in the app that you connect.
- **One generated secret:** `JWT_SECRET`. Every app that uses the server signs its requests with it.

## Monthly cost

About $15.23 in Ashburn (`iad`): $14.78 for the Machine and $0.45 for the volume. Outbound data is extra.

## Connect Nextcloud

1. Copy the secret key from the deploy's steps. You can read it later with `fly ssh console -a <app> -C "printenv JWT_SECRET"`. The command needs [flyctl](https://docs.fly.io/flyctl/install) on your computer.
2. In Nextcloud, open **Apps**, find **ONLYOFFICE** under **Office & text**, and choose **Download and enable**.
3. Open **Administration settings > ONLYOFFICE**. Enter `https://<app>.fly.dev/` as the **ONLYOFFICE Docs address** and the key as the **Secret key**, then choose **Save**. Nextcloud tests both and shows the server's version.
4. Click a DOCX, XLSX or PPTX file. Share it with edit rights, and a second person can open it at the same time.

Nextcloud, the document server and each person's browser must be able to reach each other over HTTPS. Edits go back to Nextcloud within a minute after the last person closes the file.

## Connect something else

- **Other apps:** the same address and key work in the ONLYOFFICE connectors for ownCloud, Confluence, Jira, WordPress, Moodle, Odoo, Redmine, Drupal, Alfresco and others.
- **Your own app:** load `https://<app>.fly.dev/web-apps/apps/api/documents/api.js` in the page, and sign the editor's settings with the key. The [API guide](https://api.onlyoffice.com/docs/docs-api/get-started/basic-concepts/) shows how.

Give the key only to apps you trust. A request signed with it can make the server fetch any address, your organization's private network included.

## Known limits

- **A start takes about three minutes.** After each start, the image prepares its fonts and slide themes and then restarts its own editor process, which drops any edit that is open at that moment. The health check waits for that restart, so the address doesn't answer before it is safe. A second start soon after the first can take over ten minutes, because the CPU has used up its burst. For the same reason, converting many files right after a start is slow.
- **Open edits are in memory.** A deploy or a restart saves them to Nextcloud first, and people then reload the page. A crash loses what was typed since the file was opened. To save during a long session, turn on **Keep intermediate versions when editing** in Nextcloud's ONLYOFFICE settings, and use the editor's save button. It writes the file to Nextcloud while people keep editing.
- **For small teams.** ONLYOFFICE recommends the Community edition for up to 20 users. It has no admin panel and no editing in a phone's browser, and its AI tools are a separate install.
- **Security updates can come later than for the paid editions.** ONLYOFFICE patched the Node.js runtime in Enterprise and Developer in October 2026, and says that Community will follow. Watch the [releases](https://github.com/ONLYOFFICE/DocumentServer/releases).
- **Other apps in your Fly.io organization can reach port 8000** without nginx in front. Documents and conversions still need the key there. The status page doesn't, and neither does the internal address that closes all open documents.
- **One Machine only.** All people who edit one file must be on the same server.
- Not tested: the other connectors, WOPI, PDF forms, more than two people in one file, and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Pick a quiet time, because the editors are away for a few minutes.
- **After an update, check the health check.** It asks for `/sdkjs/common/AllFonts.js.gz`, which the image writes after its restart. If a new version drops that file, the deploy stops at its health check. Change the path to `/healthcheck` then.
- **Back up the files in the app that keeps them.** This volume needs no backup of its own.
- **A new key:** run `fly secrets set -a <app> JWT_SECRET=$(openssl rand -hex 32)`, then enter the new one in every connected app.
- **Your own fonts:** put the font file next to `fly.toml`, add a `[[files]]` section with `guest_path = "/usr/share/fonts/truetype/custom/Brand.ttf"` and `local_path = "Brand.ttf"`, and run `fly deploy`.
- **More memory:** change `memory` under `[[vm]]` in `fly.toml`, then run `fly deploy`. Keep the four shared CPUs. With two, a start took ten minutes.

## Troubleshooting

- **"ONLYOFFICE cannot be reached. Please contact admin" in Nextcloud.** The server is starting. Wait until `https://<app>.fly.dev/healthcheck` shows `true`, and open the file again.
- **Nextcloud turned ONLYOFFICE off.** It tests the connection once a day and turns the editors off when the test fails. Open **Administration settings > ONLYOFFICE** and choose **Save** again.
- **"The document security token is not correctly formed".** The key in the other app differs from `JWT_SECRET`. Copy it again, with no spaces.
- **A file didn't come back to Nextcloud.** When Nextcloud refuses a file, for example because its key is wrong, ONLYOFFICE keeps the new version on the volume. List the kept files with `fly ssh console -a <app> -C "find /var/lib/onlyoffice/documentserver/App_Data/cache/files/forgotten -type f"`, and copy one with `fly ssh sftp get <path> -a <app>`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 3 min 24 s |

Two people typed in one Word file at the same moment from two browsers, through Nextcloud 35.0.4 and its ONLYOFFICE app 10.2.1. Both saw the same text, and the saved file had all of it. A restart and a deploy during open edits lost nothing. An Excel file with a chart and a PowerPoint file opened. Requests with no key, a wrong key or an unsigned token were refused. With six conversions at a time next to two people in a file, 1.3 GB of the 2 GB stayed free.

The logo is [`idx-logo.svg`](https://github.com/ONLYOFFICE/desktop-apps/blob/ed7a208a0fc99b7643230c063b9ac5fc8ab3193c/common/loginpage/res/img/idx-logo.svg) from the ONLYOFFICE desktop apps repository. ONLYOFFICE is a trademark of Ascensio System SIA.
