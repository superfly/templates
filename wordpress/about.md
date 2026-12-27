Build a website you own, and take it with you whenever you like. [WordPress](https://wordpress.org) is the free, open source website builder behind a large share of the web: personal blogs, newsrooms, online shops. Host it yourself, and it is an alternative to Wix, Squarespace and Shopify with no feature locked behind the next plan up. You write in a visual editor, choose from thousands of free themes, and add what your site needs with plugins.

This template gives you a WordPress site with its own database and HTTPS, ready for you to choose a title and publish your first page.

## What you can do with WordPress

- **Launch a business site this week.** A cafe can put up its menu, opening hours, a map and a booking form, and change the menu from a phone.
- **Sell without a shop subscription.** Add the free WooCommerce plugin, list your products, and take cards through Stripe or PayPal.
- **Publish on your own schedule.** Write five posts on Sunday, and have one go out each weekday morning.
- **Get found on Google.** Edit every address, title and description, and let a plugin such as Yoast SEO point out what a page is missing.
- **Run a site with a team.** Writers send drafts, editors publish them, and only admins can touch the plugins.
- **Build for clients.** Start from a block theme, design the header, pages and footer in the browser, and hand over a site that the client can edit.

## WordPress compared with other tools

### WordPress vs Wix

Wix is quick to start: choose a design, drag things into place, and Wix looks after the rest. The site lives on Wix, though, and you can't take it to another host. A WordPress site is files and a database that you can move anywhere, with far more plugins and themes to choose from. Pick Wix if you want a simple site today and never want to see an update. Pick WordPress if the site will grow, or if leaving has to stay possible.

### WordPress vs Squarespace

Squarespace has polished designs that are hard to spoil, and hosting, support and a shop come in one bill. You can do what Squarespace has thought of. WordPress takes more choices at the start, and then does nearly anything: memberships, courses, bookings, a shop in three languages. Pick Squarespace for a good-looking portfolio with little effort. Pick WordPress when the site has a job that a standard template doesn't cover.

### WordPress vs Shopify

Shopify is made for selling, with checkout, shipping and support that work from the first day, for a monthly fee. With WooCommerce, the shop software is free, and the shop sits inside the same site as your blog and pages. You look after it yourself. Pick Shopify if selling is the whole business and you want a support team behind it. Pick WordPress if content brings your customers in, or if you want to own the shop.

### WordPress vs Ghost

Ghost does one thing: writing that goes to a site and to subscribers' inboxes, with paid memberships built in. WordPress can do that with plugins, along with shops, forms and pages of every kind. Pick Ghost if you mainly write a newsletter. Pick WordPress for any other website. Fly.io has a template for each.

## WordPress.com or self-hosting

WordPress.com is a hosting service from Automattic that runs WordPress for you. It has a free plan with ads on your site, and paid plans that add your own domain, more storage and more control ([pricing](https://wordpress.com/pricing/)). It is the right pick if you want someone else to handle updates, backups and speed.

Self-hosting uses the software from WordPress.org, the same WordPress, with any plugin, any theme and full access to the files and the database. No plan decides what you may install. Running it yourself usually means a server, PHP, a database, HTTPS and passwords. This template sets them up.

## Hosting WordPress on Fly.io

WordPress needs PHP, a web server and a database, and most guides spend a page on each. Here all of it is ready when the deploy ends. WordPress and its MariaDB database run side by side on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your pages, photos, themes and plugins.

The database password is generated for you, and WordPress already has it. The site opens on HTTPS from the first visit, with no mixed-content warnings to chase. PHP's upload limit, which stops at 2 MB on a plain install, is already raised, so photos and themes go up without an error.

## Why run WordPress on Fly.io

- **The database can't be reached from the internet.** MariaDB answers only WordPress, on the same Machine, so nobody outside can try its password.
- **No other sites on your server.** Cheap WordPress hosting puts many sites on one server, where one hacked site can put the rest at risk. Yours runs alone in a VM of its own.
- **Close to your readers.** Choose the region nearest the people who visit, and pages have less distance to travel.
- **Protected where it's stored.** Posts, customer details and orders are on a Volume that is encrypted at rest, with a snapshot every day, and the database passwords are encrypted in a vault.
- **More room when you need it.** Give the Machine more memory before a sale, and take it back after.

## After you deploy

1. Open the site right away and create your admin account. Until you do, anyone who opens it can.
2. Under Appearance, choose a theme, then edit the home page.
3. Add a mail plugin and connect your mail service, so password resets and contact forms reach an inbox.

The deploy notes below cover email, updates, backups, larger uploads and your own domain.

## Questions

### Is WordPress free?

Yes. WordPress is open source under the GPL, and so are thousands of themes and plugins. You pay for the server, a domain if you want one, and any premium theme or plugin you choose to buy.

### How much does it cost to self-host WordPress?

{cost} WordPress itself costs nothing, so the cost is the server: here, one Machine and a Volume that hold the site and its database. A shop with many visitors needs more memory. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What is the difference between WordPress.com and WordPress.org?

WordPress.org is the home of the free software, which you run on a server that you choose. WordPress.com is a company's hosting service that runs that software for you, on a free or paid plan. This template runs the WordPress.org software.

### What are the alternatives to WordPress?

Wix and Squarespace, for a hosted site builder. Shopify, for a hosted shop. Ghost, for newsletters and paid memberships. DokuWiki, for a wiki or documentation. A static site generator such as Hugo, for a developer's blog.

### Can I move my WordPress site to Fly.io?

Yes. For a blog, export the posts and pages from the old site under Tools > Export and import the file here. For a full site with its theme, plugins and settings, use a migration plugin such as Duplicator or UpdraftPlus on both sites.

### Can I use any plugin or theme?

Yes. Install them from the WordPress directory, or upload a ZIP that you bought. Nothing is blocked. A large plugin such as WooCommerce runs better with more memory.

### Is self-hosted WordPress secure?

WordPress installs its own updates, and most break-ins come through old plugins and weak passwords. Keep plugins few and updated, use a long password, and add a two-factor plugin. On Fly.io, HTTPS is on and the database is closed to the internet from the start.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app, then change the site address under Settings. HTTPS certificates are made and renewed for you.

## Deploy WordPress on Fly.io

Choose Deploy, pick a name and the region closest to your readers. When it's ready, open the site, give it a title and create your admin account. Then choose a theme and publish your first page.

## Links

- [WordPress website](https://wordpress.org)
- [WordPress documentation](https://wordpress.org/documentation/)
- [Plugins](https://wordpress.org/plugins/)
- [Themes](https://wordpress.org/themes/)
- [WordPress.com pricing](https://wordpress.com/pricing/)
- [WordPress source on GitHub](https://github.com/WordPress/WordPress)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
