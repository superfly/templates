#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-2026.1221.0}"
PORT=3100
DATA="$HOME/.paperclip"
SETTINGS="$HOME/.config/paperclip-sprite/settings.env"
DEST="$HOME/.local/lib/paperclip-$VERSION"

if [ ! -x "$DEST/bin/paperclipai" ]; then
  rm -rf "$DEST" "$DEST.new"
  npm install --global --prefix "$DEST.new" --legacy-peer-deps --no-fund --no-audit --loglevel=error \
    --allow-scripts=@embedded-postgres/linux-x64,@paperclipai/server,opencode-ai "paperclipai@$VERSION"
  mv "$DEST.new" "$DEST"
fi
mkdir -p "$DATA" "$(dirname "$SETTINGS")"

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

sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$DATA" --cmd /bin/bash \
  --args "-c,set -a; . '$SETTINGS'; exec '$DEST/bin/paperclipai' onboard --yes --bind lan"
sprite-env services restart http

for _ in $(seq 300); do
  sleep 1
  if curl -fs -o /dev/null "http://127.0.0.1:$PORT/api/health"; then
    echo "Paperclip $VERSION is ready."
    exit 0
  fi
done
echo "Paperclip did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
