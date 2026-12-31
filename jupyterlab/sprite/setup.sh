#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-4.7.0}"
PORT=8888
DATA="$HOME/jupyter"
SETTINGS="$HOME/.jupyter/settings.env"

uv tool install --quiet --force --python 3.13 "jupyterlab==$VERSION" \
  --with ipykernel --with numpy --with pandas --with matplotlib --with scipy --with pip

if [ ! -f "$SETTINGS" ]; then
  : "${JUPYTER_TOKEN:?Pass JUPYTER_TOKEN}"
  mkdir -p "$DATA/work" "$(dirname "$SETTINGS")"
  (umask 077; declare -p JUPYTER_TOKEN > "$SETTINGS")
fi

STARTED="$(date +%s)"
sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$DATA" --cmd /bin/bash \
  --args "-c,set -a; . '$SETTINGS'; exec '$HOME/.local/bin/jupyter-lab' --no-browser --ip 127.0.0.1 --port $PORT --ServerApp.allow_remote_access=True --ServerApp.root_dir='$DATA'"
sleep 2
sprite-env services restart http

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 120); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/api"; then
    echo "JupyterLab $VERSION is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "JupyterLab $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "JupyterLab did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
