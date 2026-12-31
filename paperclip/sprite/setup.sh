#!/usr/bin/env bash
set -euo pipefail
shopt -s nullglob

IMAGE_VERSION=2026.1221.0-2
VERSION="${VERSION:-$IMAGE_VERSION}"
IMAGE_SHA256=66a8878acf8d9a44ebbf5bc77ac28a311c666e5db0124fce3438e184f2572b8e
IMAGES=https://fly-template-images.t3.tigrisfiles.io/images
PORT=3100
DATA="$HOME/.paperclip"
INSTANCE="$DATA/instances/default"
SETTINGS="$HOME/.config/paperclip-sprite/settings.env"
OPENCODE="$HOME/.local/bin/opencode"
BUNDLE="$HOME/.bundle"
NEW="$BUNDLE/versions/$VERSION"
APP="$NEW/app"
RUNNING="bin/paperclipai'? onboard|@embedded-postgres/.*/bin/postgres"

install_app() {
  rm -rf "$APP.new"
  mkdir -p "$APP.new"
  # npm ignores Paperclip's own overrides, and then its agents are too old for their default models: https://github.com/paperclipai/paperclip/blob/f5ed6c430eaae358e0312eaaebfc5c9ea036c9d7/package.json#L131
  cat > "$APP.new/package.json" <<'JSON'
{
  "private": true,
  "allowScripts": { "@embedded-postgres/linux-x64": true, "@paperclipai/server": true, "opencode-ai": true },
  "overrides": {
    "@agentclientprotocol/claude-agent-acp@0.73.0": { "@anthropic-ai/claude-agent-sdk": "0.3.328" },
    "@agentclientprotocol/codex-acp@1.6.2": { "@openai/codex": "0.177.4" }
  }
}
JSON
  npm install --prefix "$APP.new" --legacy-peer-deps --no-fund --no-audit --loglevel=error \
    "paperclipai@${VERSION%-[0-9]}" || return 1
  stop
  ! mountpoint -q "$APP" || sudo umount -R "$APP" || return 1
  rm -rf "$APP" "$NEW"/app.sqfs* "$NEW/packages"
  mv "$APP.new" "$APP"
}

stop() {
  local signal dir
  # The service manager starts the app again when it ends, so first move away what the service starts.
  for dir in "$HOME"/.local/lib/paperclip-*[0-9]; do
    rm -rf "$BUNDLE/versions/npm/app"
    mv "$dir" "$BUNDLE/versions/npm/app"
  done
  [ ! -L "$BUNDLE/current" ] || mv -T "$BUNDLE/current" "$BUNDLE/stopped"
  pkill -f "${RUNNING%%|*}" || true
  for signal in 0 INT KILL; do
    pkill -"$signal" -f "$RUNNING" || break
    for _ in $(seq 50); do
      pgrep -f "$RUNNING" >/dev/null || break
      sleep 0.2
    done
  done
  sprite-env services delete http >/dev/null 2>&1 || true
}

if [ "${1:-}" = install ]; then
  install_app
  exit
fi

