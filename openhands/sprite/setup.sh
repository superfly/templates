#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-1.60.0}"
MODEL="${MODEL:-anthropic/claude-opus-5-5}"
PORT=8000
WORK="$HOME/work"
SETTINGS="$HOME/.config/openhands-sprite/settings.env"
DEST="$HOME/.local/lib/openhands-$VERSION"

if [ ! -x "$DEST/bin/agent-canvas" ]; then
  rm -rf "$DEST" "$DEST.new"
  npm install --global --prefix "$DEST.new" --no-fund --no-audit --loglevel=error "@openhands/agent-canvas@$VERSION"
  mv "$DEST.new" "$DEST"
fi
mkdir -p "$WORK" "$(dirname "$SETTINGS")"

FIRST_RUN=
if [ ! -f "$SETTINGS" ]; then
  FIRST_RUN=1
  : "${PUBLIC_URL:?Pass PUBLIC_URL, the address from fly sprites url}"
  : "${LOCAL_BACKEND_API_KEY:?Pass LOCAL_BACKEND_API_KEY}"
  (umask 077; {
    declare -p LOCAL_BACKEND_API_KEY
    echo "OH_SECRET_KEY=$(openssl rand -hex 32)"
    echo "OH_ALLOWED_HOSTS=${PUBLIC_URL#https://}"
  } > "$SETTINGS")
fi

STARTED="$(date +%s)"
sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$WORK" --cmd /bin/bash \
  --args "-c,set -a; . '$SETTINGS'; exec '$DEST/bin/agent-canvas' --public --port $PORT"
sleep 2
sprite-env services restart http

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 300); do
  sleep 1
  new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/api/automation/health" || continue
  if [ -n "$FIRST_RUN" ] && [ -n "${ANTHROPIC_API_KEY:-}" ]; then
    export ANTHROPIC_API_KEY MODEL
    PROFILE="http://127.0.0.1:$PORT/api/profiles/default"
    node -p 'JSON.stringify({ llm: { model: process.env.MODEL, api_key: process.env.ANTHROPIC_API_KEY } })' |
      curl -fsS -o /dev/null -X POST -H "X-Session-API-Key: $LOCAL_BACKEND_API_KEY" -H "Content-Type: application/json" --data @- "$PROFILE"
    curl -fsS -o /dev/null -X POST -H "X-Session-API-Key: $LOCAL_BACKEND_API_KEY" "$PROFILE/activate"
  fi
  echo "OpenHands $VERSION is ready."
  exit 0
done
if [ -n "$PID" ] && ! new_process; then
  echo "OpenHands $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "OpenHands did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
