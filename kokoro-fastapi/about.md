Turn as much text as you like into natural speech, without paying by the character. Kokoro-FastAPI is a free, open source text-to-speech server built on Kokoro, a small open voice model that sounds far better than its size suggests. It speaks the same API as OpenAI's text-to-speech, so apps made for OpenAI can use it by changing one address. For audiobooks, voice-overs and prototypes, it's a self-hosted alternative to ElevenLabs.

This template runs Kokoro-FastAPI on Fly.io with the voice model already downloaded, plus a web player where you type a sentence and hear it. No GPU, no API key and no account with a voice company.

## What you can do with Kokoro-FastAPI

- **Listen instead of read.** Paste an article or a chapter into the web player, pick a voice and play it, or save it as an MP3.
- **Make an audiobook.** Feed it a whole book, chapter by chapter, with no character limit and no bill that grows with every page.
- **Give your app a voice.** Point an OpenAI client at your server, and your script or chat app can speak.
- **Voice a video or a course.** Try dozens of voices on the same script, and record the line again as often as you like.
- **Mix a voice of your own.** Blend two voices, with more weight on one of them, until it sounds right.
- **Caption what it says.** Ask for timestamps for each word along with the audio, for subtitles or read-along text.

## Kokoro-FastAPI compared with other tools

### Kokoro vs ElevenLabs

ElevenLabs has some of the most expressive voices you can buy, clones a voice from a recording, and covers many more languages. Its plans count the characters you turn into speech. Kokoro has a fixed set of voices and no cloning, but the text you give it is unlimited and stays on your server. Pick ElevenLabs for acting, cloning and dubbing. Pick Kokoro for clear narration in volume.

### Kokoro vs OpenAI text-to-speech

OpenAI's speech API needs no server, follows instructions about tone, and bills for what you generate. Kokoro-FastAPI accepts the same kind of request, so you can swap one for the other in most clients. Pick OpenAI if you need speech now and then in an app that already uses it. Pick Kokoro if you generate a lot, or if the text shouldn't leave your server.

### Kokoro vs Piper

Piper is another open source voice engine. It's light enough for a Raspberry Pi and has voices in many languages, which makes it a favorite for smart homes. Kokoro needs more computer and sounds more natural. Pick Piper for small devices. Pick Kokoro when people will listen for longer than a sentence.

## Hosting Kokoro-FastAPI on Fly.io

Running Kokoro yourself means Python, PyTorch, a phoneme library, the model files and a computer with enough memory. The server also has a web player with no sign-in, so it shouldn't sit on a public address.

This template installs all of it on a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. The model and voices are downloaded during setup, and the server runs on the CPU. The Sprite is private to your Fly.io organization, and you reach it through a tunnel, so on your computer it looks like a local server at `http://localhost:8880`.

## Why run Kokoro-FastAPI on Fly.io

- **Real computing power, only while you use it.** Speech keeps a CPU busy. A Sprite has plenty of it, without a GPU or a big monthly server.
- **Private by default.** Nobody outside your organization can use your server, even though the web player has no password.
- **The model stays downloaded.** It's on the Sprite's disk, so a wake doesn't fetch it again.
- **No cost for silence.** The Sprite sleeps when nobody uses it, and a sleeping Sprite costs only its stored data.

## After you deploy

1. Copy the proxy command from this page, run it in a terminal on your computer, with the [Fly CLI](https://docs.fly.io/flyctl/install) installed, and leave it running.
2. Open the web player at `http://localhost:8880/web`, type a sentence, choose a voice and press Generate.
3. In your own app or script, set the OpenAI base URL to `http://localhost:8880/v1`. Any text works as the API key.

The deploy notes below have an example request, and cover updates and what to do if the port is in use.

## Questions

### Is Kokoro text-to-speech free?

Yes. The Kokoro model and Kokoro-FastAPI are both open source under the Apache 2.0 license, which allows commercial use. There is no charge for each character, and no account to create.

### How much does it cost to self-host Kokoro-FastAPI?

The software costs nothing, so the cost is the server: a Sprite, billed for the time it's awake. Asleep, it costs only its stored data. This page shows the cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and light use can fit in it.

### What are the alternatives to Kokoro-FastAPI?

ElevenLabs and OpenAI, if you want a hosted API with nothing to run. Piper, if you want speech on a small device. LocalAI, if you want one self-hosted server for text, images and speech.

### Which languages does Kokoro speak?

English, with American and British voices, plus Spanish, French, Hindi, Italian, Japanese, Brazilian Portuguese and Mandarin Chinese. The English voices are the strongest and the most numerous.

### Does Kokoro need a GPU?

No. The model is small enough to run on a CPU, and it makes speech faster than you can listen to it. A GPU would help if many people used it at the same moment.

### Can Kokoro clone my voice?

No. It comes with a set of voices that you can use as they are or blend together. If you need a copy of a certain voice, look at ElevenLabs.

### Can I use it with my chat app or e-book tool?

Yes, if the tool lets you set an OpenAI-style speech address. Open WebUI, SillyTavern and several audiobook makers do. Run the tool on the computer where the tunnel is open, because the server has no public address.

## Deploy Kokoro-FastAPI on Fly.io

Choose Deploy, pick a name, and Fly.io creates the Sprite, downloads the voices and starts the server. A few minutes later you open the tunnel, type a sentence and hear it read back to you.

## Links

- [Kokoro-FastAPI source and docs on GitHub](https://github.com/remsky/Kokoro-FastAPI)
- [The Kokoro model on Hugging Face](https://huggingface.co/hexgrad/Kokoro-82M)
- [Sprites](https://docs.fly.io/sprites)
- [How Sprites sleep and wake](https://docs.fly.io/sprites/concepts/lifecycle)
- [Fly.io Free plan](https://docs.fly.io/about/free-plan)
