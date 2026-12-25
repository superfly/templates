#!/usr/bin/env bash
set -euo pipefail

node=24.24.0
here=$(cd "$(dirname "$0")" && pwd)
app="$HOME/.bundle/versions/$VERSION/app"
modules=lib/node_modules/paperclipai/node_modules
server="$modules/@paperclipai/server"

cd "$(mktemp -d)"
curl -fsSO "https://nodejs.org/dist/v$node/node-v$node-linux-x64.tar.xz"
curl -fsS "https://nodejs.org/dist/v$node/SHASUMS256.txt" | grep " node-v$node-linux-x64.tar.xz$" | sha256sum -c --quiet
tar xJf "node-v$node-linux-x64.tar.xz"
export PATH="$PWD/node-v$node-linux-x64/bin:$PATH"

bash "$here/sprite/setup.sh" install
mkdir -p "$app/node/bin"
cp "node-v$node-linux-x64/bin/node" "$app/node/bin/"
cp "node-v$node-linux-x64/LICENSE" "$app/node/"

# The Cursor and Claude SDK licenses allow no copies, and the Copilot CLI's allows only unmodified ones, which provider-assets isn't.
for dir in "$modules"/@cursor/sdk{,-linux-x64} {"$modules","$server/node_modules"}/@anthropic-ai/claude-agent-sdk{,-linux-x64}; do
  package=$(node -p "const p = require('$app/$dir/package.json'); p.name + '@' + p.version")
  tarball=$(npm pack --silent "$package")
  echo "$dir $(npm view "$package" dist.tarball) $(sha256sum "$tarball" | cut -d ' ' -f 1)" >> "$app/launch-packages.txt"
done
echo "$server/provider-assets" >> "$app/launch-packages.txt"
while read -r dir _; do
  rm -r "${app:?}/$dir"
  mkdir "$app/$dir"
done < "$app/launch-packages.txt"

node "$here/notices.mjs" "$app/$modules" "$here/paperclip.licenses.json" > "$app/THIRD_PARTY_NOTICES"
mksquashfs "$app" "$OUT/app.sqfs" -comp zstd -all-root -quiet -no-progress
