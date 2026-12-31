# relate

[relate](https://relatedb.ai) is an open source graph database for AI agents, from Neo4j. This template serves one relate graph over MCP from a Sprite, so your agents (Claude Code, Codex, Cursor) can save facts to the same graph and query them with Cypher. It runs v1.7.0.

It is for one person's agents, or a few people who trust each other: everyone with a token can read, change and delete the whole graph.

## What it creates

- **One Sprite** at the default size: 8 CPUs and 8 GB of memory. `sprite/setup.sh` downloads relate's release, checks its SHA-256 and starts it as a service.
- **One graph,** in `~/relate-data/graph` on the Sprite's disk.
- **A private address.** The Sprite's URL refuses every request without the sign-in of an organization admin or a token that allows this Sprite. relate's own sign-in is off here. It would need the same `Authorization` header as the token.

It asks for nothing, and relate's usage metrics are off.

## Monthly cost

About 3 cents for each hour awake, and less than a cent a month asleep. It sleeps about 30 seconds after the last request. Your agents' model provider bills its own usage.

## Connect your agents

You need an organization on Sprites 2 (see [Known limits](#known-limits)), and [flyctl](https://docs.fly.io/flyctl/install) on your computer, signed in as an admin of that organization. `fly sprites url <sprite> -o <org>` prints the address.

**Claude Code.** This makes a token that opens only this Sprite's address, and adds relate to every project:

```sh
TOKEN=$(fly tokens create sprites -o <org> --name <sprite> --sprite <sprite>=proxy) && claude mcp add --scope user --transport http relate <address> --header "Authorization: Bearer $TOKEN"
```

**Codex.** This makes a second token and adds relate to Codex's config file. Run it again to replace the token:

```sh
TOKEN=$(fly tokens create sprites -o <org> --name <sprite>-codex --sprite <sprite>=proxy) && codex mcp remove relate && (umask 077; printf '\n[mcp_servers.relate]\nurl = "%s"\nhttp_headers = { Authorization = "Bearer %s" }\n' <address> "$TOKEN" >> ~/.codex/config.toml)
```

**Cursor.** Make a token with the same `fly tokens create` command, then add this to `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "relate": {
      "url": "<address>",
      "headers": { "Authorization": "Bearer <token>" }
    }
  }
}
```

Any other MCP client works the same way if it can use an HTTP server and send a header. Give each agent its own token. A token works until you revoke it; add `--expiry 8760h` to end it after a year. To cut an agent off, revoke its token at `https://fly.io/dashboard/<org>/sprites/tokens`.

Agents get three tools: `write_cypher`, `read_cypher` and `get_schema`. To make them use the graph without being asked, say so in your `CLAUDE.md` or `AGENTS.md`, such as "Save decisions and who owns what in relate, and look there first."

## Known limits

- **relate needs Sprites 2.** An organization that already used Sprites stays on Sprites 1 until an admin [turns on Sprites 2](https://docs.fly.io/sprites/sprites-2/overview#turn-on-sprites-2-in-your-organization) in its settings. An admin can also [make a separate Sprites 2 organization](https://docs.fly.io/sprites/sprites-2/overview#create-a-separate-sprites-2-organization), but not on the Free plan or from a child organization. Then deploy relate again, because a Sprite stays on the version it was made on. On Sprites 1, `fly tokens create` can't make a token for one Sprite. Don't use an unrestricted token in its place: it opens every Sprite in the organization. If the organization must stay on Sprites 1, because Sprites 2 isn't in Fly.io's SOC 2 report or EU data terms yet, leave `fly sprites proxy -o <org> -s <sprite> 8080` running and give your agent `http://localhost:8080` with no token.
- **Keep the address private.** On a public address, anyone who finds it can read and change the graph. If you made it public, `fly sprites config update <sprite> -o <org> --url-auth sprite` makes it private again.
- **The whole graph must fit in the Sprite's memory.** The disk keeps a safe copy, not extra room.
- **One writer.** All your agents write through this one server. Nothing else can open the graph for writing while it runs. Reading it in the Sprite works.
- **MCP only.** relate can also speak Bolt, for Neo4j's drivers, and an HTTP query API. A Sprite's address serves one port, so this template serves MCP.
- **Vector search needs an embedding model.** relate makes no vectors itself. Word search works at once.
- **An answer has at most 100 rows and 64 KB.** Ask for less, or for totals.
- Not tested: a session in Codex or Cursor. The Codex CLI read the config above. The tests used Claude Code, the MCP Inspector and `curl`.

## Update and back up

- **Back up:** `fly sprites checkpoint create -o <org> -s <sprite> --comment "before update"` saves the whole disk, and `fly sprites start <sprite> -o <org> && fly sprites restore -o <org> -s <sprite> <id>` brings it back. The start is needed, because a restore fails while the Sprite sleeps. `fly sprites checkpoint list -o <org> -s <sprite>` shows each `<id>`. A restore drops everything written after the checkpoint, and checkpoints go away with the Sprite.
- **A copy of your own:** in the Sprite (`fly sprites console -o <org> -s <sprite>`), run `rm -f ~/backup.rl && relate clone ~/relate-data/graph ~/backup.rl`. It works while the server runs. Then `fly sprites file pull -o <org> -s <sprite> /home/sprite/backup.rl .` downloads the file.
- **Load that copy:** put it back with `fly sprites file push -o <org> -s <sprite> backup.rl /home/sprite/backup.rl`. Then, in the Sprite, run `relate clone ~/backup.rl ~/graph-new && sprite-env services stop http && sleep 3 && mv ~/relate-data/graph ~/graph-old && mv ~/graph-new ~/relate-data/graph && sprite-env services start http`. The graph that you replaced is in `~/graph-old`.
- **Update:** make a checkpoint first. A newer relate can change the graph's format, and an older one can't read it afterwards. Copy the setup script from this page into the Sprite as `setup.sh`, then run `VERSION=<version> SHA256=<hash> bash setup.sh`. The hash is on the `relate-linux-amd64` line of `SHA256SUMS` in [relate's release](https://github.com/relatedb/relate/releases). The graph stays.
- **Read-only:** to let agents read but not write, change `--auth,none` to `--auth,none,--read-only` in `setup.sh` and run it again. After an update, pass the same `VERSION` and `SHA256`, or the script installs v1.7.0.
- **Usage metrics:** `relate telemetry on` in the Sprite turns relate's anonymous usage metrics on, and `relate telemetry off` turns them off.

## Troubleshooting

- **The agent gets `401` or `unauthorized`.** The token is missing, revoked or for another Sprite. For Claude Code, run `claude mcp remove --scope user relate` first, then the Claude Code command above. For Codex, run its command again. Then revoke the old token.
- **`unknown tool 'write_cypher'`.** The server runs read-only. Run `setup.sh` again without `--read-only`.
- **The setup stops with "doesn't match its SHA-256".** The download is damaged, or `VERSION` and `SHA256` are from different releases. Nothing was installed. A server that was running keeps running.
- **The setup stops with "still answers".** The new version is installed, but the old one still runs. Run `sprite-env services restart http` in the Sprite.
- **relate doesn't answer.** Read the log in the Sprite: `/.sprite/logs/services/http.log`.

## Last tested

| Target | Date | flyctl | Time to healthy |
|---|---|---|---|
| Sprite (Sprites 2) | Dec 30, 2026 | v0.5.44 | 8 s, 5 s of it to create |
| Sprite (Sprites 1) | Dec 30, 2026 | v0.5.44 | 17 s, 3 s of it to create |

On Sprites 2, Claude Code and the MCP Inspector connected with a token for this Sprite only. No token, a wrong token and a revoked token were refused, and the token couldn't run a command in the Sprite. A Claude Code session that was open before the Sprite slept read its data back afterwards, in 1.2 s, with no reconnect. The graph survived a stop, a second run of the setup script, an update from v1.6.0 and a restore from sleep. The Codex step, run twice, left one working entry. On Sprites 1, Claude Code connected through `fly sprites proxy`, and a wrong SHA-256 stopped the setup before the install.

The logo is [`icon-512.png`](https://relatedb.ai/icon-512.png) from relate's website.
