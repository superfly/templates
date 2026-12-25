Find the bugs and the weak spots in your code before your users do. [SonarQube](https://www.sonarsource.com/products/sonarqube/) reads every file in a project, checks it against thousands of rules, and shows you what is wrong, why it matters and how to fix it. It works the same on code that you wrote, that a colleague wrote and that an AI agent wrote last night.

This template runs SonarQube Community Build, the free edition, on Fly.io. You get a web address with HTTPS, a managed Postgres database and a server that is ready for scans from your computer or your build pipeline.

## What you can do with SonarQube

- **Catch real bugs.** SonarQube finds conditions that are always true, resources that nobody closes and errors that get lost, and points to the exact line.
- **Find secrets and risky settings.** It spots passwords and API keys in code, weak encryption, and containers that run as root.
- **Set a quality gate.** Decide what good enough means, for example no new bugs and tests for new code. A build that fails the gate stops there.
- **Check AI-written code.** Agents write fast and repeat the same mistakes. The rules look at all of it, and never get tired of review.
- **See where the debt is.** Each project gets a clear view of duplicated code, complex functions and test coverage, with its history.
- **Bring one standard to every team.** Choose the rules once, and use them in every project and every language.

## SonarQube compared with other tools

### SonarQube vs ESLint, Pylint and other linters

A linter runs in your editor and knows one language. It is quick, and you should keep it. SonarQube covers more than 20 languages, keeps the history of every project, and gives the team one place to see all results. Many teams use both.

### SonarQube vs Semgrep

Semgrep is made for security teams that like to write their own rules, and its rules are easy to read. SonarQube looks at bugs, security and the health of the code together, with a dashboard that a whole team can use from the first day. Pick Semgrep for custom security checks, and SonarQube for the quality of the code as a whole.

### SonarQube vs GitHub code scanning

GitHub's code scanning lives in the pull request and is free for public repositories. Private ones need a paid add-on. SonarQube works with any Git host, has no price per person, and keeps the results on your server.

### SonarQube vs Codacy or DeepSource

Both are hosted services that are quick to connect and charge for each user. SonarQube asks you to run a server, and in return you can scan as many projects, with as many people, as you like.

## SonarQube Cloud or self-hosting

[SonarQube Cloud](https://www.sonarsource.com/products/sonarqube/cloud/) is the hosted version. It scans pull requests, and there is nothing to run. It has a free plan for small private projects, and above that its price follows the number of lines.

SonarQube Community Build is free, with no limit on lines, projects or people, and your scan results stay in your own database. It scans the main branch of each project. Scans of other branches and pull requests, and the deep search for injection flaws, are in the paid editions. If your team merges small changes often, a scan of the main branch after each merge goes a long way.

## Hosting SonarQube on Fly.io

SonarQube has a reputation for being hard to install: it wants Java, a database, a search engine and special kernel settings. The template has done all of that. One Machine runs the official image with the kernel settings that its search engine asks for, and Managed Postgres keeps your projects and results.

The scan itself runs where your code is, on your laptop or in your build pipeline. The code is read there, and the scanner sends the report, with the source files, to your server.

## Why run SonarQube on Fly.io

- **Ready for every build.** The server stays on, so a pipeline never waits for it to wake up.
- **A managed database.** Fly.io looks after Postgres and its backups.
- **One price for the whole team.** Add projects and people without a new bill.
- **Room to grow.** Change one line for more memory or more processors.
- **Close to your pipeline.** Pick the region where your builds run.

## After you deploy

1. Sign in as `admin` with the password `admin`, and set your own password. Do it at once.
2. Choose Create project, and give it a name.
3. Make a token, and copy the scan command that SonarQube shows for your language.
4. Run it in your project's folder, and open the results.

The deploy notes below cover Jenkins, GitHub Actions, plugins, updates and backups.

## Questions

### Is SonarQube free?

SonarQube Community Build is free and open source under the LGPL license, also for commercial code. The language analyzers inside it are free to use too, under Sonar's own source-available license. Branch and pull request scans need a paid edition. SonarQube™ is a registered trademark of SonarSource SA. This template is not a Sonar™ product.

### How much does it cost to self-host SonarQube?

{cost} The price covers the Machine, its disk and Managed Postgres. There is no charge for each line of code, project or person. You need a paid Fly.io plan, because the Free plan doesn't include a database of this size.

### Which languages does SonarQube support?

Java, JavaScript, TypeScript, Python, C#, Go, Kotlin, PHP, HTML, CSS and more, plus Docker, Kubernetes and Terraform files. C, C++, Swift and SQL need a paid edition.

### Does it work with Jenkins, GitHub Actions and GitLab CI?

Yes. Each has an official scanner or a ready step. With Jenkins, the pipeline can also wait for the quality gate and stop a bad build.

### Can SonarQube check pull requests?

Not in the free edition. It scans one branch for each project. SonarQube Cloud and the paid editions of SonarQube Server add pull requests.

### Can I use it from my editor or an AI agent?

Yes. SonarQube for IDE connects VS Code, JetBrains and other editors to your server. The SonarQube MCP server lets tools such as Claude Code and Cursor read the issues of a project.

### What are the alternatives to SonarQube?

Semgrep, for security rules that you write yourself. GitHub code scanning with CodeQL, for public repositories on GitHub. Codacy or DeepSource, for a hosted service. For one language, a linter such as ESLint or Ruff may be enough.

## Deploy SonarQube on Fly.io

Choose Deploy, pick a region and a name, and wait a few minutes for the database and the server. Then change the admin password, and scan the project that worries you most.

## Links

- [SonarQube website](https://www.sonarsource.com/products/sonarqube/)
- [SonarQube source code](https://github.com/SonarSource/sonarqube)
- [SonarQube Community Build documentation](https://docs.sonarsource.com/sonarqube-community-build)
- [Compare the editions](https://docs.sonarsource.com/sonarqube-community-build/feature-comparison-table)
- [SonarScanner](https://docs.sonarsource.com/sonarqube-community-build/analyzing-source-code/scanners/sonarscanner)
- [SonarQube MCP server](https://github.com/SonarSource/sonarqube-mcp-server)
