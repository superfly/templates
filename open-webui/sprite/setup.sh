#!/usr/bin/env bash
set -euo pipefail
shopt -s nullglob

VERSION="${VERSION:-0.14.3}"
PORT=8080
DATA="$HOME/open-webui-data"
BUNDLE="$HOME/.bundle"
NEW="$BUNDLE/versions/$VERSION"
APP="$NEW/app"

install_app() {
  mkdir -p "$APP"
  UV_TOOL_DIR="$APP/tools" UV_TOOL_BIN_DIR="$APP/bin" UV_PYTHON_INSTALL_DIR="$APP/python" \
    uv tool install --quiet --force --managed-python --python 3.12 --torch-backend cpu "open-webui==${VERSION%-*}"
  HF_HUB_DISABLE_PROGRESS_BARS=1 HF_HUB_VERBOSITY=error "$APP/tools/open-webui/bin/python" - "$APP/model" <<'PY'
import sys
from huggingface_hub import snapshot_download

snapshot_download(
    "sentence-transformers/all-MiniLM-L6-v2",
    revision="1110a243fdf4706b3f48f1d95db1a4f5529b4d41",
    ignore_patterns=["onnx/*", "openvino/*", "*_model.*"],
    local_dir=sys.argv[1],
)
PY
}

if [ "${1:-}" = install ]; then
  install_app
  exit
fi

use_image() {
  [ -f "$APP/launch-packages.txt" ] || return 1
  [ ! -d "$NEW/packages" ] || return 0
  rm -rf "$NEW/packages.part"
  uv pip install --quiet --python "$APP/tools/open-webui/bin/python" --target "$NEW/packages.part" --no-deps \
    --requirements "$APP/launch-packages.txt" && mv "$NEW/packages.part" "$NEW/packages"
}

stop() {
  # The service manager starts the app again when it ends, so first move away what the service starts.
  [ ! -L "$BUNDLE/current" ] || mv -T "$BUNDLE/current" "$BUNDLE/stopped"
  rm -f "$HOME/.local/bin/open-webui"
  pkill -f "bin/open-webui'? serve" || true
  for _ in $(seq 30); do
    pgrep -f "bin/open-webui'? serve" >/dev/null || break
    sleep 1
  done
  pkill -KILL -f "bin/open-webui'? serve" || true
  sprite-env services delete http >/dev/null 2>&1 || true
}

start() {
  ln -sfn "versions/$1" "$BUNDLE/current"
  sprite-env services create http --http-port "$PORT" --dir "$DATA" --duration 1s --cmd /bin/bash \
    --args "-c,set -a; . '$DATA/settings.env'; STATIC_DIR='$BUNDLE/static'; PYTHONPATH='$BUNDLE/current/packages'; exec '$BUNDLE/current/app/bin/open-webui' serve --host 127.0.0.1 --port $PORT"
  echo "Waiting for Open WebUI to start. This can take up to 5 minutes. Don't stop this command."
  local end=$((SECONDS + 300))
  while [ "$SECONDS" -lt "$end" ]; do
    sleep 1
    if curl -fs -m 2 -o /dev/null "http://127.0.0.1:$PORT/ready"; then return; fi
  done
  return 1
}

restore_data() {
  local file
  for file in "$BUNDLE"/before/vector_db* "$BUNDLE"/before/webui.db-* "$BUNDLE/before/webui.db"; do
    rm -rf "$DATA/${file##*/}"
    mv "$file" "$DATA/"
  done
}

update() {
  local dir
  rm -rf "$BUNDLE/before"
  mkdir "$BUNDLE/before"
  if ! cp -a "$DATA"/webui.db* "$DATA"/vector_db* "$BUNDLE/before/"; then
    rm -rf "$BUNDLE/before"
    start "$old"
    return 1
  fi
  if ! start "$VERSION"; then
    stop
    rm -f "$DATA"/webui.db*
    restore_data
    start "$old" && echo "The version from before the update runs again, with its data." >&2
    return 1
  fi
  rm -rf "$BUNDLE/before"
  for dir in "$BUNDLE"/versions/*; do
    [ "$dir" != "$NEW" ] || continue
    rm -rf "$dir"
    [ "${dir##*/}" != pypi ] || uv tool uninstall open-webui >/dev/null 2>&1 || true
  done
}

if [ -L "$HOME/.local/bin/open-webui" ]; then
  mkdir -p "$BUNDLE/versions/pypi/app/bin"
  cp -P "$HOME/.local/bin/open-webui" "$BUNDLE/versions/pypi/app/bin/"
  ln -sfn versions/pypi "$BUNDLE/current"
fi
old=$(readlink "$BUNDLE/current" || readlink "$BUNDLE/stopped" || true)
old=${old#versions/}
if [ -f "$DATA/settings.env" ] && [ "$old" != "$VERSION" ]; then
  sprite-env checkpoint create --comment "Before Open WebUI $VERSION" >/dev/null
fi

mkdir -p "$NEW" "$BUNDLE/static"
use_image || install_app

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
    echo "RAG_EMBEDDING_MODEL=$BUNDLE/current/app/model"
    echo "RAG_EMBEDDING_MODEL_AUTO_UPDATE=false"
  } > "$DATA/settings.env")
fi

stop
[ -f "$DATA/webui.db" ] || [ ! -f "$BUNDLE/before/webui.db" ] || restore_data
if [ -z "$old" ] || [ "$old" = "$VERSION" ]; then next="start $VERSION"; else next=update; fi
if ! $next; then
  echo "Open WebUI $VERSION did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
  exit 1
fi
echo "Open WebUI $VERSION is ready."
