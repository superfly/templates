# Docling Serve

[Docling™ Serve](https://github.com/docling-project/docling-serve) is an API that turns PDFs, Word, PowerPoint, HTML and image files into Markdown, JSON or HTML, with layout, tables and reading order, for AI apps and search. Its models run on your Machine, so your documents go to no outside service. This template runs the official CPU image, v1.43.0, with the models in the image and the web page at `/ui`.

## What it creates

- **One Machine:** `shared-cpu-4x` with 4 GB. It stops when nobody uses it and starts on the next request.
- **No volume.** The models are in the image, and results are returned in the response.
- **One generated secret:** `DOCLING_SERVE_API_KEY`. Every request needs it in the `X-Api-Key` header.

## Monthly cost

At most $26.79 in Ashburn (`iad`), if the Machine runs all month. While it is stopped, you pay only for the Machine's own disk, about $0.68 a month ([Fly.io prices](https://docs.fly.io/about/pricing)). Outbound data is extra.

## First sign-in

1. Save the API key from the deploy's steps. Read it later with `fly ssh console -a <app> -C "printenv DOCLING_SERVE_API_KEY"`.
2. Open `https://<app>.fly.dev/ui`, set the API key at the top of the page, and upload a PDF.
3. From your apps, send the key with each request: `curl -X POST https://<app>.fly.dev/v1/convert/file -H "X-Api-Key: <key>" -F files=@report.pdf -F to_formats=md`

## Known limits

- **4 GB on four shared CPUs is the size.** Five clients converting a one-page PDF for a minute got 80 conversions, none failed, with 2.1 GB free. On `shared-cpu-2x` with 2 GB the same load got only 11, with 340 MB free.
- **Files are limited to 50 MB and 200 pages** (`DOCLING_SERVE_MAX_FILE_SIZE`, `DOCLING_SERVE_MAX_NUM_PAGES`). Raise them in `fly.toml` with care: memory grows with page count.
- **A synchronous request waits at most 120 seconds.** For long documents, use the async endpoints (`/v1/convert/file/async`, then poll the task).
- **The first request after a quiet spell waits about 40 seconds** while the Machine starts and loads the models.
- **No GPU.** OCR and the vision-language pipelines run on CPU and are slow on large scans.
- Not tested: OCR of scanned pages, Office files, the async endpoints, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Nothing on the Machine needs a backup.
- **Long documents:** post to `/v1/convert/file/async`, poll `/v1/status/poll/<task_id>` until it finishes, then fetch `/v1/result/<task_id>`. Keep polling: with no requests the Machine stops, and unfinished work and unfetched results are lost.
- **Larger files:** raise `memory` under `[[vm]]`, and `DOCLING_SERVE_MAX_FILE_SIZE` and `DOCLING_SERVE_MAX_NUM_PAGES` under `[env]`, then run `fly deploy`.
- **Close the way to your private network:** a key holder can make Docling Serve send callbacks and results to any address, private ones included. Set `DOCLING_SERVE_ENABLE_CALLBACKS = "false"` and `DOCLING_SERVE_ALLOWED_TARGET_TYPES = "inbody,zip"` under `[env]` and deploy.
- **What the key protects:** every conversion. The web page, the API reference, the list of features and the metrics open without it. Everyone with the key can also clear all stored results, so keep it on your server.
- **Not in this image:** picture descriptions, formula recognition, audio and the vision-language pipeline need other models, and requests for them fail. Chunking by token count downloads a small tokenizer from Hugging Face first.

## Troubleshooting

- **401 on every request.** The `X-Api-Key` header is missing or wrong. In the web page, set the key again at the top.
- **The Machine restarts during a big file.** It ran out of memory. Lower `DOCLING_SERVE_MAX_NUM_PAGES`, or raise `memory` in `fly.toml`.
- **A long document times out.** Use the async endpoints.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37, with `fly launch --template` from a development build | `iad` | 1 min 43 s |

Requests with no key and a wrong key got 401; the generated key converted a PDF to Markdown, before and after a restart and a redeploy.

The logo is [`ui/public/logo.svg`](https://github.com/docling-project/docling-serve/blob/0c53a1ab393384cf8911b1b1cbe92bff5b0e4a81/ui/public/logo.svg) from the Docling Serve repo. Docling is a trademark of LF Projects, LLC.
