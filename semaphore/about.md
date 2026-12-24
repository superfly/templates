Turn the scripts only you can run into buttons your whole team can press. Semaphore UI is an open source web interface for Red Hat's Ansible, HashiCorp's Terraform, OpenTofu, PowerShell and shell scripts, and a light alternative to AWX and Ansible Tower. It keeps the SSH keys and passwords your jobs need, runs them on a click, a schedule or a webhook, and saves the full output of every run. No more "it works from my laptop", and no more keys passed around in chat.

This template runs Semaphore UI on Fly.io, always on, with an admin account, a disk for its data and an HTTPS address.

## What you can do with Semaphore UI

- **Let others run a job safely.** A teammate presses Run on the deploy playbook and never sees the SSH key behind it.
- **Patch servers while you sleep.** Put updates and backups on a schedule, and read the result with your coffee.
- **Know who did what.** Each run keeps its log, its date and the name of the person who started it.
- **Plan and apply infrastructure from one page.** Run Terraform or OpenTofu, read the plan, then approve it.
- **Start a job from Git.** A push to GitHub or Bitbucket can call a webhook that runs the playbook.
- **Ask before you run.** A small form can ask for the version to install or the server to use.

## Semaphore UI compared with other tools

### Semaphore UI vs AWX

AWX is the open source project behind Red Hat's Ansible Automation Platform. It has deep access rules, workflows and inventories from every cloud, and it runs on Kubernetes. Its releases have been paused since 2024 while the project is rebuilt. Semaphore UI is one small program that runs anywhere and gets regular updates. Pick AWX if you have Kubernetes and a team that knows it. Pick Semaphore UI if you want to be running playbooks this afternoon.

### Semaphore UI vs Ansible Automation Platform

Ansible Tower is now part of Red Hat's Ansible Automation Platform. It is a commercial product with support, certified content and controls for large companies. If you need a vendor to call, it is the right choice. If you need a web page for your playbooks, Semaphore UI does that for free.

### Semaphore UI vs Rundeck

Rundeck, from PagerDuty, runs any kind of operations job and has many plugins. It is a larger Java app, and some of its features are only in the commercial version. Semaphore UI is made for Ansible and Terraform, so inventories, playbooks and plans feel at home. Pick Rundeck for runbooks across many tools. Pick Semaphore UI for infrastructure as code.

### Semaphore UI vs Jenkins

Jenkins can run a playbook, as it can run nearly anything, after you add plugins and write a pipeline. Semaphore UI understands Ansible from the first minute. Keep Jenkins for building software, and use Semaphore UI to look after servers.

## Hosting Semaphore UI on Fly.io

The template runs Semaphore UI from its official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database and the key that protects your saved passwords. Ansible, Terraform, OpenTofu, Terragrunt, Python and Bash are already in the image, so there is nothing to install. The launch creates the admin account, nobody can sign up on their own, and the app gets an HTTPS address.

## Why run Semaphore UI on Fly.io

- **Schedules that run.** The Machine stays on, so the nightly job doesn't depend on a laptop or a forgotten cron server.
- **Your keys are encrypted twice.** Semaphore encrypts the SSH keys and passwords you save, and the Volume under them is encrypted at rest too.
- **A private path to your apps.** Jobs can reach other apps in your Fly.io organization over its private network, with no public port.
- **Separate from what it manages.** When your servers have a problem, the tool that repairs them runs somewhere else.

## After you deploy

1. Save the admin password from the deploy and sign in.
2. In Key Store, add the SSH key that your servers accept.
3. Add the Git repository with your playbooks, and an inventory with your servers.
4. Create a task template and press Run.

The deploy notes below cover updates, backups, state files for Terraform and servers on a closed network.

## Questions

### Is Semaphore UI free?

Yes. The Community edition is open source under the MIT license, with no price per user. The Pro and Enterprise editions add controls and support for larger teams, and they are self-hosted too. See [Semaphore's plans](https://semaphoreui.com/pricing).

### How much does it cost to self-host Semaphore UI?

The software costs nothing, so the cost is one small Machine and a Volume. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Semaphore UI?

AWX, if you run Kubernetes and want the project behind Ansible Tower. Red Hat's Ansible Automation Platform, if you want support. Rundeck, for operations jobs of every kind. Jenkins, if you already have it.

### Is Semaphore UI the same as Semaphore CI?

No. Semaphore CI is a different product that builds and tests software. Semaphore UI runs Ansible, Terraform and scripts, and was called Ansible Semaphore before.

### Can it manage servers on a private network?

Yes. Install a Semaphore runner inside that network. It connects out to your app to collect jobs, so your firewall needs no open port.

### Is it safe to store SSH keys in it?

Semaphore encrypts them and never shows them again in the browser. People with the Task Runner role can start jobs but not change them. Anyone who can edit a job can use its keys, so give that role with care.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and change Semaphore's web address to the new one.

## Deploy Semaphore UI on Fly.io

Choose Deploy, enter your email, and pick a name and a region. Fly.io creates the Machine, the Volume, the admin account and the HTTPS address, and a few minutes later your first playbook runs from a button.

## Links

- [Semaphore UI website](https://semaphoreui.com)
- [Semaphore UI source on GitHub](https://github.com/semaphoreui/semaphore)
- [Semaphore UI docs](https://semaphoreui.com/docs)
- [Semaphore plans](https://semaphoreui.com/pricing)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
