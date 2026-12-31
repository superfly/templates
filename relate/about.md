Tell one AI agent something once and the next one already knows it. [relate](https://relatedb.ai) is an open source graph database for AI agents, made by Neo4j. It keeps people, projects, decisions and services as facts that link to each other, and agents read and write them through MCP, the protocol that Cursor, Anthropic's Claude Code and OpenAI's Codex use for tools. People pick it because a graph can answer questions that a folder of notes can't: who decided this, what depends on it, and what breaks if it changes.

This template gives you a self-hosted MCP memory server on Fly.io: one relate graph at a private HTTPS address, shared by all your agents, on your laptop or anywhere else.

It runs on a small Linux VM that Fly.io calls a Sprite, and connecting your agents needs Sprites 2, the current version. An organization that never made a Sprite has it already. If yours uses Sprites 1, an admin can [turn on Sprites 2](https://docs.fly.io/sprites/sprites-2/overview#turn-on-sprites-2-in-your-organization) or [make a separate Sprites 2 organization](https://docs.fly.io/sprites/sprites-2/overview#create-a-separate-sprites-2-organization) before you deploy.

## What you can do with relate

- **Stop explaining your project again.** An agent saves that billing uses the ledger service and that Ada owns it. Tomorrow's session looks it up and doesn't ask you.
- **Share one memory between agents.** Codex reads in the afternoon what Claude Code wrote down in the morning.
- **Ask what breaks.** Record how your services depend on each other, then ask for everything that sits behind the one you want to change, however many steps away.
- **Keep the reason with the fact.** Link a decision to the meeting, ticket or message it came from. An agent can then show why it believes something.
- **Let old facts retire.** Mark the date a fact stopped being true and link the new one to it. The agent sees today's answer and last month's.
- **Search by word, then follow the links.** Full-text and vector indexes find a starting point. From there, an agent follows the graph to the people and projects around it.

## relate compared with other tools

### relate vs Neo4j

Both come from the same company and speak Cypher. What you learn in one carries over to the other. Neo4j is a full database server: it keeps large graphs on disk, has a browser that draws them, a library of graph algorithms and clusters in its paid edition. relate is one small program that holds the whole graph in memory, for one person or one app. Pick Neo4j, which has a Fly.io template too, for a big graph, for many users, or if you want its tools. Pick relate as a light Neo4j alternative for the memory of your own agents. It can copy a graph to or from Neo4j if you outgrow it.

### relate vs a vector memory store

A vector store, such as Chroma or Qdrant, which both have a Fly.io template, saves passages and finds the ones that sound like the question. It is the simpler choice for search over many documents. It doesn't know that the person in one note runs the project in another. relate stores that link for an agent to follow. Pick a vector store if finding similar text is the whole job. Pick relate if answers have to join facts, or if facts change and you need to know which one is current.

### relate vs the MCP memory server

The Model Context Protocol project has a small reference server, Knowledge Graph Memory, that keeps entities and relations in a file on your computer. It takes a minute to try. Its tools can add facts, search them and open them by name. With relate's query language, an agent can count, filter by date and follow a chain of links in one question. Pick the reference server for one agent on one laptop. Pick relate once the graph grows, or when agents in several places need it.

## Hosting relate on Fly.io

relate's own server has a password and no HTTPS. To share it between computers you would need a machine to run it on, a disk and an HTTPS certificate.

This template sets up all three. relate runs on a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. The setup checks the download before it installs it, turns relate's usage metrics off and starts the server. The address is private from the start. One command makes a token for it and connects Claude Code.

## Why run relate on Fly.io

- **One address for every agent.** The agent on your laptop, the one on your desktop and the one in the cloud use the same HTTPS address and the same graph.
- **A memory that costs little between questions.** Agents ask in bursts. The Sprite sleeps after the last question and wakes on the next one. Asleep, it costs only its stored data.
- **Each agent gets its own token.** It opens this one address and nothing else in your organization. The other agents keep working when you revoke it.
- **A way back from a bad write.** An agent that can write can also delete. A checkpoint saves the whole disk. Restore it, and the graph is as it was.
- **What agents know about you stays apart.** Names, plans and decisions sit on a hardware-isolated VM of their own, behind an admin's sign-in or a token.

## After you deploy

1. Install [flyctl](https://docs.fly.io/flyctl/install), then copy the first step's command and run it on your computer. It connects Claude Code.
2. Connect Codex or Cursor too, if you use them.
3. Ask your agent to save two facts that belong together, and then to read them back.
4. Add a line to your `CLAUDE.md` or `AGENTS.md` that says when to use relate. The agent then does it without being asked.

The deploy notes below cover updates, backups, more tokens and read-only access.

## Questions

### Is relate free?

Yes. relate is open source under the Apache 2.0 license, and it needs no account. Fly.io bills the Sprite. Your agent's model provider bills its own usage.

### How much does it cost to self-host relate?

{cost} The software is free. The Sprite is the whole cost. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and a Sprite that sleeps between questions can fit in it.

### What is an MCP memory server?

It is a place outside the chat where an AI agent keeps what it learns, reached through the Model Context Protocol. The agent calls it like any other tool: save this, look that up. The memory belongs to you and not to one app. You keep it when you change agents.

### Why use a graph for agent memory?

Because much of what an agent needs to remember is about links: who owns a service, which decision replaced another, what a project depends on. A graph stores those links as data, and an agent can follow several of them in one query. relate can search by words or by vectors too.

### What are the alternatives to relate?

Neo4j, if you want a full graph database server. Chroma or Qdrant, if searching text by meaning is enough. Graphiti and Mem0, if you want a library that pulls facts out of conversations for you. The MCP project's own memory server, for a quick try on one computer.

### Which agents work with it?

Any that can use an MCP server over HTTP and send a header with a token. Claude Code, Codex and Cursor can. The deploy notes have the setup for each. An agent that you build with an SDK connects the same way.

### Do I need to know Cypher?

No. The agent writes the queries and looks at the graph's schema to get them right. You ask in plain words. If you do know Cypher, you can ask to see each query, or write your own.

### Is my agents' memory private?

The address refuses anyone without the sign-in of an organization admin or a token that allows this Sprite. The graph stays on the Sprite's disk. When an agent looks something up, the answer goes to the model it uses, under that provider's terms.

## Deploy relate on Fly.io

Choose Deploy and pick a name. Fly.io creates the Sprite, installs relate and gives it a private HTTPS address. Then run one command to connect your agent, and tell it the first thing worth remembering.

## Links

- [relate website](https://relatedb.ai)
- [relate docs](https://relatedb.ai/docs/)
- [How to model agent memory in relate](https://relatedb.ai/docs/guides/agents/model-agent-memory/)
- [relate source on GitHub](https://github.com/relatedb/relate)
- [Sprites](https://docs.fly.io/sprites)
- [Turn on Sprites 2](https://docs.fly.io/sprites/sprites-2/overview#turn-on-sprites-2-in-your-organization)
- [How Sprites sleep and wake](https://docs.fly.io/sprites/concepts/lifecycle)
