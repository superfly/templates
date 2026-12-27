Share your team's npm packages without making them public and without a monthly price for each person. [Verdaccio](https://verdaccio.org) is a free, open source private npm registry that you host yourself. Your team publishes to it with plain `npm publish`, and everyone installs from it as usual. It also passes public packages through from npmjs.com and keeps a copy of each one, so installs still work when npm has a bad day. It works with npm, pnpm, Yarn and Bun.

This template runs Verdaccio on Fly.io, closed to strangers, with a disk for your packages and an HTTPS address for laptops and CI.

## What you can do with Verdaccio

- **Reuse code across projects.** Put your UI kit, API client or lint rules in a private package, and stop copying files between repositories.
- **Keep building when npmjs.com is down.** Packages you installed before come from Verdaccio's copy.
- **Fix a dependency today.** Publish a patched version under the same name, and your projects use it while you wait for the real fix.
- **Slow down bad releases.** Hide versions that are only a few days old, so a hijacked package has time to be found before you install it.
- **Rehearse a release.** Publish to your own registry first, install the result in a test project, then publish to the world.
- **Speed up CI.** Point the build at one registry for both your private packages and the public ones.

## Verdaccio compared with other tools

### Verdaccio vs npm private packages

npm's own paid plans let you publish private packages next to the public ones. There is nothing to run, access is per user and team, and you pay for each member. Verdaccio has no price per person and keeps the packages on your own server, one small enough to fit in Fly.io's Free plan. Pick npm if you want zero upkeep and have a small team. Pick Verdaccio if many people or build servers need access, or if you want the cached copies too.

### Verdaccio vs GitHub Packages

GitHub Packages hosts npm packages beside your code. Each person and each server needs a GitHub token to install, and the package name has to match the GitHub account. That is fine when the whole team is on GitHub. Verdaccio doesn't care where your code is, uses any package name, and acts as a cache for the public registry.

### Verdaccio vs JFrog Artifactory and Sonatype Nexus

Artifactory and Nexus store every kind of package: npm, Maven, Docker, Python and more, with roles and security scans. They are the standard in large companies and a lot of software for a small one. Verdaccio does npm only, in one light Node.js server. Pick Artifactory or Nexus for many languages. Pick Verdaccio for a JavaScript team.

### Verdaccio vs the registry in Gitea

Gitea and OneDev have npm registries too, next to your Git repositories. They don't cache public packages for you. Pick them if you host your Git server anyway. Fly.io has a template for each.

## Hosting Verdaccio on Fly.io

A registry has to be reachable from every laptop and every build server, and closed to everyone else. This template runs Verdaccio from its official image on one VM, which Fly.io calls a Machine, with a disk of its own, a Volume, for the packages, the cached copies and the accounts. The Machine stops when nobody uses it and starts again on the next install. Verdaccio's usual settings let anyone read packages and create an account. This template changes that. Installs need a sign-in, and after your account is made, sign-up is closed.

## Why run Verdaccio on Fly.io

- **CI and laptops use one address.** There is no VPN to join, and strangers get nothing without an account.
- **You pay for disk between installs.** The Machine stops when the builds are done, and the next `npm install` starts it.
- **Quick installs with signed-in users.** The template sets up token sign-in, so Verdaccio doesn't check a password for each of a project's hundreds of packages.
- **Your private code is on an encrypted disk.** Fly.io takes a snapshot of the Volume every day and keeps each one for 5 days.

## After you deploy

1. Create your account right away with `npm adduser` and your app's address. After the first one, sign-up is closed.
2. Add one line to your project's `.npmrc`, so your company's scope comes from Verdaccio.
3. Run `npm publish` in a package.
4. Install it in another project.

The deploy notes below cover teammates, protected package names, updates and backups.

## Questions

### Is Verdaccio free?

Yes. It is open source under the MIT license, with no paid edition and no limit on packages or people. You pay Fly.io for the server and the disk.

### How much does it cost to host a private npm registry?

{cost} With Verdaccio the software costs nothing, so the cost is one small Machine and a Volume. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Verdaccio?

npm's paid plans, for no upkeep. GitHub Packages, if your team is on GitHub. Artifactory or Nexus, if you store packages for many languages.

### Do public packages still work?

Yes. When Verdaccio doesn't have a package, it gets it from npmjs.com, gives it to you and keeps a copy. Your lockfiles and commands stay the same.

### Does Verdaccio work with pnpm, Yarn and Bun?

Yes. They all read the registry address from their settings, as npm does. pnpm and Yarn may refuse a version that you published in the last day, and one setting makes an exception for your own packages.

### Who can publish packages?

Only people with an account on your Verdaccio. You open sign-up for each teammate and close it again, and rules in the settings file can limit a package to certain names.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and set Verdaccio's public address to the new one, so download links use it.

## Deploy Verdaccio on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you create your account and run your first private `npm publish`.

## Links

- [Verdaccio website](https://verdaccio.org)
- [Verdaccio source on GitHub](https://github.com/verdaccio/verdaccio)
- [Verdaccio docs](https://verdaccio.org/docs/what-is-verdaccio)
- [Package access rules](https://verdaccio.org/docs/packages)
- [Fly.io's Free plan](https://docs.fly.io/about/free-plan)

The [Verdaccio logo](https://verdaccio.org/docs/logo) is by Breno Rodrigues, under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license.
