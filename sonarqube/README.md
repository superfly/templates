# SonarQube

[SonarQube](https://www.sonarsource.com/products/sonarqube/) checks your code for bugs, security risks and code that is hard to maintain, in more than 20 languages. This template runs the free edition, SonarQube Community Build, from the official image.

## What it creates

- **One Machine:** `shared-cpu-8x` with 4 GB, always on. SonarQube is three Java programs: the web server, the search engine (Elasticsearch) and the one that works on the scan reports.
- **One volume:** 3 GB at `/opt/sonarqube/extensions`, for your plugins and the search index. It grows by 3 GB each time it is 70% full, up to 30 GB.
- **Managed Postgres,** Basic plan, for projects, results, settings and users. The smaller Developer plan isn't enough: in tests it stopped answering when several big scans came in together.
- **The kernel settings that Elasticsearch needs.** `kernel_args` in `fly.toml` sets `vm.max_map_count` to 524288, the value from SonarQube's guide. The image runs as a container, because a container gets a high enough limit for open files. All of Elasticsearch's own start checks stay on.

The page and the API need a sign-in. Anyone can open the sign-in page.

## Monthly cost

About $68.01 in Ashburn (`iad`): $29.56 for the Machine, $38 for Postgres and $0.45 for the volume. Postgres storage is $0.28 more for each GB in use. Outbound data is extra.

The Free plan of Fly.io has only the Developer plan of Managed Postgres, so this template needs a paid plan. Destroying the app leaves the Postgres cluster, which keeps costing money until you destroy it too.

## First sign-in

**Do this right after the deploy.** SonarQube starts with a known account, `admin` with the password `admin`, and has no setting to change that before the first start. Until you change the password, anyone who finds the address can sign in.

1. Open `https://<app>.fly.dev`. For about a minute after the deploy it says that SonarQube is starting. Then load the page again.
2. Sign in as `admin` with the password `admin`. SonarQube asks for a new password at once.

If `admin` doesn't work, somebody was there first: destroy the app and its database, and deploy again. If you waited for some time before you changed the password, open **Administration > Security > Users** and check that `admin` is the only user and has no tokens. A token that somebody made before the change still works after it.

## Scan a project

1. Choose **Create a local project**, give it a name and a key, and choose **Follows the instance's default** for new code.
2. Choose **Locally**, and generate a token. SonarQube shows it once.
3. Run the scan in your project's folder. SonarQube shows the command for Maven, Gradle and .NET. For all other languages, with Docker:

   ```sh
   docker run --rm -v "$PWD:/usr/src" -v sonar-cache:/opt/sonar-scanner/.sonar/cache \
     -e SONAR_HOST_URL=https://<app>.fly.dev -e SONAR_TOKEN=<token> \
     sonarsource/sonar-scanner-cli -Dsonar.projectKey=<key>
   ```

The first scan downloads the analyzers, about a minute. The result is on the project's page some seconds after the scan ends.

**With Jenkins:** install the SonarQube Scanner plugin. Add this server and a token under **Manage Jenkins > System > SonarQube servers**, and a scanner under **Manage Jenkins > Tools**. In SonarQube, add a webhook to `https://<jenkins>/sonarqube-webhook/` under **Administration > Configuration > Webhooks**. Then a pipeline can scan and wait for the quality gate:

```groovy
stage('Scan') {
  steps {
    withSonarQubeEnv('sonar') {
      sh "${tool 'scanner'}/bin/sonar-scanner -Dsonar.projectKey=<key>"
    }
  }
}
stage('Quality gate') {
  steps {
    timeout(time: 10, unit: 'MINUTES') {
      waitForQualityGate abortPipeline: true
    }
  }
}
```

**With GitHub Actions:** use the official [scan action](https://github.com/SonarSource/sonarqube-scan-action), with the address and the token as secrets.

## Known limits

- **One branch for each project.** Community Build doesn't scan pull requests or other branches, and doesn't search for injection flaws. See the [comparison of the editions](https://docs.sonarsource.com/sonarqube-community-build/feature-comparison-table).
- **One report at a time.** Reports from many builds wait in a queue.
- **One Machine only.** A restart stops SonarQube for about a minute, and a deploy too.
- **Usage reports to Sonar are off** (`SONAR_TELEMETRY_ENABLE`).
- Not tested: GitHub Actions, a custom domain, email, sign-in with GitHub, GitLab or SAML, and SonarQube for IDE.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, with the container in its `machine_config` line, and the commands below read it.
- **Back up:** everything that matters is in Postgres. Managed Postgres makes backups by itself, and `fly mpg backup create <cluster id>` makes one now (`fly mpg list` shows the ID). SonarQube builds the search index again from the database.
- **Update:** make a backup. Pick a version that ends in `-community` from [Docker Hub](https://hub.docker.com/_/sonarqube/tags), change it and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **After an update, open `https://<app>.fly.dev/setup`,** choose **Continue**, then **Start update**. SonarQube waits for this before it works again. Anyone can open this page, so do it at once.
- **Plugins:** install them under **Administration > Marketplace**, then restart with `fly apps restart <app>`. They stay after an update. Check first that they work with the new version.
- **Your own domain:** run `fly certs add <domain> -a <app>`, add the DNS records that it shows, and change `SONAR_CORE_SERVERBASEURL` in `fly.toml`.
- **More memory:** change `memory` in `fly.toml`, then run `fly deploy`. Keep the `kernel_args` line.

## Troubleshooting

- **Every page says that SonarQube is under maintenance.** It waits for the database upgrade after an update. Open `/setup`, as above.
- **`max virtual memory areas vm.max_map_count [65530] is too low` in the log.** The `kernel_args` line is missing from `fly.toml`. Put it back and run `fly deploy`.
- **A scan ends with `401 Unauthorized`.** The token is wrong or has ended. Make a new one under **My Account > Security**.
- **The result of a scan doesn't show.** Look at **Administration > Projects > Background tasks**. A big project can take a minute or more.
- **Pages hang, and the log says `Connection is not available`.** The database doesn't answer. Look at it with `fly mpg status <cluster id>`. If it is ready, restart SonarQube with `fly apps restart <app>`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 65 s |

The setup went as the steps say. Three scans of a project with 75,000 lines at the same time, with a script that opened pages as eight people, finished with no error, and each report took less than a minute. A Jenkins pipeline scanned a project and waited for the quality gate, and a gate that failed stopped the build. Projects, issues, tokens and the quality gates survived a restart and a redeploy. An update from 26.11 through `/setup` kept the results and a plugin from the Marketplace.

The logo is [`sonarqube server.svg`](https://github.com/SonarSource/sonarlint-vscode/blob/cd451a8e45c4b53294faec52eea3e378bad54d20/images/sonarqube%20server.svg) from the repository of SonarQube for VS Code. SonarQube is a trademark of SonarSource.
