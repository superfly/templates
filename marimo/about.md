Change one cell and watch the rest of your notebook catch up. marimo is a free, open source Python notebook, and a modern alternative to Jupyter for people who are tired of "restart and run all". When you edit a cell or move a slider, marimo runs the cells that depend on it, so what you see on the page always matches the code. Each notebook is a plain Python file. It works with Git, runs as a script, and can become a small web app.

This template runs marimo on Fly.io behind a private address and a password. Open it in any browser, and your notebooks, packages and data are where you left them.

## What you can do with marimo

- **Explore data without stale results.** Change a filter once, and every chart and table that uses it updates. No more wondering which cell you forgot to run.
- **Add controls in one line.** Sliders, dropdowns and tables are Python objects, so you can test ten values by dragging instead of editing.
- **Ask questions in SQL.** Query a dataframe, a CSV file or a database in a SQL cell, and use the result as a dataframe in the next one.
- **Review a notebook like code.** A changed line shows up in Git as a changed line, not as a page of JSON.
- **Turn an analysis into an app.** Hide the code, keep the controls, and give a colleague a page they can use.
- **Write cells with AI.** Add your own API key, and the assistant writes code that knows what's in your data.

## marimo compared with other tools

### marimo vs Jupyter

Jupyter is the standard. Nearly every course, tutorial and data tool supports it, and it has kernels for many languages. But its cells run in whatever order you click, so a notebook can show results that its code no longer produces. marimo is only for Python, and it keeps code and results in step. Pick Jupyter if you need other languages, a certain extension or files that everyone can open. Pick marimo if you want notebooks you can trust, review and reuse. Fly.io has a template for JupyterLab too.

### marimo vs Google Colab

Colab is free to start, needs no setup and can lend you a GPU, which is hard to beat for a quick machine learning experiment. Its sessions end, and the packages and files you added go with them. With marimo on your own server, both stay. Pick Colab for a GPU or a one-off. Pick marimo for work you come back to.

### marimo vs Streamlit

Streamlit turns a Python script into a web app, and it does that job well. It isn't a place to explore, because there are no cells to try things in. With marimo, the notebook where you did the work and the app you share are the same file. Pick Streamlit for an app you already have in mind. Pick marimo when you don't know the answer yet.

## molab or self-hosting

marimo's makers also run [molab](https://docs.marimo.io/guides/molab/), a hosted notebook service that is free for the community. It's the quickest way to try marimo, and its notebooks are easy to share, because anyone with the link can open them by default.

Host marimo yourself when the notebook or its data should be private, or when you want your own packages and files to stay put. That means a server, a password and HTTPS, and this template sets them up.

## Hosting marimo on Fly.io

A notebook server runs any Python you type and installs packages as you go, so it needs a computer that keeps what you add and a door that's locked.

This template installs marimo on a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. Your notebooks are in one folder, the launch creates your password, and the HTTPS address opens only for people in your Fly.io organization. There are no settings to choose first.

## Why run marimo on Fly.io

- **Packages stay installed.** Import a library, let marimo install it, and it's still there tomorrow, because the Sprite keeps its whole disk.
- **A safe place to run code.** Each Sprite is a hardware-isolated VM, so an experiment or an AI-written cell can't touch your laptop.
- **Costs stop when you do.** The Sprite sleeps soon after you close the tab. Asleep, it costs only its stored data.
- **The same notebook everywhere.** Start on your desktop and carry on from another computer, with no Python to install on either.

## After you deploy

1. Save the password from the launch page.
2. Open marimo, sign in and create a notebook.
3. Type `import pandas` or another library you use. marimo offers to install what's missing.
4. Run `import marimo as mo`, add a slider with `mo.ui.slider(1, 10)`, use its value in another cell, and drag it.

The deploy notes below cover updates, backups and changing the password.

## Questions

### Is marimo free?

Yes. marimo is open source under the Apache 2.0 license, with no paid edition of the notebook. You pay for the server, and for an AI provider if you connect one.

### How much does it cost to self-host marimo?

The software costs nothing, so the cost is the server: a Sprite, billed for the time it's awake. Asleep, it costs only its stored data. This page shows the cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and a Sprite that sleeps between sessions can fit in it.

### What are the alternatives to marimo?

JupyterLab, if you want the standard notebook. Google Colab, if you want a hosted one with a GPU. Streamlit, if you only need the app and not the notebook.

### Can I open my Jupyter notebooks in marimo?

Yes, by converting them. `marimo convert` turns an `.ipynb` file into a marimo notebook. A notebook that defines the same variable in two cells needs a small edit, because marimo allows each name once. That rule is what keeps results in step.

### Is marimo good for machine learning?

It suits data work, model evaluation and small training jobs. Expensive cells can be set to wait for a click instead of running by themselves. This server has no GPU, so use a GPU service to train large models.

### Can my team use it?

Yes. One command in the deploy notes opens the address to every member of your Fly.io organization, and everyone signs in with the same password. Anyone with it can run code on the server, so share it only with people you trust.

### Are my notebooks backed up?

They're on the Sprite's own disk, which keeps them through every sleep. Because each one is a plain `.py` file, the best backup is a Git repository, and marimo's files make clean commits.

## Deploy marimo on Fly.io

Choose Deploy, pick a name, and Fly.io creates the Sprite, installs marimo and gives it a private HTTPS address. A few minutes later you sign in, make a notebook and drag your first slider.

## Links

- [marimo website](https://marimo.io)
- [marimo source on GitHub](https://github.com/marimo-team/marimo)
- [marimo docs](https://docs.marimo.io)
- [Coming from Jupyter](https://docs.marimo.io/guides/coming_from/jupyter/)
- [Sprites](https://docs.fly.io/sprites)
- [Fly.io Free plan](https://docs.fly.io/about/free-plan)
