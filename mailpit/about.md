Test every email your app sends, and never send one to a real customer by mistake. Mailpit is a free, open source email testing tool, a modern replacement for MailHog and a self-hosted alternative to Mailtrap's Email Sandbox. Point your staging app at it in place of a real mail server, and every message lands in one web inbox, whoever it is addressed to. You see the message as your customer would, check its links and its HTML, and let your automated tests read it too.

This template runs Mailpit on Fly.io, always on, with separate sign-ins for sending and reading, so your whole team can share one test inbox.

## What you can do with Mailpit

- **Use real data in staging without fear.** The password resets, receipts and reminders all stop at Mailpit.
- **Test sign-up from start to end.** A Playwright or Cypress test asks Mailpit's API for the newest message and reads the code from it.
- **See how a design holds up.** Mailpit checks your HTML against what Gmail, Outlook and other mail apps support.
- **Catch a dead link before you send.** One click tests all the links and images in a message.
- **Show a colleague the email.** Send them to the inbox instead of a screenshot.
- **Find one message in hundreds.** Search by sender, subject or tag, with new mail appearing as it arrives.

## Mailpit compared with other tools

### Mailpit vs MailHog

MailHog was the usual choice for years, and its last release is from 2020. Mailpit follows the same idea, uses the same default ports and adds what was missing: search, tags, HTML and link checks, a spam score and a quicker inbox. If your Docker Compose file still has MailHog in it, Mailpit takes its place with few changes.

### Mailpit vs Mailtrap

Mailtrap's Email Sandbox is a hosted service with separate inboxes for projects, team access and ready reports. Its plans set how many test emails you can send in a month. Mailpit has no monthly count and no price per inbox, and the messages stay on your own server, one small enough to fit in Fly.io's Free plan. Pick Mailtrap if you want separate inboxes for each client and nothing to run. Pick Mailpit if one shared inbox is enough.

### Mailpit vs a real mail provider's test mode

Some mail providers have a sandbox that accepts messages and drops them. That proves your app can send, but you can't look at the result. Mailpit shows you the message.

### Mailpit vs a local copy on each laptop

Mailpit also runs on a developer's own computer, and that is a good way to work alone. A staging server, a CI job or a tester on a phone can't reach that laptop. A shared Mailpit on Fly.io has one address that all of them can use.

## Hosting Mailpit on Fly.io

A test inbox has to be up at the moment your app sends, or the app reports an error. This template runs Mailpit from its official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the messages. Fly.io adds HTTPS for the inbox and TLS for incoming mail, so there is no certificate to create. The launch generates two sign-ins: one for people who read the mail, and one for the apps that send it.

## Why run Mailpit on Fly.io

- **Every environment sends to one place.** Staging, preview apps, CI and laptops use the same host name and the same sign-in.
- **Safe on the public internet.** Mail and passwords travel over TLS, and strangers can neither read the inbox nor send to it.
- **Reset links stay private.** Test mail is full of codes and links, and it is stored on a Volume that is encrypted at rest.
- **Cheap to leave on.** Mailpit needs so little that the smallest Machine runs it all month.

## After you deploy

1. Save the two sign-ins from the deploy.
2. Open the inbox and sign in with the first one.
3. In your app's mail settings, enter your Mailpit's address, port 465 with TLS on, and the second sign-in.
4. Send a message and watch it arrive.

The deploy notes below cover updates, backups, how many messages Mailpit keeps and what to do when an app can't connect.

## Questions

### Is Mailpit free?

Yes. It is open source under the MIT license, with no paid edition and no limit on messages or people. You pay Fly.io for the small server that runs it.

### How much does it cost to host Mailpit?

The software costs nothing, so the cost is one small Machine and a Volume. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Mailpit?

Mailtrap's Email Sandbox, if you want a hosted service with separate inboxes. MailHog, if an old project depends on it. A copy of Mailpit on your own computer, if nobody else needs the inbox.

### Can Mailpit send email to real people?

Not as this template sets it up, and that is the point. Every message stops in the inbox. If you want to pass a few on, you can give Mailpit a real mail server and release messages by hand.

### How do I use Mailpit with Django, Rails, Laravel or Node.js?

Set your framework's SMTP host to your Mailpit's address, the port to 465, and turn on SSL, not STARTTLS. The user name and password are the sending sign-in from the deploy.

### Can automated tests read the messages?

Yes. Mailpit has a REST API that returns the newest message, searches by recipient and deletes old mail between tests. It uses the inbox sign-in.

### Is it private?

People need the inbox sign-in to read messages, and apps need the other sign-in to send. Everyone with the inbox sign-in sees all the mail, so share it only with your team.

## Deploy Mailpit on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, both sign-ins and the address. A few minutes later your staging app sends its first email, and nobody but you gets it.

## Links

- [Mailpit website](https://mailpit.axllent.org)
- [Mailpit source on GitHub](https://github.com/axllent/mailpit)
- [Mailpit docs](https://mailpit.axllent.org/docs/)
- [API reference](https://mailpit.axllent.org/docs/api-v1/)
- [Fly.io's Free plan](https://docs.fly.io/about/free-plan)
