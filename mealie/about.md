Keep every recipe your family likes in one place, without the ads and the life story above them. Mealie is a free, open source recipe manager and meal planner that you host yourself. Paste a link, and it saves the ingredients, the steps and the photo. Then plan the week, and it fills the shopping list. It is a self-hosted alternative to Paprika and Plan to Eat, made for households: everyone cooks from the same collection, on any phone, tablet or laptop.

This template runs Mealie on Fly.io with HTTPS and its own encrypted disk, so your family can open it from the kitchen or the supermarket a few minutes after you choose Deploy.

## What you can do with Mealie

- **Save a recipe from a link.** Paste the address from hundreds of cooking sites and get a clean page with a photo, ingredients and steps.
- **Plan dinners for the week.** Put recipes on a calendar, or let Mealie pick at random when nobody can decide.
- **Shop from one list.** Send a recipe or a whole week to a shopping list, and tick things off together, grouped by labels such as frozen or fresh.
- **Cook without losing your place.** Scale a recipe for six people and follow the steps from the tablet on the counter.
- **Rescue the paper ones.** Connect your own AI key, and Mealie reads a recipe from a photo of a card or a cookbook page.
- **Share with anyone.** Send a friend a link to one recipe. They don't need an account.

## Mealie compared with other tools

### Mealie vs Paprika

Paprika is a polished recipe app for phones and computers, with offline use and a cook mode that reads the steps aloud. Some of its features need a subscription. Mealie runs in the browser, so nobody installs anything, and one server covers the whole house for free. Pick Paprika if you want a native app and cook where there is no signal. Pick Mealie if you share recipes with other people and want to own the collection. Mealie imports a Paprika export.

### Mealie vs Tandoor

Tandoor is the other favorite for self-hosting, made for power users, with detailed search, ingredient properties and cost tracking. Mealie is easier to pick up and quicker to like. Pick Tandoor if you want fine control over foods and units. Pick Mealie if the rest of the family has to use it too.

### Mealie vs Plan to Eat

Plan to Eat is a paid service for saving recipes, dragging them to a calendar and building a shopping list. Mealie covers the same three jobs with no subscription, on a server small enough to fit in Fly.io's Free plan. Pick Plan to Eat if you want someone else to run it. Pick Mealie if you'd rather own the collection. It imports your Plan to Eat recipes.

## Hosting Mealie on Fly.io

Mealie is a web app with a database and a folder of photos. This template runs it on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for both. Open the page, and it starts again. You get an HTTPS address that works at home and in the shop, with no router settings, no certificate and no separate database. New people join only by invitation.

## Why run Mealie on Fly.io

- **The shopping list comes with you.** A server at home is no help in aisle five. This one has a public HTTPS address.
- **It rests between meals.** The Machine stops when nobody has Mealie open and starts with the next visit, so you don't pay for an idle server all night.
- **One server for the household.** Add your partner, the kids and the friend who cooks, with no charge per person from Mealie or from Fly.io.
- **Your recipes are backed up.** Fly.io takes a snapshot of the Volume every day and keeps each one for 5 days, and Mealie can export everything as a ZIP file.

## After you deploy

1. Open the app and sign in with the first account, `changeme@example.com` and the password `MyPassword`. Do this right away, because everyone knows that password. A short setup page asks for your own.
2. Paste a link to a recipe you like, and check how it comes out.
3. Send your household an invitation link from your profile.
4. Add the page to your phone's home screen.

The deploy notes below cover updates, backups and your own domain.

## Questions

### Is Mealie free?

Yes. It is open source under the AGPL-3.0, with no paid edition and no charge per user or recipe. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host Mealie?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. The Machine stops when nobody uses it, which lowers the bill. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Mealie?

Paprika, for native apps with offline use. Tandoor, for a self-hosted tool with more detail. Plan to Eat, for a paid service that someone else runs.

### Can I import my recipes from Paprika or another app?

Yes. Mealie imports exports from Paprika, Tandoor, Plan to Eat, Recipe Keeper and Nextcloud Cookbook. For recipes on the web, paste one link or a whole list of them.

### Does Mealie have a mobile app?

It is a web app that fits a phone. Add it to your home screen and it opens full screen, like an app. Everyone in the house can use it at once.

### Can my family have separate accounts?

Yes. Each person gets a sign-in, with their own favorites. A household shares its meal plan and shopping lists, and one group can hold several households that share the same recipes.

### Do I need AI to use Mealie?

No. Saving from a link, planning and shopping all work without it. If you add a key from OpenAI or a compatible service, Mealie can also read recipes from photos, plain text and videos.

### Can I use my own domain?

Yes. Add it with `fly certs add <domain>`, point its DNS at the app, and set Mealie's address to match, so that invitations and shared links use it.

## Deploy Mealie on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you save your first recipe, plan the week and stop asking what's for dinner.

## Links

- [Mealie docs](https://docs.mealie.io)
- [Mealie source on GitHub](https://github.com/mealie-recipes/mealie)
- [Mealie features](https://docs.mealie.io/documentation/getting-started/features/)
- [Move recipes from another app](https://docs.mealie.io/documentation/getting-started/migrating-to-mealie-v1/)
- [Stop and start on demand](https://docs.fly.io/launch/autostop-autostart)
