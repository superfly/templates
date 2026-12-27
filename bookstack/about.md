Give your team a wiki that everyone understands on the first day. [BookStack](https://www.bookstackapp.com) is a free, open source wiki that you host yourself, and an alternative to Confluence. Pages go in books, and books go on shelves, so people find things the way they would in a library. People pick it because it needs no training: the editor works like a word processor, and the search covers every page.

This template runs BookStack on Fly.io with its database, a disk and an HTTPS address, so the handbook you keep meaning to write can start today.

## What you can do with BookStack

- **Write without learning a markup language.** Format text, add tables and paste pictures in a visual editor, or switch to Markdown if you prefer it.
- **Keep order as the wiki grows.** Shelves, books, chapters and pages give each guide one clear place.
- **Find the answer fast.** Search every page at once or inside one book, and link straight to a single paragraph.
- **Draw it.** Make flowcharts and network diagrams with the diagrams.net editor that opens inside a page.
- **Decide who sees what.** Set roles, and give a shelf, a book or one page its own permissions.
- **Look back.** Each page keeps its earlier versions, so you can compare them and restore an old one.
- **Take it with you.** Export a page or a whole book as a PDF, a web page or Markdown.

## BookStack compared with other tools

### BookStack vs Confluence

Confluence is Atlassian's wiki, with close ties to Jira, whiteboards, editing together in real time and many add-ons. It is free for a very small team and charges for each person after that. BookStack has no price per person, a simpler page tree, and nothing to configure before you write. There is no automatic import from Confluence, so plan to copy pages over. Pick Confluence if your work lives in Jira. Pick BookStack if you want a wiki that people use without a course.

### BookStack vs Notion

Notion mixes documents, databases and task boards, and you can bend it into almost anything. That freedom is also why Notion workspaces get messy. BookStack only does documentation, and its fixed order of shelves and books keeps it tidy. Pick Notion to plan projects. Pick BookStack for handbooks, procedures and how-to guides that must still make sense next year.

### BookStack vs Outline

Outline is a fast, modern team wiki where several people can type on the same page at once. BookStack warns you when a colleague has the same page open, and one of you edits at a time. BookStack asks for less to begin: it has its own accounts with email and password, and Outline wants a sign-in service or email. Pick Outline if your team writes together, live. Pick BookStack if you want a wiki with a fixed order and its own logins. Fly.io has a template for each.

### BookStack vs DokuWiki

DokuWiki keeps its pages as plain text files, runs without a database and has a very long list of plugins. You write in its own markup. BookStack gives you a visual editor and a cleaner look from the start. Pick DokuWiki if you want text files you can grep. Pick BookStack if colleagues who aren't technical will write too. Fly.io has a template for each.

## Hosting BookStack on Fly.io

BookStack needs PHP, a web server and a MySQL database, and setting those up is the part that people put off. This template has them ready. BookStack and its database share one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the pages, the pictures and the attachments. The deploy generates the database password and the app's key, and Fly.io gives it an HTTPS address.

## Why run BookStack on Fly.io

- **The wiki is there when someone needs it.** The Machine stays on, so the on-call guide opens at three in the morning.
- **Pictures are private too.** BookStack normally lets anyone with a picture's address open it. This template asks for a sign-in first, so a screenshot is as safe as its page.
- **The database is out of reach.** It listens only inside the Machine, with a password made for you.
- **Password guessing gets stopped.** After a few wrong tries, BookStack makes that visitor wait. The template passes on each visitor's real address, so nobody else is locked out.
- **A copy every day.** The Volume is encrypted at rest, and Fly.io takes a snapshot of it daily.

## After you deploy

1. Sign in with the default login that the deploy's steps show, and change the password right away.
2. Set your own email in your profile, because it is your login.
3. Create a first shelf, such as Handbook, with one book on it.
4. Add your colleagues in the settings, and give each one a role.

The deploy notes below cover email, your own domain, updates and backups.

## Questions

### Is BookStack free?

Yes. BookStack is open source under the MIT license, with no paid edition and no limit on people or pages. The project sells support plans if your company wants one. You pay Fly.io for the server.

### How much does it cost to self-host BookStack?

{cost} The software costs nothing, so the cost is one small Machine and a Volume, and it stays the same when more colleagues join. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### Is BookStack a good Confluence alternative?

Yes, for documentation. You get a visual editor, search, permissions, page history, comments and sign-in with your company's accounts. You don't get Jira's ties or editing together in real time.

### Can I sign in with Google, Microsoft or LDAP?

Yes. BookStack supports OpenID Connect, SAML and LDAP, plus sign-in with services such as Google and GitHub. You add the settings after the deploy. Two-factor codes work with normal accounts, and you can require them for a role.

### Can I make the wiki public?

Yes. One switch in the settings lets everyone read it without an account, and permissions still hide the shelves you keep for the team. That works well for a help center or product docs.

### Can I use my own domain?

Yes. Add the domain to the app, change one setting, and run one command that updates the links in your pages. The deploy notes have all three.

### Who can see my pages?

Only people you add. Registration is closed at the start, and strangers get the sign-in page. Change the default password straight after the deploy, because BookStack's first login is the same everywhere.

### What are the alternatives to BookStack?

Outline, for writing together in real time. DokuWiki, for a wiki in plain text files. Confluence, for a team that works in Jira. Notion, for documents mixed with databases.

## Deploy BookStack on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the database, the Volume and the HTTPS address. Then change the password, name your first shelf, and write down the one thing that everybody keeps asking you.

## Links

- [BookStack website](https://www.bookstackapp.com)
- [BookStack source on Codeberg](https://codeberg.org/bookstack/bookstack)
- [BookStack user guide](https://www.bookstackapp.com/docs/user/)
- [BookStack admin guide](https://www.bookstackapp.com/docs/admin/installation/)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
