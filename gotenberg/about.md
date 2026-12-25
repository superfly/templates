Make PDFs from the HTML you already write, with one request and no PDF library. Gotenberg is a free, open source HTML to PDF API that turns web pages, HTML, Markdown and Microsoft Office files into PDFs: a self-hosted alternative to DocRaptor and other paid PDF services. It uses Chromium, the engine behind Google Chrome, so an invoice looks the way it does in your browser. Developers pick it because it works with any programming language and doesn't charge per document.

This template gives you Gotenberg with HTTPS and a password, ready for your app to call.

## What you can do with Gotenberg

- **Send invoices and receipts.** Fill an HTML template with an order, post it, and attach the PDF to the email.
- **Export reports.** Turn a dashboard page into a PDF for the people who want it in their inbox on Monday.
- **Convert Office files.** Give it a Word, Excel or PowerPoint file, and get a PDF that opens the same everywhere.
- **Put files together.** Merge a contract with its annexes, split a long file, add a stamp or set a password.
- **Meet the rules.** Produce PDF/A files for archives and PDF/UA files for accessibility.
- **Print tickets and certificates.** Design them in CSS with your own fonts, and make a thousand from one page.

## Gotenberg compared with other tools

### Gotenberg vs DocRaptor

DocRaptor is a hosted service built on the Prince engine, which is very good at book-like pages with footnotes and mixed page sizes. Its plans count documents. Gotenberg has no count, and the pages look like they do in Chrome. Pick DocRaptor for complex print layouts or a service with an uptime promise. Pick Gotenberg for invoices, reports and other pages you already have as HTML.

### Gotenberg vs Puppeteer

Google's Puppeteer controls the same browser engine from your own code. It is flexible, and you're the one who installs Chrome, limits its memory and cleans up when it hangs. Gotenberg wraps that work in an API, and adds Office files and PDF tools. Pick Puppeteer if you need to click through pages, or see the Browserless template. Pick Gotenberg if a PDF is all you want.

### Gotenberg vs wkhtmltopdf

wkhtmltopdf made PDFs from HTML for years, but the project is archived and its old engine doesn't understand modern CSS. Gotenberg supports flexbox, grid and web fonts, because it uses a current browser. If you're looking for a wkhtmltopdf replacement, start here.

### Gotenberg vs WeasyPrint

WeasyPrint is a Python library with good support for print CSS and no browser at all, so it is light, but it doesn't run JavaScript. Pick WeasyPrint for a Python app with simple pages. Pick Gotenberg if your pages use JavaScript charts, or your app isn't written in Python.

## Hosting Gotenberg on Fly.io

Chromium and LibreOffice are large programs, and few people want them inside their own app: they need fonts, memory and a careful restart now and then. This template keeps them in a place of their own. Gotenberg runs on one VM that stops when nobody uses it, which Fly.io calls a Machine, with no disk of its own, because it deletes your files after each request.

Out of the box, Gotenberg asks for no password. The template turns one on and generates it for you, adds HTTPS, and stops the browser from opening pages on your private network. There is nothing to fill in before you choose Deploy.

## Why run Gotenberg on Fly.io

- **Your app stays light.** The browser has its own memory and processor, so a heavy document can't slow down your website.
- **No bill between PDFs.** The Machine stops when no requests come in, and month-end invoices wake it again.
- **Nothing left behind.** Files are deleted when the request is done, so there is no disk to clean and no copy to forget.
- **Works from any host.** Your app can run on Fly.io or anywhere else, because Gotenberg has a secure address of its own.
- **Handle more when you need it.** Raise the memory with one setting for larger files and more conversions at once.

## After you deploy

1. Save the password from the launch. The user name is `gotenberg`.
2. Send the test request from the deploy notes, which turns a web page into a PDF.
3. Send your own HTML as `index.html`, with its images and styles.
4. Call it from your app's server, so that nobody can read the password in a browser.

The deploy notes below cover the first request, fonts and memory, safety settings and updates.

## Questions

### Is Gotenberg free?

Yes. It is open source under the MIT license, with no limit on documents, no watermark and no paid edition. Fly.io bills the server.

### How much does it cost to self-host Gotenberg?

The software costs nothing, so the cost is the server: here, one small Machine, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Gotenberg?

DocRaptor, for a hosted service with the Prince engine. Puppeteer or Browserless, for full control of a browser, and Browserless has a Fly.io template. WeasyPrint, for a Python library. Stirling PDF, which has a Fly.io template too, if people and not programs will use it.

### Can Gotenberg convert Word documents to PDF?

Yes, along with Excel, PowerPoint, OpenDocument and many other formats, through LibreOffice. The result is close to the original when the same fonts are available. Convert Office files only from people you trust, as the deploy notes explain.

### Which programming languages work with Gotenberg?

All of them. A conversion is a normal web form upload, so PHP, Python, Ruby, Go, JavaScript and even `curl` can make one. There are ready-made client libraries for the popular ones.

### Why does my PDF look different from the web page?

Browsers use a separate print style when they make a PDF. Look for print rules in your CSS, turn on background colors in the request, and send your fonts along with the page.

### Is Gotenberg safe on the public internet?

This one asks for a password on every conversion, and nobody else can use it without that. Keep the password on your server. If your own users choose what gets converted, turn on the extra limits in the deploy notes first.

### Is Gotenberg hard to set up?

Not with this template. There are no fields to fill in, and the first PDF is one request away. Most of the work is the part you would do anyway: a good HTML page.

## Deploy Gotenberg on Fly.io

Choose Deploy, pick a name and a region, and save the password. Then send one request with a web address in it, and open the PDF that comes back.

## Links

- [Gotenberg website](https://gotenberg.dev)
- [Gotenberg docs](https://gotenberg.dev/docs)
- [Gotenberg troubleshooting](https://gotenberg.dev/docs/troubleshooting)
- [Control what Gotenberg can reach](https://gotenberg.dev/docs/operate/outbound)
- [Gotenberg source on GitHub](https://github.com/gotenberg/gotenberg)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