fetch_image() {
  local url="$IMAGES/paperclip/$IMAGE_VERSION/x86_64/app.sqfs" file="$NEW/app.sqfs.part" size part i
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

fetch_package() {
  local dir=$1 url=$2 sum=$3 file
  file=$(mktemp)
  curl -fsS --connect-timeout 10 --speed-limit 500000 --speed-time 20 -o "$file" "$url" &&
    echo "$sum  $file" | sha256sum -c --status &&
    tar xzf "$file" -C "$NEW/packages/$dir" --strip-components=1 && rm "$file"
}

fetch_packages() {
  local dir url sum pid pids=()
  while read -r dir url sum; do
    fetch_package "$dir" "$url" "$sum" &
    pids+=($!)
  done < <(grep https:// "$APP/launch-packages.txt" | grep "$@")
  for pid in "${pids[@]}"; do wait "$pid" || return 1; done
}

# Paperclip doesn't start without @cursor/sdk, so it comes first.
use_image() {
  if [ ! -f "$NEW/app.sqfs" ]; then
    [ "$VERSION" = "$IMAGE_VERSION" ] && fetch_image || return 1
  fi
  bash "$BUNDLE/mount.sh" "$NEW" || return 1
  [ ! -f "$NEW/packages/ready" ] || return 0
  fetch_packages @cursor/ || return 1
  {
    fetch_packages -v @cursor/ & others=$!
    rm -rf "$APP/node_modules/@paperclipai/server/provider-assets"/*
    "$APP/node/bin/node" "$APP/node_modules/@paperclipai/server/scripts/install-copilot-assets.mjs" >/dev/null &&
      wait "$others" && touch "$NEW/packages/ready"
  } &
  packages=$!
}

install_without_image() {
  packages=
  echo "The prebuilt image isn't available, so this installs Paperclip from npm. That takes longer."
  install_app
}

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

start() {
  local run="'$BUNDLE/current/app/node_modules/.bin/paperclipai'"
  [ ! -f "$BUNDLE/versions/$1/app.sqfs" ] || run="'$BUNDLE/current/app/node/bin/node' $run"
  ln -sfn "versions/$1" "$BUNDLE/current"
  mkdir -p "$(dirname "$OPENCODE")"
  [[ "$(readlink "$OPENCODE")" != "$HOME/.local/lib/paperclip-"* ]] || rm "$OPENCODE"
  command -v opencode >/dev/null || ln -s "$BUNDLE/current/app/node_modules/.bin/opencode" "$OPENCODE" 2>/dev/null || true
  STARTED="$(date +%s)"
  sprite-env services create http --http-port "$PORT" --dir "$DATA" --duration 1s --cmd /bin/bash \
    --args "-c,bash '$BUNDLE/mount.sh' '$BUNDLE/current'; set -a; . '$SETTINGS'; set +a; exec $run onboard --yes --bind lan"
  sleep 2
  sprite-env services restart http
  echo "Waiting for Paperclip to start. This can take up to 5 minutes. Don't stop this command."
  local end=$((SECONDS + 300))
  while [ "$SECONDS" -lt "$end" ]; do
    sleep 1
    if new_process && curl -fs -m 2 -o /dev/null "http://127.0.0.1:$PORT/api/health"; then return; fi
  done
  return 1
}

launch() {
  start "$VERSION" && wait $packages && return
  [ -f "$NEW/app.sqfs" ] || return 1
  install_without_image && start "$VERSION"
}

restore_data() {
  rm -rf "$BUNDLE/failed"
  [ ! -d "$INSTANCE/db" ] || mv "$INSTANCE/db" "$BUNDLE/failed"
  [ ! -f "$BUNDLE/before/config.json" ] || mv "$BUNDLE/before/config.json" "$INSTANCE/"
  mv "$BUNDLE/before/db" "$INSTANCE/db"
  rm -rf "$BUNDLE/failed"
}

update() {
  local dir
  rm -rf "$BUNDLE/before"
  mkdir "$BUNDLE/before"
  if ! cp -a "$INSTANCE/db" "$INSTANCE/config.json" "$BUNDLE/before/"; then
    rm -rf "$BUNDLE/before"
    start "$old"
    return 1
  fi
  if ! start "$VERSION"; then
    stop
    restore_data
    start "$old" && echo "The version from before the update runs again, with its data." >&2
    return 1
  fi
  rm -rf "$BUNDLE/before"
  for dir in "$BUNDLE"/versions/*; do
    [ "$dir" != "$NEW" ] || continue
    ! mountpoint -q "$dir/app" || sudo umount -R "$dir/app" || continue
    rm -rf "$dir"
  done
}

for dir in "$HOME"/.local/lib/paperclip-*[0-9]; do
  mkdir -p "$BUNDLE/versions/npm"
  ln -sfn "$dir" "$BUNDLE/versions/npm/app"
  ln -sfn versions/npm "$BUNDLE/current"
done
old=$(readlink "$BUNDLE/current" || readlink "$BUNDLE/stopped" || true)
old=${old#versions/}
if [ -f "$SETTINGS" ] && [ "$old" != "$VERSION" ]; then
  sprite-env checkpoint create --comment "Before Paperclip $VERSION" >/dev/null
fi

mkdir -p "$APP" "$DATA" "$(dirname "$SETTINGS")"
cat > "$BUNDLE/mount.sh" <<'SH'
set -e
cd "$1"
[ -f app.sqfs ] || exit 0
mountpoint -q app || sudo mount -o ro,nodev,nosuid app.sqfs app
while read -r dir _; do
  mkdir -p "packages/$dir"
  mountpoint -q "app/$dir" || sudo mount --bind "packages/$dir" "app/$dir"
done < app/launch-packages.txt
SH
packages=
if [ -f "$NEW/app.sqfs" ] || [ ! -x "$APP/node_modules/.bin/paperclipai" ]; then
  use_image || install_without_image
fi

if [ ! -f "$SETTINGS" ]; then
  : "${PUBLIC_URL:?Pass PUBLIC_URL, the address from fly sprites url}"
  (umask 077; {
    [ -z "${ANTHROPIC_API_KEY:-}" ] || declare -p ANTHROPIC_API_KEY
    [ -z "${OPENAI_API_KEY:-}" ] || declare -p OPENAI_API_KEY
    echo "PAPERCLIP_DEPLOYMENT_MODE=authenticated"
    echo "PAPERCLIP_PUBLIC_URL=$PUBLIC_URL"
    echo "BETTER_AUTH_SECRET=$(openssl rand -hex 32)"
  } > "$SETTINGS")
fi

next=launch
if [ -n "$old" ] && [ "$old" != "$VERSION" ]; then
  next=update
  wait $packages || install_without_image
fi
stop
[ -d "$INSTANCE/db" ] || [ ! -d "$BUNDLE/before/db" ] || restore_data
if ! "$next"; then
  if [ -n "$PID" ] && ! new_process; then
    echo "Paperclip $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
    exit 1
  fi
  echo "Paperclip $VERSION did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
  exit 1
fi
echo "Paperclip $VERSION is ready."
