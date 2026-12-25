Convert nearly any file without handing it to a website you have never heard of. ConvertX is a self-hosted file converter, and an open source alternative to CloudConvert, Convertio and Zamzar. Drop in a photo, a document, an ebook, a song or a video, choose from more than 1,000 formats, and download the result. There are no ads, no daily limit and no "upgrade to convert larger files".

This template runs ConvertX on Fly.io behind your own sign-in. It stops when you aren't converting, so it costs little between jobs.

## What you can do with ConvertX

- **Open photos from an iPhone anywhere.** Turn a whole batch of HEIC pictures into JPEG or PNG.
- **Make a PDF from a document.** Convert Word, Markdown or HTML files without an office program.
- **Read your ebooks on any reader.** Go from EPUB to MOBI or AZW3, or the other way.
- **Get the sound out of a video.** Turn an MP4 into an MP3 for a podcast or a transcript.
- **Prepare files for AI.** Turn a PDF, a Word file or a spreadsheet into Markdown that a model can read.
- **Do many at once.** Drop in a folder's worth of files, pick one format and download them all.

## ConvertX compared with other tools

### ConvertX vs CloudConvert

CloudConvert is a polished service with fast servers, an API and careful output for office files. The free plan gives a few conversions a day, and after that you buy credits. ConvertX has no credits, and runs on a server small enough to fit in Fly.io's Free plan. It has no official API. Pick CloudConvert to add conversions to a product. Pick ConvertX for your own files, as many as you like.

### ConvertX vs Convertio and Zamzar

These sites do the job in a minute, with limits on file size and daily use until you subscribe. Your file goes to their servers, and you trust them to delete it. That is fine for a holiday photo. Pick ConvertX for contracts, medical papers or anything from work.

### ConvertX vs Stirling PDF

Stirling PDF is a toolbox for PDFs, with merging, splitting, compressing, signing and redacting. ConvertX changes one format into another, and PDF is only one of many. If your work is mostly PDFs, pick Stirling PDF. Fly.io has a template for each.

### ConvertX vs installing the programs yourself

ConvertX uses known tools such as FFmpeg, ImageMagick, LibreOffice, Pandoc and Calibre. You can install them all and learn their commands. ConvertX gives you one page for the lot, which also works from a phone or a locked work laptop.

## Hosting ConvertX on Fly.io

The hard part of a converter is the collection of programs behind it. The ConvertX image has them all, and this template runs it on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the accounts and the files in progress. The launch generates the key that signs your sessions, closes sign-up after the first account, and gives the app an HTTPS address.

## Why run ConvertX on Fly.io

- **Pay while you convert.** You need a converter for ten minutes a week. The Machine stops after that, and only the disk is billed.
- **More power for one big job.** Raise the memory before a batch of videos, and lower it again after.
- **Files clean up after themselves.** ConvertX deletes uploads and results after a day, and until then they are on your own encrypted Volume.
- **It works from any device.** There is nothing to install on the phone or laptop that has the file.

## After you deploy

1. Open the setup page right away and create your account. Until you do, anyone who opens the URL can. Sign-up closes after that.
2. Drop in a file and pick a format.
3. Download the result, one by one or all together.
4. Keep the page open during a long job, so the Machine doesn't stop.

The deploy notes below cover more accounts, large files, updates and backups.

## Questions

### Is ConvertX free?

Yes. It is free and open source under the AGPL-3.0 license, with no paid plan and no limits to unlock. Fly.io bills for the server.

### How much does it cost to self-host ConvertX?

The software costs nothing, so the cost is one small Machine, which stops when idle, and a Volume. This page shows the most it costs in a month before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to ConvertX?

CloudConvert, for an API and a hosted service. Convertio or Zamzar, for one quick file that isn't private. Stirling PDF, for work on PDFs. HandBrake, for large videos on your own computer.

### Are my files private?

They stay on your server while they convert, and only your account sees them. There is one exception to know. If you turn an audio file into Markdown, the tool behind that step sends the sound to Google to write it out as text.

### How big a file can I convert?

ConvertX sets no limit, but a file has to fit in the Machine's memory. The start size is good for photos, documents and songs. Give it more memory for long videos.

### Does ConvertX have an API?

Not an official one. It is made for people with a browser. If your app has to convert files by itself, CloudConvert or Gotenberg fits better.

### Can other people use it?

Yes. Open sign-up for a moment, let them make an account, and close it again. Each person sees only their own files.

### Is ConvertX hard to set up?

No. Everything it needs is in the image. You create one account and convert your first file.

## Deploy ConvertX on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the key and the HTTPS address. A few minutes later you create your account and drop in the first file.

## Links

- [ConvertX source and docs on GitHub](https://github.com/C4illin/ConvertX)
- [The converters and formats it supports](https://github.com/C4illin/ConvertX#converters-supported)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
- [Fly.io's Free plan](https://docs.fly.io/about/free-plan)
