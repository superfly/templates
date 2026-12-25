Write a resume that looks good and download it as a PDF, with no paywall at the last step. [Reactive Resume](https://rxresu.me) is a free, open source resume builder. You fill in your experience on one side of the screen and see the finished page on the other, then pick a template, a font and a color. Many resume sites are free until you press Download. This one has no paid tier, so people come to it after they meet that button.

This template runs your own copy on Fly.io, with a Postgres database and private storage for photos. It suits a school, a career center or a bootcamp that helps many people, and anyone who would like to keep a home address and a work history on their own server.

## What you can do with Reactive Resume

- **Fit each resume to the job.** Copy your main resume, change the lines that matter for this role, and keep both versions.
- **Send the format they ask for.** Download a PDF or a Word file, and keep a JSON copy as your backup.
- **Share a link in place of an attachment.** Publish a resume at your own address, add a password if you like, and see how many people opened it.
- **Catch problems before a recruiter does.** Check mode points at weak lines and at text that applicant tracking software may read badly.
- **Follow every application.** Save a job, attach the resume you sent, and move it from applied to offer on a board.
- **Help a whole class.** Each student gets an account, and nobody needs a credit card to finish.

## Reactive Resume compared with other tools

Most resume builders are hosted services with a subscription. These are the ones people compare most.

### Reactive Resume vs Resume.io

Resume.io leads you through each section with sample phrases, which helps if a blank page stops you. Its free plan lists plain text as the only download, and a PDF comes with a paid plan. Reactive Resume gives you every template and every file format, and it has less ready-made text. Pick Resume.io if you want phrases to start from. Pick Reactive Resume if you want to download the design you chose without a subscription.

### Reactive Resume vs Canva

Canva is a design tool with a huge library of pictures and layouts, and a resume there can look like a poster. You move each text box by hand. Reactive Resume keeps your jobs and skills as separate entries, so you can change the template without typing anything again. Pick Canva for a creative portfolio piece. Pick Reactive Resume for a resume that you will edit many times.

### Reactive Resume vs Overleaf

Overleaf edits LaTeX in the browser, and engineers and academics like the exact control it gives. It takes some time to learn. Reactive Resume gives you a form and a live page. Pick Overleaf if you write LaTeX already, or need a long academic CV with citations. Pick Reactive Resume if you want a clean page tonight.

## rxresu.me or self-hosting

The makers run Reactive Resume at rxresu.me, free for everyone and paid for by donations. For one resume, that is the quick choice, and it has the same features.

Host your own when the data or the audience is yours. A career center can give students accounts on its own address, a company can keep it inside, and you decide who can sign up. You also choose when to update, and nobody can close the service on you.

## Hosting Reactive Resume on Fly.io

This template runs the official image on one VM that stays on, which Fly.io calls a Machine. Accounts, resumes and applications go in a Managed Postgres database that Fly.io runs and backs up. Photos go in a private bucket on Tigris, an object storage service that works with Fly.io. The app makes the PDFs itself, so you don't have to run a second service with a browser in it, as older versions needed.

## Why run Reactive Resume on Fly.io

- **Personal data on your own server.** A resume holds a name, a phone number and a work history. The database and the bucket are encrypted at rest, and the app's keys are encrypted in a vault.
- **A link that opens when a recruiter clicks it.** The app stays on, with HTTPS from the first minute.
- **Nothing to connect by hand.** The template makes the database, the storage and the keys, and joins them.
- **Use your own domain.** Point a name such as resume.example.com at the app, and Fly.io takes care of the certificate.
- **One price for the whole group.** The bill follows the server, and there is no charge for each person.

## After you deploy

1. Create your account.
2. Close sign-up, or leave it open for your group.
3. Import the resume you have, or start from the sample.

The deploy notes below cover email, sign-in with Google or GitHub, AI, updates and backups.

## Questions

### Is Reactive Resume really free?

Yes. It is open source under the MIT license, with no paid tier, no ads and no watermark on the PDF. If you host it yourself, you pay only for the server, the database and the storage.

### How much does it cost to self-host Reactive Resume?

{cost} The software costs nothing, so the cost is one Machine, a small Managed Postgres database and the photos you store. It stays the same when more people make accounts.

### Can applicant tracking systems read the resumes?

The PDF contains real text and not a picture of it, so software can read it. Check mode shows what may cause trouble, and there is a checker that reads any resume PDF the way such a system does. No tool can promise how one employer's system will treat a file.

### Can I import my old resume?

Yes. Bring in a PDF, a LinkedIn export or a JSON Resume file, and check the result before you keep it. The browser reads a PDF on your own device. A Word file needs an AI provider that you connect first.

### Does it use AI?

Only if you turn it on. Add a key from OpenAI, Anthropic, Google or another provider, and the assistant suggests edits that you accept or reject. Without a key, the rest of the app works as usual.

### Who can see my resume?

Only you, until you publish it. A published resume opens for anyone who has the link, and you can add a password or hide your contact details.

### Can a school or a career center use it?

Yes. The license allows it, each person gets a separate account, and sign-in can go through Google, GitHub or your own identity provider.

### Can I use it on a phone?

Yes, in the phone's browser, or in the iPhone and Android apps, which can sign in to your own server. You can fix a typo on the way to an interview.

## Deploy Reactive Resume on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the database, the storage and the HTTPS address. A few minutes later you can make an account and download your first PDF.

## Links

- [Reactive Resume website](https://rxresu.me)
- [Reactive Resume docs](https://docs.rxresu.me)
- [Reactive Resume source on GitHub](https://github.com/reactive-resume/reactive-resume)
- [How to connect an AI provider](https://docs.rxresu.me/guides/using-ai)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
