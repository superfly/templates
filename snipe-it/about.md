Stop hunting for that laptop. [Snipe-IT](https://snipeitapp.com) tells you what gear your company owns, who has it, and when its warranty ends. It is free, open source IT asset management software, and a common step up from the spreadsheet that nobody keeps current.

People pick it because there is no charge per asset or per user. Add every laptop, phone, license and cable you own, and give the whole team a login. This template gives you your own Snipe-IT with its database, on HTTPS and ready for your first asset.

## What you can do with Snipe-IT

- **Know who has what.** Check a laptop out to a person, a room or another asset. When somebody leaves, open their name and see everything to collect.
- **Hand over gear with a signature.** Snipe-IT can ask people to accept your terms when they receive an item, and keeps the record with the asset.
- **Stop paying for licenses you don't use.** Track software seats next to the hardware, and see which ones are free before you buy more.
- **Find an asset with your phone.** Print QR code labels, scan one, and the asset's page opens with its owner and full history.
- **Get ready for an audit.** Set when each item is due for a check, walk the floor, and mark what you find.
- **Connect it to your other tools.** Use the REST API, or bring in devices from Jamf, Microsoft Intune, Google Workspace and other device managers.

## Snipe-IT compared with other tools

### Snipe-IT vs a spreadsheet

A spreadsheet in Microsoft Excel or Google Sheets is a fine start for ten laptops. It doesn't know that a laptop is already with somebody, and it won't email you before a warranty ends. Snipe-IT does both, keeps a history for each item, and imports your sheet as a CSV file. Pick a spreadsheet if one person tracks a handful of things. Pick Snipe-IT when several people hand out gear.

### Snipe-IT vs Asset Panda

Asset Panda is a hosted service for all kinds of business assets, with forms and workflows you can shape, and a sales team that gives you a quote. Snipe-IT is made for IT gear and is free to run yourself. Pick Asset Panda if you want a vendor to fit the system to your business. Pick Snipe-IT if you want to start today, with no quote and no charge per user.

### Snipe-IT vs GLPI

GLPI, from Teclib', is a full service desk: tickets, contracts and budgets, plus an agent that finds computers on your network. That is more to learn and more to set up. Snipe-IT does one job, tracking assets, and has no network discovery of its own. Pick GLPI if you want support tickets and inventory in one place. Pick Snipe-IT if you have a help desk already and need to know where the hardware is.

### Snipe-IT vs Homebox

Homebox is a small, friendly inventory for the things in your home. Snipe-IT is built for organizations, with roles, checkouts, licenses and audits. Pick Homebox for the garage and the insurance list. Pick Snipe-IT for a company, school or nonprofit. Fly.io has a template for each.

## Hosted Snipe-IT or self-hosting

Grokability, the company that makes Snipe-IT, also hosts it for you. They handle upgrades and maintenance, and their engineers answer your questions. The plans are on the [pricing page](https://snipeitapp.com/pricing).

The version you host yourself is the same Snipe-IT, with no limit on assets or users, and your records stay in an account you control. Running it usually means a server, PHP, a database, HTTPS and an encryption key in the right format. This template sets them up.

## Hosting Snipe-IT on Fly.io

This template runs Snipe-IT on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your asset records, photos and files.

The MariaDB database runs next to the app and is already connected. The encryption key and the database passwords are generated for you. The site has HTTPS from the first visit, and Snipe-IT's own system check is green when you open it.

## Why run Snipe-IT on Fly.io

- **The database can't be reached from the internet.** MariaDB answers only Snipe-IT, on the same Machine, so nobody outside can try its password.
- **Your inventory is private.** A list of serial numbers and who has each laptop is useful to a thief. Yours is on a Volume that is encrypted at rest, with a snapshot every day, and people must sign in to see it.
- **Awake when you scan a label.** The Machine doesn't sleep, so the asset's page opens without a wait for a server to start.
- **Close to your office.** Choose the region nearest the people who use it, and each search has less distance to travel.
- **Room for a longer list.** Give the Machine more memory or the Volume more space when your inventory grows.

## After you deploy

1. Open the site right away and follow the setup to create your admin account. Until you do, anyone who opens it can.
2. Add your first asset by hand, or import your spreadsheet as a CSV file.
3. Connect a mail server, so people get their checkout emails and can reset a password.
4. Add your team, and check out the first laptop.

The deploy notes below cover email, updates, backups and your own domain.

## Questions

### Is Snipe-IT free?

Yes. Snipe-IT is open source under the AGPL license, and the version you host yourself has no limit on assets or users. Grokability sells hosting and support if you want them.

### How much does it cost to self-host Snipe-IT?

{cost} Snipe-IT itself costs nothing, so the cost is the server: one Machine, and a Volume that holds the database, photos and files. Nobody charges you per person or per asset. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Snipe-IT?

Asset Panda, for a hosted service with a sales team. GLPI, for a service desk with an inventory. Homebox, for things at home. For a few items, a spreadsheet still works.

### Can I import my assets from Excel?

Yes. Save the sheet as a CSV file and upload it on the Import page, where you match your columns to Snipe-IT's fields. You can import people, licenses and accessories the same way.

### Can Snipe-IT find the computers on my network?

Not by itself, because it has no network agent. It can bring in devices from a device manager such as Jamf, Microsoft Intune or Google Workspace, and scripts can add them with the API.

### Does Snipe-IT work with barcode scanners and phones?

Yes. It prints labels with QR codes and barcodes, and works with a USB or Bluetooth scanner or a phone's camera. The site fits a phone screen, so you can check gear in and out where it is.

### Can my team sign in with Google or Microsoft?

Yes. Google sign-in is built in, and Microsoft Entra ID connects through SAML single sign-on. Snipe-IT also works with LDAP and Active Directory, and has two-factor codes for people with a password. You turn them on in the admin settings.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and give Snipe-IT the new address. The deploy notes show where. HTTPS certificates are made and renewed for you.

## Deploy Snipe-IT on Fly.io

Choose Deploy, pick a name and the region closest to your team. When it's ready, open the site, create your admin account, and add the first laptop.

## Links

- [Snipe-IT website](https://snipeitapp.com)
- [Snipe-IT documentation](https://snipe-it.readme.io)
- [Snipe-IT on GitHub](https://github.com/grokability/snipe-it)
