Remember the birthday, the new job and the name of the dog. [Monica](https://www.monicahq.com) is an open source personal CRM: a private place for what you know about your family and friends, with reminders for the dates that matter. People pick it because a phone's contact list stores a number, and Monica stores the person.

This template runs Monica on Fly.io with its database, a disk for your photos and an HTTPS address. You get your own copy, on a server that belongs to you, and nobody mines it for ads.

## What you can do with Monica

- **Never miss a birthday.** Add the date once, and Monica reminds you every year, with a heads-up a month and a week before, so there is time to buy a present.
- **Stay in touch on purpose.** Tell Monica how often you want to talk to someone, and it nudges you when it has been too long.
- **Pick up where you left off.** Note what you talked about, and read it again before the next call.
- **Keep the gift ideas.** Write down the thing they mentioned in March, and find it in December.
- **Know who belongs to whom.** Link partners, children, parents and pets, so you ask about the right people.
- **Settle up.** Track who owes what, in either direction.
- **Keep a journal.** Rate your day and write a few lines beside the people you spent it with.

## Monica compared with other tools

### Monica vs Dex

Dex is a paid personal CRM with phone apps, and it syncs with LinkedIn, your email and your calendar. That suits people who grow a professional network. Monica is free software that you fill in yourself, and it leans toward family and friends: gifts, pets, debts, a journal. Pick Dex if you want your contacts pulled in for you. Pick Monica if you would rather not hand your relationships to another company.

### Monica vs a contacts app

The contacts app on your phone is good at numbers and addresses. It has no place for "started a new job in May" or "don't mention the ex". Monica keeps that history and reminds you to call. The two also work together, because Monica can share its people with your phone over CardDAV.

### Monica vs Notion

You can build a personal CRM in Notion, and many people start one from a template. Then you maintain it. Monica already knows what a birthday, a relationship and a gift are, so you type less and design nothing. Pick Notion if you want one tool for everything. Pick Monica if you want one that does this job.

### Monica vs a sales CRM

A sales CRM such as HubSpot or Twenty counts deals, stages and revenue. Your sister isn't a lead. Monica has no pipeline and no team dashboard. Pick a sales CRM for customers, and Monica for the people you would call on a bad day.

## Monica Cloud or self-hosting

Monica's makers sell a hosted plan, [with its price on their site](https://www.monicahq.com). They run the server, the updates and the backups for you. When you host Monica yourself, the software is free, and your notes about other people stay on your own server. You handle the updates, and this template's notes show how.

## Hosting Monica on Fly.io

Monica needs PHP, a MySQL database and a scheduler that wakes up every minute to send reminders. The scheduler is the part that home setups often miss, and then no birthday reminder ever arrives. This template runs all three. They share one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your notes and photos.

## Why run Monica on Fly.io

- **Reminders need a server that is awake.** Monica sends a reminder only in the hour you chose, so a laptop that sleeps would miss it. This Machine stays on.
- **The door closes behind you.** The first account is yours, and after that nobody else can sign up.
- **Your notes about people stay private.** The database listens only inside the Machine, the Volume is encrypted at rest, and every page asks for a sign-in.
- **Guessing your password is slow.** After a few wrong tries, a visitor has to wait. You can add a two-factor code or a security key too.
- **It is with you when you need it.** Open the HTTPS address on your phone in the car, and read up on the kids' names before you ring the bell.

## After you deploy

1. Create your account right away, because the first visitor gets it.
2. Add five people you care about, with their birthdays.
3. Set your time zone and the hour for your reminders.
4. Connect an email service, so the reminders reach your inbox and not only the dashboard.

The deploy notes below cover email, your own domain, updates and backups.

## Questions

### What is a personal CRM?

It is an address book with a memory. A company uses a CRM to remember its customers. A personal CRM does that for your friends and family: who they are, what you talked about, and when to call again.

### Is Monica free?

Yes. Monica is open source under the AGPL license, and the version you host has every feature, with no limit on contacts. You pay Fly.io for the server.

### How much does it cost to self-host Monica?

{cost} The cost is one small Machine and a Volume, and it stays the same however many people you add. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### Can I import my contacts?

Yes. Export them from Google, Apple or your phone as a vCard file, and upload it in the settings. Monica makes a page for each person.

### Can my partner use it too?

Yes. Invite them in the settings, and you both keep the same list of people. You can also open sign-ups for a moment, so someone gets a separate account.

### Does Monica have a phone app?

Not one from Monica's makers for this version. The website works on a phone. An iPhone can also sync the contacts over CardDAV, and Android can with a sync app such as DAVx5.

### Which version of Monica is this?

The stable release, which is from 2024. Its makers now work on the next one, which is still a preview, with vaults and a list of the things you own. They have built an import for data from this release.

### What are the alternatives to Monica?

Dex and Mesh, for professional networks. Notion, if you like to build your own. Twenty or HubSpot, for customers.

## Deploy Monica on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the database, the Volume and the HTTPS address. Then create your account, and add the person whose birthday you forgot this year.

## Links

- [Monica website](https://www.monicahq.com)
- [Monica source on GitHub](https://github.com/monicahq/monica)
- [Monica documentation](https://my.monicahq.com/docs)
- [Contact sync guide](https://github.com/monicahq/monica/blob/4.x/docs/user/carddav.md)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
