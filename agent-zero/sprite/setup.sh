#!/usr/bin/env bash
set -euo pipefail

VERSION="${VERSION:-v2.16}"
IMAGE_VERSION=v2.16
IMAGE_COMMIT=2b0b3a416d80638379dc575798a4174ab4d3e1d9
IMAGE_SHA256=6289d380204a2375a4904665df670ec17ac331059bcaefd9811ab7422f3133aa
IMAGES=https://fly-template-images.t3.tigrisfiles.io/images
SEARXNG=b5bb27f231e5f24b3985cd7cbd3f371486c21a11
PORT=80
DATA="$HOME/agent-zero"
SETTINGS="$HOME/.config/agent-zero-sprite/settings.env"
BUNDLE="$HOME/.bundle"
NEW="$BUNDLE/versions/$VERSION"
APP="/opt/agent-zero/$VERSION"

install_app() {
  export UV_NO_CACHE=1 UV_PYTHON_INSTALL_DIR="$APP/python" UV_MANAGED_PYTHON=1
  local a0="$APP/a0" python="$APP/venv-a0/bin/python" ref=$VERSION released
  [ "$VERSION" != "$IMAGE_VERSION" ] || ref=$IMAGE_COMMIT
  mkdir -p "$APP"
  git -c http.lowSpeedLimit=1000 -c http.lowSpeedTime=60 clone --quiet https://github.com/agent0ai/agent-zero "$a0"
  git -C "$a0" checkout --quiet -B main "$ref"
  released=$(git -C "$a0" log -1 --format=%cI)

  uv venv --quiet --seed --python 3.12 "$APP/venv-a0"
  uv pip install --quiet --python "$python" torch==2.4.0 torchvision==0.19.0 --index-url https://download.pytorch.org/whl/cpu
  echo "triton; python_version < '3'" > "$APP/overrides.txt"
  uv pip install --quiet --python "$python" --exclude-newer "$released" --overrides "$APP/overrides.txt" \
    --requirements "$a0/requirements.txt" supervisor
  uv venv --quiet --seed --python 3.12 "$APP/venv"
  uv pip install --quiet --python "$APP/venv/bin/python" pipx ipython requests
  HF_HOME="$APP/huggingface" HF_HUB_DISABLE_PROGRESS_BARS=1 HF_HUB_VERBOSITY=error "$python" -c \
    'from huggingface_hub import snapshot_download as get; get("sentence-transformers/all-MiniLM-L6-v2", ignore_patterns=["onnx/*", "openvino/*", "*_model.*"])'

  install_searxng
  uv venv --quiet --python 3.12 "$APP/searxng/searx-pyenv"
  uv pip install --quiet --python "$APP/searxng/searx-pyenv/bin/python" --requirements "$APP/searxng/searxng-src/requirements.txt"
  echo /usr/local/searxng/searxng-src > "$APP/searxng/searx-pyenv/lib/python3.12/site-packages/searxng.pth"

  cp -r "$a0/docker/run/fs" "$APP/fs"
  chmod +x "$APP"/fs/exe/*.sh
  mkdir "$APP/venv-a0/etc"
  sed -e '/^\[program:run_sshd\]/,/^$/d' -e '/^\[program:run_cron\]/,/^$/d' \
    -e 's/^user=searxng/user=nobody/' -e 's/run_A0\.sh/run_ui.sh/' \
    "$APP/fs/etc/supervisor/conf.d/supervisord.conf" > "$APP/venv-a0/etc/supervisord.conf"
}

install_searxng() {
  mkdir -p "$APP/searxng/searxng-src"
  curl -fsSL --connect-timeout 10 --speed-limit 1000 --speed-time 20 "https://github.com/searxng/searxng/archive/$SEARXNG.tar.gz" |
    tar -xz --strip-components 1 -C "$APP/searxng/searxng-src"
}

install_launch_parts() {
  uv pip install --quiet --python "$APP/venv-a0/bin/python" --no-deps --requirements "$APP/launch-packages.txt"
  install_searxng
}

if [ "${1:-}" = install ]; then
  install_app
  exit
fi

as_root() {
  local step=$1
  shift
  sudo env "PATH=$PATH" "$@" bash -euo pipefail -c \
    "$(declare -p VERSION IMAGE_VERSION IMAGE_COMMIT APP SEARXNG; declare -f install_app install_searxng install_launch_parts); $step"
}

fetch_image() {
  local url="$IMAGES/agent-zero/$IMAGE_VERSION/x86_64/app.sqfs" size part i
  size=$(curl -fsSI --max-time 20 "$url" | awk 'tolower($1) == "content-length:" {print $2 + 0}') || return 1
  part=$((size / 8 + 1))
  rm -f "$NEW/app.sqfs"
  for i in 0 1 2 3 4 5 6 7; do
    curl -fsS --connect-timeout 10 --speed-limit 500000 --speed-time 20 \
      -r "$((i * part))-$(((i + 1) * part - 1))" "$url" |
      dd of="$NEW/app.sqfs" bs=1M iflag=fullblock oflag=seek_bytes seek="$((i * part))" conv=notrunc status=none &
  done
  wait
  echo "$IMAGE_SHA256  $NEW/app.sqfs" | sha256sum -c --status
}

use_image() {
  [ "$VERSION" = "$IMAGE_VERSION" ] && fetch_image &&
    as_root install_launch_parts bash "$BUNDLE/start.sh" "$VERSION" &&
    touch "$NEW/ready"
}

install_without_image() {
  echo "The prebuilt image isn't available, so this installs Agent Zero. That takes longer."
  remove "$VERSION"
  mkdir -p "$NEW"
  as_root install_app && touch "$NEW/ready"
}

new_process() {
  PID="$(sudo ss -Hltnp "sport = :$PORT" | sed -n 's/.*pid=\([0-9]*\).*/\1/p' | head -n 1)"
  [ -n "$PID" ] && [ "$(ps -o etimes= -p "$PID")" -le $(( $(date +%s) - STARTED )) ]
}

