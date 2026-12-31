#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-2.6.3}"
PORT=4096
DATA="$HOME/.config/opencode-sprite"
WORK="$HOME/work"

case "$(uname -m)" in
  x86_64) ARCH=x64 ;;
  aarch64) ARCH=arm64 ;;
  *) echo "Unsupported CPU: $(uname -m)" >&2; exit 1 ;;
esac

DEST="$HOME/.local/lib/opencode-$VERSION"
if [ ! -x "$DEST/opencode" ]; then
  mkdir -p "$DEST"
  curl -fsSL "https://github.com/anomalyco/opencode/releases/download/v$VERSION/opencode-linux-$ARCH.tar.gz" \
    | tar -C "$DEST" -xz
fi
mkdir -p "$HOME/.local/bin" "$WORK"
ln -sfn "$DEST/opencode" "$HOME/.local/bin/opencode"

if [ ! -f "$DATA/settings.env" ]; then
  : "${OPENCODE_SERVER_PASSWORD:?Pass OPENCODE_SERVER_PASSWORD}"
  mkdir -p "$DATA"
  (umask 077; {
    declare -p OPENCODE_SERVER_PASSWORD
    [ -z "${ANTHROPIC_API_KEY:-}" ] || declare -p ANTHROPIC_API_KEY
  } > "$DATA/settings.env")
fi

STARTED="$(date +%s)"
sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$WORK" --cmd /bin/bash \
  --args "-c,set -a; . '$DATA/settings.env'; exec '$DEST/opencode' serve --hostname 127.0.0.1 --port $PORT"
sleep 2
sprite-env services restart http

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 60); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/"; then
    echo "OpenCode $VERSION is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "OpenCode $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "OpenCode did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
