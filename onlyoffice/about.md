Let your team edit Word, Excel and PowerPoint files in the browser, without sending them to Google or Microsoft. [ONLYOFFICE Docs](https://www.onlyoffice.com) is an open source office suite that you host yourself. It opens documents, spreadsheets, presentations and PDFs, and several people can work in the same file at once, each with a named cursor. It plugs into the app that already keeps your files, such as Nextcloud, ownCloud, Confluence, Moodle or a product you are building.

This template runs the free Community edition of ONLYOFFICE Docs on Fly.io, with HTTPS and its own secret key. Launch it, paste two values into Nextcloud, and the next document you click opens in a full editor.

## What you can do with ONLYOFFICE Docs

- **Write together in real time.** Everyone sees the same page as it changes, with names, comments and a chat next to it. Track Changes covers the slower kind of review.
- **Keep Office files as Office files.** ONLYOFFICE works in DOCX, XLSX and PPTX, so a contract that came from Word goes back out as a Word file, with no import step in between.
- **Run the budget in a real spreadsheet.** Formulas, pivot tables, charts and conditional formatting are there, in the tab next to your files.
- **Build a slide deck with a colleague.** One person fixes the story while the other fixes the charts.
- **Fill in and edit PDFs.** Make a form, send it round, and correct a PDF without a separate tool.
- **Put an editor in your own product.** A JavaScript API places the editor in a page, and your app decides who may read, comment or edit.
- **Convert documents from code.** One HTTP request turns a DOCX into a PDF, or a CSV file into a spreadsheet.

## ONLYOFFICE Docs compared with other tools

The choice usually comes down to where the files live and which format they are in.

### ONLYOFFICE vs Google Docs

Google Docs is quick, free for personal use, and works on any device, and Google keeps the files. Office documents can be edited there too, but the suite is built around its own format. ONLYOFFICE stores nothing in an account of its own. The file stays in your Nextcloud or your own app, and it stays a Word or Excel file. Choose Google Docs when everyone already has a Google account and no rule says otherwise. Choose ONLYOFFICE when the files have to stay with you.

### ONLYOFFICE vs Microsoft 365

Microsoft 365 has the original Word, Excel and PowerPoint, on the desktop and on the web, for a price per person each month. If your company depends on macros in VBA or on Outlook and Teams, stay there. ONLYOFFICE has a similar ribbon and the same file types, so people find their way around in minutes, and a new colleague adds nothing to the bill.

### ONLYOFFICE vs Collabora Online

Both are open source office suites that connect to Nextcloud. Collabora is built on LibreOffice, so it is a good match for OpenDocument files such as ODT and ODS. It draws the pages on the server and sends them to the browser. ONLYOFFICE does that work in the browser and is built around Microsoft's formats. If your files come from LibreOffice, try Collabora. If they come from Office, start with ONLYOFFICE.

### ONLYOFFICE vs Euro-Office

Euro-Office began in 2026 as a fork of ONLYOFFICE, made by Nextcloud, IONOS and other European companies, and new versions of Nextcloud offer it in their settings. ONLYOFFICE comes from the original makers, has ready connectors for many more apps, and has paid editions for when you outgrow the free one. Pick Euro-Office if Nextcloud is the only app you connect and you want the suite that its makers stand behind. Pick ONLYOFFICE if you also connect Confluence, Moodle or your own product.

## Paid editions, the cloud or self-hosting

The makers of ONLYOFFICE sell two bigger editions and a cloud service. Enterprise adds an admin panel, editing in a phone's browser, clustering and support with a response time. Developer adds your own branding for software that you sell. Docs Connect is the hosted version, for people who don't want a server at all.

The Community edition has the same editors at no charge, and the makers recommend it for teams of up to 20 people. That is the one this template runs. You can move to a paid edition later, because the documents never live in ONLYOFFICE itself.

## Hosting ONLYOFFICE Docs on Fly.io

The usual way to host ONLYOFFICE is a Linux server with Docker, a domain, a certificate, a proxy that passes WebSockets through, and a secret key that has to match on both sides. Most of the trouble people report is in that list: a mixed HTTP and HTTPS address, or a key that differs. Here the launch does all of it. The official image runs on one small VM that stays on, which Fly.io calls a Machine, behind an HTTPS address that is ready for Nextcloud. The key is made for you and is required from the first minute, so nobody else can use your server to open or convert files.

## Why run ONLYOFFICE Docs on Fly.io

- **HTTPS that Nextcloud accepts.** The address has a valid certificate from the start, and live editing works through it.
- **Closed to strangers.** Every request to open, save or convert a document needs your secret key.
- **Close to the people who type.** Pick the region near your team, and cursors keep up with hands.
- **Safe to update.** Before the server stops, it saves the open documents back to where they came from.
- **One price for everybody.** You pay for a Machine, not for a seat.

## After you deploy

1. Copy the secret key and the server's address from the steps on this page.
2. In Nextcloud, open Apps and install ONLYOFFICE.
3. Under Administration settings, ONLYOFFICE, paste the address and the key, and save. Nextcloud tests the connection and says whether it works.
4. Click any DOCX, XLSX or PPTX file. To try it together, share the file with a colleague who can edit, and open it at the same time.

Each start takes a few minutes, also after an update, because the server prepares its fonts before it lets anyone in. The deploy notes below cover your own app, updates, fonts and limits.

## Questions

### Is ONLYOFFICE Docs free?

Yes. The Community edition is open source under the AGPL license, with no charge per user. The paid Enterprise and Developer editions add administration tools, support and branding. ONLYOFFICE is a trademark of Ascensio System SIA.

### How much does it cost to self-host ONLYOFFICE Docs?

{cost} The price covers a Machine that is always on and a small volume. It doesn't depend on how many people edit.

### How do I connect ONLYOFFICE to Nextcloud?

Install the ONLYOFFICE app from Nextcloud's app list, then enter two values in its settings: the address of this server and the secret key. Your Nextcloud can run anywhere, as long as the two servers and your browser can reach each other over the internet.

### Can I use ONLYOFFICE without Nextcloud?

Yes, but it needs some app that keeps the files, because it has no file list or sign-in of its own. There are ready connectors for ownCloud, Confluence, Jira, WordPress, Moodle, Odoo, Redmine, Drupal, Alfresco and more. For your own software, use the JavaScript API.

### Is ONLYOFFICE compatible with Microsoft Office?

It opens and saves DOCX, XLSX and PPTX, which are the formats that Word, Excel and PowerPoint use. Layout, tables, charts and comments carry over well. A file with VBA macros still opens, but its macros need Microsoft Office.

### Where are my documents stored?

In the app you connect, not in ONLYOFFICE. The editor takes a copy while somebody has the file open, and sends the new version back after the last person closes it.

### What are the alternatives to ONLYOFFICE?

Euro-Office, the fork that Nextcloud backs. Collabora Online, for OpenDocument files. Google Docs or Microsoft 365, for a hosted suite. CryptPad, for documents that the server can't read.

### Does ONLYOFFICE work on a phone?

Editing in a phone's browser belongs to the paid editions. The free ONLYOFFICE apps for iPhone, iPad and Android edit the same file types.

## Deploy ONLYOFFICE Docs on Fly.io

Choose Deploy, pick a region and a name, and Fly.io sets up the editors, the HTTPS address and the secret key. Paste both into Nextcloud, open the document your team argues about most, and fix it together.

## Links

- [ONLYOFFICE Docs website](https://www.onlyoffice.com)
- [ONLYOFFICE Docs source on GitHub](https://github.com/ONLYOFFICE/DocumentServer)
- [ONLYOFFICE help center](https://helpcenter.onlyoffice.com/docs)
- [ONLYOFFICE app for Nextcloud](https://apps.nextcloud.com/apps/onlyoffice)
- [API for your own app](https://api.onlyoffice.com/docs/docs-api/get-started/basic-concepts/)
- [Compare the editions](https://www.onlyoffice.com/compare-editions)
