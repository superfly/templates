#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-0.26.1}"
PORT=8080
DATA="$HOME/notebooks"
TOKEN_FILE="$HOME/.config/marimo/password"

uv tool install --quiet --force --python 3.13 "marimo==$VERSION" --with pip

if [ ! -f "$TOKEN_FILE" ]; then
  : "${MARIMO_PASSWORD:?Pass MARIMO_PASSWORD, the password for the notebooks}"
  mkdir -p "$DATA" "$(dirname "$TOKEN_FILE")"
  (umask 077; printf '%s' "$MARIMO_PASSWORD" > "$TOKEN_FILE")
fi

STARTED="$(date +%s)"
sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$DATA" \
  --cmd "$HOME/.local/bin/marimo" \
  --args "-q,edit,--headless,--skip-update-check,--host,127.0.0.1,-p,$PORT,--token-password-file,$TOKEN_FILE,$DATA" \
  --no-stream >/dev/null
sleep 2
sprite-env services restart http >/dev/null

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 120); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/health"; then
    echo "marimo $VERSION is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "marimo $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "marimo did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
