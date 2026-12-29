#!/usr/bin/env bash
set -euo pipefail

rm -rf "$HOME"/.cache/{uv,huggingface,pip} "$HOME"/.*_history "$HOME"/.wget-hsts
sudo sh -c '
  rm -rf /root/.*_history /root/.cache /tmp/* /tmp/.[!.]* /var/tmp/* /etc/ssh/ssh_host_*_key*
  systemctl stop systemd-journald-dev-log.socket systemd-journald.socket systemd-journald.service
  rm -rf /var/log/journal/*
  find /var/log -type f -exec truncate -s 0 {} +
'
# A deleted file stays readable in the image until its blocks are discarded.
sync
sudo fstrim /
