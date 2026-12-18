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

sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$HOME" --cmd /bin/bash \
  --args "-c,OLLAMA_HOST=127.0.0.1:$PORT exec '$DEST/bin/ollama' serve"
sprite-env services restart http

for _ in $(seq 60); do
  sleep 1
  if curl -fs -o /dev/null "http://127.0.0.1:$PORT/api/version"; then
    "$DEST/bin/ollama" pull "$MODEL"
    echo "Ollama $VERSION is ready, with $MODEL."
    exit 0
  fi
done
echo "Ollama did not start on port $PORT. Read: sprite-env services logs http --no-tail" >&2
exit 1
