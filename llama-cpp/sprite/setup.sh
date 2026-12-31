#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-b13368}"
PORT=8080
APP="$HOME/llama.cpp"
DATA="$HOME/llama-data"

if [ ! -f "$DATA/settings.env" ]; then
  : "${LLAMA_API_KEY:?Pass LLAMA_API_KEY}" "${LLAMA_ARG_HF_REPO:?Pass LLAMA_ARG_HF_REPO}"
  mkdir -p "$DATA/models"
  (umask 077; {
    declare -p LLAMA_API_KEY LLAMA_ARG_HF_REPO
    echo "LLAMA_CACHE=$DATA/models"
    echo "LLAMA_ARG_CTX_SIZE=8192"
    echo "LLAMA_ARG_N_PARALLEL=2"
  } > "$DATA/settings.env")
fi

mkdir -p "$APP.new"
curl -fsSL "https://github.com/ggml-org/llama.cpp/releases/download/$VERSION/llama-$VERSION-bin-ubuntu-x64.tar.gz" \
  | tar -xz -C "$APP.new" --strip-components=1
rm -rf "$APP.old"
[ ! -d "$APP" ] || mv "$APP" "$APP.old"
mv "$APP.new" "$APP"

STARTED="$(date +%s)"
sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$DATA" --cmd /bin/bash \
  --args "-c,set -a; . '$DATA/settings.env'; exec '$APP/llama-server' --host 127.0.0.1 --port $PORT"
sleep 2
sprite-env services restart http

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 900); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/health"; then
    echo "llama.cpp $VERSION is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "llama.cpp $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "llama.cpp did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
