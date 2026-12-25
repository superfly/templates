Translate as much text as you like, without sending it to Google and without paying per character. LibreTranslate is a free, open source translation service with a web page and an API: a self-hosted alternative to Google Translate and DeepL. The translation models run on your own server, so contracts, support tickets and private messages never go to a translation company. Developers pick it because the API takes one short request, and because a busy month costs the same as a quiet one.

This template gives you LibreTranslate with eight major languages loaded, HTTPS, and API keys that keep strangers from using your server.

## What you can do with LibreTranslate

- **Add translation to your app.** Send text and a target language, and show the answer next to the original, such as a review written in Japanese.
- **Read your support inbox.** Detect the language of each message and turn it into yours before a person opens it.
- **Translate web content.** Send HTML, and the tags stay where they were.
- **Handle whole files.** Give it a PDF, a Microsoft Word document or a subtitle file, and get a translated one back.
- **Offer it to your community.** Mastodon and Weblate have a setting for LibreTranslate, so readers and translators get a translate button.
- **Keep your product names intact.** Send a short glossary with the request, and those words come out the way you want them.

## LibreTranslate compared with other tools

### LibreTranslate vs Google Translate

Google Translate covers far more languages and reads more naturally, above all for long or informal text. Its API charges for each character, and your text goes to Google. LibreTranslate has no charge per character and keeps the text on your server. Pick Google for the widest choice and the smoothest result. Pick LibreTranslate when privacy or volume matters more than polish.

### LibreTranslate vs DeepL

DeepL is known for some of the most natural translations you can buy, with plans for each user and an API billed by use. LibreTranslate is good for understanding a text, less so for publishing it unread. Pick DeepL for marketing pages and contracts that go to a customer. Pick LibreTranslate for search, support, chat and internal text.

### LibreTranslate vs a chat model

Models such as OpenAI's GPT or Anthropic's Claude translate very well and follow instructions about tone. They cost money for each token, and the text goes to their makers. LibreTranslate does one job, needs no prompt and gives the same answer to the same text. Pick a chat model for a few important texts. Pick LibreTranslate for thousands of ordinary ones.

## LibreTranslate.com or self-hosting

LibreTranslate's makers sell access to an API that they run, with monthly plans that set how many requests you can make ([plans](https://portal.libretranslate.com)). It is a fair way to skip the server and support the project. With your own server, you decide the limits, the languages and the length of a text, and nothing leaves it. Running it yourself usually means a server with enough memory, a download of the models, HTTPS and a way to stop strangers from using it. This template sets them up.

## Hosting LibreTranslate on Fly.io

A translation server that is open to everyone is soon busy with other people's text. This template asks for an API key on every request, on the web page as well as the API, and you make the keys yourself: one for each app or person, with a limit on how fast it can go.

LibreTranslate runs on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the language models and the API keys. It starts with English, Spanish, French, German, Portuguese, Italian, Chinese and Japanese. The first start downloads the models, and after that they stay on the disk.

## Why run LibreTranslate on Fly.io

- **Your text stays in one place.** The models translate on your Machine, in the region you choose, such as Frankfurt or São Paulo.
- **You pay for busy hours.** The Machine stops when no requests come in, and starts on the next one.
- **Close to your app.** Run it in the same region as your app, and each translation takes a shorter trip.
- **More languages when you need them.** Add a code to one setting and deploy again.
- **HTTPS is included.** Your app can send private text to a secure address from the first day.

## After you deploy

1. Open the app and wait a few minutes while the language models download.
2. Make your first API key with the command in the deploy notes.
3. Paste the key on the web page and translate a sentence.
4. Send the same key from your app, from your server and not from a page that visitors can read.

The deploy notes below cover API keys, more languages, updates and backups.

## Questions

### Is LibreTranslate free?

Yes. The software is open source under the AGPL license, with no charge for a character or a language. The API on libretranslate.com is a paid service, and you don't need it when you host your own. Fly.io bills the server.

### How much does it cost to self-host LibreTranslate?

The software costs nothing, so the cost is the server: here, one Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy, for a Machine that never stops. This one stops when nobody uses it, so light use costs less. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and a LibreTranslate that runs a few hours a day can fit in it.

### What are the alternatives to LibreTranslate?

Google Translate, DeepL and Microsoft's Azure Translator, for hosted services with more languages. Argos Translate, the engine inside LibreTranslate, if you write Python and don't need a server. A chat model, for text where tone matters.

### How good are LibreTranslate's translations?

Good enough to understand a message, a ticket or an article, and best between English and the major European languages. The big paid services are better at idioms and long sentences. Let a person read anything that you publish.

### Which languages does LibreTranslate support?

This template starts with eight, and LibreTranslate has models for many more, such as Arabic, Dutch, Hindi, Korean, Polish and Ukrainian. Each extra language needs more memory and disk. The deploy notes show how to add one.

### Is LibreTranslate private?

Yes. The text you translate is worked on in your own server's memory and isn't sent to a translation company. Anyone who uses your server needs a key from you.

### Can I use LibreTranslate as a Google Translate API replacement?

Yes, for the main jobs: translate text, detect a language and list the languages. The request format is different, so your code needs a small change, and there are client libraries for most programming languages.

### Why does LibreTranslate ask for an API key?

Because your server would otherwise translate for the whole internet. You're the operator, so you make the keys, and you can remove one at any time.

## Deploy LibreTranslate on Fly.io

Choose Deploy, pick a name and a region, and there is nothing else to fill in. When the models have downloaded, make a key and translate your first sentence on a service that sends no bill per character.

## Links

- [LibreTranslate website](https://libretranslate.com)
- [LibreTranslate docs](https://docs.libretranslate.com)
- [Use the API](https://docs.libretranslate.com/guides/api_usage/)
- [Manage API keys](https://docs.libretranslate.com/guides/manage_api_keys/)
- [LibreTranslate source on GitHub](https://github.com/LibreTranslate/LibreTranslate)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
