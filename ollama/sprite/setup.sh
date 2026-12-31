#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-0.40.23}"
MODEL="${MODEL:-gemma3:1b}"
PORT=11434

case "$(uname -m)" in
  x86_64) ARCH=amd64 ;;
  aarch64) ARCH=arm64 ;;
  *) echo "Unsupported CPU: $(uname -m)" >&2; exit 1 ;;
esac

DEST="$HOME/.local/lib/ollama-$VERSION"
if [ ! -x "$DEST/bin/ollama" ]; then
  command -v zstd >/dev/null || { sudo apt-get update -qq && sudo apt-get install -y -qq zstd >/dev/null; }
  mkdir -p "$DEST"
  curl -fsSL "https://github.com/ollama/ollama/releases/download/v$VERSION/ollama-linux-$ARCH.tar.zst" \
    | zstd -dc | tar -C "$DEST" -x
fi
mkdir -p "$HOME/.local/bin"
ln -sfn "$DEST/bin/ollama" "$HOME/.local/bin/ollama"

STARTED="$(date +%s)"
sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$HOME" --cmd /bin/bash \
  --args "-c,OLLAMA_HOST=127.0.0.1:$PORT exec '$DEST/bin/ollama' serve"
sleep 2
sprite-env services restart http

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 60); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/api/version"; then
    "$DEST/bin/ollama" pull "$MODEL"
    echo "Ollama $VERSION is ready, with $MODEL."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "Ollama $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "Ollama did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
