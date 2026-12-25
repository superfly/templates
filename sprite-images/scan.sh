#!/usr/bin/env bash
set -euo pipefail

image=$1
allow=$(mktemp)
cat > "$allow"
root=$(mktemp -d)
found=$(mktemp)
sudo mount -o ro "$image" "$root"
trap 'cd / && sudo umount "$root"' EXIT
cd "$root"

content() {
  find . -type f ! -name '*.pyc' -print0 | xargs -0 -P "$(nproc)" -n 200 sh -c 'grep "$@" || [ $? = 1 ]' grep "$@" >> "$found"
}

find . -type f \( -name '.env' -o -name '.env.*' -o -name '*_history' -o -name .netrc -o -name .npmrc \
  -o -name .git-credentials -o -name settings.env -o -name authorized_keys -o -name 'id_rsa*' \
  -o -name 'id_ecdsa*' -o -name 'id_ed25519*' -o -name 'ssh_host_*_key' -o -name '*.db' \
  -o -name '*.sqlite' -o -name '*.sqlite3' \) >> "$found"
[ ! -s etc/machine-id ] || echo ./etc/machine-id >> "$found"

content -lF -e "$(hostname)" -e "$(cat /etc/machine-id 2>/dev/null || hostname)"
content -lIPz -e '-----BEGIN ([A-Z]+ )*PRIVATE KEY-----(\\n|\s)*[A-Za-z0-9+/=]{40}|\b((AKIA|ASIA)[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{36}|github_pat_\w{60}|xox[abprs]-[\w-]{20}|sk-(ant|proj|or)-[\w-]{20}|FlyV1 [\w+/=-]{20}|fm2_[\w+/=]{20}|hf_[A-Za-z0-9]{34}|tsec_[\w+-]{20}|AIza[\w-]{35}|npm_[A-Za-z0-9]{36})'

if sort -u "$found" | grep -vxFf "$allow"; then
  echo "The files above may hold a secret. Read each one. Add its path to sprite-images/<template>.allow only if it's a public file from a package." >&2
  exit 1
fi
