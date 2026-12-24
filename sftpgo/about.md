Give a client, a bank or a backup script a place to drop files, without giving them a login to your server. SFTPGo is a self-hosted SFTP server with a web page to run it. Create a user in the browser, choose a folder, a quota and a password or key, and they can connect a minute later. People who have never heard of SFTP open the same files in their browser. It is an open source alternative to AWS Transfer Family and hosted SFTP services.

This template runs SFTPGo on Fly.io with SFTP on its usual port, an admin account and a disk for the files.

## What you can do with SFTPGo

- **Accept files from partners.** Each company gets its own account, and sees only its own folder.
- **Give backups a target.** Point a router, a camera or a nightly script at it, since nearly everything speaks SFTP.
- **Serve people and machines from one place.** The script uses a key. The client uses a web page with upload and download.
- **Send a link.** Users can share a file with a password, an end date or a download limit.
- **Keep files in a bucket.** Store a user's files in S3-compatible storage, Google Cloud Storage or Azure Blob Storage.
- **React when a file arrives.** A rule can call a webhook, so your app starts work at once.

## SFTPGo compared with other tools

### SFTPGo vs AWS Transfer Family

AWS Transfer Family is a managed SFTP front for S3 storage. It scales, and Amazon runs it. It is billed for each hour that an endpoint is open and for the data that passes through, even if one partner sends one file a day. SFTPGo is one small server with a fixed size. Pick AWS Transfer Family for large flows inside AWS. Pick SFTPGo for a handful of partners and a bill you can guess.

### SFTPGo vs OpenSSH

Each Linux server can already do SFTP. For every user you then create a system account, lock it into a folder and edit config files. SFTPGo's users exist only in SFTPGo, and you manage them on a web page, with quotas, limits and logs. Pick OpenSSH for one person, yourself. Pick SFTPGo for people you don't want on your server.

### SFTPGo vs FileZilla Server

FileZilla Server is a well-known free FTP server that you install and manage with a desktop program. SFTPGo is managed in the browser, and gives its users a web page too. Pick FileZilla Server for a simple FTP server on a Windows computer in the office. Pick SFTPGo for SFTP on the internet.

### SFTPGo vs PsiTransfer

PsiTransfer sends files by link, like WeTransfer, with no accounts. Pick it for one large file to one person. Pick SFTPGo when the same people or machines come back each day. Fly.io has a template for each.

## SFTPGo's paid plans or self-hosting

The team behind SFTPGo sells an Enterprise edition to run on your own servers, and a hosted service. They add support, document editing, PGP encryption and faster cloud storage. Companies with audits and strict contracts should look there first. See the [SFTPGo plans](https://sftpgo.com/plans).

The open source edition is a complete server, with SFTP, the web pages, quotas, two-factor sign-in, share links and event rules. The rest is a server with the right port open and a disk that lasts, which this template sets up.

## Hosting SFTPGo on Fly.io

SFTP isn't web traffic, so many app hosts can't take it. This template can. It runs SFTPGo from its official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the files, the user database and the server's SSH keys. SFTP gets a dedicated IPv4 address, billed monthly, and the web pages get HTTPS. You choose the admin name and password at launch, so there is no open setup page to race for.

## Why run SFTPGo on Fly.io

- **SFTP on port 22.** Partners with strict firewalls and old software connect with the settings they expect.
- **An address of its own.** Give a partner's security team one IPv4 address for their allow list.
- **Awake for the night shift.** The Machine stays on, so the 3 AM upload arrives.
- **The same server after each update.** The SSH keys are on the Volume, so nobody sees a warning that the server has changed.

## After you deploy

1. Sign in to the admin page with the name and password that you chose, and turn on two-factor sign-in.
2. Add a user with a password or a public key, and set a quota.
3. Connect with any SFTP program, or open the web client and sign in as that user.
4. Send the address and the user name to your partner.

The deploy notes below cover backups, connection limits, updates and a larger disk.

## Questions

### Is SFTPGo free?

Yes. The open source edition, which this template runs, is free under the AGPL-3.0 license, for companies too. The Enterprise edition and the hosted service are paid. Fly.io bills for the server.

### How much does it cost to self-host SFTPGo?

The software costs nothing, so the cost is one small Machine, a Volume and the IPv4 address, however many users you add. This page shows that monthly cost before you deploy. Data that people download is billed too.

### What are the alternatives to SFTPGo?

AWS Transfer Family, for a managed service on S3. OpenSSH, for your own use. FileZilla Server, for FTP on an office computer. PsiTransfer, for links without accounts.

### Can users upload with a browser?

Yes. SFTPGo has a web client where they see their folder, drop in files and make share links. They use the same name and password as for SFTP.

### Is SFTPGo secure?

Each user is locked into a folder, and nobody can sign up alone. SFTP and HTTPS encrypt the transfer, and the disk is encrypted at rest. For partners, prefer keys to passwords.

### Does it support FTP and WebDAV?

SFTPGo does, and this template leaves both off. Plain FTP sends passwords in the clear, so use SFTP where you can.

### Can I use my own domain?

Yes, for both SFTP and the web pages. Run `fly certs add <domain>` and point its DNS at the app.

## Deploy SFTPGo on Fly.io

Choose Deploy, enter an admin name and password, and pick a region. Fly.io creates the Machine, the Volume, the IPv4 address and the HTTPS pages, and a few minutes later your first partner can upload.

## Links

- [SFTPGo website](https://sftpgo.com)
- [SFTPGo source on GitHub](https://github.com/drakkan/sftpgo)
- [SFTPGo docs](https://docs.sftpgo.com/latest/)
- [SFTPGo plans](https://sftpgo.com/plans)
- [Public network services on Fly.io](https://docs.fly.io/networking/services)
