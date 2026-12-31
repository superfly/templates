Someone is in the shop, someone else is at home, and the milk gets bought twice. [KitchenOwl](https://kitchenowl.org) is a free, open source shopping list that everyone in the household shares: add oat milk on the couch, and it shows up on the phone in aisle four. It keeps your recipes, your meal plan and who paid for what in the same app. If you want a self-hosted alternative to apps like Bring! or AnyList, start here.

This template runs KitchenOwl on Fly.io with HTTPS and its own encrypted disk, so every phone in the house can reach it, also from the shop.

## What you can do with KitchenOwl

- **Shop from one list.** Everyone adds to it and ticks things off, and the other phones follow at once. If the signal drops between the shelves, the list stays on your phone.
- **Turn dinner into a shopping list.** Open a recipe, choose what you are missing, and the ingredients land on the list with their amounts.
- **Save recipes from the web.** Paste a link and keep the ingredients and the steps, without the life story above them.
- **Plan the week.** Put recipes on days, so the question "what's for dinner?" has an answer before six o'clock.
- **Split the costs.** Enter who paid for the groceries or the electricity, and KitchenOwl shows who owes whom.
- **Walk the shop once.** The list learns the order you tick things off, and sorts itself to match your store.

## KitchenOwl compared with other tools

### KitchenOwl vs Bring!

Bring! is a well-known shopping list app with pictures for each item, and it is free to start because it shows offers from shops. KitchenOwl has the picture tiles and the shared list, with no offers in between, and adds expenses. Pick Bring! if you want an app that works in a minute and don't mind the offers. Pick KitchenOwl if you want a list with no ads, on your own server.

### KitchenOwl vs AnyList

AnyList is a polished list and recipe app, and a favorite of many American families. Some of it, such as the meal planning calendar, needs its paid plan. In KitchenOwl, the whole household gets everything, on iPhone and Android. Pick AnyList if you want a finished product with support. Pick KitchenOwl if you want every feature without a subscription for each household.

### KitchenOwl vs Mealie

Mealie is a cookbook first. It has more tools for collecting, editing and sharing recipes, and it is a website, not a phone app. KitchenOwl is a shopping list first, with apps for both kinds of phone. Pick Mealie if recipes are the point. Pick KitchenOwl if the weekly shop is. Fly.io has a template for each.

### KitchenOwl vs Splitwise

Splitwise is made for shared costs, and it handles trips, groups and settling up better than anything else here. It knows nothing about the shopping list. Pick Splitwise for a holiday with ten friends. Pick KitchenOwl for the people who share your fridge.

## Hosting KitchenOwl on Fly.io

KitchenOwl is one small server with a small database. This template runs its official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume. The lists, recipes, photos and expenses are on that disk. The first visitor creates the admin user, so do that as soon as the deploy ends. After that, nobody can sign up on their own.

## Why run KitchenOwl on Fly.io

- **The list works in the shop.** Your phone reaches the server over HTTPS on mobile data, with no VPN and no open port at home.
- **Updates arrive right away.** The Machine stays on, so a new item shows up on the other phones without a refresh.
- **What you buy stays private.** The list and the household's money are on your own encrypted Volume, not in an advertising profile.
- **A copy every day.** Fly.io takes a daily snapshot of the disk, with the photos and the database.

## After you deploy

1. Open the app and create your user at once, because the first visitor becomes the admin.
2. Create a household, and turn on the meal planner and the balances if you want them.
3. Make an account for each person, and add them to the household.
4. Install the app on every phone, type your app's address as the server, and sign in.
5. Add what you need for tonight.

The deploy notes below cover recipe import, updates, backups, forgotten passwords and your own domain.

## Questions

### Is KitchenOwl free?

Yes. KitchenOwl is open source under the AGPL-3.0, and the phone apps are free. On Fly.io you pay for the Machine and the disk.

### How much does it cost to self-host KitchenOwl?

{cost} The price doesn't change with the number of people, lists or recipes. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### Does KitchenOwl have an iPhone and Android app?

Yes, both. They are in the App Store, Google Play and F-Droid. There are desktop apps too, and the web page works in any browser.

### Does the shopping list work offline?

Partly. The app keeps the list on your phone, so you still see what to buy when the signal is gone. Changes go to everyone else once you are online again.

### Can I import recipes from a website?

Yes. Paste the link, and KitchenOwl reads the recipe and matches the ingredients to items on your list. It reads English best. Some sites block it, and then you copy the recipe by hand.

### Can more than one family use the same server?

Yes. Each household has its own lists, recipes and expenses, and one person can be in several. You can host your parents' shopping list next to yours.

### Is KitchenOwl a good Grocy alternative?

For lists, recipes and meal plans, yes, and it is easier to live with. It doesn't track what is in the pantry or best-before dates, which is what Grocy is for.

### What are the alternatives to KitchenOwl?

Bring! or AnyList, for a finished app with nothing to host. Mealie, if recipes come first. Grocy, if you want to track the pantry and best-before dates.

## Deploy KitchenOwl on Fly.io

Choose Deploy, pick a name and a region close to home, and Fly.io starts KitchenOwl with its disk and an HTTPS address. Create your user, send the address to the people you live with, and add the milk.

## Links

- [KitchenOwl website](https://kitchenowl.org)
- [KitchenOwl documentation](https://docs.kitchenowl.org/latest/)
- [KitchenOwl on GitHub](https://github.com/TomBursch/kitchenowl)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
