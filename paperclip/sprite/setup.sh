#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-2026.1221.0}"
PORT=3100
DATA="$HOME/.paperclip"
SETTINGS="$HOME/.config/paperclip-sprite/settings.env"
DEST="$HOME/.local/lib/paperclip-$VERSION"
OPENCODE="$HOME/.local/bin/opencode"

if [ ! -x "$DEST/node_modules/.bin/paperclipai" ]; then
  rm -rf "$DEST" "$DEST.new"
  mkdir -p "$DEST.new"
  # npm ignores Paperclip's own overrides, and then its agents are too old for their default models: https://github.com/paperclipai/paperclip/blob/f5ed6c430eaae358e0312eaaebfc5c9ea036c9d7/package.json#L131
  cat > "$DEST.new/package.json" <<'JSON'
{
  "private": true,
  "allowScripts": { "@embedded-postgres/linux-x64": true, "@paperclipai/server": true, "opencode-ai": true },
  "overrides": {
    "@agentclientprotocol/claude-agent-acp@0.73.0": { "@anthropic-ai/claude-agent-sdk": "0.3.328" },
    "@agentclientprotocol/codex-acp@1.6.2": { "@openai/codex": "0.177.4" }
  }
}
JSON
  npm install --prefix "$DEST.new" --legacy-peer-deps --no-fund --no-audit --loglevel=error \
    "paperclipai@$VERSION"
  mv "$DEST.new" "$DEST"
fi
mkdir -p "$DATA" "$(dirname "$SETTINGS")" "$(dirname "$OPENCODE")"

[[ "$(readlink "$OPENCODE")" != "$HOME/.local/lib/paperclip-"* ]] || rm "$OPENCODE"
command -v opencode >/dev/null || ln -s "$DEST/node_modules/.bin/opencode" "$OPENCODE" 2>/dev/null || true

if [ ! -f "$SETTINGS" ]; then
  : "${PUBLIC_URL:?Pass PUBLIC_URL, the address from fly sprites url}"
  (umask 077; {
    [ -z "${ANTHROPIC_API_KEY:-}" ] || declare -p ANTHROPIC_API_KEY
    [ -z "${OPENAI_API_KEY:-}" ] || declare -p OPENAI_API_KEY
    echo "PAPERCLIP_DEPLOYMENT_MODE=authenticated"
    echo "PAPERCLIP_PUBLIC_URL=$PUBLIC_URL"
    echo "BETTER_AUTH_SECRET=$(openssl rand -hex 32)"
  } > "$SETTINGS")
fi

STARTED="$(date +%s)"
sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$DATA" --cmd /bin/bash \
  --args "-c,set -a; . '$SETTINGS'; exec '$DEST/node_modules/.bin/paperclipai' onboard --yes --bind lan"
sleep 2
sprite-env services restart http

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 300); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/api/health"; then
    echo "Paperclip $VERSION is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "Paperclip $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "Paperclip did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
