#!/usr/bin/env bash
set -euo pipefail

template=$1 version=$2 org=$3
image=${IMAGE:-$template}
sprite=${SPRITE:-build-$template-$(openssl rand -hex 2)}
here=$(cd "$(dirname "$0")" && pwd)
allow="$here/$template.allow"
[ -f "$allow" ] || allow=/dev/null
build=/dev/shm/build

in_sprite() { fly sprites exec -o "$org" -s "$sprite" --dir /home/sprite --no-port-forward "$@"; }
api() { fly sprites api -o "$org" "$@"; }

fly sprites create "$sprite" -o "$org" --skip-console
trap 'fly sprites destroy "$sprite" -o "$org" --yes' EXIT

# In memory, so nothing of the build is in the image. A file push to /dev/shm doesn't reach the one that commands see.
COPYFILE_DISABLE=1 tar --no-xattrs -cf - -C "$here" . -C "$here/../$template" sprite | in_sprite --stdin -- sh -c "mkdir $build && tar -xf - -C $build"

in_sprite -e VERSION="$version" -- bash "$build/$template.sh"
in_sprite -- bash "$build/scrub.sh"
in_sprite --stdin -- bash "$build/scan.sh" < "$allow"

checkpoint=$(fly sprites checkpoint create -o "$org" -s "$sprite" --comment "$template $version" --json |
  sed -n '/^{/,$p' | jq -r .checkpoint)
body=$(jq -n --arg s "$sprite" --arg c "$checkpoint" '{from_checkpoint: {sprite: $s, checkpoint: $c}}')
number=$(api "/named-images/$image/versions" -- -X POST -H 'content-type: application/json' -d "$body" | jq -re .data.version)

for _ in $(seq 300); do
  answer=$(api "/named-images/$image/versions/$number" 2>/dev/null)
  state=$(jq -r .data.state <<< "$answer")
  [ "$state" = building ] || break
  sleep 2
done
jq .data <<< "$answer"
[ "$state" = ready ] || exit 1
echo "$image@$number"
