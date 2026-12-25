Every push builds, tests and ships your code, on a server that you control. [Jenkins®](https://www.jenkins.io) is the open source automation server that teams have trusted with their releases for well over a decade. You describe the work in a `Jenkinsfile` next to your code, and Jenkins runs it on each commit, on a schedule, or when you press a button.

This template puts Jenkins on Fly.io with a web address, HTTPS and a disk that keeps every job and build. You have your first pipeline running a few minutes after the deploy, with no server to prepare and no Java to install.

## What you can do with Jenkins

- **Test every pull request.** Connect GitHub, or GitLab or Bitbucket with their plugins, and Jenkins finds your branches, builds each one and reports the result back on the pull request.
- **Deploy without a checklist.** Put the steps of a release in a pipeline, with a pause where a person has to approve it.
- **Run the night shift.** Database copies, reports, clean-up scripts and long test suites start on time, and you get the log of each run.
- **Use the tools you have.** More than 2,000 plugins connect Jenkins to Slack, Jira, Docker, Kubernetes, AWS and most of what your team uses.
- **Build on any computer.** Connect a Mac for iOS apps, a big server for heavy jobs, or a machine in your office that can reach the private network.
- **Let an AI agent look at a failed build.** With the MCP Server plugin, a tool such as Claude Code can read jobs and logs, and start builds.

## Jenkins compared with other tools

### Jenkins vs GitHub Actions

GitHub Actions is built into GitHub and is the easy choice when your code is there and the included minutes are enough. Jenkins works with any Git host, keeps your secrets and logs on your server, and has no bill per minute. Pick Actions for the least work. Pick Jenkins when builds are long, private or spread over several Git hosts.

### Jenkins vs GitLab CI

GitLab CI is part of GitLab, so code, issues and pipelines sit in one product. That is a strength if you use all of it. Jenkins doesn't ask you to move your code, and its plugins reach further. Pick GitLab for one big platform, and Jenkins for automation around the tools you already have.

### Jenkins vs CircleCI

CircleCI is a hosted service with quick start-up and ready-made build images, and its price follows your usage. Jenkins costs the same in a busy month as in a quiet one, and you decide what runs where. The trade is that you update it yourself.

### Jenkins vs OneDev or Semaphore

OneDev is a Git server with its own pipelines, good for a team that wants code and builds in one light app. Semaphore gives Ansible, Terraform and shell scripts a clean web page. Jenkins is the one to pick when you need long pipelines and a plugin for almost everything. Fly.io has a template for each of them too.

## Hosted CI or self-hosting

Hosted CI is comfortable until the minutes run out, or until a build needs something that the provider doesn't have. With your own Jenkins there are no minutes, no limit on users or jobs, and your deploy keys stay on your own server. You choose the plugins and when to update.

The usual pain is the server under it. That part is done here: the address, the certificate, the disk and the daily snapshots come with the deploy, and an update is one line in a file.

## Hosting Jenkins on Fly.io

The template runs the official long-term support version of Jenkins on one always-on Machine. Jobs, plugins, users and credentials are on a disk that grows as your build history does.

Two builds run at the same time on the server itself, which suits shell scripts, Java builds and deploy jobs. Docker isn't available there. For Docker images and heavy builds, connect another computer as an agent: it needs one command and calls Jenkins over HTTPS, so there is no firewall to open.

## Why run Jenkins on Fly.io

- **No sleep between builds.** The server stays on, so a push at midnight starts a build at midnight.
- **Closed from the first minute.** Jenkins asks for a password that only you can read, before anybody can set it up.
- **A fixed price.** Run ten builds a day or five hundred. The server costs the same.
- **More power when you need it.** Change one line to give your builds more memory.
- **Snapshots each day.** Fly.io keeps five days of them, so a bad plugin update isn't the end of your history.

## After you deploy

1. Run the command that prints the setup password. It needs [flyctl](https://docs.fly.io/flyctl/install) on your computer. Then finish the setup right away.
2. Choose the suggested plugins, and make your admin account.
3. Make a new item, choose Multibranch Pipeline, and point it at your repository.
4. Add a `Jenkinsfile` to the repository, and push.

The deploy notes below cover agents, backups, updates and a move from an old Jenkins server.

## Questions

### Is Jenkins free?

Yes. Jenkins is open source under the MIT license, with no paid edition, no limit on users and no license key.

### How much does it cost to self-host Jenkins?

{cost} The price covers the server and its disk. The disk grows with your build history, and outbound traffic is extra. Agents on your own computers add nothing to it.

### Can Jenkins build Docker images here?

Yes, with an agent. The server has no Docker of its own, so connect a computer that has it, and send those jobs there with a label. The rest of your jobs can stay on the server.

### Does Jenkins work with GitHub?

Yes. The suggested plugins include the GitHub connection. Add an access token or a GitHub App, and Jenkins builds each branch and pull request, and starts when a webhook tells it about a push.

### Can I move my existing Jenkins to Fly.io?

Yes. Everything is in one folder, the Jenkins home. Copy it to the new server, and your jobs, history, users and credentials come along. The deploy notes have the commands.

### How much memory does Jenkins need?

The Machine in this template is good for a small team and two builds at a time. For more builds at once, add memory or an agent.

### Is Jenkins still worth it?

For a small open source project on GitHub, Actions is simpler. For private networks, long builds, unusual hardware or many Git hosts, few tools can do as much as Jenkins.

### What are the alternatives to Jenkins?

GitHub Actions, GitLab CI and CircleCI, if you want a hosted service. OneDev, Semaphore, Woodpecker CI and TeamCity, if you want to run it yourself.

## Deploy Jenkins on Fly.io

Choose Deploy, pick a region and a name, and wait for the address. Then read the setup password, make your account, and let the next push do the work.

## Links

- [Jenkins website](https://www.jenkins.io)
- [Jenkins source code](https://github.com/jenkinsci/jenkins)
- [Jenkins pipeline documentation](https://www.jenkins.io/doc/book/pipeline/)
- [Jenkins plugins](https://plugins.jenkins.io/)
- [Build agents](https://www.jenkins.io/doc/book/managing/nodes/)
- [Custom domains on Fly.io](https://fly.io/docs/networking/custom-domain/)

Jenkins® is a registered trademark of LF Charities Inc. The logo is by the [Jenkins project](https://www.jenkins.io), under the [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) license.
