#!/usr/bin/env bash
set -euo pipefail

here=$(cd "$(dirname "$0")" && pwd)
app="/opt/agent-zero/$VERSION"
python="$app/venv-a0/bin/python"

as_root() { sudo env "PATH=$PATH" VERSION="$VERSION" UV_COMPILE_BYTECODE=1 "$@"; }

as_root bash "$here/sprite/setup.sh" install
as_root "$python" -m compileall -q -j 0 "$app/python" "$app/a0" || true

# GPL and AGPL packages: who gives out an image with these in it must also offer their source.
packages=(ansio espeakng-loader html2text phonemizer-fork pymupdf)
uv pip freeze --quiet --python "$python" | grep -E "^($(IFS='|'; echo "${packages[*]}"))==" | as_root tee "$app/launch-packages.txt"
[ "$(wc -l < "$app/launch-packages.txt")" = "${#packages[@]}" ]
as_root uv pip uninstall --quiet --python "$python" "${packages[@]}"
as_root rm -r "$app/searxng/searxng-src" "$app/a0/.git/logs"

PYTHONPATH="$app/venv/lib/python3.12/site-packages:$app/searxng/searx-pyenv/lib/python3.12/site-packages" \
  "$python" "$here/notices.py" < "$here/agent-zero.licenses.toml" | as_root tee "$app/THIRD_PARTY_NOTICES" >/dev/null
sudo mksquashfs "$app" "$OUT/app.sqfs" -comp zstd -quiet -no-progress
