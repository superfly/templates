Run your own capture the flag contest this week, not after a month of building a website for it. CTFd is a free, open source platform for CTFs, the security contests where each solved puzzle gives up a flag that players submit for points. You write the challenges. CTFd handles the sign-ups, teams, scoring, hints and live scoreboard. Universities, security clubs and companies use it for competitions, classes and training.

This template runs CTFd on Fly.io with a disk for its data and a public HTTPS address. A few minutes after you choose Deploy, you name your contest and add the first challenge.

## What you can do with CTFd

- **Run a timed contest.** Set the start and the end, and CTFd opens and closes by itself. Freeze the scoreboard for the last hour to keep people guessing.
- **Let people play alone or in teams.** Players sign up, form teams and watch their place on the graph.
- **Make scoring fair.** A challenge can lose points as more people solve it, and a hint can cost some.
- **Build a path through the challenges.** Unlock a harder one only after the easier one is solved.
- **Teach a class.** Keep challenges open all term, and see who solved what.
- **Train new hires.** Leave a set of security puzzles running all year, for whoever joins next.

## CTFd compared with other tools

### CTFd vs picoCTF

picoCTF, from Carnegie Mellon University, is a free site where beginners play ready-made challenges and yearly contests. There is nothing to host, and the challenges are already written. CTFd is for the other side of the table: your own contest, with your puzzles, your players and your name on it. Pick picoCTF to learn or to give students practice today. Pick CTFd to run an event.

### CTFd vs Hack The Box

Hack The Box is a training service with a large library of vulnerable machines, and it sells ready-made CTF events for companies. You pay for content that experts wrote. CTFd gives you the platform and leaves the content to you. Pick Hack The Box if you have a budget and no time to write challenges. Pick CTFd if your team enjoys writing them.

### CTFd vs rCTF

rCTF is another open source platform, made by CTF players, with a fast, simple design. It suits people who run large online contests and are at home with servers. CTFd is set up from an admin page in the browser, with plugins, themes and years of guides. Pick rCTF for a big public event run by an experienced crew. Pick CTFd if you want to click your way through it.

## Hosted CTFd or self-hosting

The company behind CTFd sells hosting by the month, with email already set up, servers that can run your challenges, and people to ask for help. For a large public event, that's worth a look, and CTFd's [pricing page](https://ctfd.io/pricing) has the plans.

Self-hosting has no monthly plan and no limit on page views. The server sleeps between events, so a contest that you run twice a year doesn't cost you all year. It's a good fit for writing challenges, a class, a club night or a small contest, on a server small enough to fit in Fly.io's Free plan.

## Hosting CTFd on Fly.io

CTFd is a Python web app that keeps its database and the files you attach in one place. This template runs it on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for both. Challenges that players connect to and attack, such as a vulnerable web server, need a server of their own, away from the scoreboard.

## Why run CTFd on Fly.io

- **Pay for CPU and memory while people play.** Between contests the Machine stops, and only the storage is billed. Challenges, players and scores stay on the Volume.
- **One public address for everyone.** Players at home, in class or in another country open the same HTTPS link.
- **More power on the day.** Give the Machine more memory before the contest, and take it back when it's over.
- **One guesser doesn't lock everyone out.** CTFd limits sign-in attempts by network address, and this template gives it each player's own.
- **Flags stay secret.** They're on a Volume encrypted at rest, with a snapshot every day that Fly.io keeps for 5 days.

## After you deploy

1. Open the app right away and finish the setup page: name the contest and create the admin account. Until you do, anyone who opens the address can.
2. Decide who can join. Anyone can at first. Set a registration code under Admin Panel > Config to keep it to your group.
3. Add a challenge under Admin Panel > Challenges, with a description, a flag and its points.
4. Sign up as a player in another browser and solve it.

Before the contest, read the deploy notes below. They show how to keep the Machine on and give it more memory for the day.

## Questions

### Is CTFd free?

Yes. The version in this template is open source under the Apache 2.0 license, with no limit on players. The company also sells hosting and an Enterprise edition.

### How much does it cost to host a CTF?

One small Machine and a Volume, and the Machine stops when nobody plays. This page shows the monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to CTFd?

Hosted CTFd, if you don't want a server. rCTF, if you want another open source platform. picoCTF or Hack The Box, if you want challenges that are already written.

### How many players can it handle?

This setup suits a class, a club or a small contest. For a large event, give it a bigger Machine and connect a separate database and Redis before you add your challenges, because the new database starts empty.

### Where do the challenges run?

A puzzle with a file or a question lives in CTFd itself. A challenge with a live server to attack needs a separate app, so a player who breaks it can't touch the scoreboard.

### Can I hide the scoreboard?

Yes. You can hide scores and accounts from the public, or freeze the scoreboard at a set time.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. There is no address to change in CTFd.

## Deploy CTFd on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you name your contest and write the first flag.

## Links

- [CTFd website](https://ctfd.io)
- [CTFd source on GitHub](https://github.com/CTFd/CTFd)
- [CTFd docs](https://docs.ctfd.io)
- [Getting started tutorial](https://docs.ctfd.io/tutorials/getting-started/)
- [Update CTFd](https://docs.ctfd.io/docs/deployment/updating)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
