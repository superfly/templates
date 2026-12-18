# AnythingLLM

[AnythingLLM](https://anythingllm.com) is a chat site for your own documents. You upload files into workspaces, and it answers questions about them with the AI model you pick, such as OpenAI, Anthropic, OpenRouter or Gemini. It also runs AI agents. This template runs the official image, version 1.21.0.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB. It stops when nobody uses it and starts again on the next visit.
- **One volume:** 5 GB at `/app/server/storage`, for the database, your documents, their vectors and the settings. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Three generated secrets:** `JWT_SECRET`, `SIG_KEY` and `SIG_SALT`, for sign-ins and for encrypting saved data.

It asks for the password of the site, which AnythingLLM reads from `AUTH_TOKEN`.

## Monthly cost

At most $14.14 in Ashburn (`iad`): $13.39 for the Machine if it never stops, and $0.75 for the volume. A Machine that is stopped costs nothing for its CPU and memory, so light use costs less. The AI provider bills its own usage.

## First sign-in

1. Open the app's URL. AnythingLLM takes about a minute to start after a deploy or a stop.
2. Sign in with the password from the deploy.
3. Pick your AI provider and model, and paste its API key.
4. Create a workspace, upload a document, and ask about it.

## Known limits

- **One password for everyone.** This is AnythingLLM's single-user mode. For accounts for several people, turn on multi-user mode in **Settings** > **Security**.
- **Documents are embedded on the Machine.** The built-in embedder took about 4 minutes for a 440 KB text file, and memory fell to 50 MB free while it ran. On `shared-cpu-1x` the same file took about a minute for each 22 KB. At 1 GB the embedder ran out of memory and stopped. For large files, choose an embedder from your AI provider in the embedder settings, or add memory with `fly scale memory 4096 -a <app>`.
- **The start command links `/app/server/.env` to the volume.** AnythingLLM saves the settings from its UI to that file, outside its storage folder. Without the link, a restart would forget the AI provider and its key.
- **Web scraping in agents may fail.** AnythingLLM's docs ask for `--cap-add SYS_ADMIN` for its browser, which this template doesn't set. Not tested.
- **One Machine only.** The data is on one volume.
- Not tested: a real answer from a model, agents, multi-user mode and an upgrade. The test used a placeholder key.

## Troubleshooting

- **The AI provider is gone after a restart.** The `[experimental]` entrypoint in `fly.toml` is missing, so the settings file isn't on the volume.
- **A document stays at "embedding", or the log says "Out of memory".** The Machine has less than 2 GB. Scale it up, or use an embedder from your AI provider.
- **The first page takes a minute.** The Machine was stopped. It starts on the first visit, and AnythingLLM needs about a minute before it answers.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 1 min 34 s |

The password from the launch signed in, and a wrong password was refused. An AI provider set in the app and a workspace survived a restart and a redeploy. The launch, the restart and the redeploy ran on `shared-cpu-1x` with 2 GB. The size changed to `shared-cpu-2x` after the size test.

The logo is [`frontend/src/media/logo/anything-llm-icon.png`](https://github.com/Mintplex-Labs/anything-llm/blob/05e3446c45084a31ae9dbcde3d7aab8cfea667c6/frontend/src/media/logo/anything-llm-icon.png) from the AnythingLLM repo, made smaller.
