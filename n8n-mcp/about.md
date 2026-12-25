Ask your AI assistant for an n8n workflow and get one that uses real nodes, with the right settings. n8n-MCP is a free, open source MCP server that teaches assistants such as Anthropic's Claude and Cursor how n8n works. It gives them the documentation for thousands of nodes, a library of workflow templates and tools that check a workflow before it runs. Connect it to your own n8n, and the assistant can also build, change, test and repair workflows there.

This template puts n8n-MCP on Fly.io at one HTTPS address, protected by a token, so every assistant you use can share it.

## What you can do with n8n-MCP

- **Describe a workflow and have it built.** "When a form arrives, add it to the CRM and tell sales in Slack" becomes a workflow in your n8n.
- **Find out why it failed.** The assistant reads the failed run, finds the node that broke and explains the cause in plain words.
- **Fix one node, not the whole workflow.** Changes go to the parts you named, and the rest stays as it was.
- **Stop guessing at node settings.** Ask which node posts to Slack or which fields it needs, and the answer comes from n8n's own documentation.
- **Catch mistakes early.** Validation finds unknown nodes, missing fields and broken connections before the workflow goes live.
- **Learn n8n faster.** Ask for a template close to your idea, and have the assistant explain it step by step.

## n8n-MCP compared with other tools

### n8n-MCP vs n8n's built-in MCP server

n8n comes with an MCP server of its own, and it covers a lot: building, editing and running workflows on that one instance. If you have one recent n8n and set up credentials by hand, it may be all you need. n8n-MCP is an independent project, not an n8n product. It adds strict validation, automatic fixes, analysis of failed runs and credential management, and it works with older n8n versions. The two also work together. Start with the built-in server if you only want to try AI editing. Add n8n-MCP when you build a lot, or when your n8n is older.

### n8n-MCP vs asking an assistant without it

A general assistant knows n8n from its training, so it often invents a node, or uses settings from an old version. You import the JSON, and it breaks. With n8n-MCP, the assistant looks up the real node and checks the workflow before it gives you anything.

### n8n-MCP vs running it on your laptop

You can start n8n-MCP on your own computer with one `npx` command, and for one person with one assistant, that is the simplest way. A server helps when you use several devices or assistants, or work in a team. There is one address, one version and one place for the n8n key, with nothing to install on each computer.

## The hosted n8n-MCP or self-hosting

The author of n8n-MCP runs a hosted service with a free tier. It has one-click sign-in for claude.ai and OpenAI's ChatGPT, handles several n8n instances from one account, and follows each n8n release. It is a fast way to try the tool. The [n8n-MCP website](https://www.n8n-mcp.com) has the details.

Self-hosting has no daily limit on calls, and your n8n API key stays on a server that you control. The template also turns off n8n-MCP's usage reporting, so the workflows you build aren't sent to its author. That normally means a server with HTTPS, a token to guard it and correct proxy settings. This template sets those up, and you only paste your n8n address and key.

## Hosting n8n-MCP on Fly.io

The template runs n8n-MCP from its official image on one VM with no disk of its own, which Fly.io calls a Machine. The node documentation is inside the image, so there is no database to set up. The Machine stops when nobody uses it and starts again on the next request. The launch generates the access token, asks for your n8n's address and API key, keeps the token and the key as Fly.io secrets, and gives the server an HTTPS address. Leave the n8n fields empty to use only the documentation and validation tools.

## Why run n8n-MCP on Fly.io

- **One address for every assistant.** Claude Code on your laptop and Cursor on your desktop use the same server and the same token.
- **It costs little when you aren't building.** The Machine stops between sessions and starts when an assistant calls.
- **Your n8n key stays off your laptop.** It is a Fly.io secret, encrypted in a vault, and assistants only ever hold the access token.
- **Near your n8n.** If you run n8n from the Fly.io template, put both in the same region for quick answers.

## After you deploy

1. Save the access token from the deploy's first step.
2. Add the server to Claude Code with the command in the next step, or enter the address and token in your own MCP client.
3. Ask "Which n8n node posts to Slack?" to check that it works.
4. With an n8n key, ask for your first workflow.

The deploy notes below cover updates, adding the n8n key later and a read-only setup.

## Questions

### Is n8n-MCP free?

Yes. It is open source under the MIT license, with no limit on calls when you host it yourself. Your AI assistant and your n8n are billed as usual, and Fly.io bills for the server while it runs.

### How much does it cost to host n8n-MCP?

The software costs nothing, so the cost is one small Machine that stops when idle. This page shows the most it costs in a month. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to n8n-MCP?

n8n's built-in MCP server, for one recent n8n. The hosted n8n-MCP service, if you don't want a server. Running it with `npx`, if you only need it on one computer.

### Which AI assistants work with it?

Any MCP client that can send a token to an HTTP server, such as Claude Code, Cursor, VS Code, Windsurf and OpenAI's Codex. Claude's web and desktop apps can add it as a custom connector with the token as an API key.

### Does it work with n8n Cloud and self-hosted n8n?

Yes, with both, as long as n8n's public API is turned on and the server can reach your n8n's address. n8n Cloud trials don't include the API. Without a key, you still get the documentation and validation tools.

### Can the assistant break my workflows?

It can change anything that the n8n API key can reach, so treat it like a new colleague. Ask it to work on a copy of important workflows, check the result, then switch it on. You can also run the server in a read-only setup, where it only reads and advises.

### Is my n8n API key safe?

The key is stored as an encrypted Fly.io secret and isn't sent to the assistant. Whoever has the access token can use your n8n through the server, though, so share the token with care, and replace it if it leaks.

## Deploy n8n-MCP on Fly.io

Choose Deploy, paste your n8n address and API key, and pick a region. Fly.io creates the Machine, the token and the HTTPS address, and a few minutes later your assistant can build its first workflow for you.

## Links

- [n8n-MCP website](https://www.n8n-mcp.com)
- [n8n-MCP source on GitHub](https://github.com/czlonkowski/n8n-mcp)
- [Create an n8n API key](https://docs.n8n.io/api/authentication/)
- [Fly.io's Free plan](https://docs.fly.io/about/free-plan)
- [Secrets on Fly.io](https://docs.fly.io/apps/secrets)
