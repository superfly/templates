# PDFMathTranslate

[PDFMathTranslate](https://pdf2zh-next.com) translates scientific PDFs with an AI model or a translation service, and keeps the formulas, charts, tables and layout. It writes a translated PDF and a side-by-side PDF. This template installs `pdf2zh-next` 2.10.2, the maintained version of the project, from PyPI.

## What it creates

- **One Sprite** that runs the web UI on port 7860. It has no sign-in, so it runs only on a Sprite, whose address is private to your organization.
- **About 2 GB on the Sprite's disk:** the app, and fonts and layout models that it downloads on the first start.

## Monthly cost

About 3 cents for each hour awake, and less than a cent a month asleep. It sleeps when nobody uses it. The translation service bills its own usage.

## First use

1. Open the Sprite's address and sign in to Fly.io if it asks.
2. Upload a PDF, choose the source and target languages, and pick a translation service. Paste its API key if it needs one, such as OpenAI, DeepSeek or Gemini.
3. Download the translated PDF when the job ends.

## Known limits

- **Free services may refuse the Sprite.** In the test, Google answered 429, Bing answered 403 and SiliconFlowFree hit its rate limit from the Sprite's address. Use a service with your own API key.
- **Keys typed in the web UI** are kept by the app on the Sprite for the next visit.
- Not tested: a full translation (no service with a key was used), and an upgrade from an older version.

## Update and back up

- **Update:** copy the setup script from this page into the Sprite as `setup.sh` (`fly sprites console -s <sprite>` opens a shell), then run `VERSION=<version> bash setup.sh`. Without `VERSION`, it installs the version in the script. It installs the new version beside the old one, in `~/pdf2zh/venv-<version>`. Delete the old folder when the new one works.
- **Back up:** download the PDFs that you want to keep. Nothing else on the Sprite needs a copy.
- **Let your organization in:** run `fly sprites config update <sprite> --url-auth sprite --private-access org_users`. Before that, only the organization's admins can open the address.

## Troubleshooting

- **The page doesn't load.** Read `/.sprite/logs/services/http.log` on the Sprite. The first start downloads assets and can take a minute.
- **A translation stops with HTTPError 429 or 403.** The free service refused the request. Choose a service with an API key.

## Last tested

| Target | Date | flyctl | Time to healthy |
|---|---|---|---|
| Sprite (Sprites 2) | Dec 25, 2026 | `fly launch --template`, development build | 1 min 14 s |
| Sprite (Sprites 1) | Dec 25, 2026 | `fly launch --template`, development build | 3 min 47 s |
| Sprite (Sprites 1) | Dec 18, 2026 | v0.5.38 | 2 min 57 s, most of it the install |

On Dec 25, the web UI opened at the Sprite's private address, and a second run of the setup script kept the install, on both.

On Dec 18, the setup script installed the app and the web UI answered 200 from inside the Sprite, 177 seconds after the launch began. Its public address redirected to Fly.io's sign-in. The service came back 2 seconds after a restart, and a second run of the setup script took 14 seconds. A one-page PDF went through layout analysis, but every free service refused the translation from the Sprite.

The logo is [`docs/images/logo_light.svg`](https://github.com/PDFMathTranslate/PDFMathTranslate-next/blob/07022b4d8585330c6b8413dd2cea9d203d1efb36/docs/images/logo_light.svg) from the project's repo.
