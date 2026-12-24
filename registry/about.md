Docker Registry is the open source server behind the `registry` image. It stores the container images you push and gives them back on `docker pull`, under an address of your own. The project is called Distribution and is free under the Apache 2.0 license.

## What you can do with Docker Registry

- Push images from a CI job, then pull them on your servers or in a Kubernetes cluster.
- Keep your own base images and start a Dockerfile with `FROM <app>.fly.dev/base`.
- Copy the public images you depend on into it, so a build doesn't fail when the original is gone.
- Store Helm charts and other OCI artifacts.

## Hosting Docker Registry on Fly.io

Docker Registry is one program with an API and no web page. It keeps images in a folder or in S3-compatible storage, and its docs call the folder suitable for development or small deployments. It needs HTTPS, because Docker sends the password with each request.

This template runs Docker Registry on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the images and the password file. The Volume grows as it fills, up to the limit in `fly.toml`. Every push and pull needs a password, and the registry makes the first user, `docker`, on its first start.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it. `fly ssh` needs a running Machine, so open the app's address before you use it. It doesn't count as traffic, so for a long cleanup or copy, set `auto_stop_machines` to `"off"` in `fly.toml` and deploy first.

1. Save the password right away, before the log drops it: `fly logs --no-tail | grep 'default user'`.
2. Run `docker login <app>.fly.dev -u docker`. Then tag an image as `<app>.fly.dev/myimage` and push it.
3. To add a user, run `docker run --rm --entrypoint htpasswd httpd:2 -Bbn <user> <password>` on your computer. In `fly ssh console`, add the line it prints with `printf '\n%s\n' '<line>' >> /var/lib/registry/auth/htpasswd`. To remove a user, delete their line with `vi`.
4. To delete an image, use the digest that `docker buildx imagetools inspect <app>.fly.dev/<image>:<tag>` shows: `curl -u docker -X DELETE https://<app>.fly.dev/v2/<image>/manifests/<digest>`. To free the disk space, run `fly ssh console -C "registry garbage-collect --delete-untagged /etc/distribution/config.yml"` while nobody pushes, then `fly apps restart <app>`. The cleanup also removes images with no tag.
5. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
6. Fly.io snapshots the Volume every day and keeps each snapshot for 5 days. For a copy of your own, run `fly ssh sftp get -R /var/lib/registry`.

## Why run Docker Registry on Fly.io

- **`docker login` works from the first deploy.** Docker expects HTTPS from a registry, and the app's address has it.
- **Between builds, you pay only for storage.** A stopped Machine isn't billed for CPU or memory, and the next push or pull starts it.
- **Private images sit on an encrypted disk.** The layers and the password file are on a Volume encrypted at rest.

## Questions

### Do I need this to deploy my own images on Fly.io?

No. Every Fly.io app already has a private registry at `registry.fly.io/<app>`. Run your own for images that other servers or people pull.

### Can I give someone pull access only?

No. Every user in the password file can pull, push and delete every image.

### How do I see which images are stored?

Run `curl -u docker https://<app>.fly.dev/v2/_catalog` to list the images. `/v2/<image>/tags/list` lists the tags of one.

### I lost the password. How do I get back in?

Open the app's address, so the Machine runs. Run `fly ssh console -C "rm /var/lib/registry/auth/htpasswd"`, then `fly apps restart <app>`. `fly logs --no-tail | grep 'default user'` shows a new password for `docker`. Your images stay, but users you added are gone.

## Links

- [Docker Registry website](https://distribution.github.io/distribution/)
- [Docker Registry source on GitHub](https://github.com/distribution/distribution)
- [Configuration](https://distribution.github.io/distribution/about/configuration/)
- [Garbage collection](https://distribution.github.io/distribution/about/garbage-collection/)
- [Volume snapshots on Fly.io](https://docs.fly.io/volumes/snapshots)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
