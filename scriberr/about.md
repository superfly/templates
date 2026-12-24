Get a written transcript of any recording without sending it to a transcription company. Scriberr is a free, open source app that turns audio and video into text on your own server, a private alternative to Otter.ai and Rev. It runs OpenAI's Whisper and other open speech models by itself, can mark who said what, and lets you annotate and summarize the result. There are no monthly minutes to run out of.

This template runs Scriberr on Fly.io with its speech models downloaded and an HTTPS address that only you can open. Upload a recording and read it a little later.

## What you can do with Scriberr

- **Write up a meeting you recorded.** Upload the file, get the text back, and copy the decisions into your notes. With a free Hugging Face token, it marks each speaker too.
- **Work through interviews.** Jump from a word in the transcript to that moment in the audio, highlight the quotes you want, and add notes as you listen.
- **Record a thought.** Use the built-in recorder in your browser, and read the idea back later instead of listening for it.
- **Get the short version.** Connect OpenAI or your own Ollama server, and Scriberr writes a summary or answers questions about the recording.
- **Transcribe things you can't upload elsewhere.** Patient notes, legal interviews and research recordings stay on a server you control.
- **Caption a video.** Upload a lecture, or paste a YouTube link, and download the transcript as an SRT subtitle file.

## Scriberr compared with other tools

### Scriberr vs Otter.ai

Otter joins your Zoom, Teams and Google Meet calls, writes the transcript live, and shares it with everyone who was there. Its plans count minutes and file imports, and recordings are processed in Otter's cloud. Scriberr works on recordings after the fact, with no limit on minutes, on your own server. Pick Otter for live meeting notes with a team. Pick Scriberr for recordings you already have, or ones that must stay private.

### Scriberr vs MacWhisper

MacWhisper is a friendly Mac app that runs the same Whisper models on your own computer, and it's fast on a recent Mac. The work happens on that Mac, and so do the transcripts. Scriberr runs on a server, so you can use it from any browser and your own computer stays free. Pick MacWhisper if you have a good Mac and a few files. Pick Scriberr if you want one library that you can open from anywhere.

### Scriberr vs Whisper on the command line

Whisper itself is free, and if you're comfortable in a terminal it does the job. You get a text file. Scriberr adds the parts around it, with a library, playback, speaker labels, notes and summaries. Pick the command line for scripts. Pick Scriberr to read and keep your transcripts.

## Hosting Scriberr on Fly.io

Transcription is hungry work. Scriberr needs several speech models, a lot of disk to keep them, and plenty of CPU for as long as a recording takes. Then it needs nothing until the next one. That's a poor fit for a small server that runs all month.

This template installs Scriberr on a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. The setup adds the tools that read audio and video, downloads the speech models and starts the app. There is nothing to configure, and no key to enter before you can transcribe.

## Why run Scriberr on Fly.io

- **Your recordings stay yours.** The models run on your Sprite, so the audio isn't sent to a speech service.
- **Big when it works, asleep when it doesn't.** The Sprite uses its CPUs while it transcribes, then sleeps. Asleep, it costs only its stored data.
- **Room for the models.** They take a lot of space, and they stay on the Sprite's disk, so each one downloads once.
- **Private address, HTTPS included.** Only people you allow in your Fly.io organization can open the page, and the browser recorder works because the address is secure.

## After you deploy

1. Give the first start about 15 minutes. Scriberr downloads its speech models before it opens.
2. Open the app and create your account. The first account is the only one, so nobody can register after you.
3. Upload a short recording and choose a small Whisper model to begin with.
4. Read the result. If the text needs to be more accurate, run it again with a larger model.

Keep the page open while a recording is being transcribed, because the Sprite sleeps when nobody uses it. The deploy notes below cover updates, backups and speaker labels.

## Questions

### Is Scriberr free?

Yes. Scriberr is open source under the MIT license, and the speech models it uses are free to run. Summaries and chat need an AI provider, such as OpenAI, or an Ollama server of your own.

### How much does it cost to self-host Scriberr?

The software costs nothing, so the cost is the server: a Sprite, billed for the time it's awake and the work it does. Asleep, it costs only its stored data, most of which is the speech models. This page shows the cost before you deploy.

### What are the alternatives to Scriberr?

Otter.ai and Rev, if you want a hosted service. MacWhisper, if you want an app on your Mac. Whisper on the command line, if you only need text files.

### How accurate is Scriberr?

It's as accurate as the model you pick. Whisper's larger models do very well with clear speech, and smaller ones are quicker but make more mistakes. A good microphone and one person talking at a time help more than anything else.

### How long does a transcription take?

It depends on the model and the length of the recording. This server uses CPUs and has no GPU, so a long recording with a large model takes a while. Start with a small model, and use a larger one for the recordings that matter.

### Can Scriberr tell speakers apart?

Yes. Speaker labels use an open model that asks you to accept its terms on Hugging Face and create a free token. The deploy notes have the steps. The audio is still processed on your own server.

### Which languages can it transcribe?

Whisper understands dozens of languages and detects which one is spoken. It's strongest in widely spoken ones such as English, Spanish, French and German.

### Can my team use Scriberr?

Scriberr has a single account, so a team would share one sign-in and one library. That's fine for a pair or a small project. For separate libraries, deploy one for each person.

## Deploy Scriberr on Fly.io

Choose Deploy, pick a name, and Fly.io creates the Sprite, installs Scriberr and starts downloading the speech models. When it opens, create your account, upload a recording and read what was said.

## Links

- [Scriberr website](https://scriberr.app)
- [Scriberr source on GitHub](https://github.com/rishikanthc/Scriberr)
- [Sprites](https://docs.fly.io/sprites)
- [How Sprites sleep and wake](https://docs.fly.io/sprites/concepts/lifecycle)
- [Private and public Sprite addresses](https://docs.fly.io/sprites/concepts/services)
