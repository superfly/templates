#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-1.16.0}"
SURREAL_VERSION="${SURREAL_VERSION:-2.7.0}"
PORT=8502
APP="$HOME/open-notebook"
SURREAL="$HOME/.local/bin/surreal"

command -v ffmpeg >/dev/null || { sudo apt-get update -qq && sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq ffmpeg >/dev/null; }

if [ "$("$SURREAL" version 2>/dev/null | cut -d' ' -f1)" != "$SURREAL_VERSION" ]; then
  mkdir -p "$HOME/.local/bin"
  curl -fsSL "https://download.surrealdb.com/v$SURREAL_VERSION/surreal-v$SURREAL_VERSION.linux-amd64.tgz" | tar -xz -C "$HOME/.local/bin" surreal
fi

if [ -d "$APP/.git" ]; then
  git -C "$APP" fetch --quiet --depth 1 origin tag "v$VERSION"
  git -C "$APP" checkout --quiet "v$VERSION"
else
  git clone --quiet --depth 1 --branch "v$VERSION" https://github.com/lfnovo/open-notebook.git "$APP"
fi

if [ ! -f "$APP/.env" ]; then
  : "${OPEN_NOTEBOOK_PASSWORD:?Pass OPEN_NOTEBOOK_PASSWORD, the password for the site}"
  (umask 077; {
    declare -p OPEN_NOTEBOOK_PASSWORD | sed 's/^declare -x //; s/^declare -- //'
    echo "OPEN_NOTEBOOK_ENCRYPTION_KEY=$(openssl rand -hex 32)"
    echo "SURREAL_PASSWORD=$(openssl rand -hex 24)"
    echo "SURREAL_URL=ws://127.0.0.1:8000/rpc"
    echo "SURREAL_USER=root"
    echo "SURREAL_NAMESPACE=open_notebook"
    echo "SURREAL_DATABASE=open_notebook"
  } > "$APP/.env")
fi

(cd "$APP" && uv sync --quiet --frozen --no-dev --managed-python --python 3.12)
(cd "$APP/frontend" && npm ci --silent --no-audit --no-fund && npm run build --silent >/dev/null)
rm -rf "$APP/frontend/.next/standalone/.next/static" "$APP/frontend/.next/standalone/public"
cp -R "$APP/frontend/.next/static" "$APP/frontend/.next/standalone/.next/static"
cp -R "$APP/frontend/public" "$APP/frontend/.next/standalone/public"

run() { echo "set -a; . '$APP/.env'; set +a; exec $1"; }
STARTED="$(date +%s)"
for svc in http worker api surrealdb; do sprite-env services delete "$svc" >/dev/null 2>&1 || true; done
sprite-env services create surrealdb --dir "$APP" --cmd /bin/bash --no-stream \
  --args "-c,$(run "'$SURREAL' start --log info --bind 127.0.0.1:8000 --user root --pass \"\$SURREAL_PASSWORD\" rocksdb:'$APP/data/surrealdb'")" >/dev/null
sprite-env services create api --needs surrealdb --dir "$APP" --cmd /bin/bash --no-stream \
  --args "-c,$(run "'$APP/.venv/bin/uvicorn' api.main:app --host 127.0.0.1 --port 5055")" >/dev/null
sprite-env services create worker --needs surrealdb --dir "$APP" --cmd /bin/bash --no-stream \
  --args "-c,$(run "'$APP/.venv/bin/surreal-commands-worker' --import-modules commands --max-tasks 5")" >/dev/null
sprite-env services create http --http-port "$PORT" --needs api --dir "$APP/frontend/.next/standalone" --cmd /bin/bash --no-stream \
  --args "-c,PORT=$PORT HOSTNAME=127.0.0.1 exec node server.js" >/dev/null
sleep 2
for svc in surrealdb api worker http; do sprite-env services restart "$svc" >/dev/null; done

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 300); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/"; then
    echo "Open Notebook $VERSION is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "Open Notebook $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "Open Notebook did not start on port $PORT. Read the logs in /.sprite/logs/services/" >&2
exit 1
