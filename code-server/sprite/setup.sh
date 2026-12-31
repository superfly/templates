#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-4.151.0}"
PORT=8080
DATA="$HOME/.config/code-server"

case "$(uname -m)" in
  x86_64) ARCH=amd64 ;;
  aarch64) ARCH=arm64 ;;
  *) echo "Unsupported CPU: $(uname -m)" >&2; exit 1 ;;
esac

DEST="$HOME/.local/lib/code-server-$VERSION"
if [ ! -x "$DEST/bin/code-server" ]; then
  mkdir -p "$HOME/.local/lib"
  curl -fsSL "https://github.com/coder/code-server/releases/download/v$VERSION/code-server-$VERSION-linux-$ARCH.tar.gz" \
    | tar -C "$HOME/.local/lib" -xz
  mv "$HOME/.local/lib/code-server-$VERSION-linux-$ARCH" "$DEST"
fi

if [ ! -f "$DATA/settings.env" ]; then
  : "${PASSWORD:?Pass PASSWORD}"
  mkdir -p "$DATA"
  (umask 077; declare -p PASSWORD > "$DATA/settings.env")
fi

STARTED="$(date +%s)"
sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$HOME" --cmd /bin/bash \
  --args "-c,set -a; . '$DATA/settings.env'; exec '$DEST/bin/code-server' --bind-addr 127.0.0.1:$PORT --auth password --disable-telemetry '$HOME'"
sleep 2
sprite-env services restart http

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 120); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/healthz"; then
    echo "code-server $VERSION is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "code-server $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "code-server did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
