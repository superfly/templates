# Kokoro-FastAPI

[Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI) turns text into natural speech with the open Kokoro-82M model. It answers on an OpenAI-style API (`/v1/audio/speech`), so OpenAI text-to-speech clients work with it, and it has a web player for trying voices. This template runs v0.10.0 on a Sprite, on the CPU, with 72 voices.

## Why only a Sprite

The web player has no sign-in. A Sprite's address is private, so only your organization can reach it. Kokoro-FastAPI can require API keys, but its web player can't send one, so on a public address you would have to choose between an open server and a web player that doesn't work.

## What it creates

- **One Sprite** at the default size: 8 CPUs and 8 GB of memory. `sprite/setup.sh` installs espeak-ng from apt and Kokoro-FastAPI from its release with uv, downloads the model (313 MB), and starts it as a service.

It asks for nothing.

## Monthly cost

About 3 cents for each hour awake, and less than a cent a month asleep. It sleeps when nobody uses it.

## First use

1. Connect from your terminal, and leave it running: `fly sprites proxy -o <org> -s <sprite> 8880`.
2. Open `http://localhost:8880/web`, type some text, pick a voice and press **Generate**.

Or call the API from a second terminal:

```sh
curl http://localhost:8880/v1/audio/speech -H 'Content-Type: application/json' \
  -d '{"model": "kokoro", "input": "Hello from my Sprite.", "voice": "af_heart"}' -o hello.mp3
```

Anyone in your Fly.io organization can open it the same way.

## Known limits

- **Requests take turns.** One sentence took about 3 seconds, and a minute of speech about 21 seconds. Four long requests at once all finished, in about 75 seconds.
- **It uses about 3.7 GB of memory** under load, with 4.6 GB left free.
- **Setup takes a few minutes** the first time: uv downloads Python 3.12 and PyTorch for the CPU. A second run of the script took 20 seconds.
- **It may stay awake for a while.** In the test it was still awake 7 minutes after the last request, so a wake from sleep wasn't measured.
- Not tested: an upgrade.

## Update and back up

- **Update:** copy the setup script from this page into the Sprite as `setup.sh` (`fly sprites console -o <org> -s <sprite>` opens a shell), then run `VERSION=<version> bash setup.sh`. Without `VERSION`, it installs the version in the script. It downloads the model again for the new version. The old version stays in `~/.local/lib/kokoro-fastapi-<old version>`: delete that folder when the new one works.
- **Back up:** the Sprite holds nothing of yours. Keep the audio files that you download.

## Troubleshooting

- **`fly sprites proxy` says the port is in use.** Use another port, such as `fly sprites proxy -o <org> -s <sprite> 18880:8880`, and open `http://localhost:18880/web`.
- **The setup script hangs at `uv venv`.** uv is asking the Sprite's own Python for 3.12. The script sets `UV_PYTHON_PREFERENCE=only-managed` so that uv uses its own Python; keep that line.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 30, 2026 | v0.5.44 | Sprite (Sprites 2) | 4 s to create, then 2 min 18 s |
| Dec 18, 2026 | v0.5.38 | Sprite | 2 min 18 s |

On Sprites 2, the speech API returned an MP3 and the web player opened. A second run took 20 s and started a new process. An update to 0.11.1 took 29 s and started a new process from the 0.11.1 folder, and speech still worked.

Through `fly sprites proxy`, the web player loaded, the API listed 72 voices and returned MP3 speech, and both still worked after a service restart and a second run of the setup script.

The logo is [`web/favicon.svg`](https://github.com/remsky/Kokoro-FastAPI/blob/f2a5270d2ccd9590bc87e2393c774814f23fe7a1/web/favicon.svg) from the Kokoro-FastAPI repo.
