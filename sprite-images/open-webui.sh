#!/usr/bin/env bash
set -euo pipefail

here=$(cd "$(dirname "$0")" && pwd)
app="$HOME/.bundle/versions/$VERSION/app"
python="$app/tools/open-webui/bin/python"

UV_COMPILE_BYTECODE=1 bash "$here/sprite/setup.sh" install
"$python" -m compileall -q -j 0 "$app/python" || true
rm -rf "$app/model/.cache"

# The av package holds a GPL build of FFmpeg, so an image can't include it: https://pypi.org/project/av/
uv pip freeze --quiet --python "$python" | grep '^av==' > "$app/launch-packages.txt"
uv pip uninstall --quiet --python "$python" av

"$python" "$here/notices.py" < "$here/open-webui.licenses.toml" > "$app/THIRD_PARTY_NOTICES"
mksquashfs "$app" "$OUT/app.sqfs" -comp zstd -quiet -no-progress
