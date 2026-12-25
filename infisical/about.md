Take your API keys out of Slack messages, shared .env files and old CI settings, and keep them in one place. [Infisical](https://infisical.com) is an open source secrets manager, a self-hosted alternative to Doppler and HashiCorp Vault: people look up what they need in a dashboard, and your apps fetch their secrets when they start. When you rotate a key, you change it once. When someone leaves, you remove one account instead of wondering what they still have.

Self-host Infisical on Fly.io and your secrets sit in a database you own, on an address you choose, with no fee for each person or server that uses them. This template sets up Infisical, its database and HTTPS, and it protects the first admin account with a setup token that only you can see.

## What you can do with Infisical

- **Retire the .env file.** Developers run `infisical run -- npm start`, and the app gets today's values. A new hire is ready on the first morning.
- **Keep dev, staging and production apart.** Store the same Stripe key name with a different value in each environment, and compare them side by side.
- **Give each app its own identity.** Your API, your CI job and your cron task each sign in as themselves and read only the project they belong to.
- **Send secrets where they're used.** Sync them to GitHub Actions, Vercel, AWS or Kubernetes, so changing a database password doesn't mean visiting five dashboards.
- **See what changed.** Every secret keeps its older versions, so when a deploy breaks at 5 p.m. you can find the edit and put the old value back.
- **Keep keys away from AI agents.** Agent Vault lets a coding agent call an API without ever seeing the key itself.

## Infisical compared with other tools

Teams that outgrow .env files usually look at a hosted service, the vault in their cloud account, or HashiCorp Vault and its open source fork.

### Infisical vs Doppler

Doppler is a polished hosted service that many teams set up in an afternoon, and it charges for each person. There is no version to run yourself, so your secrets live with Doppler. Pick Doppler if you never want to look after a secrets server. Pick Infisical if your secrets have to stay on your own infrastructure, or if a fee for each seat adds up.

### Infisical vs AWS Secrets Manager

AWS Secrets Manager fits neatly when everything you run is on AWS, with IAM rules and built-in rotation. It charges for each secret and for API calls, and it has no friendly home for a developer's local settings. Pick AWS Secrets Manager if you live entirely in AWS. Pick Infisical if your apps are spread over several providers, or if your developers need the same secrets on their laptops.

### Infisical vs HashiCorp Vault and OpenBao

Vault is the heavyweight of this field, and OpenBao is its open source fork under the Linux Foundation. Both create short-lived database logins on demand and offer deep policy control. Both also ask you to learn unsealing, policies and their own command line. Pick OpenBao or Vault if you have a platform team and need those engines. Pick Infisical if you want your developers to use it without training.

## Infisical Cloud or self-hosting

Infisical also runs a cloud version with a free tier, priced by the number of people and machines that sign in. It is the quicker start for a small team. When you host it yourself, the free edition covers unlimited people, projects, environments and machine identities, with secret versions, syncs, two-factor sign-in and Google, GitHub and GitLab login.

Some features need a paid license on your own server too: secret rotation, dynamic secrets, point-in-time recovery, custom roles, approval steps, audit logs, IP allowlists, and SAML, OIDC, LDAP or SCIM for sign-in. If your auditor asks for audit logs, plan for the license.

## Hosting Infisical on Fly.io

This template runs Infisical from its official Docker image on one VM that stays on, which Fly.io calls a Machine. A Postgres database for your encrypted secrets and Valkey, an open source version of Redis, for background jobs run beside it on the same Machine, closed to everything outside it. Both keep their data on one disk of their own, a Volume. The launch generates the encryption key, the sign-in key, the database password and the setup token, and gives the app an HTTPS address. You choose a name and a region.

## Why run Infisical on Fly.io

- **Your secrets are encrypted twice.** Infisical encrypts each value with a key that only your app holds, and Fly.io encrypts the whole disk under the database. The key itself is kept in Fly.io's encrypted vault, apart from the data.
- **Nobody can claim your server first.** A new Infisical install lets its first visitor become the admin. This template asks for a setup token that is shown only to you.
- **It never goes to sleep.** The Machine stays on, so a deploy at 3 a.m. gets its secrets at once.
- **A short, private path to your apps.** Pick the region where the rest of your stack runs, and apps in the same Fly.io organization can fetch secrets without crossing the internet.
- **A snapshot every day.** Fly.io copies the disk with your database each day and keeps the copies for a few days. You can make another before an update.
- **One small bill.** The app, its database and its job queue share one Machine, so there is no second or third service to pay for.

## After you deploy

1. Copy the setup token that the launch shows you.
2. Open the sign-up page, paste the token and create the admin account.
3. Name your organization, create a project and add your first secret.
4. Save a copy of the encryption key somewhere outside Infisical.
5. Point the Infisical CLI at your address, and start an app with it.

The deploy notes below cover the CLI, email, updates, backups and your own domain.

## Questions

### Is Infisical free to self-host?

Yes. The core is open source under the MIT license, with no limit on people, projects or secrets. Features for larger companies, such as secret rotation, audit logs and SAML sign-in, need a license from Infisical.

### How much does it cost to self-host Infisical?

{cost} The price covers the Machine and the disk that holds the database, for as many people and apps as you connect.

### Is Infisical a good alternative to HashiCorp Vault?

For most product teams, yes. It stores, versions and shares secrets with a dashboard and a CLI that developers pick up quickly. Vault and OpenBao are still stronger for dynamic secrets and fine-grained policies, which need a paid license in Infisical.

### How do my apps get their secrets?

In three ways. Start the app with the Infisical CLI, which passes secrets in as environment variables. Fetch them in code with an SDK for Node.js, Python, Go or another language. Or let Infisical sync them into the platform that runs your app.

### What happens if I lose the encryption key?

Nobody can read your stored secrets again, and that includes you. Save the key when you deploy, in a password manager that doesn't depend on this server.

### Can I use Infisical with Kubernetes?

Yes. The Infisical operator for Kubernetes copies secrets from your server into the cluster and keeps them up to date. It works with a server that you host yourself.

### Can I import my existing .env files?

Yes. Drop a .env file on an environment in the dashboard, and Infisical reads each line as a secret. You can also set them in bulk with the CLI.

### What are the alternatives to Infisical?

Doppler, if you want a hosted service. AWS Secrets Manager, if everything you run is on AWS. HashiCorp Vault or OpenBao, if a platform team needs database logins made on demand.

## Deploy Infisical on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, its database, your keys and an HTTPS address. A few minutes later you can add your first secret and delete the .env file it came from.

## Links

- [Infisical website](https://infisical.com)
- [Infisical source on GitHub](https://github.com/Infisical/infisical)
- [Self-hosting docs](https://infisical.com/docs/self-hosting/overview)
- [Infisical CLI docs](https://infisical.com/docs/cli/overview)
- [Infisical pricing and paid features](https://infisical.com/pricing)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
