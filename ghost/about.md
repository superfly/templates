Publish your writing, send it as a newsletter, and keep what your readers pay you. [Ghost®](https://ghost.org) is a free, open source platform for blogs, newsletters and paid memberships: an independent alternative to Substack, and a simpler one to WordPress. You write a post once, and it goes to your site and to your subscribers' inboxes. Writers and newsrooms pick it because Ghost takes no share of their income, and because the site, the design and the subscriber list belong to them.

This template gives you a Ghost site with its own database and HTTPS, ready for you to open the editor.

## What you can do with Ghost

- **Start a newsletter.** Write a post, choose who gets it, and send it by email from the same screen.
- **Get paid by readers.** Offer monthly and yearly memberships, and take payments through your own Stripe account.
- **Mix free and paid.** Leave this week's post open to all, and keep the archive for members.
- **Make it look like you.** Choose a theme, change colors and fonts, or build your own design.
- **Write with a team.** Give contributors drafts to write and editors the button that publishes them.
- **Use it behind your own site.** Feed a Next.js site from Ghost's API, and keep the editor that writers like.

## Ghost compared with other tools

### Ghost vs Substack

Substack is the fastest start: sign up, write, send. It also brings readers through its app and its network, and takes a tenth of what paying subscribers give you. Ghost takes nothing from your income and lets you design the site, but the readers have to come from you. Pick Substack if you're starting from zero and want its network. Pick Ghost if you have an audience, or plan to earn enough that a tenth of it matters.

### Ghost vs WordPress

WordPress can become any kind of website, with a plugin for nearly everything, and those plugins need regular updates. Ghost does publishing, email and memberships, and has them built in. Pick WordPress for a shop, or a site with special needs. Pick Ghost if you mainly write.

### Ghost vs Medium

Medium has readers and a clean editor, and your work sits on Medium's site under Medium's rules. Ghost gives you a site of your own, with your name on the address. Pick Medium to try out an idea. Pick Ghost to build something that is yours.

### Ghost vs beehiiv

beehiiv is a hosted newsletter service with strong tools for growth and ads. Its price goes up with your list. Ghost is a full website as well as a newsletter. Pick beehiiv if email is all you do and growth is the goal. Pick Ghost if the site matters as much as the inbox.

## Ghost(Pro) or self-hosting

Ghost(Pro) is the hosted version from the people who make Ghost ([pricing](https://ghost.org/pricing/)). They run the site, send the newsletters and answer questions, and what you pay helps fund Ghost. It is the right choice if you never want to think about a server. Self-hosting gives you the same open source Ghost with every theme and integration, and a price that doesn't follow the size of your list. You add your own email service. Running it yourself usually means a server, a MySQL database, HTTPS and secrets. This template sets them up.

## Hosting Ghost on Fly.io

Ghost is particular about its home: it wants MySQL, a secure address and a folder that it can keep. Most guides spend a dozen steps on that. Here it is done when the deploy ends. Ghost and its MySQL database run side by side on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for posts, pictures and themes.

The database password is generated for you, and Ghost already knows its address. You start in the editor and not in a terminal. When you're ready to send email, you connect a mail service such as Mailgun.

## Why run Ghost on Fly.io

- **No share of your income.** You pay for a server, and it costs the same with ten paying readers or a thousand.
- **The database comes along.** MySQL runs next to Ghost and can't be reached from the internet.
- **Posts go out on time.** The Machine stays on, so a post planned for 7 in the morning is sent at 7 in the morning.
- **Your own domain with HTTPS.** Add it once, and the certificate renews by itself.
- **One disk holds the site.** Everything is on an encrypted Volume, with a snapshot every day.

## After you deploy

1. Open `/ghost/` on your site right away and create the owner account.
2. Pick a theme and write a first post.
3. Connect a mail service, because readers sign in with a link by email.
4. Connect Stripe when you want to offer paid memberships.

The deploy notes below cover email, updates, backups and your own domain.

## Questions

### Is Ghost free?

Yes, when you host it yourself. It is open source under the MIT license, and it takes no cut of your memberships. Stripe charges its usual fee for payments, your mail service may charge for newsletters, and Fly.io bills the server.

### How much does it cost to self-host Ghost?

{cost} The software costs nothing, so the cost is the server: here, one Machine and a Volume, billed by Fly.io. A mail service for newsletters is extra, and its price depends on how many emails you send.

### What are the alternatives to Ghost?

Substack, beehiiv and Medium, for hosted publishing. WordPress, for a website of any kind. Hugo or Astro, for a blog made of files with no database. Memos, for short public notes, with a Fly.io template of its own.

### Can I move from Substack to Ghost?

Yes. Ghost has a guide and tools for moving posts and subscribers from Substack, and for WordPress, Medium and others. You keep your Stripe account, so paying readers can come with you. Substack goes on taking its tenth from those existing subscriptions until its fee is removed, and [Ghost's guide](https://docs.ghost.org/migration/substack) says who can help with that.

### Can Ghost send newsletters when I host it myself?

Yes. Ghost sends newsletters through Mailgun, so you need an account there with your domain. Sign-in links and invitations go through any normal mail server.

### Is Ghost good for SEO?

Yes. Ghost makes fast pages, a sitemap, clean addresses and the tags that search engines and social networks read, with no plugin. You can edit the title and description of each post.

### Can I use my own theme?

Yes. Self-hosted Ghost takes any theme: a free one, one you bought or one you wrote. You upload it as a ZIP in the settings.

### Is Ghost hard to self-host?

The hard part is normally MySQL, HTTPS and the settings, and the template does that. What is left for you is email, which takes some copying from your mail service. The deploy notes list each setting.

## Deploy Ghost on Fly.io

Choose Deploy, pick a name for your site and a region near your readers. When it's ready, open `/ghost/`, create your account, and write the first post on a site that is yours.

## Links

- [Ghost website](https://ghost.org)
- [Ghost docs](https://docs.ghost.org)
- [Ghost newsletters](https://docs.ghost.org/newsletters)
- [Move to Ghost](https://docs.ghost.org/migration)
- [Ghost source on GitHub](https://github.com/TryGhost/Ghost)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)

Ghost is a trademark of Ghost Foundation - <https://ghost.org>
