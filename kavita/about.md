Put every comic, manga volume and ebook you own on one shelf that opens on any screen. [Kavita](https://www.kavitareader.com) is a free, open source reading server that you host yourself, and an alternative to Komga and Calibre-Web. Give it a folder of files, and it turns them into series with covers, opens them in the browser, and remembers your page on every device. People pick it because the reading is as good as the filing: webtoons scroll, manga turns from right to left, and books have highlights and notes.

This template runs Kavita on Fly.io with a disk for your files and an HTTPS address, so the shelf is there on the train as well as on the sofa.

## What you can do with Kavita

- **Read comics the way they were drawn.** Choose single pages, double pages or one long scroll for webtoons, and set the reading direction for each series.
- **Read books in the browser.** Open EPUB and PDF files, change the font and the theme, and keep highlights and notes.
- **Pick up where you stopped.** Start a volume on a tablet and finish it on your phone, at the same page.
- **Read it in the app you like.** Kavita speaks OPDS, a standard that many reading apps know, and it can sync with a Kobo e-reader.
- **Share with your family.** Give each person an account, choose the libraries they see, and set an age limit for the children.
- **Find the next one.** Build collections, reading lists and a Want to Read shelf, and filter by genre, author or whatever the files tell.

## Kavita compared with other tools

### Kavita vs Komga

Komga is the closest relative: a free, open source media server for comics, manga, magazines and ebooks, with OPDS and Kobo sync. It has a clean, simple library and is quick to learn. Kavita puts more into the reading itself, with highlights and notes in books, custom fonts and themes, and home screen shelves made from your own filters. Pick Komga if you mostly read comics and like a plain library. Pick Kavita if comics and novels share the shelf.

### Kavita vs Calibre-Web

Calibre-Web puts a Calibre library on the web. It edits book details, converts formats, takes uploads in the browser and sends a book to your e-reader by email. Kavita needs no Calibre: it reads plain folders, and its reader is made for comics and manga as much as for books. Pick Calibre-Web if you already sort your ebooks in Calibre. Pick Kavita if your files are in folders and you want to read them right there.

### Kavita vs Kindle

Kindle is a shop with very good e-readers, and the books you buy there stay in Amazon's apps. Kavita has no shop. It is for files that are yours: comics from Humble Bundle, books from Project Gutenberg, DRM-free novels and your own scans. Pick Kindle to buy tonight's bestseller. Pick Kavita for the collection that you want to keep.

### Kavita vs Audiobookshelf

Audiobookshelf, which has a Fly.io template too, is for listening. It plays audiobooks and podcasts and has apps for your phone. Kavita is for reading. Many people run both, one for the ears and one for the eyes.

## Hosted Kavita or self-hosting

PikaPods runs Kavita for you, installs the updates, and gives a part of the price to the project. Hosting it yourself gives you the disk, the backups and the choice of region, and the shelf can grow by the gigabyte.

Kavita+ is something else. It is a paid add-on from Kavita's developer that fetches ratings, reviews and recommendations from the internet and works with a server that you host. Everything on this page works without it.

## Hosting Kavita on Fly.io

A reading server at home works until you leave the house. Then you need an open router port or a VPN on every tablet. This template puts Kavita on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the books, the covers and the database. It gives the app an HTTPS address, and there is no database to install and no setting to fill in.

Kavita reads its books from a folder and has no upload button. You copy your files in with [flyctl](https://docs.fly.io/flyctl/install), Fly.io's command line tool: one command sends a whole folder, and the deploy's steps show it ready to paste.

## Why run Kavita on Fly.io

- **Your tablet finds it on any network.** The address works on hotel Wi-Fi and mobile data, with your router closed.
- **E-readers get an answer.** The Machine stays on, so reading apps and a Kobo can sync at any hour.
- **The shelf can grow.** Scans are big. Start with the disk in this template and make it larger when you need to, without moving a file.
- **Your reading stays private.** What you read, highlight and note is on a Volume of your own, encrypted at rest, and Fly.io takes a snapshot of it every day.
- **Pages turn quickly.** Pick a region near you, and the next page doesn't have to cross an ocean.

## After you deploy

1. Open Kavita right away and register. The first account is the admin, and registration closes after it.
2. Install flyctl and copy your folder of comics and books with the command from the deploy's steps.
3. Add a library for each kind, one at a time, and wait for the covers.
4. Open a book, then sign in on your phone or tablet and carry on.

The deploy notes below cover file names, Kobo and reading apps, more room, updates and backups.

## Questions

### Is Kavita free?

Yes. Kavita is open source under the GPL-3.0 license, with no limit on books or people. Kavita+, the optional add-on for ratings and recommendations, is a paid subscription from its developer. On Fly.io you pay for the server.

### How much does it cost to self-host Kavita?

{cost} The software costs nothing, so the cost is one Machine and a Volume the size of your collection. Each page you read and each book you download leaves the server, and that data is billed too.

### Which files can Kavita read?

Comics and manga as CBZ, CBR, ZIP, RAR, 7Z or folders of images, and books as EPUB or PDF. It can't open files with copy protection, such as most Kindle purchases.

### Is there a Kavita app for iPhone or Android?

Kavita has no app of its own. The website goes on your home screen and opens full screen like an app. Several other reading apps connect to it, among them Mihon on Android, Paperback on iPhone, and KOReader on e-readers.

### Why doesn't my series show up correctly?

Kavita reads the series and the number from the file's name, so `Night Harbor v01.cbz` in a folder called `Night Harbor` works well. Give each series its own folder. If a new library stays empty, start its scan again from the library's menu.

### Can my children use it?

Yes. Make an account for each child, choose the libraries it sees and set an age limit. The limit uses the age rating in the files, so a separate library for children is the safer choice.

### Is my library private?

Yes. Nobody sees a cover or a page without an account, and only an admin can invite people. Register right after the deploy, so the admin account is yours. Kavita sends anonymous usage data to its makers, and one switch in the settings stops it.

### What are the alternatives to Kavita?

Komga, for a plain comic library. Calibre-Web, for ebooks that you sort in Calibre. Audiobookshelf, for audiobooks and podcasts. Kindle or Kobo, for a shop with its own e-reader.

## Deploy Kavita on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you register, copy in your first folder and open chapter one.

## Links

- [Kavita website](https://www.kavitareader.com)
- [Kavita source on GitHub](https://github.com/Kareadita/Kavita)
- [Kavita wiki](https://wiki.kavitareader.com/getting-started/)
- [How Kavita reads your folders](https://wiki.kavitareader.com/guides/scanner/)
- [Kobo sync in Kavita](https://wiki.kavitareader.com/guides/features/kobo-sync/)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