start() {
  echo "$1" > "$BUNDLE/current"
  STARTED="$(date +%s)"
  sprite-env services create http --http-port "$PORT" --duration 1s --cmd /bin/bash \
    --args "-c,exec sudo env 'PATH=$PATH' bash '$BUNDLE/start.sh' '$1'" >/dev/null
  sleep 2
  sprite-env services restart http >/dev/null
  echo "Waiting for Agent Zero to start. This can take up to 5 minutes. Don't stop this command."
  local end=$((SECONDS + 300))
  while [ "$SECONDS" -lt "$end" ]; do
    sleep 1
    if new_process && curl -fs -m 2 -o /dev/null "http://127.0.0.1:$PORT/api/health"; then return; fi
  done
  return 1
}

stop() {
  # The service manager starts the app again when it ends, so first remove what start.sh needs.
  rm -f "$BUNDLE/current"
  sudo pkill -TERM -f '^bash [^ ]*[.]bundle/start.sh v' || true
  for _ in $(seq 20); do
    pgrep -f '[.]bundle/start.sh' >/dev/null || break
    sleep 1
  done
  sudo pkill -KILL -f '[.]bundle/start.sh' || true
  sprite-env services delete http >/dev/null 2>&1 || true
}

remove() {
  sudo rm -rf "$BUNDLE/versions/$1" "/opt/agent-zero/$1" "/var/lib/docker/agent-zero/$1"
}

old=$(cat "$BUNDLE/version" 2>/dev/null || cat "$BUNDLE/current" 2>/dev/null || true)
if [ -f "$SETTINGS" ] && [ "$old" != "$VERSION" ]; then
  sprite-env checkpoints create --comment "Before Agent Zero $VERSION" >/dev/null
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

mkdir -p "$NEW"
cat > "$BUNDLE/start.sh" <<'EOS'
#!/usr/bin/env bash
set -euo pipefail

if [ "$1" != inside ]; then
  trap 'pkill -TERM --parent $!' TERM
  unshare --mount --pid --fork --kill-child --mount-proc bash "$0" inside "$@" &
  wait $! || wait $!
  exit
fi

