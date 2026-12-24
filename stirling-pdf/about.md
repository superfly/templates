Stirling PDF is a PDF toolbox in your browser, with more than 50 tools to merge, split, compress, convert, redact and sign PDFs. It suits contracts, payslips and other files you don't want to upload to a PDF website. The project is open core: the PDF tools are MIT-licensed, and the module with accounts and sign-in has a license of its own.

## What you can do with Stirling PDF

- Merge, split, rotate and reorder the pages of a PDF.
- Make a large PDF small enough to email.
- Convert Word, HTML, Markdown and images to PDF, or a PDF to Word, PowerPoint, Markdown or images.
- Black out names and numbers, add a password, or remove hidden data before you send a file.
- Draw a signature, or sign with a certificate.

## Hosting Stirling PDF on Fly.io

Stirling PDF is one Java server that works on uploads in a temporary folder. It needs no database here. The project's docs suggest 2 GB of memory for this image, and a large PDF can take many times its file size in memory. The template starts with less than 2 GB, so begin with smaller files.

This template runs Stirling PDF on one VM that stays on, which Fly.io calls a Machine, with no disk of its own. It uses the `ultra-lite` image, which leaves out the login module and needs the least memory. With no login, the app gets no public address: you open it through a private tunnel with [flyctl](https://docs.fly.io/flyctl/install), the Fly.io command line. Usage analytics are off.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Run `fly proxy 8080 -a <app>` and leave it running.
2. Open `http://localhost:8080` and drop in a PDF. If the page doesn't load right after a deploy, wait a minute while Java starts.
3. Files you open stay in your browser until you delete them from the PDF Library, so clean up on a shared computer.
4. If big jobs fail, raise `memory` in `fly.toml` and run `fly deploy`. Settings go under `[env]` in the same file.
5. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. There is nothing on the server to back up.

## Why run Stirling PDF on Fly.io

- **A tool with no login stays off the internet.** The app has no public address. `fly proxy` reaches it through a WireGuard tunnel.
- **Your other apps can use it.** An app in the same Fly.io organization can call its API at `http://<app>.internal:8080`, and the Machine stays on to answer.

## Questions

### Who can open it?

Anyone in your Fly.io organization who can run `fly proxy`, each from their own computer, and the organization's other apps. Stirling PDF has no accounts here, so to add or remove someone, change the organization's members.

### Can I give it a public address?

Don't do it with this image, because anyone who finds the address could use it. Stirling PDF's standard image has a login. Its docs say the free plan covers 5 users, and the login module's license asks for a paid subscription beyond trial or minimal use.

### Which tools are missing?

OCR, auto-rotate, PDF to CBR, PDF/UA, the accessibility report, form detection, replace and invert colors, and URL to PDF. The app shows them greyed out. PDF to PDF/X is offered but fails, and Office files in Chinese, Japanese or Korean convert without the right fonts.

### Are my files kept on the server or sent anywhere?

The server deletes its working copy after each job. Your browser asks Stirling's update service for new versions, which gets the version you run and none of your files. The Timestamp PDF tool sends a hash of the PDF, not the PDF, to a timestamp service such as DigiCert.

### Does it have an API?

Yes, with no key on this image. For example, with the tunnel open, run `curl -F fileInput=@big.pdf -F optimizeLevel=5 -o small.pdf http://localhost:8080/api/v1/misc/compress-pdf`. The full list is at `/swagger-ui/index.html`.

## Links

- [Stirling PDF website](https://www.stirlingpdf.com)
- [Stirling PDF source on GitHub](https://github.com/Stirling-Tools/Stirling-PDF)
- [Stirling PDF docs](https://docs.stirlingpdf.com)
- [Stirling PDF API](https://docs.stirlingpdf.com/Developers/API/)
- [`fly proxy`](https://docs.fly.io/flyctl/cmd/fly_proxy)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
