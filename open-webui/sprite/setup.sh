#!/usr/bin/env bash
set -euo pipefail
shopt -s nullglob

IMAGE_VERSION=0.14.3
VERSION="${VERSION:-$IMAGE_VERSION}"
IMAGE_SHA256=e35c6cac813fa0fa1e5653f497b95ddd198366307439da7256abb196cfb94582
IMAGES=https://fly-template-images.t3.tigrisfiles.io/images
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

fetch_image() {
  local url="$IMAGES/open-webui/$IMAGE_VERSION/x86_64/app.sqfs" file="$NEW/app.sqfs.part" size part i
  size=$(curl -fsSI --connect-timeout 10 --max-time 20 "$url" | awk 'tolower($1) == "content-length:" {print $2 + 0}') || return 1
  part=$((size / 8 + 1))
  rm -f "$file"
  for i in 0 1 2 3 4 5 6 7; do
    curl -fsS --connect-timeout 10 --speed-limit 500000 --speed-time 20 \
      -r "$((i * part))-$(((i + 1) * part - 1))" "$url" |
      dd of="$file" bs=1M iflag=fullblock oflag=seek_bytes seek="$((i * part))" conv=notrunc status=none &
  done
  wait
  echo "$IMAGE_SHA256  $file" | sha256sum -c --status && mv "$file" "$NEW/app.sqfs"
}

use_image() {
  [ "$VERSION" = "$IMAGE_VERSION" ] || return 1
  if ! mountpoint -q "$APP"; then
    { [ -f "$NEW/app.sqfs" ] || fetch_image; } && mkdir -p "$APP" && sudo mount -o ro,nodev,nosuid "$NEW/app.sqfs" "$APP" || return 1
  fi
  [ ! -d "$NEW/packages" ] || return 0
  rm -rf "$NEW/packages.part"
  uv pip install --quiet --python "$APP/tools/open-webui/bin/python" --target "$NEW/packages.part" --no-deps \
    --requirements "$APP/launch-packages.txt" && mv "$NEW/packages.part" "$NEW/packages"
}

install_without_image() {
  echo "The prebuilt image isn't available, so this installs Open WebUI. That takes longer."
  ! mountpoint -q "$APP" || sudo umount "$APP"
  rm -rf "$NEW"/app.sqfs* "$NEW"/packages*
  install_app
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

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

start() {
  ln -sfn "versions/$1" "$BUNDLE/current"
  STARTED="$(date +%s)"
  sprite-env services create http --http-port "$PORT" --dir "$DATA" --duration 1s --cmd /bin/bash \
    --args "-c,bash '$BUNDLE/mount.sh'; set -a; . '$DATA/settings.env'; STATIC_DIR='$BUNDLE/static'; PYTHONPATH='$BUNDLE/current/packages'; exec '$BUNDLE/current/app/bin/open-webui' serve --host 127.0.0.1 --port $PORT"
  sleep 2
  sprite-env services restart http
  echo "Waiting for Open WebUI to start. This can take up to 5 minutes. Don't stop this command."
  local end=$((SECONDS + 300))
  while [ "$SECONDS" -lt "$end" ]; do
    sleep 1
    if new_process && curl -fs -m 2 -o /dev/null "http://127.0.0.1:$PORT/ready"; then return; fi
  done
  return 1
}

launch() {
  start "$VERSION" && return
  [ -f "$NEW/app.sqfs" ] || return 1
  stop
  install_without_image && start "$VERSION"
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
    ! mountpoint -q "$dir/app" || sudo umount "$dir/app" || continue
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
cat > "$BUNDLE/mount.sh" <<'SH'
cd "$HOME/.bundle/current"
[ ! -f app.sqfs ] || mountpoint -q app || sudo mount -o ro,nodev,nosuid app.sqfs app
SH
use_image || install_without_image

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
if [ -z "$old" ] || [ "$old" = "$VERSION" ]; then next=launch; else next=update; fi
if ! "$next"; then
  if [ -n "$PID" ] && ! new_process; then
    echo "Open WebUI $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
    exit 1
  fi
  echo "Open WebUI $VERSION did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
  exit 1
fi
echo "Open WebUI $VERSION is ready."
