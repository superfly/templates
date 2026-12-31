Connect things that were never made to talk to each other, by drawing a line between them. [Node-RED®](https://nodered.org) is a free, open source automation tool with a visual editor in the browser: drag in a webhook, a timer or an MQTT sensor, wire it to whatever should happen next, and choose Deploy. It is a self-hosted alternative to Zapier that is just as happy with devices as with web services. There is no charge per flow, per run or per user, and JavaScript is there when you want it.

This template runs Node-RED on Fly.io with a password on the editor and a public HTTPS address for your webhooks, ready for your first flow a few minutes after you choose Deploy.

## What you can do with Node-RED

- **Catch a webhook and do something with it.** Take a form, a payment or a GitHub event, change the data and send it on.
- **Run jobs on a timer.** Fetch a report every morning, tidy it up and post the summary to your team's chat.
- **Listen to sensors.** Subscribe to an MQTT broker and send yourself a message when the freezer gets warm.
- **Build a dashboard without a front end.** Add the FlowFuse Dashboard nodes, and drop charts, gauges and buttons onto a live page.
- **Make a small API in minutes.** Two nodes answer an HTTP request, and a function node between them does the work.
- **Borrow what others built.** The community library has thousands of nodes and flows, and you install them from the editor.

## Node-RED compared with other tools

### Node-RED vs n8n

n8n is built around business apps, with ready-made nodes for hundreds of online services, saved credentials and AI agents. Node-RED is lighter and more general. It speaks MQTT, HTTP, TCP and WebSockets out of the box, and its flows react to a stream of messages. Pick n8n if your work is Slack, Stripe and a CRM. Pick Node-RED if it is devices, data and custom logic. Fly.io has a template for each.

### Node-RED vs Zapier

Zapier is a hosted service with a very large catalog of apps, and it needs no technical skill. It bills by the number of tasks you run. Node-RED asks you to think a bit more like a programmer, and in return a flow can run every second without adding to a bill, on a server small enough to fit in Fly.io's Free plan. Pick Zapier to link two popular apps quickly. Pick Node-RED for busy flows, unusual services and full control.

### Node-RED vs Home Assistant

Home Assistant runs a smart home, with its own automations and support for a huge range of devices, and it belongs on your home network. Many people use the two together. Pick Home Assistant to control lights and heating. Pick Node-RED in the cloud for flows that serve webhooks, talk to online services or collect data from several places.

### Node-RED vs FlowFuse

FlowFuse is a company's platform around Node-RED, hosted or on your own servers, for teams that manage many instances and devices. Pick it if you run Node-RED across a factory. Pick plain Node-RED if one instance is all you need.

## Hosting Node-RED on Fly.io

Node-RED has no password when you install it, and anyone who reaches the editor can run code on the server. This template fixes that before the first start: the editor asks for a password that the launch makes for you, and a second generated key encrypts the logins you save in your flows. It runs Node-RED on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your flows and the nodes you add. You choose a name and a region.

## Why run Node-RED on Fly.io

- **Webhooks work at once.** Your flows have a public HTTPS address, so Stripe, GitHub or a sensor can reach them with no tunnel to your desk.
- **Timers don't miss a run.** The Machine stays on, so the 6 AM job runs at 6 AM with your laptop shut.
- **Safe to put online.** The editor is behind a password, and too many wrong ones block the address they come from.
- **Your flows have a private side too.** Apps in one Fly.io organization share a private network, so a flow can use an internal database or API that has no public address.
- **Saved logins are encrypted.** Node-RED encrypts them with a key from Fly.io's secrets vault, on a Volume that is encrypted at rest.

## After you deploy

1. Open the app and sign in as `admin`, with the password that the launch shows.
2. Drag in an inject node and a debug node, wire them together and choose Deploy. That is a working flow.
3. Add an "http in" node and an "http response" node, and open the new URL in your browser.
4. Find more nodes under Manage palette in the menu.

The deploy notes below cover updates, backups, time zones and passwords for public pages.

## Questions

### Is Node-RED free?

Yes. It is open source under the Apache 2.0 license and belongs to the OpenJS Foundation, with no paid edition and no charge per flow or run. On Fly.io you pay only for the Machine and its Volume. Node-RED and the Node-RED logo are trademarks of the OpenJS Foundation.

### How much does it cost to self-host Node-RED?

{cost} The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Node-RED?

n8n, for business apps and AI agents. Zapier or Make, for a hosted service with nothing to run. Home Assistant, for a smart home. FlowFuse, for many Node-RED instances in one company.

### Do I need to know how to code?

Not to start. Many flows are only nodes joined by wires, with a form to fill in for each. A little JavaScript helps when you want to reshape data in a function node.

### Can Node-RED in the cloud control devices at home?

Yes, through something both sides can reach. The usual way is an MQTT broker: your devices send and receive messages there, and so do your flows. It can't discover devices on your home network by itself.

### Is it safe to run Node-RED on the internet?

With a password on the editor, HTTPS and up-to-date software, yes, and this template starts with the first two. The webhooks and pages that your flows serve are public by design, so check a token in the flow, or put a password on them all.

### Can my team use it?

Yes. This template starts with one `admin` user, and you can add more people in the settings file, each with full or read-only access. Everyone works on the same set of flows.

### Can I use my own domain?

Yes. Add it with `fly certs add <domain>` and point its DNS at the app. The editor and your webhooks then answer on that name too.

## Deploy Node-RED on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the password and the HTTPS address. A few minutes later you sign in, draw your first flow and give the world a URL to call.

## Links

- [Node-RED website](https://nodered.org)
- [Node-RED source on GitHub](https://github.com/node-red/node-red)
- [Node-RED user guide](https://nodered.org/docs/user-guide/)
- [Library of nodes and flows](https://flows.nodered.org)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
