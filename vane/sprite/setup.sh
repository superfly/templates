#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-1.12.2}"
NODE_VERSION="${NODE_VERSION:-24.24.0}"
SEARXNG_COMMIT="${SEARXNG_COMMIT:-2396f9f9c5cc870e03c83d8c7f9c668c08f6458b}"
PORT=3000
SEARXNG_PORT=8080
ROOT="$HOME/vane"
SRC="$ROOT/src-$VERSION"
APP="$ROOT/app-$VERSION"
SEARX="$ROOT/searxng"
NODE="$ROOT/node-$NODE_VERSION"
export PLAYWRIGHT_HOST_PLATFORM_OVERRIDE=ubuntu24.04-x64

mkdir -p "$ROOT/data" "$ROOT/uploads"

if ! command -v xsltproc >/dev/null || ! dpkg -s python3-venv >/dev/null 2>&1; then
  sudo apt-get update -qq
  sudo apt-get install -y -qq python3-venv python3-dev build-essential libxslt-dev zlib1g-dev libffi-dev libssl-dev xsltproc >/dev/null
fi

if [ ! -x "$NODE/bin/node" ]; then
  rm -rf "$NODE.new"
  mkdir -p "$NODE.new"
  curl -fsSL "https://nodejs.org/dist/v$NODE_VERSION/node-v$NODE_VERSION-linux-x64.tar.xz" | tar -xJ -C "$NODE.new" --strip-components=1
  mv "$NODE.new" "$NODE"
fi
export PATH="$NODE/bin:$PATH"

if [ ! -f "$APP/.installed" ]; then
  if [ ! -f "$SRC/.next/standalone/server.js" ]; then
    rm -rf "$SRC"
    git clone -q --depth 1 --branch "v$VERSION" https://github.com/ItzCrazyKns/Vane.git "$SRC"
    (cd "$SRC" && npx --yes yarn@1.22.22 install --frozen-lockfile --network-timeout 600000)
    for try in 1 2 3; do
      (cd "$SRC" && npx --yes yarn@1.22.22 build) && break
      if [ "$try" = 3 ]; then
        echo "Vane's build failed 3 times. The build needs fonts.googleapis.com to answer: run the script again later." >&2
        exit 1
      fi
      echo "Vane's build failed. Trying again in 20 seconds." >&2
      sleep 20
    done
  fi
  rm -rf "$APP"
  cp -r "$SRC/.next/standalone" "$APP"
  mkdir -p "$APP/public/_next"
  cp -r "$SRC/public/." "$APP/public/"
  cp -r "$SRC/.next/static" "$APP/public/_next/static"
  cp -r "$SRC/drizzle" "$APP/drizzle"
  for m in playwright playwright-core; do
    rm -rf "$APP/node_modules/$m"
    cp -r "$SRC/node_modules/$m" "$APP/node_modules/$m"
  done
  rm -rf "$APP/data" "$APP/uploads"
  ln -s "$ROOT/data" "$APP/data"
  ln -s "$ROOT/uploads" "$APP/uploads"
  sudo PLAYWRIGHT_HOST_PLATFORM_OVERRIDE="$PLAYWRIGHT_HOST_PLATFORM_OVERRIDE" "$(command -v node)" "$APP/node_modules/playwright/cli.js" install-deps chromium >/dev/null
  node "$APP/node_modules/playwright/cli.js" install --only-shell chromium
  touch "$APP/.installed"
  rm -rf "$SRC"
fi

if [ "$(git -C "$SEARX/src" rev-parse HEAD 2>/dev/null)" != "$SEARXNG_COMMIT" ]; then
  rm -rf "$SEARX"
  git clone -q https://github.com/searxng/searxng.git "$SEARX/src"
  git -C "$SEARX/src" checkout -q "$SEARXNG_COMMIT"
  python3 -m venv "$SEARX/venv"
  "$SEARX/venv/bin/pip" install -q --upgrade pip setuptools wheel pyyaml msgspec typing_extensions
  (cd "$SEARX/src" && "$SEARX/venv/bin/pip" install -q --use-pep517 --no-build-isolation -e .)
  curl -fsSL "https://raw.githubusercontent.com/ItzCrazyKns/Vane/v$VERSION/searxng/settings.yml" -o "$SEARX/settings.yml"
  curl -fsSL "https://raw.githubusercontent.com/ItzCrazyKns/Vane/v$VERSION/searxng/limiter.toml" -o "$SEARX/limiter.toml"
fi
[ -f "$ROOT/searxng.secret" ] || (umask 077; openssl rand -hex 32 > "$ROOT/searxng.secret")

STARTED="$(date +%s)"
sprite-env services delete searxng >/dev/null 2>&1 || true
sprite-env services create searxng --dir "$SEARX/src" --cmd /bin/bash \
  --args "-c,SEARXNG_SETTINGS_PATH='$SEARX/settings.yml' SEARXNG_SECRET=\$(cat '$ROOT/searxng.secret') FLASK_APP=searx/webapp.py exec '$SEARX/venv/bin/python' -m flask run --host=127.0.0.1 --port=$SEARXNG_PORT"
sleep 2
sprite-env services restart searxng

sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$APP" --cmd /bin/bash \
  --args "-c,PLAYWRIGHT_HOST_PLATFORM_OVERRIDE=$PLAYWRIGHT_HOST_PLATFORM_OVERRIDE SEARXNG_API_URL=http://127.0.0.1:$SEARXNG_PORT HOSTNAME=127.0.0.1 PORT=$PORT exec '$NODE/bin/node' server.js"
sleep 2
sprite-env services restart http

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 120); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/" && curl -fs -o /dev/null "http://127.0.0.1:$SEARXNG_PORT/"; then
    echo "Vane $VERSION is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "Vane $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "Vane did not start. Read: /.sprite/logs/services/http.log and /.sprite/logs/services/searxng.log" >&2
exit 1
