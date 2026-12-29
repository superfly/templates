#!/usr/bin/env bash
set -euo pipefail

allow=$(mktemp -p /dev/shm)
cat > "$allow"
found=$(mktemp -p /dev/shm)
since=$(uptime -s)

# Everything that changed since this Sprite's first boot, which is what the image adds to the default one.
# The platform writes the three left out here again when a Sprite starts.
changed() {
  sudo find / -xdev -newerct "$since" -type f \
    ! -path /etc/hostname ! -path /etc/hosts ! -path /etc/machine-id "$@"
}

content() {
  changed ! -name '*.pyc' -print0 | sudo xargs -0 -P "$(nproc)" -n 200 sh -c 'grep "$@" || [ $? = 1 ]' grep "$@" >> "$found"
}

changed \( -name '.env' -o -name '.env.*' -o -name '*_history' -o -name .netrc -o -name .npmrc \
  -o -name .git-credentials -o -name settings.env -o -name authorized_keys -o -name 'id_rsa*' \
  -o -name 'id_ecdsa*' -o -name 'id_ed25519*' -o -name 'ssh_host_*_key' -o -name '*.db' \
  -o -name '*.sqlite' -o -name '*.sqlite3' \) >> "$found"

content -lF -e "$(hostname)" -e "$(grep -s . /etc/machine-id || hostname)"
content -lIPz -e '-----BEGIN ([A-Z]+ )*PRIVATE KEY-----(\\n|\s)*[A-Za-z0-9+/=]{40}|\b((AKIA|ASIA)[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{36}|github_pat_\w{60}|xox[abprs]-[\w-]{20}|sk-(ant|proj|or)-[\w-]{20}|FlyV1 [\w+/=-]{20}|fm2_[\w+/=]{20}|hf_[A-Za-z0-9]{34}|tsec_[\w+-]{20}|AIza[\w-]{35}|npm_[A-Za-z0-9]{36})'

if sed 's|.*/versions/[^/]*/app/|./|' "$found" | sort -u | grep -vxFf "$allow"; then
  echo "The files above may hold a secret. Read each one. Add its path to sprite-images/<template>.allow only if it's a public file from a package." >&2
  exit 1
fi
