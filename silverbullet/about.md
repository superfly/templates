Keep your notes as plain Markdown files, and still have them behave like an app. [SilverBullet](https://silverbullet.md) is a free, open source notebook and wiki that opens in any browser, and a self-hosted alternative to Obsidian and Notion. Write a page, link it to another with double brackets, add a tag, and then ask your notes a question: which tasks are still open, or which books got five stars? People pick it because it starts as a calm text editor and grows as far as they want to take it.

This template puts SilverBullet at an HTTPS address of your own, with a disk for your notes, ready for the first page a few minutes after you choose Deploy.

## What you can do with SilverBullet

- **Think in links.** Type `[[Budget]]` and you have a link, even before that page exists. Each page also shows the other pages that mention it.
- **Turn notes into lists.** Put `[rating: 5]` next to a book, then write one query that shows every five-star book you ever noted. The list updates as you write.
- **Collect your tasks.** Leave a to-do in the meeting note where it came up, and see all open ones together on one page.
- **Keep writing without a connection.** Your browser holds a copy of your pages. Edit on a plane, and the changes sync when you are back online.
- **Go back in time.** SilverBullet can save the history of every page, so you can compare versions and restore an old one.
- **Share or publish.** Give a teammate an account that can read or write, or open a whole space to the public as a read-only site.
- **Build the tool you miss.** Add your own commands, buttons and templates with a little Lua, or install a library that somebody else wrote.

## SilverBullet compared with other tools

### SilverBullet vs Obsidian

Obsidian is a polished app for your computer and phone, with a huge choice of plugins. Its files are on each device, and its sync service costs extra. SilverBullet runs on your server and opens in any browser, so a new laptop needs an address and a password. It is open source, and queries and scripts are part of it. Both use Markdown files and double-bracket links. Pick Obsidian for the plugins and the phone app. Pick SilverBullet if you want one copy of your notes that you can reach from anywhere.

### SilverBullet vs Notion

Notion is easy to start with and strong for teams: databases, boards, comments and live editing in one hosted service. Your content is in its cloud and its format. SilverBullet is mostly text and keyboard, and your pages are files that any editor can read in twenty years. Pick Notion for a company workspace that nobody has to run. Pick SilverBullet if you like Markdown and want to leave whenever you wish.

### SilverBullet vs Logseq

Logseq is an outliner: every line is a block that you fold, move and link. It is great for daily logs, and it runs as an app on your own computer. SilverBullet works with whole pages, so long texts feel natural, and it is a website first. Pick Logseq if you think in bullets. Pick SilverBullet if you write pages.

### SilverBullet vs Trilium Notes

Trilium Notes, which has a Fly.io template too, sorts notes into a deep tree, has a rich text editor and keeps everything in a database. SilverBullet keeps Markdown files and finds things by links, tags and queries. Pick Trilium to file a large archive with the mouse. Pick SilverBullet to write in Markdown and script the rest.

## Hosted SilverBullet or self-hosting

SilverBullet's site lists companies that run the server for you. PikaPods, for one, installs the updates too, and part of what you pay goes to the project. Hosting it yourself gives you the server, the files and the choice of region, and an update is one changed line and a deploy. Your notes are the same Markdown files either way, so you can start with one and move to the other.

## Hosting SilverBullet on Fly.io

This template runs SilverBullet from its official image on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for your pages, their history and your accounts. The next visit starts it again. There is no database to set up and nothing to fill in before the launch.

The first visit opens a short setup with two steps: make the admin account, then name your first space. Do it as soon as the deploy ends, because the setup belongs to whoever opens the address first. After that, everybody else sees a login page.

## Why run SilverBullet on Fly.io

- **Offline notes need HTTPS.** Browsers keep an offline copy of an app only when it has a secure address. Yours has one from the first minute, with no certificate to renew.
- **A notebook rests most of the day.** Close the tab, and the Machine stops a few minutes later. Then you pay only for the disk.
- **Your files stay files.** Log in to the Machine and you find a folder of Markdown that you can copy, search or back up with everyday tools.
- **Private by default.** A new space is closed to visitors until you open it. The Volume is encrypted at rest, and Fly.io takes a snapshot of it every day.
- **Close to where you write.** Pick a region near you, and pages open and save without a wait.

## After you deploy

1. Open SilverBullet at once and create the admin account.
2. Name your first space, and start from the Personal kit or a blank one.
3. Write a page, link it with double brackets, and add a tag.
4. On your phone, open the same address and add it to the home screen.

The deploy notes below cover updates, backups, copying in your own Markdown files, and a bigger Machine for the command line tool.

## Questions

### Is SilverBullet free?

Yes. The server in this template is open source under the MIT license, with no paid edition and no limit on pages or accounts. SilverBullet Desktop, a separate app for your computer, is paid when you use it at work. On Fly.io you pay for the server.

### How much does it cost to self-host SilverBullet?

{cost} The software costs nothing, so the cost is one small Machine and a Volume. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### Can I use my Obsidian vault with SilverBullet?

Your notes, yes. Copy the folder into your space, and SilverBullet reads the same Markdown and finds pages by name, the way Obsidian does. Obsidian plugins don't run in SilverBullet, so pages built on Dataview or Canvas need a new version.

### Does SilverBullet work offline and on a phone?

Yes. It is a web app that you can add to the home screen on iPhone and Android. After the first sync, your pages open and save without a connection, and the changes go to the server later.

### Can a team use it?

Yes. Give each person an account and choose who can read or write each space. When two people edit the same page, SilverBullet merges the changes, and marks the spot if both changed the same words. People who can write can also add scripts, so give that right to people you trust.

### Is my notebook safe?

Visitors without an account get a login page, passwords are stored as hashes, and too many wrong tries lock the login for a while. The notes are on a Volume of your own, encrypted at rest. Finish the setup right after the deploy, so the admin account is yours.

### What are the alternatives to SilverBullet?

Obsidian or Logseq, for an app on your own computer. Notion, for a hosted team workspace. Trilium Notes, for a large sorted archive. Memos, for quick short notes. Outline, for a company wiki with live editing.

## Deploy SilverBullet on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you make your account and write the first page of a notebook that is all yours.

## Links

- [SilverBullet website](https://silverbullet.md)
- [SilverBullet source on GitHub](https://github.com/silverbulletmd/silverbullet)
- [SilverBullet docs](https://docs.silverbullet.md)
- [SilverBullet community forum](https://community.silverbullet.md)
- [Fly.io's Free plan](https://docs.fly.io/about/free-plan)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
