#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-1.7.0}"
PORT=8080
DATA="$HOME/relate-data"
RELATE="$HOME/.local/bin/relate"

case "$(uname -m)" in
  x86_64) ARCH=amd64 SHA256="${SHA256:-9568b11f59f7755b77d0d4cb631d221cddedec65c47a3e3d287fa5d2dd5ca1e1}" ;;
  aarch64) ARCH=arm64 SHA256="${SHA256:-92b8f4236cc878a214eee591e9c483e9b78ca74d15d32ebbe9e27c11af8c7024}" ;;
  *) echo "Unsupported CPU: $(uname -m)" >&2; exit 1 ;;
esac

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
curl -fsSL -o "$TMP/relate" "https://github.com/relatedb/relate/releases/download/v$VERSION/relate-linux-$ARCH"
if ! echo "$SHA256  $TMP/relate" | sha256sum --check --status; then
  echo "The relate $VERSION download doesn't match its SHA-256. Nothing was installed." >&2
  exit 1
fi
mkdir -p "$(dirname "$RELATE")"
install -m 755 "$TMP/relate" "$RELATE"

if [ ! -d "$DATA" ]; then
  DO_NOT_TRACK=1 "$RELATE" telemetry off
  mkdir -p "$DATA"
fi

sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$DATA" --cmd "$RELATE" \
  --args "serve,--mcp,$PORT,--database,$DATA/graph,--auth,none"

for _ in $(seq 60); do
  sleep 1
  if curl -fs -o /dev/null -H 'Content-Type: application/json' \
    -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' "http://127.0.0.1:$PORT"; then
    echo "relate $VERSION is ready."
    exit 0
  fi
done
echo "relate did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
