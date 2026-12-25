Merge, split, shrink and sign PDFs without uploading your contracts to a website. Stirling PDF is a self-hosted PDF toolbox, and a free alternative to Adobe Acrobat, Smallpdf and iLovePDF for everyday jobs. More than 50 tools open in one browser tab. Nothing asks for a subscription, and no file ends up on a stranger's server.

This template runs a private Stirling PDF on Fly.io. Only people in your Fly.io organization can open it, through an encrypted tunnel, so payslips and medical papers stay where they belong.

## What you can do with Stirling PDF

- **Tidy up a scan.** Rotate, reorder and delete pages, then join several files into one.
- **Get under the email limit.** Make a large PDF small enough to send.
- **Edit what you were sent.** Turn a PDF into a Word document or images, and turn Office files back into a PDF.
- **Hide what others shouldn't see.** Black out names and numbers, and strip hidden data before you publish.
- **Sign without a printer.** Draw your signature, or sign with a certificate.
- **Automate the boring part.** The same tools have an API that your other apps can call.

## Stirling PDF compared with other tools

### Stirling PDF vs Adobe Acrobat

Acrobat is the original, with careful editing of text inside a PDF, forms, reviews and signing services, sold by subscription for each person. Stirling PDF covers the jobs most people open Acrobat for, with no price per person. Pick Acrobat if PDFs are your profession. Pick Stirling PDF to merge, convert, compress and sign now and then.

### Stirling PDF vs Smallpdf and iLovePDF

These sites are quick and need no setup. The free versions limit how much you can do, and each file goes to their servers first. That is fine for a menu, and less fine for a contract. Pick them for one harmless file. Pick Stirling PDF for anything with a name or a number in it.

### Stirling PDF vs ConvertX

ConvertX changes files from one format to another, such as photos, ebooks, audio and video. Stirling PDF knows only PDFs, and knows them much better. Fly.io has a template for each.

### Stirling PDF vs the PDF viewer you have

Preview on a Mac can merge and sign, and a browser can fill in a form. For redaction, compression or conversion you need more, and Stirling PDF has it all on one page.

## Stirling PDF Cloud or self-hosting

The makers offer Stirling PDF as a hosted service and a desktop app, with a free plan and paid ones for larger teams and more automation. If you want nothing to run and don't mind that files go to their cloud, start there. See the [Stirling PDF pricing page](https://www.stirlingpdf.com/pricing).

Self-hosting keeps the files on a server that you control. The project has several images. This template uses the light one, which contains only the MIT-licensed tools and no sign-in module. It leaves out a few heavy tools, such as text recognition (OCR) and turning a web page into a PDF.

## Hosting Stirling PDF on Fly.io

A PDF tool with no sign-in must not be open to the whole internet. This template therefore gives the app no public address at all. It runs Stirling PDF on one VM that stays on, which Fly.io calls a Machine, with no disk of its own, and you reach it through a tunnel with Fly.io's command line. There is no database, no password and no storage to set up. Usage analytics are turned off.

## Why run Stirling PDF on Fly.io

- **Private without a login screen.** Your Fly.io organization decides who gets in. Add a colleague there, and they can open it.
- **An API next to your apps.** Other apps in the same organization can call it over the private network, to make or shrink PDFs for your customers.
- **Nothing left on the server.** It deletes its working copy after each job, and there is no disk where files could pile up.
- **More memory when files are large.** Change one line before a job with thousands of pages.

## After you deploy

1. Install Fly.io's command line, if you don't have it.
2. Open the tunnel with the command from the deploy, and leave it running.
3. Open the local address in your browser and drop in a PDF.
4. Try a merge or a compression, and download the result.

The deploy notes below cover the tunnel, the missing tools, memory and updates.

## Questions

### Is Stirling PDF free?

The version in this template is. Its tools are open source under the MIT license. The project also has a module with accounts, sign-in and other business features, which has its own license and paid plans. Fly.io bills for the server.

### How much does it cost to self-host Stirling PDF?

The software in this template costs nothing, so the cost is one Machine, whatever the number of people or files. This page shows that monthly cost before you deploy.

### What are the alternatives to Stirling PDF?

Adobe Acrobat, for full editing. Smallpdf or iLovePDF, for one file that isn't private. ConvertX, for other formats. Gotenberg, for an app that has to make PDFs.

### Are my files safe?

They go from your computer to your own server through an encrypted tunnel, and the server deletes them after each job. The timestamp tool contacts an outside service, which gets a fingerprint of the file and not the file.

### Can I give it a public address?

Not with this version, because it has no sign-in. For a public page, look at Stirling PDF's standard image with accounts, and check its license and plans first.

### Does it have OCR?

Not in this light version. The project's larger images can recognize text in scans.

### Can my whole team use it?

Yes, if they are members of your Fly.io organization and can run one command to open the tunnel. For people who only use a browser, a hosted PDF service is easier.

## Deploy Stirling PDF on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine on your private network. A few minutes later you open the tunnel and merge your first two PDFs.

## Links

- [Stirling PDF website](https://www.stirlingpdf.com)
- [Stirling PDF source on GitHub](https://github.com/Stirling-Tools/Stirling-PDF)
- [Stirling PDF docs](https://docs.stirlingpdf.com)
- [Stirling PDF pricing](https://www.stirlingpdf.com/pricing)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
