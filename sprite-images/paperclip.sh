#!/usr/bin/env bash
set -euo pipefail

node=24.24.0
node_sha256=e18f625c59096773a08eabc889e41a9b44a265478ca3ad36441b66f8216dde17
here=$(cd "$(dirname "$0")" && pwd)
app="$HOME/.bundle/versions/$VERSION/app"
server=node_modules/@paperclipai/server

cd "$(mktemp -d)"
curl -fsSO "https://nodejs.org/dist/v$node/node-v$node-linux-x64.tar.xz"
echo "$node_sha256  node-v$node-linux-x64.tar.xz" | sha256sum -c --quiet
tar xJf "node-v$node-linux-x64.tar.xz"
export PATH="$PWD/node-v$node-linux-x64/bin:$PATH"

bash "$here/sprite/setup.sh" install
mkdir -p "$app/node/bin"
cp "node-v$node-linux-x64/bin/node" "$app/node/bin/"
cp "node-v$node-linux-x64/LICENSE" "$app/node/"

# The Cursor and Claude SDK licenses allow no copies, the Copilot CLI's allows no changed ones such as provider-assets, and heif2jpeg and opencode have LGPL code linked in.
for dir in node_modules/@cursor/sdk{,-linux-x64} node_modules/@anthropic-ai/claude-agent-sdk{,-linux-x64} "$server/node_modules/@anthropic-ai/claude-agent-sdk" \
  node_modules/@heif2jpeg/heif2jpeg-linux-x64-gnu node_modules/opencode-linux-x64-baseline; do
  package=$(node -p "const p = require('$app/$dir/package.json'); p.name + '@' + p.version")
  tarball=$(npm pack --silent "$package")
  url=$(npm view "$package" dist.tarball)
  echo "$dir $url $(sha256sum "$tarball" | cut -d ' ' -f 1)" >> "$app/launch-packages.txt"
done
echo "$server/provider-assets" >> "$app/launch-packages.txt"
while read -r dir _; do
  rm -r "${app:?}/$dir"
  mkdir "$app/$dir"
done < "$app/launch-packages.txt"

rm -r "$app/node_modules/opencode-linux-x64" "$app/node_modules/ssh2/test"
ln -sf ../../opencode-linux-x64-baseline/bin/opencode "$app/node_modules/opencode-ai/bin/opencode.exe"

node "$here/notices.mjs" "$app/node_modules" "$here/paperclip.licenses.json" > "$app/THIRD_PARTY_NOTICES"
mksquashfs "$app" "$OUT/app.sqfs" -comp zstd -all-root -quiet -no-progress