version=$2
shift 2
bundle=$(cd "$(dirname "$0")" && pwd)
home=$(dirname "$bundle")
app="/opt/agent-zero/$version"
[ $# != 0 ] || [ "$version" = "$(cat "$bundle/current")" ]

if [ -f "$bundle/versions/$version/app.sqfs" ]; then
  layer="$bundle/versions/$version/layer"
  # On Sprites 1, / is an overlay, and Linux refuses an overlay as another overlay's upperdir.
  [ "$(findmnt -no FSTYPE /)" != overlay ] || layer="/var/lib/docker/agent-zero/$version"
  mkdir -p "$app" "$layer/image" "$layer/upper" "$layer/work"
  mount -o ro,nodev,nosuid "$bundle/versions/$version/app.sqfs" "$layer/image"
  mount -t overlay -o "lowerdir=$layer/image,upperdir=$layer/upper,workdir=$layer/work" overlay "$app"
fi

place() {
  [ ! -d "$1" ] || mkdir -p "$2"
  [ -e "$2" ] || touch "$2"
  mount --bind "$1" "$2"
}
place "$app/a0" /a0
cp -r --update=none "$app/a0/usr/." "$home/agent-zero/"
place "$home/agent-zero" /a0/usr
place "$app/venv-a0" /opt/venv-a0
place "$app/venv" /opt/venv
place "$app/searxng" /usr/local/searxng
place "$app/fs/etc/searxng" /etc/searxng
place "$app/fs/exe" /exe
place "$bundle/run_ui.sh" /exe/run_ui.sh
place "$app/fs/ins" /ins
place "$app/fs/per/root/.bashrc" /root/.bashrc
place "$app/fs/per/root/.profile" /root/.profile

if [ $# = 0 ]; then
  set -- supervisord -c "$app/venv-a0/etc/supervisord.conf"
  export DEBIAN_FRONTEND=noninteractive
  tools="ffmpeg poppler-utils tesseract-ocr tesseract-ocr-script-latn 7zip"
  {
    if [ -n "$(dpkg --audit)" ]; then
      dpkg --configure -a || true
      apt-get install -y --fix-broken --reinstall \
        $(dpkg-query -W -f '${db:Status-Eflag} ${binary:Package}\n' | sed -n 's/^reinstreq //p') || true
    fi
    while [ "$(dpkg-query -W -f '${db:Status-Status}\n' $tools 2>/dev/null | grep -cx installed)" != 5 ]; do
      # On a Sprite, "apt-get update" deletes the packages that another apt-get has downloaded.
      idle=0
      until [ "$idle" = 20 ]; do
        sleep 1
        idle=$((idle + 1))
        if pgrep -x apt-get || ! curl -fs http://127.0.0.1/api/health; then idle=0; fi
      done
      apt-get update && apt-get install -y --no-install-recommends $tools || sleep 60
    done
  } >/dev/null &
fi

mapfile -t settings < "$home/.config/agent-zero-sprite/settings.env"
ulimit -n "$(ulimit -Hn)"
exec env -i "${settings[@]}" "PATH=$app/venv-a0/bin:$PATH" HOME=/root LANG=C.UTF-8 TZ=UTC \
  HF_HOME="$app/huggingface" UV_LINK_MODE=copy "$@"
EOS
cat > "$BUNDLE/run_ui.sh" <<'EOS'
#!/bin/bash
# self_update_manager.py installs LibreOffice with apt before it starts the UI. The UI installs it too, in the background.
if [ "$(dpkg-query -W -f '${db:Status-Status}' libreoffice-gtk3 2>/dev/null)" = installed ]; then exec /exe/run_A0.sh; fi
. /ins/setup_venv.sh
cd /a0
python prepare.py --dockerized=true
exec python run_ui.py --dockerized=true --port=80 --host=0.0.0.0
EOS
chmod +x "$BUNDLE/run_ui.sh"

launch() {
  start "$VERSION" && return
  [ ! -e "$BUNDLE/version" ] && [ -f "$NEW/app.sqfs" ] || return 1
  stop
  install_without_image && start "$VERSION"
}

[ -e "$NEW/ready" ] || use_image || install_without_image

stop
if launch; then
  echo "$VERSION" > "$BUNDLE/version"
  for dir in "$BUNDLE"/versions/*; do
    dir=$(basename "$dir")
    [ "$dir" = "$VERSION" ] || remove "$dir"
  done
  echo "Agent Zero $VERSION is ready. It installs its desktop and browser in the background."
  exit 0
fi
if [ -n "$PID" ] && ! new_process; then
  echo "Agent Zero $VERSION is installed, but the process from before still answers. Run: sprite-env services restart http" >&2
  exit 1
fi
echo "Agent Zero $VERSION did not start on port $PORT. Read: /.sprite/logs/services/http.log" >&2
if [ -n "$old" ] && [ "$old" != "$VERSION" ]; then
  stop
  remove "$VERSION"
  start "$old" && echo "Agent Zero $old runs again. The checkpoint from before the update has the data as it was." >&2
fi
exit 1
