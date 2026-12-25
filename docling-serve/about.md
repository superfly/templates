Convert PDF to Markdown that an AI can read, tables included, a whole folder at a time. Docling Serve is the API for Docling, the free, open source document converter that began at IBM: a self-hosted alternative to LlamaParse and Unstructured. Send it a PDF, a Microsoft Office file or a scan, and it returns Markdown, JSON or HTML with the headings, tables and reading order kept. Teams pick it because there is no charge per page, and because confidential documents stay on their own server.

This template gives you Docling Serve with its models already inside, a web page to try files on, and an API key that protects it.

## What you can do with Docling Serve

- **Feed your AI better text.** Convert reports and manuals to Markdown before you put them in a search index, and the answers improve because the headings and tables survive.
- **Get tables out of PDFs.** Turn a price list or a bank statement into rows and columns, and not into a jumble of numbers.
- **Read scans.** Built-in OCR turns a photographed letter or an old contract into text.
- **Cut documents into chunks.** Ask for pieces that are ready to embed, for question answering over your own files (RAG).
- **Clear a backlog.** Send a year of invoices through the API overnight, and let the server stop when it's done.
- **Try before you code.** Drop a file on the web page, change the settings and look at the result.

## Docling Serve compared with other tools

### Docling Serve vs LlamaParse

LlamaParse is a hosted service from LlamaIndex that charges credits for each page, with stronger models for difficult layouts. Your documents go to its cloud. Docling Serve runs on your server with no charge per page. Pick LlamaParse for complicated charts and messy scans, or if you don't want to run anything. Pick Docling Serve for ordinary business documents, large volumes and files that mustn't leave.

### Docling Serve vs Unstructured

Unstructured is a platform for moving documents from places such as Google Drive or SharePoint into a database, with many ready-made connections, and it charges for each page. Docling Serve does the conversion only. Pick Unstructured if you want the whole pipeline as a service. Pick Docling Serve if you have the files and want them converted well at no cost per page.

### Docling Serve vs Marker

Marker is another popular open source converter, made by Datalab, and it is fast, above all with a graphics card. Docling reads more kinds of files and has ready connections to LangChain and LlamaIndex. Pick Marker if you have a GPU and many books or papers. Pick Docling Serve if you want an API that takes Office files as well as PDFs.

### Docling Serve vs a plain PDF library

A library such as PyPDF reads the letters in a file and is very quick. It doesn't know what a table or a column is. Pick a library for simple, text-only PDFs. Pick Docling Serve when layout carries meaning.

## Docling for IBM watsonx or self-hosting

IBM sells a managed Docling as part of watsonx, for companies that want the service run for them. Self-hosting gives you the open source version with your own limits and no contract. Running it yourself usually means a server with plenty of memory, large model files, HTTPS and an API key. This template sets them up.

## Hosting Docling Serve on Fly.io

Docling runs several AI models on each page: one finds the layout, one reads the tables, and one reads text in images. Setting that up by hand means Python packages, model downloads and a lot of memory. Here the models come inside the image, so there is nothing to download and nothing to install.

Docling Serve runs on one VM that stops when nobody uses it, which Fly.io calls a Machine, with no disk of its own, because each result goes back to you. The launch makes an API key, and every conversion needs it.

## Why run Docling Serve on Fly.io

- **Batches cost what batches cost.** The Machine stops when the work is done, so you don't pay for a month to convert one folder.
- **Documents stay on your Machine.** They are converted there, in the region you pick, and no AI company receives them.
- **Bigger files need one change.** Raise the memory in the settings and deploy again.
- **HTTPS and a key from the start.** You can call it from your app without building a security layer first.
- **Nothing to back up.** The server keeps no documents, so you can delete it and deploy it again at any time.

## After you deploy

1. Open your app's address with `/ui` on the end.
2. Enter the API key from the launch at the top of the page.
3. Convert a PDF that you know well, and compare the tables with the original.
4. Call the API from your code with the same key.

The deploy notes below cover the API, long documents, file limits and updates.

## Questions

### Is Docling Serve free?

Yes. Docling and Docling Serve are open source under the MIT license, with no charge per page. Fly.io bills the server. No AI provider is involved, because the models run on your Machine.

### How much does it cost to self-host Docling Serve?

The software costs nothing, so the cost is the server: here, one Machine, billed by Fly.io. This page shows that monthly cost before you deploy, for a Machine that never stops. This one stops when nobody uses it, so a few hours of work a week cost far less. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and that much can fit in it.

### What are the alternatives to Docling Serve?

LlamaParse and Unstructured, for hosted services. Marker and MinerU, for other open source converters. Stirling PDF, which has a Fly.io template too, if you want to edit PDFs and not read them with an AI.

### Which files can Docling Serve convert?

PDFs, Word, PowerPoint and Excel files, HTML, and images such as PNG and JPEG. It returns Markdown, HTML, plain text or JSON that keeps the full structure.

### Can Docling Serve read scanned PDFs?

Yes. OCR is on by default, so a scan becomes text you can search. It runs on the CPU here, so a long scan takes a while.

### Does Docling work with LangChain and LlamaIndex?

Yes, both have a Docling integration. You can also convert files to Markdown through the API and load the result into any tool that reads text.

### Is Docling Serve private?

Yes. Your documents go from you to your own server and back. They aren't stored after you have the result, and they aren't sent to a model company.

### Can Docling Serve handle long documents?

Yes. Use the endpoints made for long jobs: you send the file, check on it and collect the result later. The deploy notes show the three calls.

## Deploy Docling Serve on Fly.io

Choose Deploy, pick a name and a region, and save the API key. When it's ready, drop a PDF on the web page and see your tables come out as tables.

## Links

- [Docling website](https://www.docling.ai)
- [Docling docs](https://docling-project.github.io/docling/)
- [Docling Serve API guide](https://github.com/docling-project/docling-serve/blob/main/docs/usage.md)
- [Docling Serve source on GitHub](https://github.com/docling-project/docling-serve)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
