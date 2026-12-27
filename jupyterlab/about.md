Open your notebooks from any computer, with your data and packages already there. [JupyterLab](https://jupyter.org) is the free, open source workspace that data scientists, researchers and students use to write Python, draw charts and keep notes in one document. On your own server it becomes a self-hosted alternative to Google Colab, and you don't upload your files again for every session.

This template runs JupyterLab on Fly.io with NumPy, pandas, SciPy and Matplotlib installed, an HTTPS address and a token that only you have. Start analyzing a few minutes after you choose Deploy.

## What you can do with JupyterLab

- **Explore a dataset step by step.** Load a CSV file, clean it, plot it, and see each result under the code that made it.
- **Show your work.** Mix charts, formulas and text in one file, so a colleague can follow how you got the answer.
- **Do more than notebooks.** Use the terminal, the text editor and the file browser in the same window, side by side.
- **Learn or teach Python.** Hand a student a browser tab with everything installed, and skip the first hour of setup problems.
- **Try a model.** Install scikit-learn or PyTorch, or call an AI provider's API, and keep the experiments that worked.
- **Make it yours.** Add extensions for Git, themes, formatting and more from a large collection.

## JupyterLab compared with other tools

### JupyterLab vs Google Colab

Colab is Google's hosted notebook. It's free to start, opens in a second and can lend you a GPU. Its resources aren't guaranteed, and a session's files and packages disappear when it ends, unless you save them to Google Drive. Your own JupyterLab keeps your files where you put them, on a server small enough to fit in Fly.io's Free plan. Pick Colab for a GPU or a quick experiment. Pick JupyterLab for a project that lasts.

### JupyterLab vs marimo

marimo is a newer Python notebook that runs dependent cells again when you change one, and saves each notebook as a Python file. That makes for cleaner notebooks. JupyterLab has the larger world around it, with more extensions, more languages and the `.ipynb` files everyone else uses. Pick marimo for new Python work you'll keep in Git. Pick JupyterLab to work with others and with existing notebooks. Fly.io has a template for both.

### JupyterLab vs VS Code

VS Code opens notebooks too, and it's the better tool when the notebook is a small part of a larger codebase. JupyterLab is built around the notebook and needs nothing installed on your computer. Pick VS Code if you mostly write software. Pick JupyterLab if you mostly work with data. If you'd like VS Code in a browser, look at Fly.io's code-server template.

## Hosting JupyterLab on Fly.io

A notebook server runs any code you type, so it needs a lock, HTTPS and a place for files that lasts. This template sets up all three, and offers two ways to run it.

The first choice, and the right one for most people, is a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. Its address is private to your Fly.io organization, and everything on it stays, including packages you install.

The other is a VM that Fly.io calls a Machine, started from the Jupyter project's own image, with a disk of its own, a Volume, for your `work` folder. It has a public address that asks for the token, which helps when you share it with people outside your organization. It stops when nobody uses it and starts again on the next visit.

## Why run JupyterLab on Fly.io

- **Your environment is still there tomorrow.** On a Sprite, installed packages, notebooks and data stay on the disk. No setup cell to run each morning.
- **Costs follow your work.** Both choices stop when nobody uses them. Asleep, a Sprite costs only its stored data.
- **Code runs somewhere safe.** Each one is an isolated VM, so a stranger's notebook or an AI-written cell runs there and not on your laptop.
- **Grow when the data does.** If a dataset needs more memory on a Machine, change its size and deploy again. Your files stay on the Volume.

## After you deploy

1. Save the token from the launch page. It's your password.
2. Open JupyterLab and enter the token.
3. Go to the `work` folder and create a notebook there. On a Machine, that's the folder that is kept.
4. Drag a CSV file into the file browser, load it with pandas and plot a column.

Keep the tab open while a long cell runs, because the server sleeps when nobody is connected. The deploy notes below cover updates, backups, extra packages and changing the token.

## Questions

### Is JupyterLab free?

Yes. JupyterLab is open source under the BSD license, and it's developed by the Jupyter community. There is no paid edition. Jupyter® and the Jupyter logos are trademarks or registered trademarks of LF Charities.

### How much does it cost to self-host JupyterLab?

{cost} The software costs nothing, so the cost is the server, billed by Fly.io for the time it runs. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to JupyterLab?

Google Colab, if you want a hosted notebook with a GPU. marimo, if you want notebooks that update themselves. VS Code, if you mostly write software. JupyterHub, if you need accounts for a whole class.

### What is the difference between JupyterLab and Jupyter Notebook?

They come from the same project and open the same files. Jupyter Notebook shows one document at a time. JupyterLab is the fuller version, with tabs, a file browser and terminals next to your notebooks.

### Can I install more Python packages?

Yes, with `%pip install` in a notebook cell. On a Sprite they stay installed. On a Machine they last until the next deploy, so keep that cell at the top of the notebook.

### Can I share JupyterLab with my team?

One server has one token, and anyone with it can run code and read every file, so share it only with people you trust. A small group can work that way. For separate accounts, use JupyterHub, or deploy one JupyterLab for each person.

### Is it safe to put a notebook server online?

With a strong token and HTTPS, yes, and this template gives you both. On a Sprite, visitors also have to sign in to your Fly.io organization before they see JupyterLab at all.

## Deploy JupyterLab on Fly.io

Choose Deploy, pick a name, and Fly.io creates the server, its disk and the HTTPS address. A few minutes later you enter your token, open a notebook and load your first dataset.

## Links

- [Project Jupyter](https://jupyter.org)
- [JupyterLab source on GitHub](https://github.com/jupyterlab/jupyterlab)
- [JupyterLab docs](https://jupyterlab.readthedocs.io)
- [Sprites](https://docs.fly.io/sprites)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Fly.io Free plan](https://docs.fly.io/about/free-plan)
