#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-0.10.0}"
PORT=8880

if ! command -v espeak-ng >/dev/null; then
  sudo apt-get update -qq
  sudo apt-get install -y -qq --no-install-recommends espeak-ng libsndfile1 >/dev/null
fi
command -v uv >/dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH" UV_PYTHON_PREFERENCE=only-managed

DEST="$HOME/.local/lib/kokoro-fastapi-$VERSION"
if [ ! -f "$DEST/api/src/models/v1_0/kokoro-v1_0.pth" ]; then
  mkdir -p "$DEST"
  curl -fsSL "https://github.com/remsky/Kokoro-FastAPI/archive/refs/tags/v$VERSION.tar.gz" \
    | tar -C "$DEST" -xz --strip-components=1
  cd "$DEST"
  uv venv -q --python 3.12
  uv sync -q --frozen --extra cpu --no-install-project
  .venv/bin/python docker/scripts/download_model.py --output api/src/models/v1_0
fi

ESPEAK_DATA="$(dirname "$(find /usr/lib -maxdepth 3 -type d -name espeak-ng-data | head -1)")/espeak-ng-data"

STARTED="$(date +%s)"
sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$DEST" --cmd /usr/bin/env \
  --args "USE_GPU=false,PYTHONPATH=$DEST:$DEST/api,MODEL_DIR=$DEST/api/src/models,VOICES_DIR=$DEST/api/src/voices/v1_0,WEB_PLAYER_PATH=$DEST/web,ESPEAK_DATA_PATH=$ESPEAK_DATA,PHONEMIZER_ESPEAK_DATA=$ESPEAK_DATA,$DEST/.venv/bin/python,-m,uvicorn,api.src.main:app,--host,127.0.0.1,--port,$PORT"
sleep 2
sprite-env services restart http

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 180); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/health"; then
    echo "Kokoro-FastAPI $VERSION is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "Kokoro-FastAPI $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "Kokoro-FastAPI did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
