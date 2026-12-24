OpenCode is an open source AI coding agent. It reads your code, edits files and runs shell commands and tests, and you use it from a terminal, a desktop app or a web app. It works with models from many providers, including Claude, GPT and Gemini. OpenCode is free under the MIT license.

## What you can do with OpenCode

- Ask it to find where a setting lives in a codebase, change it, and run the tests that cover it.
- Explore an unfamiliar codebase with the read-only plan agent before you change anything.
- Undo a response and its file changes with `/undo`, and bring them back with `/redo`.
- Make it ask before shell commands, or block commands such as `git push`, with permission rules.
- Give it new tools from MCP servers, and teach it a repeatable task with a skill file.

## Hosting OpenCode on Fly.io

OpenCode runs as a server that hosts its API and its web app, and works in the folder where it starts. A password protects every request for sessions, files and settings. It needs a model provider: an API key, a sign-in, or a key in the server's environment. It keeps sessions and saved keys in a SQLite file in your home folder. By default the agent runs shell commands without asking, so it belongs on a computer where that's safe.

This template installs OpenCode on a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. The setup script starts the server as a service in a `~/work` folder, sets the password you chose and gives the server the Anthropic key from the launch. The Sprite's URL is private, so you sign in to Fly.io before OpenCode asks for its password.

## After you deploy

1. Save the password. Open the app's URL and sign in to Fly.io if the browser asks. By default, only your organization's admins can open it.
2. On "Connect to a server", choose Use password and type the password. The web app needs a recent Chrome, Edge, Firefox or Safari.
3. To use another provider, connect it in the web app or with `/connect`. A saved account takes the place of the launch key for that provider.
4. Settings for providers, permissions, MCP servers and agents go in `~/.config/opencode/opencode.json`. To change the password or the launch key, edit the settings file that the setup script wrote, and run the script again.
5. To update, run the setup script again with the new version. Your code is on the Sprite's disk: push anything important to Git, and take a checkpoint before a big change.

## Why run OpenCode on Fly.io

- **Its commands run in an isolated VM.** The agent runs shell commands without asking by default. On a Sprite they run in a dedicated microVM with hardware isolation, not on your laptop.
- **Your work stays between visits.** Code, sessions and saved keys stay on the Sprite's durable disk through every sleep.
- **Time away costs almost nothing.** The Sprite sleeps when nobody uses it and is billed by the second while it's awake. Asleep, it costs only its stored data.
- **Two sign-ins guard it.** The URL asks for a Fly.io sign-in first, and OpenCode asks for its own password after that.

## Questions

### Which models can it use?

Claude, through the Anthropic key from the launch, or any provider in OpenCode's catalog that you connect from the web app.

### Does it ask before running commands?

Not by default. Add `ask` rules for shell commands in `opencode.json`.

### Does it keep working after I close the tab?

Keep the tab open while the agent works. Running processes don't keep a Sprite awake, only an open connection does, so the Sprite goes to sleep soon after you close the tab.

### Where is my work kept?

In `~/work` on the Sprite's disk. Sessions and saved keys are in OpenCode's database there.

### Can my team use it?

By default only organization admins can open the URL. `fly sprites config update <name> --private-access org_users` opens it to every member, and they all use the same password.

## Links

- [OpenCode website](https://opencode.ai)
- [OpenCode source on GitHub](https://github.com/anomalyco/opencode)
- [OpenCode docs](https://opencode.ai/docs)
- [OpenCode web app](https://opencode.ai/docs/cli/web)
- [OpenCode permissions](https://opencode.ai/docs/permissions)
- [Sprites](https://docs.fly.io/sprites)
