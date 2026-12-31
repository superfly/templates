#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-26.11.3}"
PORT=5230
DATA="$HOME/memos-data"
BIN="$HOME/.local/bin/memos"

case "$(uname -m)" in
  x86_64) ARCH=amd64 ;;
  aarch64) ARCH=arm64 ;;
  *) echo "Unsupported CPU: $(uname -m)" >&2; exit 1 ;;
esac

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
BASE="https://github.com/usememos/memos/releases/download/$VERSION"
FILE="memos_${VERSION}_linux_${ARCH}.tar.gz"
curl -fsSL -o "$TMP/$FILE" "$BASE/$FILE"
curl -fsSL -o "$TMP/checksums.txt" "$BASE/checksums.txt"
(cd "$TMP" && grep " $FILE\$" checksums.txt | sha256sum -c --quiet -)
tar -xzf "$TMP/$FILE" -C "$TMP" memos
mkdir -p "$(dirname "$BIN")" "$DATA"
install -m 755 "$TMP/memos" "$BIN"

if [ ! -f "$DATA/settings.env" ]; then
  : "${PUBLIC_URL:?Pass PUBLIC_URL, the address from fly sprites url}"
  (umask 077; {
    echo "MEMOS_INSTANCE_URL=$PUBLIC_URL"
    echo "MEMOS_DATA=$DATA"
    echo "MEMOS_PORT=$PORT"
    echo "MEMOS_ADDR=127.0.0.1"
  } > "$DATA/settings.env")
fi

STARTED="$(date +%s)"
sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$DATA" --cmd /bin/bash \
  --args "-c,set -a; . '$DATA/settings.env'; exec '$BIN'"
sleep 2
sprite-env services restart http

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 120); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/healthz"; then
    echo "Memos $VERSION is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "Memos $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "Memos did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
