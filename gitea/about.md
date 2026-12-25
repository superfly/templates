Keep your code, your issues and your packages on a Git server that belongs to you. Gitea is a free, open source alternative to GitHub and GitLab that you host yourself. It has the parts a team uses every day: repositories, pull requests with code review, issues, project boards, a wiki, a package registry and CI that runs workflows written for GitHub Actions. If you know GitHub, you know your way around Gitea on the first day, and there is no price per user.

This template runs Gitea on Fly.io with a disk for your repositories and an HTTPS address, ready for your first push a few minutes after you choose Deploy.

## What you can do with Gitea

- **Give every project a private home.** Make as many private repositories as you like, for client work, side projects or a whole company.
- **Review code before it lands.** Protect the main branch, ask for approvals and discuss changes line by line in a pull request.
- **Move in from GitHub or GitLab in minutes.** The importer brings the repository with its wiki, issues, pull requests and releases.
- **Keep a second copy of what matters.** Mirror a GitHub repository into Gitea, or push your commits from Gitea out to GitHub.
- **Publish packages next to the code.** One registry holds container images and npm, PyPI, Maven, Go and Cargo packages.
- **Tell the team what happened.** Send pushes, issues and reviews to Slack, Discord, Matrix, Microsoft Teams or Telegram.

## Gitea compared with other tools

### Gitea vs GitHub

GitHub is where most open source lives, and nothing matches its community, its marketplace and its hosted CI. Gitea gives you the same way of working on a server you control, with no per-user plan and no rules but your own, on a server small enough to fit in Fly.io's Free plan. Pick GitHub if you want outside contributors to find you. Pick Gitea for private work, for code that has to stay on your own server, or as a second home for repositories you can't afford to lose.

### Gitea vs GitLab

GitLab covers the whole path from planning to security scans, and large companies use all of it. It is also heavy, and its docs ask for many times the memory that a small Gitea needs. Pick GitLab if you want its deep CI/CD and compliance features in one place. Pick Gitea if you want a fast Git server with code review and issues that runs on a small machine.

### Gitea vs Forgejo

Forgejo began as a copy of Gitea and is now developed on its own, under the non-profit Codeberg. The two still look much alike. Pick Forgejo if you want a project run by a non-profit. Pick Gitea if you want a company behind it that also sells support and hosting.

### Gitea vs OneDev

OneDev adds code search by symbol, a visual pipeline editor and issues that change state by themselves. It needs more memory. Gitea is lighter and looks more like GitHub. Fly.io has a template for each.

## Gitea Cloud or self-hosting

Gitea's makers sell Gitea Cloud, a managed instance in the region you choose, and an Enterprise edition with single sign-on and audit logs. They suit a company that wants a contract and a support team. See the [Gitea pricing page](https://about.gitea.com/pricing/).

Self-hosting is the free edition, with every feature on this page. What usually stops people is the server around it, with a disk for the repositories, HTTPS, a reverse proxy and the right clone address. This template sets those up for you.

## Hosting Gitea on Fly.io

The template runs Gitea from its official image on one VM, which Fly.io calls a Machine, with a disk of its own, a Volume, for the repositories, the database and the settings. The Machine stops when nobody uses it, and the next page view or `git pull` starts it again. There is no setup page to fill in. The launch chooses the database, sets the app's HTTPS address as the clone address, and generates the key that encrypts saved secrets.

## Why run Gitea on Fly.io

- **A quiet Git server costs almost nothing.** Nobody pushes at night. The Machine stops, and you pay for the disk until the next `git` command wakes it.
- **Clone addresses are right from the start.** Git over HTTPS works with the address you see in the browser, with no proxy settings to repair.
- **Your code is on an encrypted disk.** Fly.io takes a snapshot of the Volume every day and keeps each one for 5 days.
- **Near your deploys.** If your apps run on Fly.io, the code and the apps sit with one provider, in regions you pick.

## After you deploy

1. Open Gitea and register right away. The first account becomes the admin.
2. Create a repository, or import one from GitHub.
3. Clone it over HTTPS and push your first commit.
4. Let teammates register, then activate their accounts in Site Administration.

The deploy notes below cover updates, backups, closing sign-up and CI runners.

## Questions

### Is Gitea free?

Yes. Gitea is open source under the MIT license, for companies too, with no limit on users or private repositories. The Enterprise edition and Gitea Cloud are paid. On Fly.io you pay for the server.

### How much does it cost to self-host Gitea?

The software costs nothing, so the cost is one small Machine, which stops when idle, and a Volume. This page shows the most it costs in a month before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Gitea?

GitHub and GitLab, if you want a hosted service. Forgejo, if you want a non-profit project. OneDev, if you want pipelines and issue workflows built in, and have more memory to give it.

### Can I move my repositories from GitHub to Gitea?

Yes. Choose New Migration, paste the repository's address and an access token, and Gitea copies the code, issues, pull requests, wiki and releases. Users, permissions and old CI runs don't come along.

### Does Gitea have CI/CD?

Yes. Gitea Actions uses workflow files in the same format as GitHub Actions, so many of them run with few changes. The jobs run on a runner that you add, on any computer you like.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and set Gitea's root address to the new one, so clone links use it.

### Is my code safe?

Repositories are private when you say so, new accounts wait for your approval, and Gitea supports two-factor sign-in. The data is on a Volume of your own, encrypted at rest. Git works over HTTPS only, with SSH closed.

## Deploy Gitea on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you register the first account, import a repository and push to a Git server of your own.

## Links

- [Gitea website](https://about.gitea.com)
- [Gitea source on GitHub](https://github.com/go-gitea/gitea)
- [Gitea docs](https://docs.gitea.com)
- [Gitea pricing](https://about.gitea.com/pricing/)
- [Fly.io's Free plan](https://docs.fly.io/about/free-plan)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
