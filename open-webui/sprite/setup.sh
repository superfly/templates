#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-0.14.3}"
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

STARTED="$(date +%s)"
sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$DATA" --cmd /bin/bash \
  --args "-c,set -a; . '$DATA/settings.env'; exec '$HOME/.local/bin/open-webui' serve --host 127.0.0.1 --port $PORT"
sleep 2
sprite-env services restart http

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 300); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/ready"; then
    echo "Open WebUI $VERSION is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "Open WebUI $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "Open WebUI did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
