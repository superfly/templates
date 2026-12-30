#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-26.12.0}"
PORT=5006
DATA="$HOME/actual-data"

npm install --global --silent "@actual-app/sync-server@$VERSION"
mkdir -p "$DATA"

STARTED="$(date +%s)"
sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$DATA" --cmd "$(command -v node)" \
  --args "$(npm prefix --global)/bin/actual-server" \
  --env "ACTUAL_DATA_DIR=$DATA,ACTUAL_HOSTNAME=127.0.0.1,ACTUAL_PORT=$PORT"
sleep 2
sprite-env services restart http

new_process() {
  PID="$(ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 120); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/health"; then
    echo "Actual Budget $VERSION is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "Actual Budget $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "Actual Budget did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
