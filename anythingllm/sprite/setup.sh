#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-1.21.0}"
NODE_VERSION="${NODE_VERSION:-24.24.0}"
PORT=3001
APP="$HOME/anything-llm"
YARN="$HOME/.local/bin/yarn"
NODE="$HOME/.local/lib/node-$NODE_VERSION"

case "$(uname -m)" in
  x86_64) ARCH=x64 ;;
  aarch64) ARCH=arm64 ;;
  *) echo "Unsupported CPU: $(uname -m)" >&2; exit 1 ;;
esac

if [ ! -x "$NODE/bin/node" ]; then
  rm -rf "$NODE.new"
  mkdir -p "$NODE.new"
  curl -fsSL "https://nodejs.org/dist/v$NODE_VERSION/node-v$NODE_VERSION-linux-$ARCH.tar.xz" | tar -xJ -C "$NODE.new" --strip-components=1
  mv "$NODE.new" "$NODE"
fi
export PATH="$NODE/bin:$PATH"
# From AnythingLLM's Dockerfile. Puppeteer's own address for Chrome can take 10 minutes.
export PUPPETEER_DOWNLOAD_BASE_URL=https://storage.googleapis.com/chrome-for-testing-public

CHROME_LIBS=(fonts-liberation libasound2t64 libgbm1 libgtk-3-0t64 libnss3)
if ! dpkg -s "${CHROME_LIBS[@]}" >/dev/null 2>&1; then
  sudo apt-get update -qq
  sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends "${CHROME_LIBS[@]}" >/dev/null
fi

[ -x "$YARN" ] || npm install --global --silent --prefix "$HOME/.local" yarn@1.22.22

if [ -d "$APP/.git" ]; then
  git -C "$APP" fetch --quiet --depth 1 origin tag "v$VERSION"
  git -C "$APP" checkout --quiet "v$VERSION"
else
  git clone --quiet --depth 1 --branch "v$VERSION" https://github.com/Mintplex-Labs/anything-llm.git "$APP"
fi

if [ ! -f "$APP/server/.env" ]; then
  : "${AUTH_TOKEN:?Pass AUTH_TOKEN, the password for the site}"
  (umask 077; {
    echo "SERVER_PORT=$PORT"
    echo "STORAGE_DIR=$APP/server/storage"
    echo "AUTH_TOKEN='$AUTH_TOKEN'"
    echo "JWT_SECRET=$(openssl rand -hex 32)"
    echo "SIG_KEY=$(openssl rand -hex 32)"
    echo "SIG_SALT=$(openssl rand -hex 32)"
    echo "DISABLE_TELEMETRY=true"
  } > "$APP/server/.env")
fi
[ -f "$APP/collector/.env" ] || cp "$APP/collector/.env.example" "$APP/collector/.env"
echo "VITE_API_BASE='/api'" > "$APP/frontend/.env"

(cd "$APP/server" && "$YARN" install --silent --frozen-lockfile)
(cd "$APP/collector" && "$YARN" install --silent --frozen-lockfile)
(cd "$APP/frontend" && "$YARN" install --silent --frozen-lockfile && "$YARN" build >/dev/null)
rm -rf "$APP/server/public"
cp -R "$APP/frontend/dist" "$APP/server/public"
(cd "$APP/server" && npx prisma generate --schema=./prisma/schema.prisma >/dev/null && npx prisma migrate deploy --schema=./prisma/schema.prisma >/dev/null)

STARTED="$(date +%s)"
for svc in http collector; do sprite-env services delete "$svc" >/dev/null 2>&1 || true; done
sprite-env services create collector --dir "$APP/collector" --env "NODE_ENV=production,STORAGE_DIR=$APP/server/storage" --cmd "$NODE/bin/node" --args index.js --no-stream >/dev/null
sprite-env services create http --http-port "$PORT" --needs collector --dir "$APP/server" --env NODE_ENV=production --cmd "$NODE/bin/node" --args index.js --no-stream >/dev/null
sleep 2
for svc in collector http; do sprite-env services restart "$svc" >/dev/null; done

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 300); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/api/ping"; then
    echo "AnythingLLM $VERSION is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "AnythingLLM $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "AnythingLLM did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
