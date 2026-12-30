#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-1.4.316}"
PORT=8080
WORK="$HOME/work"
DATA="$HOME/.orca-data"

PUBLIC_URL="${PUBLIC_URL:-$(sprite-env services get http 2>/dev/null | jq -r '(.args // .service.process.argv)[] | select(startswith("wss://")) | sub("^wss:"; "https:")' 2>/dev/null || true)}"
: "${PUBLIC_URL:?Pass PUBLIC_URL, the address from fly sprites url}"
PUBLIC_URL="${PUBLIC_URL%/}"
WSS="wss://${PUBLIC_URL#https://}"

ARCH="$(dpkg --print-architecture)"
case "$ARCH" in
  amd64) MANIFEST=latest-linux.yml; SHA512=rxMziAghAO9rwsMc7VMXLZsIHskHNGUeHWz3U7mYEriP/M+1lLHxazbfgIyY0ayEoL9CSW7f21symS5IyR7I4A== ;;
  arm64) MANIFEST=latest-linux-arm64.yml; SHA512=+u5c5OsCPbmHL2kc2ssWxq1I/CAJUVhXDk5ctZwIZFHVrrJb9lx4/J2C29K+wRUrhUKK08+AGLCzjE9JFHMjbA== ;;
  *) echo "Unsupported CPU: $ARCH" >&2; exit 1 ;;
esac
DEB="orca-ide_${VERSION}_$ARCH.deb"
BASE="https://github.com/stablyai/orca/releases/download/v$VERSION"
# A VERSION other than the default has no pinned checksum here: take it from the release's update manifest.
if [ "$VERSION" != 1.4.316 ]; then
  SHA512="$(curl -fsSL "$BASE/$MANIFEST" \
    | awk -v f="$DEB" '$2 == "url:" { hit = ($3 == f) } hit && $1 == "sha512:" { print $2; exit }')"
fi

# The desktop package, not the server-only tarball: only the package has the browser client.
# apt also installs what Orca's browser panes need on a server: GTK, X11 and Xvfb.
if [ "$(dpkg-query -W -f='${Status} ${Version}' orca-ide 2>/dev/null || true)" != "install ok installed $VERSION" ]; then
  TMP="$(mktemp -d)"
  trap 'rm -rf "$TMP"' EXIT
  curl -fsSL -o "$TMP/$DEB" "$BASE/$DEB"
  [ -n "$SHA512" ] && [ "$(openssl dgst -sha512 -binary "$TMP/$DEB" | base64 -w0)" = "$SHA512" ] \
    || { echo "$DEB does not match its SHA-512." >&2; exit 1; }
  chmod 644 "$TMP/$DEB"; chmod 755 "$TMP"
  sudo env DEBIAN_FRONTEND=noninteractive dpkg --configure -a >/dev/null
  sudo env DEBIAN_FRONTEND=noninteractive apt-get update -qq >/dev/null
  sudo env DEBIAN_FRONTEND=noninteractive apt-get install -y -qq "$TMP/$DEB" >/dev/null
fi

# Every orca-ide command on this Sprite, the service's and yours, uses the same profile.
mkdir -p "$HOME/.local/bin" "$WORK" "$DATA"
chmod 700 "$DATA"
cat > "$HOME/.local/bin/orca-ide" <<EOF
#!/bin/sh
export ORCA_USER_DATA_PATH="$DATA"
exec /usr/bin/orca-ide "\$@"
EOF
chmod 755 "$HOME/.local/bin/orca-ide"

STARTED="$(date +%s)"
# --supervise keeps terminals alive across server restarts and keeps pairing links out of the log.
sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$WORK" --cmd "$HOME/.local/bin/orca-ide" \
  --args "serve,--supervise,--port,$PORT,--bind,127.0.0.1,--pairing-address,$WSS" >/dev/null
rm -f "$DATA/serve-supervisor-brake.json"
sleep 2
sprite-env services restart http >/dev/null

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 120); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/web-index.html"; then
    echo "Orca $VERSION is ready. To make a pairing link, run: orca-ide pair --address $WSS"
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "Orca $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "Orca did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
