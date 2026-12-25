Sell from a storefront that you design, with orders, stock and payments handled by one API. [Saleor](https://saleor.io) is an open-source headless commerce platform. It gives you the store's engine and a dashboard for your staff, and you build the shop that customers see with any framework. People pick it because one GraphQL API covers products, prices, checkouts and orders, in many currencies and countries.

This template gives you your own Saleor on Fly.io, with the API, the dashboard, the background worker and the database ready. It suits developers who build shops for clients, brands that have outgrown a theme, and companies that sell in several markets from one catalog.

## What you can do with Saleor

- **Build any storefront.** A website, a mobile app and a kiosk in a store can share one API. Saleor's own Next.js storefront is a ready start.
- **Sell in many markets.** Each channel has its own currency, prices, stock and shipping, so one catalog can serve several countries.
- **Run the store from a dashboard.** Staff manage products, orders, refunds, discounts and gift cards in the browser, each with their own permissions.
- **Model products your way.** Add attributes, variants and collections for clothes, digital files or spare parts, without a developer changing the database.
- **Connect the rest of your business.** Webhooks tell your own services about each order and stock change, and apps add payments, taxes and search.

## Saleor compared with other tools

Most shop software ships the storefront and the back office as one product. Saleor ships the back office and an API, and leaves the storefront to you.

### Saleor vs Shopify

Shopify hosts everything, and a shop can open the same day with a theme and an app store. Saleor gives you the code, the database and the checkout rules, and takes no share of your sales. Pick Shopify if you want to sell this week without a developer. Pick Saleor if your checkout, catalog or storefront needs to work in its own way.

### Saleor vs WooCommerce

WooCommerce adds a shop to a WordPress site, with thousands of plugins and themes. Saleor keeps the shop's engine apart from the website, so several storefronts can use one catalog. Pick WooCommerce if your site already runs on WordPress. Pick Saleor if you sell through more than one site, app or country.

### Saleor vs Medusa

Medusa is a commerce framework in Node.js, and developers extend it by writing modules inside the server. Saleor is a finished server in Python, and developers extend it from the outside with webhooks and apps. Pick Medusa if your team writes TypeScript and wants to change the backend itself. Pick Saleor if you want to upgrade the backend without merging your own code into it.

## Saleor Cloud or self-hosting

The makers of Saleor run Saleor Cloud. It has free sandboxes for development, and paid plans for growing merchants, priced by monthly sales. They run the servers and the upgrades. See [Saleor's pricing page](https://saleor.io/pricing) for the plans.

With your own copy there is no plan and no fee on your orders. You get the same API and dashboard, and your customers' data stays in your own database. You look after updates, and you pay for the server.

## Hosting Saleor on Fly.io

This template runs Saleor on one VM that stays on, which Fly.io calls a Machine. The API, the dashboard and the background worker run side by side. Postgres holds your products, customers and orders, and Valkey, which works like Redis, holds the queue of background jobs. They run on the same Machine. The database and your product images are on a disk, which Fly.io calls a Volume.

**One thing to do before you deploy: make a signing key.** Saleor signs every login with an RSA key that only you have. Run this in a terminal on macOS or Linux, and paste the one line that it prints into the form:

```
echo $(openssl genrsa 2048 2>/dev/null)
```

**And one thing to do right after: run the setup command.** Until you do, the shop answers with errors, because its database has no tables. The first step gives you the command, ready to copy.

The dashboard and the API share one address with HTTPS. Your storefront can run anywhere, on Fly.io or not, and talk to that address.

## Why run Saleor on Fly.io

- **Close to your shoppers.** Pick a region near your customers when you deploy, and the API answers from there.
- **Always on.** Shoppers check out at any hour, and the worker sends webhooks and updates prices all the time.
- **Your customers' data is yours.** It lives in your own database, encrypted at rest, and the passwords and keys are encrypted in a vault.
- **Backups.** Fly.io takes a snapshot of the disk each day, with your database and your images in it.

## After you deploy

1. Run the command from the first step, which needs [flyctl](https://docs.fly.io/flyctl/install) on your computer. It builds the database and makes your staff account in a few minutes. Then sign in to the dashboard, and change your password.
2. Create a channel with your currency and country, then add a warehouse and your first product.
3. Point a storefront at your API address.
4. Set up a payment app before you open the shop.

The deploy notes below cover email, updates, backups and your own domain.

## Questions

### Is Saleor free?

Yes. Saleor is open source under the BSD license, and you can use it for a commercial shop. You pay for the server, and your payment provider charges its own fees.

### How much does it cost to self-host Saleor?

{cost} The price covers the server and the disk, and the database runs on them.

### Does Saleor include a storefront?

No, and that is the point of a headless platform. Saleor publishes a storefront in Next.js that you can copy and change, or you can build your own with the GraphQL API.

### Which payment providers work with Saleor?

Saleor takes payments through apps, and this template doesn't include one. Saleor's makers publish the code of [one for Stripe](https://docs.saleor.io/developer/app-store/apps/stripe/overview). A developer builds it, runs it beside your store and gives it a DynamoDB table on AWS. They can also write an app for another provider.

### Can one Saleor run several shops?

Yes. Each channel can be a shop with its own currency, prices and stock. They share the catalog, the customers and the staff.

### What are the alternatives to Saleor?

Shopify, if you want no servers and a ready theme. WooCommerce, if your site runs on WordPress. Medusa, if your team wants a TypeScript backend that it can change. Saleor Cloud, for the same product with the servers looked after.

## Deploy Saleor on Fly.io

Make the signing key, deploy the template, and add one product. Then ask the API for it from your storefront, and you have the first page of your shop.

## Links

- [Saleor website](https://saleor.io)
- [Documentation](https://docs.saleor.io)
- [Saleor Cloud pricing](https://saleor.io/pricing)
- [Next.js storefront](https://github.com/saleor/storefront)
- [Source code](https://github.com/saleor/saleor)
