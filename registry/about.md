Push and pull your own container images, with no pull limits and no count of private repositories. [Docker Registry](https://distribution.github.io/distribution/) is the open source server behind the `registry` image, and the simplest self-hosted alternative to Docker Hub. It works with the commands you already know, `docker push` and `docker pull`, under an address of your own. The images your CI builds, the base images your team shares and copies of public images all have one private place.

This template runs a private Docker Registry on Fly.io with a password, a disk that grows and an HTTPS address, so `docker login` works a minute after you deploy.

## What you can do with Docker Registry

- **Ship private images to any server.** Build in CI, push once, and pull on a VPS, a Kubernetes cluster or a device in the field.
- **Stop running into pull limits.** Keep the public images you depend on in your own registry, and pull them as often as your builds need.
- **Survive a missing image.** When a public image is deleted or changed, your copy still builds.
- **Share a base image.** Start each Dockerfile with `FROM <app>.fly.dev/base`, and the whole team builds on the same thing.
- **Store more than containers.** Helm charts and other OCI artifacts go in the same registry.
- **Hand images to a customer.** Give them an address and a password, with no account to create anywhere.

## Docker Registry compared with other tools

### Docker Registry vs Docker Hub

Docker Hub is the default home for public images, with a web page, teams and a huge library of ready-made images. Its free plan limits pulls and private repositories, and the paid plans charge for each person. Your own registry has no such limits, and the images never leave your server. Pick Docker Hub to publish images for the world. Pick Docker Registry for private images and for builds that pull all day.

### Docker Registry vs Harbor

Harbor is a complete registry for companies, with a web page, projects, roles, vulnerability scans, signing and copies between sites. It is also a set of services that somebody has to run. Docker Registry is one small program. Pick Harbor when security teams need reports and roles. Pick Docker Registry when you need a place to push and pull.

### Docker Registry vs GitHub Container Registry

If your code is on GitHub, its container registry is close by, and access follows your GitHub teams. Pick it if everyone who pulls has a GitHub account. Pick your own registry if servers, customers or other Git hosts need the images too, and you don't want to give out GitHub tokens.

### Docker Registry vs the registry in Gitea

Gitea and OneDev also store container images, next to the code. If you plan to host your Git server too, one of them may be all you need. Fly.io has a template for each.

## Hosting Docker Registry on Fly.io

A registry needs three things before Docker will talk to it: HTTPS, a password file and a disk that doesn't fill up. This template has all three. It runs the official image on one VM, which Fly.io calls a Machine, with a disk of its own, a Volume, for the images. The Volume grows as it fills, up to a limit that you can change. The registry makes its first user and a random password at the first start. The Machine stops when nobody pushes or pulls, and starts again on the next request.

## Why run Docker Registry on Fly.io

- **HTTPS that Docker trusts.** There is no certificate to make and no "insecure registry" setting to copy to every computer.
- **You pay for storage, not for waiting.** Between builds the Machine is stopped, and only the disk costs money.
- **Room when you need it.** The disk grows by itself, so a busy week of builds doesn't end in a failed push.
- **Private images on an encrypted disk.** Layers and the password file are encrypted at rest, and every push and pull needs a sign-in.

## After you deploy

1. Read the generated password in the app's log right away. The deploy notes give the command.
2. Run `docker login` with your app's address and the user `docker`.
3. Tag an image with the address and push it.
4. Pull it from another computer to see that it works.

The deploy notes below cover more users, deleting images, updates and backups.

## Questions

### Is Docker Registry free?

Yes. The project is called Distribution™, it belongs to the Cloud Native Computing Foundation, and it is open source under the Apache 2.0 license. There is no limit on images, pulls or repositories. You pay Fly.io for the server and the storage. Docker is a trademark or registered trademark of Docker, Inc. in the United States and/or other countries.

### How much does it cost to host a private Docker registry?

{cost} The software costs nothing, so the cost is one small Machine and the Volume at its starting size. More images need more storage.

### What are the alternatives to Docker Registry?

Docker Hub or GitHub Container Registry, if you want a hosted service. Harbor, if you need roles and vulnerability scans. Gitea or OneDev, if you want a Git server with a registry inside.

### Do I need this to deploy my own apps on Fly.io?

No. Every Fly.io app already comes with a private registry for its own images. Run Docker Registry for images that other servers, clusters or people pull.

### Who can push and pull?

Only people with a user name and a password in the registry's password file. Everyone in that file can push, pull and delete, so give each person or server its own entry, and use Harbor if you need read-only users.

### Does it work with Kubernetes and Podman?

Yes. Anything that speaks the standard registry protocol works, such as Podman, containerd, BuildKit and Kubernetes with an image pull secret.

### Does it have a web page?

No. Docker Registry is an API, so you use it from `docker` and from scripts. You can list images with one `curl` command, and several open source projects add a web page on top.

## Deploy Docker Registry on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A minute later you sign in with `docker login` and push your first private image.

## Links

- [Docker Registry website](https://distribution.github.io/distribution/)
- [Docker Registry source on GitHub](https://github.com/distribution/distribution)
- [Configuration](https://distribution.github.io/distribution/about/configuration/)
- [Volume snapshots on Fly.io](https://docs.fly.io/volumes/snapshots)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
