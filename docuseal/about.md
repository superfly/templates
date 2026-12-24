Get documents signed without paying for each one you send. DocuSeal is a free, open source tool for signing documents online, and a self-hosted alternative to DocuSign. Upload a PDF, drag in the fields for signatures, dates and checkboxes, and send each person a link. They sign in the browser on a phone or a computer, with no account to create. There is no limit on how many documents you send.

This template runs DocuSeal on Fly.io with a disk for your documents and an HTTPS address, ready for your first contract a few minutes after you choose Deploy.

## What you can do with DocuSeal

- **Turn a contract into a template.** Place the fields once, then send it to each new client in a minute.
- **Collect several signatures on one document.** Give each signer their own fields, such as the tenant, the landlord and a witness.
- **Share one link with everyone.** Put a waiver or a consent form on your website or behind a QR code, and let people fill it in and sign.
- **Keep the proof.** Each finished document has an audit log that records who signed, when, and from which IP address.
- **Check a signed PDF.** Upload it, and DocuSeal tells you if its signature is valid.
- **Connect it to your other tools.** Webhooks tell your other apps when a document is signed. Turn on the MCP server, and an assistant such as Anthropic's Claude can find a template and send it.

## DocuSeal compared with other tools

### DocuSeal vs DocuSign

DocuSign is the name that everyone knows, with a long list of integrations, identity checks and contract tools for large companies. Its eSignature plans are priced per user, and each one includes a set number of envelopes, the word for a document you send. DocuSeal has no envelopes to count, on a server small enough to fit in Fly.io's Free plan. Pick DocuSign if a client insists on it or you need its enterprise features. Pick DocuSeal if you send contracts, offers and forms, and want to stop watching a limit.

### DocuSeal vs Documenso

Documenso is another open source signing tool, with a modern design and a hosted version that includes a small free plan. To host it yourself, you need a PostgreSQL database and a signing certificate of your own. DocuSeal runs from one container with its database inside and makes a certificate for you. Pick Documenso if you like its hosted service. Pick DocuSeal for the simpler server.

### DocuSeal vs Dropbox Sign

Dropbox Sign, once called HelloSign, is a tidy hosted service that works well with Dropbox files, on a subscription. DocuSeal covers the same everyday work: templates, several signers and email requests. Pick Dropbox Sign if your files are already there. Pick DocuSeal to keep signed contracts on a server of your own.

## DocuSeal Cloud or self-hosting

DocuSeal's makers run a hosted version, with a free plan that sends a few signature requests a month and a Pro plan priced per user. It needs no server and no mail setup, and Pro adds reminders, user roles, bulk sending and your own logo. DocuSeal's [pricing page](https://www.docuseal.com/pricing) has the details.

Self-hosting removes the limit on requests and keeps every document on your own disk. You connect your own mail server, and you can add a Pro license later if you want those features. For a contract now and then, the hosted free plan is easy. For steady use, or for papers that shouldn't sit with another company, run your own.

## Hosting DocuSeal on Fly.io

DocuSeal keeps its database and your documents in one folder, and it needs a disk that lasts, a secret key, and an address that signers can reach. This template provides all three. It runs DocuSeal on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for that folder. It makes the secret key and sets the app's address, so the links you send are right from the start.

## Why run DocuSeal on Fly.io

- **A signer's link opens at any hour.** The Machine stays on, so nobody waits for a server to wake when they're ready to sign.
- **The audit log shows real addresses.** Behind many proxies, every signer looks the same. This template makes DocuSeal record each signer's own IP address.
- **HTTPS on every link.** Clients see a secure address, and you can use your own domain.
- **Signed contracts are encrypted at rest.** They're on your own Volume. Fly.io takes a snapshot of it every day and keeps it for 5 days.

## After you deploy

1. Open the app and create the admin account right away. Until you do, anyone who opens the address can.
2. Upload a PDF, drag in a signature field and a date, and save it as a template.
3. Send it to yourself: copy the signer's link and open it on your phone.
4. Add your mail server under Settings > Email, so DocuSeal can send requests and signed copies for you.

The deploy notes below cover teammates, updates, backups and the key to keep.

## Questions

### Is DocuSeal free?

Yes. The self-hosted version is open source under the AGPL-3.0 license, with an added term that keeps the DocuSeal name on the signing pages. Templates, signing and email requests are all in it.

### How much does it cost to self-host DocuSeal?

One small Machine and a Volume, however many documents you send. This page shows the monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to DocuSeal?

DocuSign and Dropbox Sign, if you want a well-known hosted service. Documenso, if you want another open source tool.

### Are signatures from DocuSeal legally binding?

Electronic signatures are accepted for most contracts in many countries, and DocuSeal records who signed, when and from where. Some documents, such as wills or property transfers, can have stricter rules. Ask a lawyer about anything important.

### Do signers need an account?

No. They open the link, fill in their fields and sign, on a phone or a computer.

### What needs DocuSeal Pro?

Automatic reminders, user roles, bulk send from a spreadsheet, SMS, single sign-on, conditional fields, embedded forms and your own logo.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then set the new address in the settings file, as the deploy notes show, so signer links use it.

## Deploy DocuSeal on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you upload your first contract and send it out to be signed.

## Links

- [DocuSeal website](https://www.docuseal.com)
- [DocuSeal source on GitHub](https://github.com/docusealco/docuseal)
- [DocuSeal guides](https://www.docuseal.com/guides)
- [DocuSeal Pro on your own server](https://www.docuseal.com/on-premises)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
