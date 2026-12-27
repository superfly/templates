Give the slow work to a queue, and let your app answer the visitor right away. [RabbitMQ®](https://www.rabbitmq.com) is an open source message broker. One program drops off a job, such as an email to send or a video to convert, and another picks it up when it has time. People pick it because it has done this job for many years, almost every programming language has a library for it, and a job waits safely when the worker is busy, slow or down.

This template gives you a RabbitMQ server on Fly.io with a user and a strong password already made, a private address for your apps, and a page in the browser where you watch the queues fill and empty.

## What you can do with RabbitMQ

- **Run background jobs.** Send the emails, make the PDFs, resize the photos and call the slow APIs after the page has loaded, not before.
- **Give Celery a proper broker.** Celery uses RabbitMQ by default, so a Django, Flask or FastAPI app needs one URL to start.
- **Tell many services about one event.** "Order paid" goes in once, and the invoice, the stock count and the thank-you note each get their own copy.
- **Survive a busy hour.** When a sale brings ten times the orders, the queue holds them and the workers go through them at their own speed.
- **Try again later.** Set failed jobs aside in a queue of their own, look at them, and send them back when the bug is fixed.
- **Connect programs that don't share a language.** A PHP shop can hand work to a Python model or a Go service, and neither knows about the other.

## RabbitMQ compared with other tools

### RabbitMQ vs Kafka

Kafka is a log. It keeps every event for days, many readers go through it at their own place, and it carries enormous streams across many servers. That power brings more to run and more to learn. RabbitMQ is a post office. It hands each job to one worker, waits for the "done", and gives the job to somebody else if the worker dies. Pick Kafka when the history of events is the product. Pick RabbitMQ when you have jobs to finish. If you need to read old events again now and then, RabbitMQ has streams for that.

### RabbitMQ vs Redis

Redis is a quick store in memory, and many job libraries, such as Sidekiq and BullMQ, are built on it. If your library wants Redis, use Redis. RabbitMQ was made for messages from the start. It confirms that a job is safely on disk, routes one message to several queues by rules, and tells a sender to wait when it is full. Pick Redis if you already run it, or if your job library is built for it. Pick RabbitMQ when each job matters, or when several services need the same message.

### RabbitMQ vs Amazon SQS

SQS is a hosted queue with nothing to look after, and it charges by the request. A worker that asks "anything for me?" all day is making requests. RabbitMQ sends jobs to the workers as they arrive, has richer routing, and works the same on your laptop as on the server. Pick SQS if everything you run is on AWS. Pick RabbitMQ if you want one steady cost and no tie to one cloud.

### RabbitMQ vs a table in Postgres

A jobs table is a fine start, and it keeps the job and the order in one transaction. It gets harder when workers in several languages compete for rows, or when polling starts to load your database. Pick the table for a small app with a few jobs an hour. Pick RabbitMQ when several services need the same news, or when jobs come in waves.

## Hosted RabbitMQ or self-hosting

CloudAMQP is a well-known company that runs RabbitMQ for you. It has a free shared plan for development, with a limit on messages and connections, and [dedicated plans](https://www.cloudamqp.com/plans.html) that add copies on several servers. It's a good choice when a queue that stops for a minute costs you money.

Self-hosting gives you a broker of your own at one steady cost, with no limit on queues or messages except the size of the server. The updates are yours to do. Setting one up yourself normally means turning off the `guest` user, closing the ports that RabbitMQ uses for clusters and arranging HTTPS for the management page. This template does all three.

## Hosting RabbitMQ on Fly.io

This template runs the official RabbitMQ image with its management page on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the queues. The launch makes the password and keeps it as a Fly.io secret.

Your apps on Fly.io connect over a private network, so the port that carries your jobs is not on the internet at all. The management page is, over HTTPS, and it shows nothing about your queues until you sign in.

RabbitMQ's newest release line turned off an old kind of queue that earlier versions of Celery need. This template turns it back on, so an app you haven't updated in a year still works.

## Why run RabbitMQ on Fly.io

- **Web app, workers and broker side by side.** Put all three in one Fly.io organization, and they talk on a private network with no open port and no certificate to arrange.
- **Workers where the work is.** Start more worker Machines when the queue is long, and stop them when it's empty. The broker holds the jobs in between.
- **See the jam before your customers do.** The management page shows which queue is growing and which consumer went quiet.
- **A deploy keeps the jobs you mark to keep.** Durable queues and persistent messages live on the Volume, and Celery uses both from the start. The Volume is encrypted at rest, and Fly.io takes a snapshot of it every day and keeps each one for 5 days.
- **It grows with one line.** Give the Machine more memory and processors in `fly.toml` when the jobs outgrow it.

## After you deploy

1. Save the password that the deploy shows you.
2. Open the management page, sign in as `admin`, and look around.
3. Put the private address and the password in your app on Fly.io, as its broker URL.
4. Send a first job, and watch it go through the queue on the page.

The deploy notes below show how to connect from your own computer, give each app its own user, and make sure that jobs survive a restart.

## Questions

### Is RabbitMQ free?

Yes. RabbitMQ is open source under the Mozilla Public License 2.0, for commercial use too, with no limit on queues or messages. Broadcom, which leads its development, sells support and an enterprise version. On Fly.io you pay only for the Machine and its Volume. RabbitMQ is a trademark of Broadcom, Inc. in the U.S. and other countries.

### How much does it cost to self-host RabbitMQ?

{cost} The software itself costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. A quiet queue and a busy one cost the same. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### Does RabbitMQ work with Celery?

Yes, and it's Celery's default broker. Give Celery the URL from the deploy notes. Older versions of Celery work too.

### Which languages can use RabbitMQ?

Python, JavaScript, PHP, Ruby, Java, Go, .NET, Rust, Elixir and more. The [tutorials](https://www.rabbitmq.com/tutorials) on RabbitMQ's site show the same first examples in most of them.

### What happens when a worker crashes?

The job goes back to the queue, and another worker gets it. That works when your worker confirms a job after it is done, not when it starts.

### What if the queue fills up?

RabbitMQ asks the senders to wait before its memory or disk runs out, and goes on when the workers catch up. Persistent jobs that are already in durable queues stay on disk.

### Should I use a classic queue or a quorum queue?

On one server, a classic durable queue is simple and quick. Quorum queues keep copies on several servers, so they show their strength in a cluster. They work here too, and they can count how often a job has failed.

### What are the alternatives to RabbitMQ?

Kafka or Redpanda for long event histories, Redis or Valkey with a job library for simple queues, NATS for light messages, and Amazon SQS or Google Pub/Sub for a hosted queue.

## Deploy RabbitMQ on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the password and the HTTPS address. A few minutes later you sign in to the management page, and your app sends its first job.

## Links

- [RabbitMQ website](https://www.rabbitmq.com)
- [RabbitMQ source on GitHub](https://github.com/rabbitmq/rabbitmq-server)
- [RabbitMQ docs](https://www.rabbitmq.com/docs)
- [RabbitMQ tutorials](https://www.rabbitmq.com/tutorials)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
