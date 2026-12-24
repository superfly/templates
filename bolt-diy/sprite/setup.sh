#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-1.0.3}"
PORT=5173
ROOT="$HOME/bolt-diy"
APP="$ROOT/app-$VERSION"

PUBLIC_URL="${PUBLIC_URL:-$(sed -n 's|^__VITE_ADDITIONAL_SERVER_ALLOWED_HOSTS=\([^,]*\),.*|https://\1|p' "$ROOT/settings.env" 2>/dev/null || true)}"
: "${PUBLIC_URL:?Pass PUBLIC_URL, the address from fly sprites url}"
HOST="${PUBLIC_URL#https://}"
HOST="${HOST%%/*}"

if [ ! -f "$APP/.installed" ]; then
  rm -rf "$APP"
  mkdir -p "$ROOT"
  git clone -q --depth 1 --branch "v$VERSION" https://github.com/stackblitz-labs/bolt.diy.git "$APP"
  (cd "$APP" \
    && HUSKY=0 CI=true npx --yes pnpm@9.15.9 install --frozen-lockfile \
    && NODE_OPTIONS=--max-old-space-size=4096 npx --yes pnpm@9.15.9 run build)
  touch "$APP/.installed"
fi

cat > "$ROOT/settings.env" <<ENV
NODE_ENV=production
WRANGLER_SEND_METRICS=false
__VITE_ADDITIONAL_SERVER_ALLOWED_HOSTS=$HOST,relay.sprites.dev
ENV

sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$APP" --cmd /bin/bash \
  --args "-c,set -a; . '$ROOT/settings.env'; exec npx --yes pnpm@9.15.9 exec vite preview --host 127.0.0.1 --port $PORT --strictPort"
sprite-env services restart http

for _ in $(seq 120); do
  sleep 1
  if curl -fs -o /dev/null "http://127.0.0.1:$PORT/"; then
    echo "bolt.diy $VERSION is ready."
    exit 0
  fi
done
echo "bolt.diy did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
