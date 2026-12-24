Docling Serve is the API server for Docling, an open source document converter that IBM started and the LF AI & Data Foundation now hosts. You send it a PDF, a Microsoft Office file or an image, and it returns Markdown, JSON or HTML with the headings, tables and reading order kept. People use it to prepare documents for search and AI apps. The license is MIT.

## What you can do with Docling Serve

- Turn reports, papers and contracts into Markdown that a language model can read.
- Pull tables out of PDFs with their rows and columns.
- Read scanned pages with OCR, which is on by default.
- Get a document back in chunks, ready to embed for retrieval (RAG).
- Try a file and its settings on the web page before you write code.

## Hosting Docling Serve on Fly.io

Docling Serve is a Python app that runs several AI models on each page: one finds the layout, one reads tables, and OCR reads text in images. It holds the document in memory while it works, so long files need more. Finished results wait in temporary storage until you fetch them.

This template runs Docling Serve on one VM that stops when nobody uses it, which Fly.io calls a Machine, with no disk of its own. The models are in the image, so nothing downloads at the start. The first call starts the Machine and waits while the models load. It has no GPU, so long scans take a while.

The launch generates one API key, kept as an encrypted secret, and every conversion needs it in the `X-Api-Key` header. The web page, the API reference, the list of features and the metrics open without the key. Everyone with the key has the same rights, including clearing all stored results, so keep it on your server.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open `https://<app>.fly.dev/ui`, so the Machine runs. Then print the key with `fly ssh console -C "printenv DOCLING_SERVE_API_KEY"`, set it at the top of the page and convert a file.
2. From your code, post the file to `/v1/convert/file` in the `files` field, with `to_formats` set to `md`.
3. For long documents, post to `/v1/convert/file/async`, poll `/v1/status/poll/<task_id>` until it finishes, then fetch `/v1/result/<task_id>`. Keep polling: with no requests the Machine stops, and unfinished work and unfetched results are lost.
4. A key holder can make Docling Serve send callbacks and results to any address, your private network included. To stop that, set `DOCLING_SERVE_ENABLE_CALLBACKS = "false"` and `DOCLING_SERVE_ALLOWED_TARGET_TYPES = "inbody,zip"` under `[env]` in `fly.toml`, then run `fly deploy`.
5. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. Nothing on the Machine needs a backup.

## Why run Docling Serve on Fly.io

- **Documents stay on your Machine.** The models run there, and Docling's calls to remote model services are off by default.
- **It suits work that comes in batches.** A stopped Machine isn't billed for CPU or memory, so you don't pay for a whole week to convert one folder.
- **Memory is one setting.** If big files fail, raise `memory` under `[[vm]]` in `fly.toml` and deploy.

## Questions

### Why does a long document time out in Docling Serve?

Docling Serve answers a normal request within two minutes or gives up with a 504 error. Use the async endpoints for long documents. The template also limits file size and page count. Change `DOCLING_SERVE_MAX_FILE_SIZE` and `DOCLING_SERVE_MAX_NUM_PAGES` in `fly.toml` to raise them.

### Does every Docling feature work in this template?

No. Picture descriptions, formula recognition, audio and the vision-language pipeline need models that aren't in this image, and requests for them fail. Layout, tables and OCR use the models in the image. Chunking by token count first downloads a small tokenizer from Hugging Face.

### Can I use Docling Serve with LangChain or LlamaIndex?

Yes. Convert your files to Markdown or chunks through the API, then load the output into either one. Docling also has integrations for both.

## Links

- [Docling website](https://www.docling.ai)
- [Docling Serve source on GitHub](https://github.com/docling-project/docling-serve)
- [Docling docs](https://docling-project.github.io/docling/)
- [Docling Serve API guide](https://github.com/docling-project/docling-serve/blob/main/docs/usage.md)
- [Docling Serve settings](https://github.com/docling-project/docling-serve/blob/main/docs/configuration.md)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
