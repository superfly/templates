#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-0.1.17}"
PORT=8080
WORK="$HOME/work"

case "$(uname -m)" in
  x86_64) ARCH=x64; SHA256=bf4f5fb427ccc44d980f67884252febc8f34f5902ac07734c1cac2b2b33f332e ;;
  aarch64) ARCH=arm64; SHA256=16e3f22dcad0a3263d8c8908961ab085a7ccdfcbc69abd9400f262a7def0f931 ;;
  *) echo "Unsupported CPU: $(uname -m)" >&2; exit 1 ;;
esac
# A VERSION other than the default has no pinned checksum here: take it from the release's SHA256SUMS.
if [ "$VERSION" != 0.1.17 ]; then
  SHA256="$(curl -fsSL "https://github.com/pingdotgg/t3code/releases/download/v$VERSION/SHA256SUMS" \
    | awk -v f="t3-$VERSION-linux-$ARCH.tar.gz" '$2 == f { print $1 }')"
fi

DEST="$HOME/.local/lib/t3-$VERSION"
if [ ! -x "$DEST/t3" ]; then
  TMP="$(mktemp -d)"
  trap 'rm -rf "$TMP"' EXIT
  curl -fsSL -o "$TMP/t3.tar.gz" \
    "https://github.com/pingdotgg/t3code/releases/download/v$VERSION/t3-$VERSION-linux-$ARCH.tar.gz"
  echo "$SHA256  $TMP/t3.tar.gz" | sha256sum -c --quiet
  tar -C "$TMP" -xzf "$TMP/t3.tar.gz"
  mkdir -p "$HOME/.local/lib"
  rm -rf "$DEST"
  mv "$TMP/t3-$VERSION-linux-$ARCH" "$DEST"
fi
mkdir -p "$HOME/.local/bin" "$WORK"
ln -sfn "$DEST/t3" "$HOME/.local/bin/t3"

# Libraries and fonts for the browser that agents and previews use. T3 Code itself runs as this user.
sudo env DEBIAN_FRONTEND=noninteractive "$DEST/t3" browser setup >/dev/null || echo "Skipped the browser setup: run sudo t3 browser setup." >&2

# The data, paired browsers and threads stay in ~/.t3, the default, so `t3` in a console finds them.
STARTED="$(date +%s)"
sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$WORK" --cmd "$DEST/t3" \
  --args "serve,--host,127.0.0.1,--port,$PORT,--no-browser,$WORK" >/dev/null
sleep 2
sprite-env services restart http >/dev/null

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 120); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/api/auth/session"; then
    echo "T3 Code $VERSION is ready."
    if [ -n "${PUBLIC_URL:-}" ]; then
      echo "Open this link within an hour to pair your browser. It works once:"
      "$DEST/t3" auth pairing create --ttl 1h --label "First browser" --base-url "$PUBLIC_URL" --json \
        | sed -n 's/.*"pairUrl": *"\([^"]*\)".*/\1/p'
    fi
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "T3 Code $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "T3 Code did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
