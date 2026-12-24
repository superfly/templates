Better training data makes a better model, and Label Studio is where your team makes it. It is a free, open source data labeling and annotation tool for text, images, audio, video and time series, and a self-hosted alternative to services such as Labelbox. Mark the objects in a photo, the names in a contract or the speakers in a call, from a web page that anyone on the team can use. Then export the result in the format your training code reads. There is no charge for each label or each person.

This template runs Label Studio on Fly.io with an admin account, a disk for your projects and an HTTPS address, so a team in different places can label the same data set today.

## What you can do with Label Studio

- **Teach a model to see.** Draw boxes, polygons and masks on images, and export to COCO, YOLO or Pascal VOC.
- **Pull facts out of text.** Tag names, dates and clauses in documents to train a model that extracts them.
- **Turn speech into data.** Split recordings by speaker, transcribe them and mark the mood of each part.
- **Judge the answers of an LLM.** Show people two answers to the same question and collect which one is better, for evaluation or fine-tuning.
- **Let a model do the first pass.** Import its predictions, or connect the model to the project, so people correct labels instead of starting from nothing.
- **Fit the screen to the task.** Start from a ready-made labeling template and change it with a few lines of markup.

## Label Studio compared with other tools

### Label Studio vs CVAT

CVAT is made for computer vision. It is quick for long videos, 3D point clouds and precise masks, with tools for tracking objects from frame to frame. Label Studio covers more kinds of data: text, audio, time series, chat and images, in one tool. Pick CVAT if your work is all images and video. Pick Label Studio if you label several kinds of data, or anything with language in it.

### Label Studio vs Labelbox

Labelbox is a commercial service for companies, with a hosted platform and people you can hire to do the labeling. Label Studio is software that you run, with no contract and no limit on labels. Pick Labelbox if you need a workforce and a vendor. Pick Label Studio if you have your own people and want the data on your own server.

### Label Studio vs Prodigy

Prodigy, from the makers of spaCy, is a fast annotation tool that developers control from Python scripts, sold as a one-time license. It is excellent for one data scientist who works on text. Label Studio is free and works from the browser, so people who don't write code can create projects and label. Pick Prodigy to move fast alone. Pick Label Studio for a group.

## Label Studio Enterprise or self-hosting

HumanSignal, the company behind Label Studio, sells two hosted editions: Starter Cloud for small teams, and Enterprise. They add roles, assigned tasks, review steps, agreement scores and dashboards for the quality of the work, and Enterprise adds single sign-on. If you manage many paid annotators, those are worth a look. See the [HumanSignal pricing page](https://humansignal.com/pricing/).

The Community edition is the free one, with the full labeling editor, every data type, import and export, the API and model connections. Everyone you invite has the same rights as an admin, so it suits a team that trusts each other. Running it needs a server, storage, HTTPS and a closed sign-up page, and this template sets all of that up.

## Hosting Label Studio on Fly.io

The template runs Label Studio from its official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database, the uploaded files and the exports. The launch creates your admin account from the email and password you enter. It also closes public sign-up, so new people need your invite link, and it sets the HTTPS address that Label Studio uses in its links. You choose the region, and there is nothing else to configure.

## Why run Label Studio on Fly.io

- **Everyone labels in the same place.** Annotators open a URL and start, with nothing to install and no VPN.
- **Sensitive data stays with you.** Contracts, medical images or customer calls sit on your own Volume, encrypted at rest, in the region you choose.
- **Strangers can't join.** A new Label Studio normally lets any visitor make an account. Here people need your invite link.
- **Ready for your pipeline.** The Machine stays on, so scripts can send new tasks and fetch finished labels over the API at any hour.

## After you deploy

1. Save the admin password from the deploy's first step, and sign in with your email.
2. Create a project and choose a labeling template.
3. Import your data and label the first task.
4. Copy the invite link from the Organization page and send it to your team.

The deploy notes below cover updates, backups and large files.

## Questions

### Is Label Studio free?

Yes. The Community edition is open source under the Apache 2.0 license, for commercial use too, with no limit on projects, labels or people. HumanSignal sells the Starter Cloud and Enterprise editions, which add review workflows and roles.

### How much does it cost to self-host Label Studio?

The software costs nothing, so the cost is one small Machine and a Volume. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Label Studio?

CVAT, for computer vision. Prodigy, for one developer who works on text. Labelbox, for a hosted platform with a workforce. Label Studio Enterprise, for the same tool with review steps and support.

### Can Label Studio label data with AI?

Yes, with a model you bring. You can import predictions with your data or connect a model through Label Studio's machine learning backend, and people then check and correct them. HumanSignal's own automatic labeling is part of the paid editions.

### Which export formats does it support?

JSON and CSV for everything, plus formats that fit the task, such as COCO, YOLO and Pascal VOC for images and CoNLL for text. You can export from the browser or over the API.

### Can I use data from Amazon S3 or Google Cloud Storage?

Yes. Connect a bucket in the project's settings, and Label Studio shows the files without copying them to its own disk. That is the best way to work with large image or video sets.

### Is my data safe?

Projects and uploads are on your own Volume, encrypted at rest, and Fly.io takes a snapshot of it every day. Only people with your invite link can create an account. Each person you invite can see and change every project, so invite only people who should see all the data.

## Deploy Label Studio on Fly.io

Choose Deploy, enter your email, and pick a name and a region. Fly.io creates the Machine, the Volume, the admin account and the HTTPS address, and a few minutes later your team can label its first data set.

## Links

- [Label Studio website](https://labelstud.io)
- [Label Studio source on GitHub](https://github.com/HumanSignal/label-studio)
- [Label Studio docs](https://labelstud.io/guide/)
- [Compare the editions](https://labelstud.io/guide/label_studio_compare)
- [HumanSignal pricing](https://humansignal.com/pricing/)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
