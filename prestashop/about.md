Open your own online store, and keep what each sale brings in. [PrestaShop](https://www.prestashop-project.org) is an open source store that you host yourself, and a self-hosted alternative to Shopify. More than 250,000 merchants sell with it. You get a catalog, a cart, checkout, stock, discounts and customer accounts, with no monthly plan and no fee on your sales. The store, its customers and its orders are yours.

This template runs PrestaShop on Fly.io with its own database, an HTTPS address and an admin account. A few minutes after you choose Deploy, you have a working store with sample products, ready for your own.

## What you can do with PrestaShop

- **Sell almost anything.** Add products with sizes and colors, packs, downloads and personal text or images. There is no limit on how many products you list.
- **Let people buy without an account.** Checkout runs on your own address, for guests and for customers who sign in.
- **Sell across borders.** Show the store in several languages and currencies, with the taxes of each country. PrestaShop grew up in Europe, so VAT rules are built in.
- **Run discounts.** Make voucher codes, sale prices, quantity discounts and free shipping over an amount.
- **Know what's in stock.** Each order lowers the stock, and the admin shows what is almost sold out.
- **Get found on Google.** Edit page titles, descriptions and addresses, and publish a sitemap.
- **Make it look like your brand.** Start from the included theme, or upload another one. Modules add reviews, card payments, shipping labels and more.

## PrestaShop compared with other tools

### PrestaShop vs Shopify

Shopify runs everything for you, with polished apps and support at any hour. It charges a monthly plan, and a fee on each sale if you use a payment company other than its own. PrestaShop has neither: you pay for the server and choose any payment company. Pick Shopify if you never want to think about a server or an update. Pick PrestaShop if you want to own the store, change its code and keep the fees.

### PrestaShop vs WooCommerce

WooCommerce adds a store to a WordPress site, so it's a good choice when a blog or a content site comes first. PrestaShop is a store from the start: stock, taxes, currencies, combinations and orders are in one admin, without a stack of plugins. Pick WooCommerce if you already have a WordPress site that you like. Pick PrestaShop if the products are the site.

### PrestaShop vs Magento

Magento Open Source is made for large catalogs and companies with developers, and it needs a search server and much more memory. PrestaShop does the daily work of a small or medium store on one small server. Pick Magento if a team will build a custom store on top of it. Pick PrestaShop if you want to add products this afternoon.

## PrestaShop's hosted offer or self-hosting

The company PrestaShop also sells hosted stores: it runs the server and gives you a store that is ready to use, for a monthly price. See [PrestaShop's offers](https://prestashop.com/prestashop-offers/).

The self-hosted edition is the same open source software, with full access to the code and the database, and any theme or module. Many modules are free, and others are paid. Hosting PrestaShop yourself normally means a web server, PHP, a MySQL or MariaDB database, HTTPS and an installer to click through. This template does all of that.

## Hosting PrestaShop on Fly.io

This template runs PrestaShop on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database, your product images, themes and modules. The database is MariaDB. It runs next to the store in the same Machine and doesn't listen on the network. The launch makes your admin account and its password, sets up HTTPS, and gives the admin page a secret name. You choose an email and the country you sell from, and PrestaShop loads that country's currency and taxes.

## Why run PrestaShop on Fly.io

- **The cost doesn't grow with your sales.** A good month brings orders, not a bigger platform bill.
- **It's near your customers.** Pick the region where most of them live, so pages open fast.
- **A sale day has room.** The Machine can work far above its usual speed for short rushes. Before a big sale, make it bigger with one setting, and make it small again after it.
- **Checkout is on HTTPS from the first minute.** Fly.io gets the certificate and renews it, for your own domain too.
- **Your store has a daily copy.** Fly.io takes a snapshot of the Volume each day and keeps it for five days.

## After you deploy

1. Copy the admin password from the first step, and find your admin page with the command in the second one. The command needs [flyctl](https://docs.fly.io/flyctl/install) on your computer.
2. Set your time zone and add a mail server, so that buyers get their order emails.
3. Add a way to pay, such as PrestaShop Checkout or Stripe, and set what shipping costs.
4. Delete the sample products, add your own and place a test order.

The deploy notes below cover updates, backups, email, your own domain and a lost password.

## Questions

### Is PrestaShop free?

Yes. PrestaShop is open source, with no monthly plan and no fee on your sales. Fly.io bills the Machine and the Volume, and your payment company takes its usual part of each card payment. Some themes and modules cost money.

### How much does it cost to self-host PrestaShop?

{cost} The price covers one Machine that runs both the store and its database, and a Volume for your products and images. It is the same for ten orders and for a thousand.

### Is PrestaShop better than Shopify?

It is if you want to own your store and avoid platform fees. Shopify is better if you want somebody else to run it and to answer the phone.

### Can I take card payments and PayPal?

Yes, with a module. PrestaShop Checkout takes cards and PayPal, and other payment companies, such as Stripe, have modules too. Bank transfer and cash on delivery work without one.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point the domain's DNS at the app, and put the domain in the store's settings. Links to the old address then go to the new one.

### Can I move my store from another host?

Yes. PrestaShop imports products, categories and customers from CSV files, which most store systems can export. Do it before you delete the old store, and compare the two.

### What are the alternatives to PrestaShop?

Shopify, if you want somebody else to run it. WooCommerce, if you already have a WordPress site. Magento Open Source, for a large catalog and a team of developers. PrestaShop's own hosted offer, for the same software with no server.

### Is my store safe?

The data is on a Volume that is encrypted at rest, and the database accepts no connection from outside the Machine. The admin page has a random address, so strangers don't find it. Install PrestaShop's updates when they appear, and only add modules that you trust.

## Deploy PrestaShop on Fly.io

Choose Deploy, enter your email and pick your country. Fly.io creates the Machine, the database, the Volume and the HTTPS address, and PrestaShop installs itself. Then add your first product.

## Links

- [PrestaShop website](https://www.prestashop-project.org)
- [PrestaShop source on GitHub](https://github.com/PrestaShop/PrestaShop)
- [PrestaShop user documentation](https://docs.prestashop-project.org)
- [PrestaShop's offers](https://prestashop.com/prestashop-offers/)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
