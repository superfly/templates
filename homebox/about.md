Find the drill, the warranty and the receipt in one search. Homebox is a free, open source inventory for your home: what you own, where it is, what it cost and when the warranty ends, with photos and paperwork attached. When the washing machine breaks or an insurer asks for proof, you're ready. It is a self-hosted alternative to apps like Sortly, made for a household and not a warehouse.

This template runs Homebox on Fly.io with HTTPS and its own encrypted disk, so you can start with the closest shelf a few minutes after you choose Deploy.

## What you can do with Homebox

- **Find the thing.** Search for "tent" and see that it is in the attic, in the third box on the left.
- **Label the boxes.** Print a QR code for a box or an item, scan it with your phone, and see what is inside without opening it.
- **Be ready for an insurance claim.** Keep photos, serial numbers, prices and receipts together, away from the house they describe.
- **Catch a warranty before it ends.** Record the date and the paperwork with the item, not in a drawer.
- **Remember the upkeep.** Schedule the boiler service or the smoke alarm batteries, and get a reminder by email or on Discord, Telegram or ntfy.
- **Share the list.** Invite your partner or roommates to the same collection, and everyone adds their own things.

## Homebox compared with other tools

### Homebox vs Sortly

Sortly is a polished hosted app with phone apps and barcode scanning, aimed mostly at businesses. Its free plan is for one user and has a limit on how many items you can list, and bigger plans are a subscription. Homebox has no limit on items or users, and its small server can fit in Fly.io's Free plan. Pick Sortly if you count stock for a business and want a native app. Pick Homebox if you want to list the whole house without counting items.

### Homebox vs Snipe-IT

Snipe-IT tracks equipment for organizations: who has which laptop, license seats, check-in and check-out. That is a great fit for an IT department, and too much for a kitchen. Pick Snipe-IT to manage a company's assets. Pick Homebox to know what's in the garage.

### Homebox vs Grocy

Grocy manages what a household uses up: food, best-before dates, shopping lists and chores. Homebox manages what you keep. Pick Grocy to run the pantry. Pick Homebox for furniture, tools, electronics and the boxes in the basement. They work well side by side.

## Hosting Homebox on Fly.io

A home inventory is most useful when the house is the problem, so it helps to keep it somewhere else. This template runs Homebox on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database, photos and receipts. It is one small program, so there is no database server to run. The launch gives it an HTTPS address, and your phone can use it from the attic or from the shop. You pick a name and a region.

## Why run Homebox on Fly.io

- **The list survives the house.** Fire, flood or theft can take a computer at home together with everything on the list. This copy is somewhere else.
- **QR codes that work anywhere.** Each label opens a public HTTPS address, so any phone can scan it, with no home Wi-Fi or VPN.
- **Reminders go out on time.** The Machine stays on, so maintenance reminders are sent even if nobody opens the app for a month.
- **Private photos stay private.** Pictures of your valuables sit on your own Volume, encrypted at rest, behind your sign-in.

## After you deploy

1. Open the app and create your account.
2. Close sign-up with the one command in the deploy notes. People you invite can still join.
3. Look at the locations that Homebox starts you with, and change them to match your rooms.
4. Add ten things from one room, with a photo of each. Print a label for a box while you're there.

The deploy notes below cover updates, backups and closing sign-up.

## Questions

### Is Homebox free?

Yes. It is open source under the AGPL-3.0, with no paid edition and no charge per user or item. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host Homebox?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Homebox?

Sortly, for a hosted app with phone apps. Snipe-IT, for a company's equipment. Grocy, for food and household supplies. A spreadsheet is fine for a start, and Homebox can import it.

### Can I import my inventory from a spreadsheet?

Yes. Save it as a CSV file with the columns that Homebox expects, and import it in one go. You can export the same way, so the list is never locked in.

### Does Homebox have a mobile app?

It is a web app that works in a phone's browser, with the camera for photos and QR codes. Add it to your home screen to open it like an app.

### Is Homebox good for home insurance?

It keeps what a claim usually asks for: photos, receipts, serial numbers, purchase dates and prices. Export the list as a CSV file when you need to send it to someone.

### Can my family use it together?

Yes. Invite them with a link, and you all see and edit the same collection. Each person has their own sign-in, and you can keep a second collection for things you don't share.

### Is this the original Homebox?

It is the version that is still developed. The first Homebox project is no longer developed, and the community at sysadminsmedia carries it on. If you used the original, its database moves over.

## Deploy Homebox on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you add the first room, and the next time someone asks where the drill is, you'll know.

## Links

- [Homebox website and docs](https://homebox.software/en/)
- [Homebox source on GitHub](https://github.com/sysadminsmedia/homebox)
- [Homebox demo](https://demo.homebox.software)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
