#!/usr/bin/env bash
# Runs inside a Sprites 2 Sprite: installs Open WebUI, or moves it to VERSION, and serves it at the Sprite's URL.
set -euo pipefail

VERSION="${VERSION:-0.14.0}"
PORT=8080
DATA="$HOME/open-webui-data"

uv tool install --quiet --force --python 3.12 --torch-backend cpu "open-webui==$VERSION"

if [ ! -f "$DATA/settings.env" ]; then
  : "${PUBLIC_URL:?Pass PUBLIC_URL, the address from fly sprites url}"
  : "${WEBUI_ADMIN_EMAIL:?Pass WEBUI_ADMIN_EMAIL}" "${WEBUI_ADMIN_PASSWORD:?Pass WEBUI_ADMIN_PASSWORD}"
  mkdir -p "$DATA"
  (umask 077; {
    declare -p WEBUI_ADMIN_EMAIL WEBUI_ADMIN_PASSWORD
    [ -z "${OPENAI_API_KEY:-}" ] || declare -p OPENAI_API_KEY
    [ -z "${OPENAI_API_BASE_URL:-}" ] || declare -p OPENAI_API_BASE_URL
    echo "WEBUI_SECRET_KEY=$(openssl rand -hex 32)"
    echo "WEBUI_URL=$PUBLIC_URL"
    echo "CORS_ALLOW_ORIGIN=$PUBLIC_URL"
    echo "DATA_DIR=$DATA"
    echo "ENABLE_OLLAMA_API=false"
    echo "RAG_EMBEDDING_MODEL_AUTO_UPDATE=false"
  } > "$DATA/settings.env")
fi

sprite-env services create http --http-port "$PORT" --dir "$DATA" -- \
  /bin/bash -c "set -a; . '$DATA/settings.env'; exec '$HOME/.local/bin/open-webui' serve --host 127.0.0.1 --port $PORT"
sprite-env services restart http

for _ in $(seq 180); do
  sleep 1
  if curl -fs -o /dev/null "http://127.0.0.1:$PORT/ready"; then
    echo "Open WebUI $VERSION is ready."
    exit 0
  fi
done
echo "Open WebUI did not start on port $PORT. Read: sprite-env services logs http --no-tail" >&2
exit 1
