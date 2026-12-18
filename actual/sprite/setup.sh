#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-26.12.0}"
PORT=5006
DATA="$HOME/actual-data"

npm install --global --silent "@actual-app/sync-server@$VERSION"
mkdir -p "$DATA"

sprite-env services delete http >/dev/null 2>&1 || true
sprite-env services create http --http-port "$PORT" --dir "$DATA" --cmd "$(command -v node)" \
  --args "$(npm prefix --global)/bin/actual-server" \
  --env "ACTUAL_DATA_DIR=$DATA,ACTUAL_HOSTNAME=127.0.0.1,ACTUAL_PORT=$PORT"
sprite-env services restart http

for _ in $(seq 120); do
  sleep 1
  if curl -fs -o /dev/null "http://127.0.0.1:$PORT/health"; then
    echo "Actual Budget $VERSION is ready."
    exit 0
  fi
done
echo "Actual Budget did not start on port $PORT. Read: sprite-env services logs http --no-tail" >&2
exit 1
