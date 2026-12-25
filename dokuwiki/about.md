Write a handbook that you can still open in twenty years. DokuWiki is a free, open source wiki that keeps every page as a plain text file, with no database behind it: a small, self-hosted alternative to Confluence and Notion. People have trusted it with manuals, school wikis and company notes since 2004, because there is little that can break and nothing that locks the text in.

This template gives you DokuWiki with HTTPS and a disk that keeps your pages, on one of the smallest servers you can rent.

## What you can do with DokuWiki

- **Write the manual.** Collect the instructions for the office, the workshop or the club, sorted into folders that it calls namespaces.
- **Decide who sees what.** Keep staff notes and public pages in one wiki, with read and write access for each group.
- **Undo any mistake.** Compare two versions of a page, see who changed it, and bring the old one back.
- **Add what you need.** Choose from a long list of plugins and templates, such as a visual editor, a blog or a new look.
- **Write the way you like.** Use DokuWiki's own simple marks, or switch the wiki to Markdown.
- **Take it with you.** Copy the folder, and you have the whole wiki in files that any text editor can read.

## DokuWiki compared with other tools

### DokuWiki vs Confluence

Atlassian's Confluence has live editing, whiteboards and a tight link to Jira, for a price per person. DokuWiki has none of that, and none of the cost or the setup meetings. Pick Confluence for a large company that uses Jira. Pick DokuWiki for a manual that must be simple, cheap and yours.

### DokuWiki vs Notion

Notion looks modern and does tables, tasks and AI, and your pages live in Notion's cloud. DokuWiki does pages. Pick Notion if people should plan their work there. Pick DokuWiki if the text matters more than the tool, and has to outlive it.

### DokuWiki vs MediaWiki

MediaWiki is the software behind Wikipedia, built for huge public wikis, and it needs a database. DokuWiki is easier to run and has access control built in. Pick MediaWiki for a big public encyclopedia. Pick DokuWiki for a team, a school or a project.

### DokuWiki vs Outline

Outline, which has a Fly.io template too, is a modern team wiki with live editing and quick search, and it needs a database, Redis and file storage. Pick Outline if a team writes in it every day. Pick DokuWiki if a few people write, many read, and the cost should stay tiny.

## Hosting DokuWiki on Fly.io

DokuWiki asks for a web server with PHP and a folder that it can write to. That folder is the wiki: pages, history, uploads, users and plugins. This template sets up both. DokuWiki runs on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for that folder.

There are no fields to fill in and no database to create. You open the installer, name the wiki, make the admin, and choose whether it is open to everyone or closed.

## Why run DokuWiki on Fly.io

- **About as cheap as a server gets.** DokuWiki is happy on a tiny Machine, and that Machine stops when nobody is reading.
- **Your pages survive updates.** The program and your files are kept apart, so a new version replaces one and leaves the other.
- **HTTPS with nothing to renew.** The address is secure from the first visit, with your own domain too.
- **A backup is a folder.** Everything is in one place on an encrypted Volume, with a snapshot every day.
- **Close to your readers.** Choose the region where most of them are.

## After you deploy

1. Open `/install.php` on your app right away, before somebody else does.
2. Name the wiki, create your admin account, and choose Public Wiki or Closed Wiki.
3. Sign in and write the first page.
4. Add people in the admin area, and give each a password.

The deploy notes below cover the installer's choices, updates, backups, email, your own domain and a lost password.

## Questions

### Is DokuWiki free?

Yes. It is open source under the GPL, with no paid edition and no limit on users or pages. Fly.io bills the server.

### How much does it cost to self-host DokuWiki?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to DokuWiki?

Confluence and Notion, for hosted services. MediaWiki, BookStack and Wiki.js, for other wikis that you host yourself. Outline, for a modern team wiki, which has a Fly.io template.

### Does DokuWiki need a database?

No. Pages are text files, and so are the users and the settings. There is no database to update, repair or back up, and the search still works.

### Can DokuWiki use Markdown?

Yes. You can choose Markdown as the wiki's syntax in the settings. DokuWiki's own marks are just as short, and most plugins and examples use them.

### Can I make DokuWiki private?

Yes. Choose Closed Wiki in the installer, and only people with an account can read. Later you can open one section to the public and keep the rest closed.

### Can I move an existing DokuWiki here?

Yes. A DokuWiki is a folder of files, so you copy its pages, uploads, users and settings onto the Volume. Bring both wikis to the same version first, and keep the old one until you have checked the new one.

### Can two people edit a page at the same time?

One at a time: DokuWiki locks a page while somebody edits it, so nobody's work gets lost. For writing together live, use Etherpad or HedgeDoc, which have Fly.io templates too.

## Deploy DokuWiki on Fly.io

Choose Deploy and pick a name and a region. There is nothing else to fill in. Open the installer, make yourself the admin, and write the page that everyone keeps asking for.

## Links

- [DokuWiki website and docs](https://www.dokuwiki.org)
- [DokuWiki source on GitHub](https://github.com/dokuwiki/dokuwiki)
- [The official DokuWiki image](https://github.com/dokuwiki/docker)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
