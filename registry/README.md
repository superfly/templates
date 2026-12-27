# Docker Registry

[Docker Registry](https://github.com/distribution/distribution) stores your container images, so you can push and pull them like on Docker Hub, but private. A password keeps strangers out. This template runs the official `registry` image, version 3.1.5.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts again on the next push or pull.
- **A 5 GB volume** at `/var/lib/registry` for the images and the password file. It grows by 5 GB when it is 80% full, up to 50 GB.
- **One secret:** `REGISTRY_HTTP_SECRET`, generated, which signs uploads in progress.

## Monthly cost

At most $2.94 in Ashburn (`iad`): $2.19 for the Machine if it never stops, and $0.75 for the volume. Each extra GB of volume is $0.15. A stopped Machine costs nothing for its CPU and memory. Outbound data is extra.

## First sign-in

1. **Do this now:** read the password. The registry makes the user `docker` with a random password at its first start, and prints the password once in its log. `fly logs` soon stops showing it.

   ```sh
   fly logs -a <app> --no-tail | grep 'default user'
   ```

2. Sign in, and paste the password when Docker asks:

   ```sh
   docker login <app>.fly.dev -u docker
   ```

3. Tag an image with the registry's address and push it:

   ```sh
   docker tag myimage <app>.fly.dev/myimage
   docker push <app>.fly.dev/myimage
   ```

**Lost the password?** Delete the password file and restart. The registry makes a new password and prints it, and the images stay:

```sh
fly ssh console -a <app> -C "rm /var/lib/registry/auth/htpasswd"
fly apps restart <app>
fly logs -a <app> --no-tail | grep 'default user'
```

## Known limits

- **One user.** To add more, write your own `htpasswd` file with bcrypt passwords on the volume.
- **Every user can delete every image,** and a deleted image still takes space. To free it, run `fly ssh console -a <app> -C "registry garbage-collect --delete-untagged /etc/distribution/config.yml"` while nobody pushes, then `fly apps restart <app>`. This also removes images with no tag.
- **After a stop, the first request waits about 3 s.**
- **Each request checks the password with bcrypt.** With 10 clients at once, a manifest took about 0.7 s.
- **256 MB is the size,** the smallest there is. With 10 clients pulling a 31 MB layer for 30 seconds (87 pulls, 2.7 GB) and then 10 clients reading a manifest for 20 seconds (268 requests), no request failed, and 142 MB stayed free.
- Not tested: a full volume and its growth, and images for other platforms.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Start the Machine first.** `fly ssh` needs a running Machine, so open the app's address before you use it. It doesn't count as traffic, so for a long cleanup or copy, set `auto_stop_machines` to `"off"` in `fly.toml` and deploy first.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** run `fly ssh sftp get -R /var/lib/registry` for a copy of the images and the password file. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Add a user:** run `docker run --rm --entrypoint htpasswd httpd:2 -Bbn <user> <password>` on your computer. In `fly ssh console`, add the line it prints with `printf '\n%s\n' '<line>' >> /var/lib/registry/auth/htpasswd`. To remove a user, delete their line with `vi`.
- **List the images:** `curl -u docker https://<app>.fly.dev/v2/_catalog`. `/v2/<image>/tags/list` lists the tags of one.
- **Delete an image:** use the digest that `docker buildx imagetools inspect <app>.fly.dev/<image>:<tag>` shows: `curl -u docker -X DELETE https://<app>.fly.dev/v2/<image>/manifests/<digest>`. Then free the disk space with the `garbage-collect` command in Known limits.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 21 s |

With no password and with a wrong one, the registry answered 401. With the logged password, `docker login` worked, and an image was pushed and pulled back. The images and the password survived a restart and a redeploy. An app on 3.1.4 upgraded to 3.1.5 with one deploy, and kept its images and password. The lost-password steps above were last tested on 3.1.4: they gave a new password, the old one stopped working, and the images stayed.

The logo is [`distribution-logo.svg`](https://github.com/distribution/distribution/blob/fc2200e74c2adf7378c96147770e1c13f1fb286f/distribution-logo.svg) from the distribution repo. Distribution™ is a trademark of The Linux Foundation. Docker is a trademark or registered trademark of Docker, Inc. in the United States and/or other countries.
