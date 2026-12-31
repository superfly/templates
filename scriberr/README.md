# Scriberr

[Scriberr](https://scriberr.app) transcribes audio and video on your own server, with speaker labels, summaries and chat about a transcript. It runs Whisper and other speech models on the CPU, so no audio leaves the server. This template runs release 1.2.0.

## What it creates

One Sprite at the default size. `sprite/setup.sh` installs ffmpeg and uv, downloads the Scriberr release binary and starts it as the `http` service on port 8080. The app and its data are in `/home/sprite/scriberr`: the SQLite database, uploads, transcripts and the speech models in `data`.

It asks for nothing at launch. Summaries and chat need an OpenAI or Ollama connection, which you add in the app's settings.

## Why a Sprite only

Transcription keeps the CPU busy for minutes, then the app waits for the next recording. A Sprite sleeps between jobs and has the disk for the 21 GB of speech models. A Machine would need a large always-on size and a 25 GB volume for the same work.

## Monthly cost

About 3 cents for each hour awake. The speech models take about 21 GB of the Sprite's disk.

## First sign-in

1. Wait for the setup to finish. **The first start takes 3 to 19 minutes**, because Scriberr downloads and installs its speech models before it opens.
2. Open the Sprite's URL and create your account. Scriberr lets only one account register: after the first one, the register page refuses everyone.
3. Upload a recording, pick a model (start with Whisper `small` on the CPU) and start the transcription.

The Sprite's URL is private, so only people you let into the Sprite can open it.

## Known limits

- **Long first start.** The first start downloads about 20 GB. A later start of the setup took 2 min 26 s.
- **CPU only.** Sprites have no GPU. A 9-second clip took 2 min 35 s with Whisper `tiny`, most of it the first model download.
- **YouTube links don't work.** Scriberr needs `yt-dlp` for them, and the setup script doesn't install it. Upload the audio or video file.
- **The NVIDIA Canary model download failed** in the test (5.9 GB, stopped at 51%). The other models installed, and Scriberr still opened.
- Not tested: the web page through the Sprite's URL in a browser (the test used the API inside the Sprite), speaker labels and summaries.

## Update and back up

- **Before an update,** run `fly sprites checkpoint create -o <org> -s <sprite>`. It saves the whole disk. `fly sprites checkpoint list -o <org> -s <sprite>` shows its ID, and `fly sprites restore -o <org> -s <sprite> <id>` goes back to it.
- **Update:** copy the setup script from this page into the Sprite as `setup.sh` (`fly sprites console -o <org> -s <sprite>` opens a shell), then run `VERSION=<version> bash setup.sh`. Without `VERSION`, it installs the version in the script. It keeps the account and the transcripts.
- **Back up:** copy the database, the recordings and the transcripts to your computer: `fly sprites file pull -o <org> -s <sprite> scriberr/data/scriberr.db .`, then the same command with `-r` for `scriberr/data/uploads` and `scriberr/data/transcripts`. The speech models in the same folder download again, so they don't need a copy.
- **Speaker labels** need a free Hugging Face token. Accept the terms of the models that [Scriberr's diarization page](https://github.com/rishikanthc/Scriberr/blob/v1.2.0/web/project-site/src/docs/Diarization.mdx) lists, create a token with read access, and paste it under Diarization in a transcription profile.
- **Let your organization in:** run `fly sprites config update <sprite> -o <org> --url-auth sprite --private-access org_users`. Before that, only the organization's admins can open the address.

## Last tested

| Date | flyctl | Target | Time to ready |
|---|---|---|---|
| Dec 30, 2026 | v0.5.44 | Sprite (Sprites 2) | 3 min 24 s (first start), 2 s of it to create |
| Dec 30, 2026 | v0.5.44 | Sprite (Sprites 1) | 4 min 41 s for 1.1.0 (first start) |
| Dec 24, 2026 | v0.5.41 | Sprite | 18 min 42 s (first start) |

On Sprites 2, the first start took 3 min 22 s and the sign-up page opened. A second run took 19 s and started a new process. An update from 1.1.0 to 1.2.0, run in the Sprite without `PUBLIC_URL` as below, took 1 min 45 s and started a new process on 1.2.0.

On Sprites 1, an update from 1.1.0 to 1.2.0, run in the Sprite without `PUBLIC_URL`, took 7 min 57 s and started a new process on 1.2.0.

On Dec 18, the first account registered and signed in. A second registration got "Registration is not allowed. Admin user already exists", a wrong password got "Invalid credentials", and the API refused requests without a token (401). A 9-second spoken clip uploaded and transcribed with Whisper `tiny`: "Hello from Fly! This is a short test of script or transcription…". A second setup run kept the account and the transcript. On Dec 24, a second run with no inputs took 2 min 9 s and kept the account and the address. A visitor who wasn't signed in to Sprites was sent to the Sprites sign-in page.

The logo is [`web/frontend/public/icon512_rounded.png`](https://github.com/rishikanthc/Scriberr/blob/becfd0ad0f6cc4fdcf373a026653fd7df4a5642f/web/frontend/public/icon512_rounded.png) from the Scriberr repo.
