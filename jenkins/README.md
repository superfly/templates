# Jenkins

[Jenkins®](https://www.jenkins.io) is the open source automation server: it builds, tests and deploys your code with pipelines, and has more than 2,000 plugins. This template runs the official long-term support (LTS) image.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on. Jenkins gets half of the memory (`JAVA_OPTS`), and your builds use the rest.
- **One volume:** 5 GB at `/var/jenkins_home`, for your jobs, build history, plugins, users and credentials. It grows by 5 GB each time it is 70% full, up to 50 GB. Fly.io takes a snapshot each day and keeps it for 5 days.

Only the web address is public, `https://<app>.fly.dev`. Port 50000, the old port for build agents, is off. Agents connect through the web address.

## Monthly cost

About $14.14 in Ashburn (`iad`): $13.39 for the Machine and $0.75 for the volume. Outbound data is extra.

## First sign-in

Do this right after the deploy.

1. Get the setup password. The command needs [flyctl](https://docs.fly.io/flyctl/install) on your computer:

   ```sh
   fly ssh console -a <app> -C "cat /var/jenkins_home/secrets/initialAdminPassword"
   ```

2. Open `https://<app>.fly.dev` and paste it.
3. Choose **Install suggested plugins**. This takes one or two minutes.
4. Make your admin account, and keep the Jenkins URL that the next page suggests.

Nobody can use the server before that without the setup password. After it, a visitor who isn't signed in can't see jobs, logs or people.

## Builds

- **Builds run on this server,** two at a time, beside Jenkins itself. That is fine for your own code and jobs you trust. A build can read Jenkins's own files, so give other people's code an agent.
- **There is no Docker on this server,** and Docker-in-Docker doesn't work here. The image has Git, `curl` and Java 21, and no Python, Node.js, Maven or C compiler. Jenkins can install Maven and Gradle for a job, under **Manage Jenkins > Tools**, and Node.js with the NodeJS plugin.
- **For Docker builds and bigger jobs, add an agent.** Any computer with Java 21 can be one, also behind a firewall, because it calls Jenkins and not the other way round.
  1. Open **Manage Jenkins > Nodes > New Node**, choose **Permanent Agent**, and give it a folder and a label, such as `docker`.
  2. Open the node's page and run its command on the other computer.
  3. Use `agent { label 'docker' }` in your `Jenkinsfile`.
- **To run everything on agents,** set **Number of executors** of the Built-In Node to 0.

## Known limits

- **One Machine only.** Jenkins keeps everything on its volume. A restart stops it for about 15 seconds, and a deploy for about 20 to 30.
- **A restart in the middle of a step breaks that build,** if it runs on this server. It stays "running" and holds its place until you stop it. To avoid this, prepare the restart, as below. Builds in the queue wait and start by themselves.
- **Jenkins stops all builds when the disk has less than 1 GB free.** The volume grows before that point. If you change `auto_extend_size_threshold`, keep 1 GB free.
- **The size fits a small team.** Two Java builds at once with ten open pages left about 400 MB free. Four or more builds at once need more memory or an agent.
- **Manage Jenkins shows three notes** on a new server: about builds on this server (see above), about Java 21, which Jenkins supports until September 2027, and about a browser protection that you can turn on.
- Not tested: a custom domain, email, sign-in with GitHub or Google, and a Docker build on an agent.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update or a restart,** choose **Manage Jenkins > Prepare for Shutdown**. Each pipeline finishes its current step and pauses. When the log of every running build ends with "Pausing", go on. The builds continue after the restart.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID). A new version can change files that the old one doesn't read.
- **Update:** pick a version from the [LTS changelog](https://www.jenkins.io/changelog-stable/), change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. The update button in Jenkins doesn't last here: the next deploy brings back the version in `fly.toml`.
- **Update the plugins** in Jenkins, under **Manage Jenkins > Plugins**. They are on the volume, so a deploy keeps them.
- **Back up:** make one file and download it. It holds your credentials and the key that opens them, so keep it private.

  ```sh
  fly ssh console -a <app> -C "tar czf /tmp/jenkins.tgz -C /var/jenkins_home --exclude=./workspace --exclude=./caches --exclude=./war --exclude=./.m2 ."
  fly ssh sftp get /tmp/jenkins.tgz -a <app>
  ```

- **Restore, or move from another server:** send the file to a new server, unpack it and restart. It replaces the data that is there. Then set the new address in **Manage Jenkins > System > Jenkins URL**.

  ```sh
  fly ssh sftp put jenkins.tgz /tmp/jenkins.tgz -a <app>
  fly ssh console -a <app> -C "sh -c 'tar xzf /tmp/jenkins.tgz -C /var/jenkins_home && chown -R jenkins:jenkins /var/jenkins_home'"
  fly apps restart <app>
  ```

- **Your own domain:** run `fly certs add <domain> -a <app>`, add the DNS records that it shows, and set the Jenkins URL.
- **More memory:** change `memory` in `fly.toml`, then run `fly deploy`. Jenkins takes half of it by itself.

## Troubleshooting

- **The password command says "No such file".** The setup is done, and Jenkins deleted the file. Sign in with the account that you made.
- **A build says `docker: not found`,** or the same for another tool. See **Builds** above.
- **Every build waits, and the Built-In Node is offline.** Read the reason in **Manage Jenkins > Nodes**. After you free some disk space, choose **Refresh status** there.
- **You lost the admin password.** Follow [the Jenkins guide](https://www.jenkins.io/doc/book/security/access-control/disable/), but only for a few minutes: it opens the server to everyone.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 38 s |

The setup went as the steps say. A pipeline got code from GitHub, ran tests in parallel, and kept the test report and a file. Two Java builds with Maven ran at the same time. An agent on another computer connected through the web address, ran a build, and connected again by itself after a restart. Jobs, history and users survived a restart, a redeploy, an update from 2.568.3, and a move to a second server. A build that Prepare for Shutdown paused went on after a restart.

The logo is [`jenkins.svg`](https://github.com/jenkins-infra/jenkins.io/blob/e4f564cb64f5b64dcd7cbaf101d013eee170670a/content/images/logos/jenkins/jenkins.svg) from the [Jenkins artwork](https://www.jenkins.io/artwork/), by the [Jenkins project](https://www.jenkins.io), under the [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) license. Jenkins® is a registered trademark of LF Charities Inc.
