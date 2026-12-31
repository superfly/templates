#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-0.108.1}"
PORT=8080
DATA="$HOME/trilium-data"
APP="$HOME/trilium/$VERSION"

case "$(uname -m)" in
  x86_64) ARCH=x64; DEFAULT_SHA256=276dc60b0fad5a3c2b06de567c70f604c126191f0148232880d91c61fc3e01cd ;;
  aarch64) ARCH=arm64; DEFAULT_SHA256=d28232d2bbc22e5e4df8c64b7a4e61005120d838a82565676159f09940c30e38 ;;
  *) echo "Unsupported CPU: $(uname -m)" >&2; exit 1 ;;
esac
if [ "$VERSION" = 0.108.1 ]; then SHA256="${SHA256:-$DEFAULT_SHA256}"; fi
: "${SHA256:?Pass SHA256, the checksum of the Server tarball of this release for this CPU}"

if [ ! -x "$APP/node/bin/node" ]; then
  TMP="$(mktemp -d)"
  trap 'rm -rf "$TMP"' EXIT
  FILE="TriliumNotes-Server-v$VERSION-linux-$ARCH.tar.xz"
  curl -fsSL -o "$TMP/$FILE" "https://github.com/TriliumNext/Trilium/releases/download/v$VERSION/$FILE"
  echo "$SHA256  $TMP/$FILE" | sha256sum -c --quiet -
  mkdir -p "$APP"
  tar -xJf "$TMP/$FILE" -C "$APP" --strip-components=1
fi

mkdir -p "$DATA"
chmod 700 "$DATA"
STARTED="$(date +%s)"
sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$APP" --cmd /usr/bin/env \
  --args "TRILIUM_DATA_DIR=$DATA,TRILIUM_NETWORK_HOST=127.0.0.1,TRILIUM_NETWORK_PORT=$PORT,$APP/node/bin/node,$APP/main.mjs"
sleep 2
sprite-env services restart http

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 120); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/api/health-check"; then
    echo "Trilium $VERSION is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "Trilium $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "Trilium did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
