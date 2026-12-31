Open RStudio in any browser and find your data, your packages and even your variables where you left them. [RStudio® Server](https://posit.co/products/open-source/rstudio/) is the editor that most R users already know, running on a server in place of your laptop: script, console, plots and data side by side. It's free and open source, and it works the same from an office PC, a Chromebook or an iPad.

This template runs RStudio Server on Fly.io from the Rocker Project's image, the standard one in data science, with an HTTPS address and a strong password made for you. Quarto and Pandoc are included, so your first report is a few minutes away.

## What you can do with RStudio Server

- **Work on one project from every computer.** Start at the office and carry on at home. Nothing to sync, and nothing to install.
- **Turn an analysis into a report.** Write R Markdown or Quarto, press one button, and get a web page or a Word file with the charts in it.
- **Keep heavy work off your laptop.** Load the big file on the server, and let the laptop's fan rest.
- **Build a Shiny app.** Run it from the editor, try it in the next tab, and change it while it runs.
- **Start somebody on R without the setup hour.** Deploy an RStudio for a new colleague or a student, send the link and the password, and they write their first line at once.
- **Begin with the packages you know.** The tidyverse, `sf` for maps and the database packages are already there. Others arrive ready-built from CRAN, with nothing to compile.

## RStudio Server compared with other tools

### RStudio Server vs RStudio Desktop

It's the same editor, with the same panes, shortcuts and projects. Desktop runs on your own computer, works offline and is the simplest choice if you only ever use one machine. Server runs somewhere else and needs only a browser. Pick Desktop for one laptop. Pick Server for several computers, a tablet, or data that shouldn't sit on a laptop.

### RStudio Server vs Posit Cloud

Posit™ Cloud is the hosted service from the makers of RStudio. It opens at once, and it is very good for classes, because a teacher can hand out projects. Its free plan has 25 compute hours a month and up to 1 GB of memory, and a run goes on for up to an hour after you close the tab. Your own server has no monthly limit, and you choose its memory and its region. Keep the tab open during a long run, or tell the server to stay on. Pick Posit Cloud to try R or to teach a class. Pick your own server for a project that you open every day.

### RStudio Server vs JupyterLab

JupyterLab is built around notebooks and is at home in Python, though it can run R too. RStudio is built around R: it shows your data frames, knows your packages, and has help and plots in the same window. Pick JupyterLab if most of your work is Python. Pick RStudio if it's R. Fly.io has a template for JupyterLab too.

## Posit Workbench or self-hosting

Posit sells a larger version of this server, called Posit Workbench. It adds accounts for a whole team, single sign-on, several sessions at a time, and other editors such as Positron and VS Code. A company that runs R for a department should look at it.

The open source RStudio Server that this template runs has the full editor, with one session for each person. That fits a freelancer, a researcher, a student or anybody with one main project. Two people who work alone can each deploy their own.

## Hosting RStudio Server on Fly.io

RStudio runs whatever R code you give it, so a server on the internet needs a good lock, HTTPS and a disk that lasts. This template sets up all three.

It starts the Rocker image on a VM of its own, which Fly.io calls a Machine, and keeps your home folder on a disk of its own, a Volume. New packages go there too. With the plain image they disappear with the container, and people install them again and again.

The Machine stops a few minutes after you close the tab. RStudio saves your session before each stop, so your variables, loaded packages and open files are there when you come back.

## Why run RStudio Server on Fly.io

- **Pay for the hours you work.** A stopped Machine costs only its storage.
- **Your session waits for you.** Close the lid on Friday, open the page on Monday, sign in, and the data frame is back.
- **More room when the data grows.** Raise the Machine's memory for a big join, then lower it again. Your files stay where they are.
- **Close to you or to your data.** Pick the region at launch, and typing feels local.
- **A safer place for code from strangers.** A script from a forum runs in an isolated VM, not next to your email. If your data is private, try the script in a second, empty RStudio.

## After you deploy

1. Save the password from this page. It opens a server that runs code, so keep it private.
2. Open RStudio and sign in as `rstudio` with that password.
3. In the console, type `library(tidyverse)`. It is already installed.
4. Choose File, New File, R Markdown, and press Knit. That's your first report.

Keep the tab open during a long run, because the server stops when nobody is connected. The deploy notes below have the setting that keeps it on, and they cover PDF reports, updates, backups and limits.

## Questions

### Is RStudio Server free?

Yes. RStudio Server is open source under the AGPL license, and R itself is free too. Posit, the company behind it, earns its money with Posit Workbench and Posit Cloud. Posit and RStudio are trademarks of Posit Software, PBC, all rights reserved, and may be registered in the United States Patent and Trademark Office and in other countries.

### How much does it cost to self-host RStudio Server?

{cost} The price covers a Machine that runs all month and its disk. The Machine stops when you don't use it, so most people pay for a fraction of those hours. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and a server that sleeps between sessions can fit in it.

### Will I lose my packages and data when the server stops?

No. Files and installed packages live on the disk, and RStudio saves your variables before the server stops. For results that took hours, save a file as well.

### Can I install any R package?

Nearly any. Most come ready-built from CRAN and just work. The harder ones, such as `sf` for maps, `ragg` for graphics and `RPostgres` for databases, are already installed. PDF reports need one short command in the console, once.

### Can several people use one RStudio Server?

This template is for one person, with one account and one session. For a team, give each person their own app, or look at Posit Workbench.

### Can I use RStudio on an iPad or a Chromebook?

Yes. It needs only a browser. A keyboard helps, because R is still a lot of typing.

### What are the alternatives to RStudio Server?

Posit Cloud, if you want it hosted. JupyterLab, for notebooks and Python. VS Code with its R extension, if you write more software than analysis. Positron, Posit's newer desktop editor for R and Python.

## Deploy RStudio Server on Fly.io

Choose Deploy, pick a region and a name, and save the password when it appears. A few minutes later you can load your first dataset from any browser you like.

## Links

- [RStudio Server website](https://posit.co/products/open-source/rstudio/)
- [RStudio user guide](https://docs.posit.co/ide/user/)
- [Rocker Project images](https://rocker-project.org/images/versioned/rstudio.html)
- [RStudio source code](https://github.com/rstudio/rstudio)
