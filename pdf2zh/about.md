Read a scientific paper in your own language, with the formulas, charts and tables still where they belong. [PDFMathTranslate](https://pdf2zh-next.com) is a free, open source PDF translator made for research papers. Most translators hand you back plain text or a page with broken equations. This one puts the translation into the original layout, and also gives you a side-by-side PDF with both languages, so you can check a sentence against the source. You may know it by its short name, `pdf2zh`.

This template runs the project's web page on Fly.io at a private address. Give it your OpenAI or OpenRouter key at launch, then upload a paper, choose the languages and download the result, with no Python to install.

## What you can do with PDFMathTranslate

- **Read papers in any major language.** Turn a Chinese, Japanese, German or Russian paper into English, or an English one into the language you think in.
- **Keep the math readable.** Formulas stay as they were, so you can follow a proof and not guess at symbols.
- **Check as you read.** The bilingual PDF shows the original beside the translation, which helps with quotes and exact terms.
- **Get a literature review moving.** Translate a paper that has no English version before you decide if it's worth a closer look.
- **Share work with colleagues.** Give your team, your students or a co-author a version of your own paper in their language.
- **Choose who translates.** Use OpenAI, DeepSeek, Google's Gemini, DeepL or another service, and pick the one that handles your field well.

## PDFMathTranslate compared with other tools

### PDFMathTranslate vs DeepL

DeepL is a very good translator for everyday documents, and it's quick and simple to use. Its plans limit how many files you can translate each month, and it wasn't made for pages full of equations. PDFMathTranslate was. It can also use DeepL as its translation service, so you can have DeepL's wording in the paper's layout. Pick DeepL for letters, reports and slides. Pick PDFMathTranslate for papers.

### PDFMathTranslate vs Google Translate

Google Translate takes a PDF for free and gives you the gist in seconds. That's often enough for a leaflet or a menu. In a two-column paper with formulas, the layout tends to suffer. Pick Google Translate for a quick look. Pick PDFMathTranslate when you have to read the whole thing.

### PDFMathTranslate vs Immersive Translate

Immersive Translate is a hosted service and browser extension that uses the same open source engine, BabelDOC, for its PDF translation. It has a free quota and paid plans, with nothing to install. Pick it if you translate a paper now and then. Pick PDFMathTranslate on your own server if you translate many, want your own choice of model, or work with unpublished papers.

### PDFMathTranslate vs LibreTranslate

LibreTranslate is a self-hosted translation server with its own models, so it needs no outside service and no API key. It's made for text and for apps that need an API, not for page layout. Pick LibreTranslate for a private translation API. Pick PDFMathTranslate for finished PDFs. Fly.io has a template for both.

## Hosting PDFMathTranslate on Fly.io

The app is a Python program with a web page, and it needs layout models, fonts for many scripts and a fair amount of memory. It has no sign-in, so on a public address anyone could use it, along with your API key.

This template installs it on a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. The fonts and models are downloaded once. The HTTPS address is private to your Fly.io organization, which gives the app the sign-in it doesn't have.

## Why run PDFMathTranslate on Fly.io

- **A lock for an app without one.** Fly.io asks visitors to sign in before they reach the page, so your API key and your papers aren't open to strangers.
- **Heavy work, light laptop.** Reading the layout of a long paper takes memory and CPU. The Sprite does that while you do something else.
- **Ready when you are.** Fonts, models and your settings stay on the Sprite's disk, so the second paper starts faster than the first.
- **No subscription to forget.** The Sprite sleeps when nobody uses it, and a sleeping Sprite costs only its stored data.

## After you deploy

1. Open the app and sign in to Fly.io if it asks.
2. Upload a PDF, and choose the language it's in and the one you want.
3. Select Translate, keep the page open, and download the translated and the side-by-side PDF.
4. To use DeepL, Gemini or another service, open the settings with the gear button and add its key.

The deploy notes below cover updates, sharing with your team and what to do when a provider refuses a key.

## Questions

### Is PDFMathTranslate free?

Yes. It is open source under the AGPL-3.0 license. You pay for the server, and your AI provider bills you for the text it translates.

### How much does it cost to self-host PDFMathTranslate?

{cost} The software costs nothing. You pay for the Sprite, and your AI provider bills the text it translates. Asleep, the Sprite costs only its stored data. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and a Sprite that sleeps between papers can fit in it.

### What are the alternatives to PDFMathTranslate?

DeepL and Google Translate, for everyday documents. Immersive Translate, for a hosted service with the same PDF engine. LibreTranslate, for a self-hosted translation API.

### How do I translate a PDF without losing the formatting?

Use a tool that rebuilds the page and doesn't only extract its text. PDFMathTranslate finds the text blocks, formulas and figures on each page, translates the text, and puts it back in place.

### Which translation service should I use?

A large language model, such as one from OpenAI, DeepSeek or Google, usually handles technical terms best, and a paper uses little enough text to be cheap. DeepL is a good choice for European languages. The template starts with OpenAI's small, low-cost model, and you can change it in the settings. Try two of them on one page and compare.

### Can it translate books and other long PDFs?

Yes, and you can choose which pages to translate. Try a few pages first to check the quality, then run the rest.

### Are my papers private?

The PDF stays on your own server. The text goes to the translation service you choose, so check its terms before you upload an unpublished paper or a confidential report.

## Deploy PDFMathTranslate on Fly.io

Choose Deploy, pick a name and paste your API key, and Fly.io creates the Sprite, installs the app and gives it a private HTTPS address. A few minutes later you upload a paper and get it back in your language.

## Links

- [PDFMathTranslate website and docs](https://pdf2zh-next.com)
- [PDFMathTranslate source on GitHub](https://github.com/PDFMathTranslate/PDFMathTranslate-next)
- [Sprites](https://docs.fly.io/sprites)
- [How Sprites sleep and wake](https://docs.fly.io/sprites/concepts/lifecycle)
- [Fly.io Free plan](https://docs.fly.io/about/free-plan)
