# InvoiceShelf

[InvoiceShelf](https://invoiceshelf.com) does invoices, estimates, payments and expenses for a small business, with customer records, recurring invoices and PDF invoices. This template runs version 2.4.9 on a Sprite.

## Why a Sprite

InvoiceShelf saves its mail and PDF settings, and the setup wizard's choices, in its own `.env` file, outside the data folder. On a Machine that file goes back to the image's copy at every restart and deploy, so those settings would be lost. A Sprite keeps its whole disk. Its address is also private: only your organization's admins can open it, so nobody else can reach the setup wizard first.

## What it creates

One Sprite at the default size. `sprite/setup.sh` installs PHP 8.5 from Ubuntu, downloads the InvoiceShelf release and starts two services: the web app (`http`, port 8080) and the scheduler, which makes recurring invoices and marks overdue ones. The app and its data are in `/home/sprite/invoiceshelf`. The SQLite database and uploads are in its `storage` folder.

It asks for nothing at launch.

## Monthly cost

About 3 cents for each hour awake, and less than a cent a month asleep.

## First sign-in

1. Open the Sprite's URL. The setup wizard opens.
2. Pick **SQLite** on the database step and keep the path it shows.
3. On the account step, set your own email and password. Until you do, the account is the wizard's default, `admin@invoiceshelf.com`.
4. Add your company and preferences, then create a customer and an invoice.

## Known limits

- **The scheduler sleeps with the Sprite.** Recurring invoices and overdue marks are made when the Sprite is awake. A Sprite that nobody opens for a week makes that week's invoices at the next visit.
- **Email is off.** Add an SMTP server in **Settings > Mail Configuration** to send invoices by email.
- **Send the PDF as an attachment.** By default, the email has a **View Invoice** button that opens the Sprite's address, and customers can't open a private address. In **Settings > Customization**, turn on **Send invoices as attachments** under Invoices, and the same setting under Estimates and Payments.
- **PHP 8.5, not 8.4.** The official image runs PHP 8.4, which Ubuntu on the Sprite doesn't ship. InvoiceShelf 2.4.9 worked on 8.5 in the test below.
- **To share it,** run `fly sprites config update <name> -o <org> --url-auth sprite --private-access org_users` so your organization's members can open it too.
- Not tested: email, payments, the customer portal, and an upgrade to a later version.

## Update and back up

- **Before an update,** run `fly sprites checkpoint create -o <org> -s <sprite>`. It saves the whole disk. `fly sprites checkpoint list -o <org> -s <sprite>` shows its ID, and `fly sprites restore -o <org> -s <sprite> <id>` goes back to it.
- **Update:** copy the setup script from this page into the Sprite as `setup.sh` (`fly sprites console -o <org> -s <sprite>` opens a shell), then run `VERSION=<version> bash setup.sh`. Without `VERSION`, it installs the version in the script. It keeps the database, the uploads and the settings, and updates the database. An older version can't use an updated database, so go back only with a checkpoint.
- **Back up:** copy both parts to your computer while nobody uses the app: `fly sprites file pull -o <org> -s <sprite> -r invoiceshelf/storage ./storage` and `fly sprites file pull -o <org> -s <sprite> invoiceshelf/.env .`. The first holds the database and the uploads. The second holds the app key: a restored copy needs the same key.
- **Open the customer portal to customers:** finish the setup wizard and set a strong admin password first. Then `fly sprites config update <sprite> -o <org> --url-auth public` makes the whole app public, its sign-in page included. `--url-auth sprite` makes it private again.

## Troubleshooting

- **The page doesn't load.** Read the log in the Sprite: `/.sprite/logs/services/http.log`, and InvoiceShelf's own log in `storage/logs/laravel.log`.

## Last tested

| Target | Date | flyctl | Region | Time to ready |
|---|---|---|---|---|
| Sprite (Sprites 2) | Dec 30, 2026 | v0.5.44 | chosen by Sprites | 2 s to create, then 27 s |
| Sprite (Sprites 1) | Dec 18, 2026 | v0.5.38 | chosen by Sprites | 1 min 17 s |

On Sprites 2, the home page sent the visitor to the installation page, which opened. A second run took 8 s and started a new web process and a new scheduler. An update from 2.4.8 to 2.4.9 started both again on 2.4.9. The installation steps were not run.

The setup wizard ran through its API: SQLite, the account, the company and the preferences. The new account signed in, and the wizard's default account was refused. A customer and an invoice were created, and the invoice's PDF downloaded. A second run of the setup script took 20 s and kept the customer. Outside the organization, the address sent visitors to the Sprites sign-in page.

The logo is [`public/favicons/android-chrome-512x512.png`](https://github.com/InvoiceShelf/InvoiceShelf/blob/b17289bfec3d820d47489541c5bb6a3b693d61c7/public/favicons/android-chrome-512x512.png) from the InvoiceShelf repo.
