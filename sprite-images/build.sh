#!/usr/bin/env bash
set -euo pipefail

template=$1 version=$2 org=$3
bucket=fly-template-images
key="${PREFIX:-images}/$template/$version/x86_64/app.sqfs"
sprite=${SPRITE:-build-$template-$(openssl rand -hex 2)}
here=$(cd "$(dirname "$0")" && pwd)
allow="$here/$template.allow"
[ -f "$allow" ] || allow=/dev/null

in_sprite() { fly sprites exec -o "$org" -s "$sprite" --dir /home/sprite --no-port-forward "$@"; }

upload=$(uv run --quiet --no-project --exclude-newer 2026-12-25 --with boto3 python "$here/presign.py" "$bucket" "$key")

fly sprites create "$sprite" -o "$org" --skip-console
trap 'fly sprites destroy "$sprite" -o "$org" --yes' EXIT
fly sprites file push -o "$org" -s "$sprite" --recursive --parents \
  "$here"/* "$here/../$template/sprite" /home/sprite/build/
in_sprite -- sudo sh -c 'apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq squashfs-tools' > /dev/null

in_sprite -e VERSION="$version" -e OUT=/home/sprite/out -- sh -c "mkdir -p out && bash build/$template.sh"
in_sprite --stdin -- bash build/scan.sh out/app.sqfs < "$allow"
read -r sha _ < <(in_sprite -- sha256sum out/app.sqfs)
in_sprite --stdin -- curl -fsS -K - -T out/app.sqfs <<< "$upload"

url="https://$bucket.t3.tigrisfiles.io/$key"
in_sprite -- sh -c "curl -fsS '$url' | sha256sum | grep -q '^$sha '"
echo
echo "$url"
echo "size:   $(in_sprite -- stat -c %s out/app.sqfs) bytes"
echo "sha256: $sha"
