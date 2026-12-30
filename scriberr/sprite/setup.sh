#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-1.2.0}"
PORT=8080
APP="$HOME/scriberr"
BIN="$HOME/.local/bin"

PUBLIC_URL="${PUBLIC_URL:-$(cat "$APP/public-url" 2>/dev/null || sprite-env services get http 2>/dev/null | jq -r '.env.ALLOWED_ORIGINS // empty' 2>/dev/null || true)}"
: "${PUBLIC_URL:?Pass PUBLIC_URL, the address from fly sprites url}"

command -v ffmpeg >/dev/null || {
  sudo apt-get update -qq
  sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq ffmpeg >/dev/null
}
command -v uv >/dev/null || [ -x "$BIN/uv" ] || curl -LsSf https://astral.sh/uv/install.sh | env UV_INSTALL_DIR="$BIN" UV_NO_MODIFY_PATH=1 sh >/dev/null

mkdir -p "$APP/data"
printf '%s\n' "$PUBLIC_URL" > "$APP/public-url"
if [ "$("$APP/scriberr" --version 2>/dev/null | grep -o '[0-9][0-9.]*' | head -1)" != "$VERSION" ]; then
  TMP=$(mktemp -d)
  curl -fsSL "https://github.com/rishikanthc/Scriberr/releases/download/v$VERSION/Scriberr_Linux_$(uname -m).tar.gz" | tar xz -C "$TMP"
  mv "$TMP/scriberr" "$APP/scriberr"
  rm -rf "$TMP"
fi

STARTED="$(date +%s)"
sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$APP" \
  --env "PATH=$BIN:$PATH,PORT=$PORT,APP_ENV=production,ALLOWED_ORIGINS=$PUBLIC_URL,UV_PYTHON=3.12" \
  --cmd "$APP/scriberr" --no-stream >/dev/null
sleep 2
sprite-env services restart http >/dev/null

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

echo "Scriberr installs its speech models before it opens. The first start takes about 19 minutes."
for _ in $(seq 1800); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/health"; then
    echo "Scriberr $VERSION is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "Scriberr $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "Scriberr did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
