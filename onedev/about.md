Plan the work, review the code and ship the build without three different tools. OneDev is a self-hosted Git server with issues, pull requests, CI/CD pipelines and package registries in one app, and an open source alternative to GitHub, GitLab and Jira. The parts know about each other. Open an issue, and you see the commits that fixed it and the build that shipped it. The Community Edition is free, with no limit on users.

This template runs OneDev on Fly.io with an admin account, a disk for your code and an HTTPS address, so you can create your first project a few minutes after you choose Deploy.

## What you can do with OneDev

- **Find code the way your editor does.** Search by symbol in any commit, and jump from a use to its definition in the browser.
- **Talk about any line at any time.** Comment on code when you read it, not only when it is part of a pull request.
- **Let issues move by themselves.** A commit that says "Fix #14" can close the issue, and a finished build can mark it as released.
- **Make a pipeline without YAML.** A visual editor builds the CI/CD job, and OneDev keeps it as code in the repository.
- **Ship packages from the same place.** Publish Docker images and npm, Maven, PyPI, NuGet or Helm packages next to the source.
- **Set the rules once.** Ask for two reviewers from a group, or for a passing build, before anything reaches the main branch.

## OneDev compared with other tools

### OneDev vs GitLab

GitLab is the big all-in-one platform, with more features, more integrations and more people who know it. It also needs far more memory, and some of its best features are in paid tiers. OneDev puts the daily work of a small team in one lighter server. Pick GitLab for a large company with compliance needs. Pick OneDev if you like the all-in-one idea and don't want to look after a big installation.

### OneDev vs GitHub

GitHub has the community, the marketplace and hosted runners. OneDev has no public crowd, and in return your code stays on your server and nobody charges for each user. Its issues also go further, with custom fields and states that change by rule. Pick GitHub for open source. Pick OneDev for a team that wants its own process.

### OneDev vs Gitea

Gitea is a small, quick Git server that looks like GitHub. OneDev is bigger, with symbol search, a pipeline editor and issue workflows. Pick Gitea for simple hosting and code review on a small machine. Pick OneDev if you would otherwise add Jira and a CI server next to it. Fly.io has a template for each.

### OneDev vs Jenkins and Jira

Many teams run Jenkins for builds and Jira for issues, and spend time on the links between them. OneDev has both, so a build, a commit and an issue already belong together. Jenkins still wins when you depend on one of its many plugins.

## Hosting OneDev on Fly.io

OneDev is a Java app that wants a real share of memory and a disk it can keep. This template runs it from the official image on one VM, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database, the repositories and the attachments. The Machine is sized so that OneDev starts well. It stops when nobody uses it and starts again on the next visit. A fresh OneDev shows an open setup page to its first visitor. Here the launch fills it in, creates the admin account and saves the HTTPS address, so nobody can get there before you.

## Why run OneDev on Fly.io

- **Pay for working hours.** The Machine stops when the team goes home, and evenings and weekends cost only the disk.
- **Nothing to claim, nothing to race.** Your admin account exists before the address is public.
- **Clone addresses work at once.** The app's HTTPS address is already OneDev's server address, so the clone link you copy is right.
- **Code and history in one safe place.** The Volume is encrypted at rest, and Fly.io takes a snapshot of it every day and keeps each one for 5 days.

## After you deploy

1. Save the admin password from the deploy and sign in as `admin`.
2. Turn off self sign-up under Administration, Security Settings, and add your team.
3. Create a project and push to it over HTTPS.
4. For CI/CD, connect a computer that has Docker as an agent.

The deploy notes below cover updates, backups, agents and a lost password.

## Questions

### Is OneDev free?

Yes. The Community Edition is open source under the MIT license, for companies too, with Git hosting, issues, CI/CD and packages. The Enterprise Edition adds features such as high availability and support, for a price per user on [OneDev's pricing page](https://onedev.io/pricing).

### How much does it cost to self-host OneDev?

The software costs nothing, so the cost is one Machine, which stops when idle, and a Volume. This page shows the most it costs in a month before you deploy. A team that works office hours pays for a part of that.

### What are the alternatives to OneDev?

GitLab, for the largest feature list. GitHub, for a hosted service and open source. Gitea, for a lighter Git server. Jenkins with a separate issue tracker, if you already have both.

### Can OneDev run my CI/CD jobs on Fly.io?

OneDev plans the jobs and shows the results on Fly.io, and the jobs run on an agent that you connect. The agent is any computer with Docker, such as a build server or a spare desktop. It connects out to OneDev, so it needs no open port.

### Can I import from GitHub or GitLab?

Yes. OneDev imports projects and issues from GitHub, GitLab, Gitea and Bitbucket, and issues from Jira and YouTrack. Push the repository, or let the importer clone it.

### Can people see my code without an account?

No. Anonymous access is off by default, and a new account sees a project only when you give it a role there. Turn off self sign-up on your first visit, so that only people you add can have an account.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and change the server address in OneDev's system settings, so clone links and emails use it.

## Deploy OneDev on Fly.io

Choose Deploy, enter your email, and pick a name and a region. Fly.io creates the Machine, the Volume, the admin account and the HTTPS address, and a few minutes later your code, issues and builds have one home.

## Links

- [OneDev website](https://onedev.io)
- [OneDev source on GitHub](https://github.com/theonedev/onedev)
- [OneDev docs](https://docs.onedev.io)
- [Community and Enterprise editions](https://onedev.io/pricing)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
