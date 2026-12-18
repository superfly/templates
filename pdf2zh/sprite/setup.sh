#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-2.10.2}"
PORT=7860
ROOT="$HOME/pdf2zh"
VENV="$ROOT/venv-$VERSION"

if ! dpkg -s python3-venv >/dev/null 2>&1; then
  sudo apt-get update -qq
  sudo apt-get install -y -qq python3-venv >/dev/null
fi

if [ ! -x "$VENV/bin/pdf2zh_next" ]; then
  rm -rf "$VENV"
  python3 -m venv "$VENV"
  "$VENV/bin/pip" install -q --upgrade pip
  "$VENV/bin/pip" install -q "pdf2zh-next==$VERSION"
fi
mkdir -p "$ROOT/work"

sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$ROOT/work" \
  --cmd "$VENV/bin/pdf2zh_next" --args "--gui,--server-port,$PORT"
sprite-env services restart http

for _ in $(seq 180); do
  sleep 1
  if curl -fs -o /dev/null "http://127.0.0.1:$PORT/"; then
    echo "PDFMathTranslate $VERSION is ready."
    exit 0
  fi
done
echo "PDFMathTranslate did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
