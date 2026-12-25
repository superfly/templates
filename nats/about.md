Let your services talk to each other without knowing each other's address. [NATS](https://nats.io) is an open source messaging server. One program says "a new order came in", and every program that cares hears it at once. People pick it because it is one small server that does the work of several: live messages, questions and answers between services, streams that are kept on disk, and a key-value store.

This template gives you a NATS server on Fly.io with a strong password already made, a private address for your apps, and storage turned on, so your messages can wait on disk until somebody reads them.

## What you can do with NATS

- **Tell many services about one event.** "Order paid" goes out once, and the invoice, the stock count and the thank-you email each get it.
- **Ask another service and get the answer.** Request and reply is built in, so a service can ask "what's the price?" without a web address, a port or a load balancer.
- **Run background jobs.** Put the work in a stream, start as many workers as you like, and each job goes to one of them. A job comes back if a worker dies before it is done.
- **Push live updates.** Send positions, prices, scores or chat messages to every server that has a visitor connected.
- **Keep small shared settings.** The key-value store holds flags and sessions, and tells your apps when a value changes.
- **Sort a flood of readings.** Your intake app on Fly.io takes them from the sensors and publishes each one on a subject such as `plant.berlin.temperature`. A listener then picks one machine, one city or everything with a wildcard.

## NATS compared with other tools

### NATS vs Kafka

Kafka is built for enormous streams of events that many teams read for years, and it has a world of connectors around it. It also asks for more memory, more servers and more knowledge. NATS runs on a very small server and covers live messages and stored streams with one tool. Pick Kafka when the event log is the heart of a data platform. Pick NATS when services need to talk, and some of that talk must be kept.

### NATS vs RabbitMQ

RabbitMQ is a careful post office for jobs. It has rich routing, a management page in the browser, and job libraries such as Celery that expect it. NATS is lighter and quicker for live messages, and its subjects with wildcards need no setup on the server. Pick RabbitMQ if your framework already speaks to it, or if you want a page to watch the queues. Pick NATS for many small services, for request and reply, or when one tool should also hold streams and settings.

### NATS vs Redis

Redis is a store in memory first, with messages on the side. Its publish and subscribe drops a message that nobody hears, and so does plain NATS. Redis has streams too, and they share its memory with the rest of your data. NATS keeps its streams on disk, and one stream can collect whole families of subjects by a wildcard. Pick Redis if you need a cache and send a few messages. Pick NATS if messages are the point.

### NATS vs plain HTTP calls

Calling a service by its URL is simple with two services. With ten, each one needs to know where the others are, and a slow one holds up the rest. With NATS, each service connects to one address, listens to its subjects, and new copies share the work as soon as they start. Stay with HTTP for a small app. Move to NATS when adding a service means changing three others.

## Hosted NATS or self-hosting

[Synadia Cloud](https://www.synadia.com/cloud) is hosted NATS from the company founded by the creator of NATS. It runs in many regions, has nothing to update, and suits you if messages must keep flowing when a server goes down. It has a free plan for trying it out, with a small number of connections, and paid plans for more.

Self-hosting gives you a server of your own at one steady cost, with no limit on connections or subjects except the size of the server. The updates are yours to do. NATS is one of the easier servers to run, but out of the box it has no password, and storage is off. This template sets both.

## Hosting NATS on Fly.io

This template runs the official NATS image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the stored messages. The launch makes the password and keeps it as a Fly.io secret.

Your apps on Fly.io reach NATS over a private network. The port isn't on the internet at all, and neither is NATS's monitoring page, which would show your connections to anyone. From your own computer, you open a tunnel with one command and use the `nats` tool as if the server ran next to you.

## Why run NATS on Fly.io

- **Close to the apps that use it.** Put your services and NATS in one Fly.io organization, and a message crosses a private network with no open port and no certificate to arrange.
- **New copies join by themselves.** Start another worker Machine, and it gets its share of the jobs as soon as it connects. There is nothing to change in NATS.
- **Stored messages survive a deploy.** Streams, settings and files live on the Volume. It is encrypted at rest, and Fly.io takes a snapshot of it every day and keeps each one for 5 days.
- **Saved to disk each second.** NATS waits up to two minutes by default. This template makes it one second, so a crash costs you little.
- **A small server goes a long way.** Even a small Machine passes thousands of messages a second, so you pay for a bigger one only when your traffic asks for it.

## After you deploy

1. Save the password that the deploy shows you.
2. Put the private address, the user `app` and the password in your app on Fly.io, as its NATS URL.
3. Open the tunnel from your computer, and send a first "hello world" with the `nats` tool.
4. Make a stream for the messages that you want to keep.

The deploy notes below show each command, and how to give every app its own user.

## Questions

### Is NATS free?

Yes. NATS is open source under the Apache 2.0 license, for commercial use too, with no limit on messages, streams or connections. It is a graduated project of the Cloud Native Computing Foundation, the home of Kubernetes. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host NATS?

{cost} The software itself costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. Messages between your apps in the same region add nothing to the bill. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What is JetStream?

JetStream is the storage part of NATS, in the same server. You name the subjects to keep, and it writes their messages to disk. An app can read them later, from the start or from where it stopped, and confirm each one. The key-value store and the file store are built on it.

### Does NATS lose messages?

A plain NATS message goes to whoever listens at that moment, and nobody else. That is what makes it quick. For messages that matter, make a stream, and let your app wait for the confirmation when it publishes. Those messages are there after a restart.

### Which languages can use NATS?

Go, Python, JavaScript and TypeScript, Java, C#, Rust, Ruby, Elixir and C have official libraries, and the community has made more than 30 others.

### Can browsers or apps outside Fly.io connect?

Not directly. This template keeps NATS private: only apps in your Fly.io organization reach it, over the private network. A browser, a sensor or a service elsewhere talks to an app of yours on Fly.io, and that app talks to NATS. For your own computer, use the tunnel.

### Is one NATS server enough?

For many apps, yes. One small server handles thousands of messages a second. If it restarts, your apps connect again after a short break. When messages must flow through the loss of a server, you need a cluster of three, or the hosted service.

### What are the alternatives to NATS?

Kafka or Redpanda for long event histories, RabbitMQ for job queues with rich routing, Redis or Valkey for simple publish and subscribe next to a cache, MQTT brokers such as EMQX or Mosquitto for devices, and Google Pub/Sub or Amazon SNS and SQS for a hosted service.

## Deploy NATS on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the password. A minute later your services have a place to talk.

## Links

- [NATS website](https://nats.io)
- [NATS source on GitHub](https://github.com/nats-io/nats-server)
- [NATS docs](https://docs.nats.io)
- [The nats command line tool](https://github.com/nats-io/natscli)
- [JetStream](https://docs.nats.io/concepts/jetstream)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
