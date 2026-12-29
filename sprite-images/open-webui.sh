#!/usr/bin/env bash
set -euo pipefail

here=$(cd "$(dirname "$0")" && pwd)
bundle="$HOME/.bundle"
data="$HOME/open-webui-data"
app="$bundle/versions/$VERSION/app"
python="$app/tools/open-webui/bin/python"
packages=/dev/shm/packages

UV_COMPILE_BYTECODE=1 bash "$here/sprite/setup.sh" install
"$python" -m compileall -q -j 0 "$app/python" || true
rm -rf "$app/model/.cache"

# The av package holds a GPL build of FFmpeg, so an image can't include it: https://pypi.org/project/av/
uv pip freeze --quiet --python "$python" | grep '^av==' > "$app/launch-packages.txt"
uv pip uninstall --quiet --python "$python" av
uv pip install --quiet --python "$python" --target "$packages" --no-deps --requirements "$app/launch-packages.txt"

"$python" "$here/notices.py" < "$here/open-webui.licenses.toml" > "$app/THIRD_PARTY_NOTICES"

# The platform loads the disk blocks read here first on each new Sprite, so the start has to read them from the disk.
sync
echo 3 | sudo tee /proc/sys/vm/drop_caches > /dev/null

mkdir -p "$data" "$bundle/static"
ln -sfn "versions/$VERSION" "$bundle/current"
cd "$data"
WEBUI_SECRET_KEY=$(openssl rand -hex 32) DATA_DIR="$data" STATIC_DIR="$bundle/static" PYTHONPATH="$packages" \
  ENABLE_OLLAMA_API=false RAG_EMBEDDING_MODEL="$bundle/current/app/model" RAG_EMBEDDING_MODEL_AUTO_UPDATE=false \
  "$app/bin/open-webui" serve --host 127.0.0.1 --port 8080 > /dev/shm/first-start.log 2>&1 &
server=$!
for _ in $(seq 300); do
  ! curl -fs -m 2 -o /dev/null http://127.0.0.1:8080/ready || break
  kill -0 "$server"
  sleep 1
done
curl -fsS -o /dev/null http://127.0.0.1:8080/health
curl -fsS -o /dev/null http://127.0.0.1:8080/
kill -INT "$server"
wait "$server" || true

"$python" - "$data/webui.db" <<'PY'
import sqlite3
import sys

db = sqlite3.connect(sys.argv[1], isolation_level=None)
# The first start saves each setting, and a saved one wins over the user's API key and URL. The next start saves them again.
db.execute("DELETE FROM config")
db.execute("VACUUM")
busy, _, _ = db.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
users = db.execute('SELECT count(*) FROM "user"').fetchone()[0]
if busy or users:
    sys.exit(f"The database can't go in an image: busy={busy}, users={users}")
PY
rm -f "$bundle/current" "$data/.webui_secret_key"
