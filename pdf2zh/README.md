# PDFMathTranslate

[PDFMathTranslate](https://pdf2zh-next.com) translates scientific PDFs with an AI model or a translation service, and keeps the formulas, charts, tables and layout. It writes a translated PDF and a side-by-side PDF. The launch asks for an [OpenAI](https://platform.openai.com/api-keys) or [OpenRouter](https://openrouter.ai/keys) API key and sets it, so the page opens ready to translate. This template installs `pdf2zh-next` 2.10.2, the maintained version of the project, from PyPI.

## What it creates

- **One Sprite** that runs the web UI on port 7860. It has no sign-in, so it runs only on a Sprite, whose address is private to your organization.
- **About 2 GB on the Sprite's disk:** the app, and fonts and layout models that it downloads on the first start.

## Monthly cost

About 3 cents for each hour awake, and less than a cent a month asleep. It sleeps when nobody uses it. The translation service bills its own usage.

## First use

1. Open the Sprite's address and sign in to Fly.io if it asks.
2. Upload a PDF, choose the source and target languages, and select **Translate**.
3. Download the translated PDF when the job ends.

## Known limits

- **An API key is required.** PDFMathTranslate also has three free services, and the template leaves them out of the list, because they don't work well from a Sprite. In the test, Google answered 429, Bing answered 403, and SiliconFlowFree hit its rate limit on a one-page PDF.
- **Everybody who can open the address can use your API key,** and can read it in the settings. The app keeps keys in `~/.config/pdf2zh/config.v3.toml` on the Sprite.
- Not tested: a translation with a paid key, and an upgrade from an older version.

## Translation services

The launch sets OpenAI's `gpt-6-luna`, at OpenAI or through OpenRouter. The gear button at the top opens the settings, where you can change the model, or choose DeepL, DeepSeek, Gemini or another service and add its key. The app remembers the last choice.

## Update and back up

- **Update:** copy the setup script from this page into the Sprite as `setup.sh` (`fly sprites console -o <org> -s <sprite>` opens a shell), then run `VERSION=<version> bash setup.sh`. Without `VERSION`, it installs the version in the script. It installs the new version beside the old one, in `~/pdf2zh/venv-<version>`. Delete the old folder when the new one works.
- **Back up:** download the PDFs that you want to keep. Nothing else on the Sprite needs a copy.
- **Let your organization in:** run `fly sprites config update <sprite> -o <org> --url-auth sprite --private-access org_users`. Before that, only the organization's admins can open the address.

## Troubleshooting

- **The page doesn't load.** Read `/.sprite/logs/services/http.log` on the Sprite. The first start downloads assets and can take a minute.
- **A translation stops with error 401.** The provider refused the API key. Correct it in the settings, under **API key for OpenAI service**.
- **A translation stops with error 429.** The provider's account has no credit, or it reached its rate limit.

## Last tested

| Target | Date | flyctl | Time to healthy |
|---|---|---|---|
| Sprite (Sprites 2) | Dec 25, 2026 | `fly launch --template`, development build | 1 min 20 s |
| Sprite (Sprites 1) | Dec 25, 2026 | `fly launch --template`, development build | 2 min 48 s |
| Sprite (Sprites 1) | Dec 18, 2026 | v0.5.38 | 2 min 57 s, most of it the install |

On Dec 25, the web UI opened with the provider, the model and the key from the launch, with OpenAI on Sprites 2 and OpenRouter on Sprites 1. A second run of the setup script kept the settings. With a made-up key, OpenAI's own "Incorrect API key" message showed on the page. For a full translation, a small open model ran on the Sprite, with its address in the same **Base URL** setting. A page of a paper with formulas came back in German after 137 seconds, as a translated PDF and as a side-by-side PDF, with the layout and the numbered formulas in place.

On Dec 18, the setup script installed the app and the web UI answered 200 from inside the Sprite, 177 seconds after the launch began. Its public address redirected to Fly.io's sign-in. The service came back 2 seconds after a restart, and a second run of the setup script took 14 seconds. A one-page PDF went through layout analysis, but every free service refused the translation from the Sprite.

The logo is [`docs/images/logo_light.svg`](https://github.com/PDFMathTranslate/PDFMathTranslate-next/blob/07022b4d8585330c6b8413dd2cea9d203d1efb36/docs/images/logo_light.svg) from the project's repo.
