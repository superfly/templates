Open VS Code in a browser tab and find your project exactly as you left it. code-server is a free, open source way to run VS Code on a server that you own, and a self-hosted alternative to GitHub Codespaces. The editor, the terminal, your extensions and your files are all on the server, so a tablet or an old laptop is enough to work on a real project.

This template runs code-server on Fly.io behind HTTPS and a password. A few minutes after you choose Deploy, you're writing code.

## What you can do with code-server

- **Pick up on any computer.** Close the laptop at work and open the same files, extensions and settings at home.
- **Code from a tablet.** An iPad with a keyboard becomes a real development machine, because the work happens on the server.
- **Keep your computer clean.** Install the compilers, databases and packages a project needs on its server, and delete them all in one go later.
- **Stop hearing the fan.** Builds and tests run on the server, and your battery lasts longer.
- **Give an AI agent a workplace.** Run Anthropic's Claude Code or OpenAI's Codex in the terminal, on a computer that isn't yours to lose.
- **Fix something in a hurry.** Borrow any computer with a browser, sign in, push the fix and sign out.

## code-server compared with other tools

### code-server vs GitHub Codespaces

Codespaces starts a fresh development environment from a GitHub repository in a click, and it can use Microsoft's extension marketplace. It's a hosted service that bills for hours and storage past the free allowance, and it's tied to GitHub. code-server is open source, works with any Git host, and keeps one lasting environment that you shape yourself, on a server small enough to fit in Fly.io's Free plan. Pick Codespaces for a team on GitHub that wants the same setup for everyone. Pick code-server for a personal machine that stays yours.

### code-server vs VS Code Remote Tunnels

Microsoft's tunnels let you reach a computer you already have from VS Code or a browser, with the full marketplace. That computer has to be on, and you sign in with a GitHub or Microsoft account. code-server is the editor and the server in one, with no other account involved. Pick tunnels to reach your desktop from the sofa. Pick code-server if you don't want a computer running at home.

### code-server vs OpenVSCode Server

OpenVSCode Server also puts VS Code in a browser, and it stays as close to the original as it can. code-server adds the things a self-hosted copy needs, such as password sign-in, a way to open your app's port in the browser, and settings saved on the server's disk. Pick OpenVSCode Server as a base to build on. Pick code-server to use as it is.

## Hosting code-server on Fly.io

Running code-server yourself means a server that is always reachable, a certificate and a password you can rely on. This template gives you those, and a choice of two places to run it.

The recommended one is a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. It's a full computer: you can install system packages and they stay. Its address is private to your Fly.io organization, and Claude Code and Codex are already installed.

The other is a VM that Fly.io calls a Machine, which starts from code-server's official image, with a disk of its own, a Volume, for your home folder. Its address is public and asks for the password. It stops when nobody is connected and starts again when you open the page.

## Why run code-server on Fly.io

- **Pay for coding, not for waiting.** Both choices stop when you do. Asleep, a Sprite costs only its stored data.
- **A whole computer, not a container.** On a Sprite, `sudo apt install` works and the result is still there next week.
- **Mistakes stay contained.** Each one is an isolated VM. A bad package or an eager AI agent can't reach your own computer.
- **HTTPS from the first minute.** Browsers switch off parts of VS Code on an insecure address. Fly.io gives you a secure one from the start.

## After you deploy

1. Save the password from the launch page.
2. Open the app and sign in. Your home folder opens in the editor.
3. Open a terminal and clone your repository with `git clone`.
4. Install your usual extensions and theme from the Extensions panel.

The deploy notes below cover updates, backups, changing the password and choosing a larger server.

## Questions

### Is code-server free?

Yes. It is open source under the MIT license. Its makers, Coder, also have a separate platform for companies that manage many development environments, but you don't need it to use code-server.

### How much does it cost to self-host code-server?

The software costs nothing, so the cost is the server, billed by Fly.io for the time it runs. This page shows the cost of each choice before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to code-server?

GitHub Codespaces, if you want a hosted service. OpenVSCode Server, if you want plain VS Code in a browser. JupyterLab, if you mostly work in notebooks.

### Is code-server the same as VS Code?

It's VS Code's open source core with small changes that make it work well on a server. The editor, shortcuts, settings and themes are the ones you know. The main difference is where extensions come from.

### Do my VS Code extensions work in code-server?

Most open source ones do. code-server uses the Open VSX registry, because Microsoft doesn't allow other editors to use its marketplace. A few of Microsoft's own extensions, such as Live Share and the Remote ones, aren't available.

### Can I run code-server on an iPad?

Yes. Open the address in Safari and add it to your home screen for a full-screen editor. A keyboard makes a big difference.

### Can my team share one code-server?

It's made for one person, with one password and one home folder. Give each person their own instead. They're quick to deploy, and each one sleeps when its owner does.

### Is code-server secure?

Every visitor needs the password, over HTTPS, and code-server slows down people who guess. On a Sprite, they also need access to your Fly.io organization first. Anyone who gets in can run commands on that server, so use a long password.

## Deploy code-server on Fly.io

Choose Deploy, pick a name, and Fly.io creates the server, its disk and the HTTPS address. A few minutes later you sign in, clone a repository and get to work.

## Links

- [code-server docs](https://coder.com/docs/code-server)
- [code-server source on GitHub](https://github.com/coder/code-server)
- [Open VSX, the extension registry](https://open-vsx.org)
- [Sprites](https://docs.fly.io/sprites)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Fly.io Free plan](https://docs.fly.io/about/free-plan)
