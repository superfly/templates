#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-v2.16@sha256:0490714bf25bf481ea50d59ead21acec04344cee410a86b4e159908cb92ed8a2}"
IMAGE="docker.io/agent0ai/agent-zero:$VERSION"
PORT=5080
DATA="$HOME/agent-zero"
SETTINGS="$HOME/.config/agent-zero-sprite/settings.env"

if ! command -v dockerd >/dev/null; then
  sudo apt-get update -qq
  sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends docker.io >/dev/null
fi

if [ ! -f "$SETTINGS" ]; then
  : "${AUTH_PASSWORD:?Pass AUTH_PASSWORD}"
  mkdir -p "$(dirname "$SETTINGS")" "$DATA"
  (umask 077; {
    echo "AUTH_LOGIN=admin"
    echo "AUTH_PASSWORD=$AUTH_PASSWORD"
    echo "FLASK_SECRET_KEY=$(openssl rand -hex 32)"
    [ -z "${API_KEY_OPENROUTER:-}" ] || echo "API_KEY_OPENROUTER=$API_KEY_OPENROUTER"
  } > "$SETTINGS")
  [ -e "$DATA/.env" ] ||
    (umask 077; echo "A0_PERSISTENT_RUNTIME_ID=$(openssl rand -hex 16)" > "$DATA/.env")
fi

STARTED="$(date +%s)"
sprite-env services delete http >/dev/null 2>&1 || true
if [ -d /run/systemd/system ]; then
  sudo systemctl enable --quiet --now docker
elif ! sprite-env services get docker >/dev/null 2>&1; then
  sprite-env services create docker --no-stream --cmd /bin/bash \
    --args "-c,sudo rm -f /var/run/docker.pid; exec sudo dockerd"
fi
timeout 60 bash -c 'until sudo docker info >/dev/null 2>&1; do sleep 1; done'

sudo docker pull --quiet "$IMAGE"
sudo docker rm --force agent-zero >/dev/null 2>&1 || true
sudo docker create --name agent-zero --env-file "$SETTINGS" \
  --publish "127.0.0.1:$PORT:80" --volume "$DATA:/a0/usr" "$IMAGE" >/dev/null

sprite-env services create http --no-stream --http-port "$PORT" --cmd /bin/bash \
  --args "-c,until sudo docker info >/dev/null 2>&1; do sleep 1; done; exec sudo docker start --attach agent-zero"
sleep 2
sprite-env services restart http

new_process() {
  PID="$(sudo ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

for _ in $(seq 300); do
  sleep 1
  if new_process && curl -fs -o /dev/null "http://127.0.0.1:$PORT/api/health"; then
    echo "Agent Zero ${VERSION%@*} is ready."
    exit 0
  fi
done
if [ -n "$PID" ] && ! new_process; then
  echo "Agent Zero ${VERSION%@*} is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "Agent Zero did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
exit 1
