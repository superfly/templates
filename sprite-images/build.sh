#!/usr/bin/env bash
set -euo pipefail

template=$1 version=$2 org=$3
bucket=${BUCKET:-fly-template-images}
key="${PREFIX:-images}/$template/$version/x86_64/app.sqfs"
sprite=${SPRITE:-build-$template-$(openssl rand -hex 2)}
here=$(cd "$(dirname "$0")" && pwd)
allow="$here/$template.allow"
[ -f "$allow" ] || allow=/dev/null
export AWS_REGION=auto AWS_ENDPOINT_URL_S3=https://fly.storage.tigris.dev AWS_PAGER=

in_sprite() { fly sprites exec -o "$org" -s "$sprite" --dir /home/sprite "$@"; }
s3() { aws s3api "$@" --bucket "$bucket" > /dev/null; }

published=$(aws s3api list-objects-v2 --bucket "$bucket" --prefix "$key" --query 'Contents[0].Key' --output text)
if [ "$published" != None ]; then
  echo "$key is published, and a published image never changes. Use a new version, such as $version-2." >&2
  exit 1
fi

fly sprites create "$sprite" -o "$org" --skip-console
trap 'fly sprites destroy "$sprite" -o "$org" --yes' EXIT
fly sprites file push -o "$org" -s "$sprite" --recursive --parents \
  "$here"/* "$here/../$template/sprite" /home/sprite/build/
in_sprite -- sudo sh -c 'apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq squashfs-tools' > /dev/null

in_sprite -e VERSION="$version" -e OUT=/home/sprite/out -- sh -c "mkdir -p out && bash build/$template.sh"
in_sprite --stdin -- bash build/scan.sh out/app.sqfs < "$allow"
read -r sha _ < <(in_sprite -- sha256sum out/app.sqfs)

aws configure export-credentials --format env-no-export | python3 "$here/presign.py" "$bucket" "$key" |
  in_sprite --stdin -- curl -fsS -K - -T out/app.sqfs
sums=$(mktemp)
echo "$sha  app.sqfs" > "$sums"
s3 put-object --key "$key.sha256" --body "$sums" --acl public-read
s3 put-object-acl --key "$key" --acl public-read

url="https://$bucket.t3.tigrisfiles.io/$key"
in_sprite -- sh -c "curl -fsS '$url' | sha256sum | grep -q '^$sha '"
echo
echo "$url"
echo "size:   $(in_sprite -- stat -c %s out/app.sqfs) bytes"
echo "sha256: $sha"
