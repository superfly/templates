Put your code on a Git server that no company can sell, close or change under you. [Forgejo](https://forgejo.org) is a free, open source alternative to GitHub that you host yourself, developed by a community under the non-profit Codeberg. It has repositories, pull requests with code review, issues, project boards, a wiki, a package registry and built-in CI, in an interface that GitHub users know already. People pick it because all of it is free software, with no paid edition holding features back.

This template runs Forgejo on Fly.io with a disk for your repositories and an HTTPS address, ready for your first push a few minutes after you choose Deploy.

## What you can do with Forgejo

- **Keep private work private.** Create as many private repositories as you like, for clients, side projects or a whole organization, with no price per person.
- **Review changes before they land.** Protect the main branch, ask for approvals, and discuss a pull request line by line.
- **Leave GitHub without leaving your history.** The importer brings a repository with its issues, pull requests, wiki, labels and releases.
- **Hold a mirror for the bad day.** Copy a GitHub repository into Forgejo, or push from Forgejo to GitHub, so one locked account doesn't stop your work. To keep a GitHub copy in sync by itself, keep the Machine on. The deploy notes show the setting.
- **Publish packages beside the code.** One registry holds container images and npm, PyPI, Maven, Cargo and other packages.
- **Run tests on every push.** Forgejo Actions uses workflow files that look like GitHub's, on a runner you add.

## Forgejo compared with other tools

### Forgejo vs Gitea

Forgejo started in 2022 as a copy of Gitea, after a company took over Gitea's name and domains, and since 2024 the two have been developed apart. They still look alike and do most of the same things. Forgejo is run by a community under a non-profit, publishes only free software, and is working on federation, so that separate servers can talk to each other. Gitea has a company behind it that sells support, hosting and an enterprise edition. Pick Forgejo if you care who controls the project. Pick Gitea if you want a contract with its makers. Fly.io has a template for each.

### Forgejo vs GitHub

GitHub is where most open source projects and contributors are, and its hosted CI needs no setup. It is also owned by Microsoft, closed source, and free or paid on terms you don't set. Forgejo gives you the same daily routine on a server you control. Pick GitHub if you want strangers to find and join your project. Pick Forgejo for private code, for a team that wants to own its tools, or for a second home for what you publish.

### Forgejo vs GitLab

GitLab covers planning, security scans, deployment and compliance, and large companies use all of it. It needs a far bigger server and more care. Pick GitLab if you want its deep CI/CD in one product. Pick Forgejo if you want code review and issues on a small server that is easy to look after.

## Codeberg or self-hosting

You can use Forgejo without running it. [Codeberg](https://codeberg.org), the non-profit behind the project, runs a public copy that is free for open source work. It is a good home for a public project. Its rules allow private repositories only in support of open source work and for small personal things.

A server of your own is for the rest: client code, company projects and anything that needs its own rules. What usually stops people is the server around it, with a disk, HTTPS, a reverse proxy and the right clone address. This template sets those up for you.

## Hosting Forgejo on Fly.io

This template runs Forgejo from its official image on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the repositories, the database and the settings. The next page view or `git pull` starts it again. The version is Forgejo's long-term support release, which gets security fixes for longer than the regular releases. The launch sets the app's HTTPS address as the clone address and generates the key that encrypts saved secrets, so there is no setup page to fill in.

## Why run Forgejo on Fly.io

- **A quiet Git server costs almost nothing.** Most repositories sleep at night and on weekends. The Machine stops, and you pay for the disk until the next `git` command wakes it.
- **Clone addresses work the first time.** Forgejo knows its public address from the start, so the link you copy is the link that works.
- **Your code is on an encrypted disk that grows with it.** The Volume gets bigger by itself when it fills up, is encrypted at rest, and Fly.io takes a snapshot of it every day and keeps each one for 5 days.
- **You choose the country.** Pick the region where your code should live, which helps when a client or a law asks where it is.
- **New accounts wait for you.** Strangers can ask for an account, and nothing happens until you approve it.

## After you deploy

1. Open Forgejo and register right away. The first account becomes the admin.
2. Create a repository, or import one from GitHub.
3. Clone it over HTTPS and push your first commit.
4. Let teammates register, then activate their accounts in Site Administration.

The deploy notes below cover updates, backups, closing sign-up and CI runners.

## Questions

### Is Forgejo free?

Yes. Forgejo is free software under the GPL, for companies too, with no paid edition and no limit on users or private repositories. On Fly.io you pay for the server.

### How much does it cost to self-host Forgejo?

{cost} The software costs nothing, so the cost is one small Machine and a Volume. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### Can I move my repositories from GitHub to Forgejo?

Yes. Choose New Migration, paste the repository's address and an access token, and Forgejo copies the code, issues, pull requests, wiki and releases. Users, permissions and old CI runs don't come along.

### Can I move from Gitea to Forgejo?

From an older version, yes. Forgejo can take over the data of Gitea 1.22 and earlier, by way of Forgejo 10. The two have grown apart since, so from a newer Gitea, import each repository through New Migration.

### Does Forgejo have CI/CD?

Yes. Forgejo Actions reads workflow files in a format close to GitHub Actions, so many of them run with small changes. The jobs run on a runner that you add, on any computer you like.

### Who is behind Forgejo?

A community of contributors, under Codeberg e.V., a non-profit association in Germany. Codeberg's own site runs on Forgejo.

### Is my code safe?

Repositories are private when you say so, new accounts wait for your approval, and Forgejo supports two-factor sign-in. The data is on a Volume of your own, encrypted at rest. Git works over HTTPS only, with SSH closed.

### What are the alternatives to Forgejo?

Gitea, for a very similar server from a company. GitHub or GitLab, for a hosted service. Codeberg, for a free public home on Forgejo itself. OneDev, for more built-in pipelines on a bigger server.

## Deploy Forgejo on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you register the first account, import a repository and push to a Git server that answers to you.

## Links

- [Forgejo website](https://forgejo.org)
- [Forgejo source on Codeberg](https://codeberg.org/forgejo/forgejo)
- [Forgejo docs](https://forgejo.org/docs/latest/)
- [Forgejo and Gitea compared](https://forgejo.org/compare-to-gitea/)
- [Fly.io's Free plan](https://docs.fly.io/about/free-plan)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)

The [Forgejo logo](https://codeberg.org/forgejo/meta/src/branch/readme/branding) is by [Caesar Schinas](https://caesarschinas.com/), under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.
