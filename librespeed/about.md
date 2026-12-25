Find out whether it's the connection or the app. LibreSpeed is a free, open source, self-hosted internet speed test for you and your customers. It measures download, upload, ping and jitter from any browser to a server you chose, with nothing to install and no ads. A public speed test tells you about the nearest test server. This one tells you about the road to yours, which is the one your users take.

This template runs LibreSpeed on Fly.io in the region you pick, with an HTTPS address you can send to anyone. A few minutes after you choose Deploy, you run the first test.

## What you can do with LibreSpeed

- **Settle "your app is slow".** Send a customer the link, and see how fast they really reach your region.
- **Compare two connections.** Test office Wi-Fi against a phone, or a VPN against no VPN, with the same server each time.
- **Pick a region with evidence.** Put a copy in two places, and ask people where the test is faster.
- **Catch a connection that drops.** The stability test charts ping over a few minutes, counts failed requests and exports a CSV file.
- **Offer it under your own name.** Change the title, use the newer design, and give clients or tenants a clean page with no advertising.

## LibreSpeed compared with other tools

### LibreSpeed vs Speedtest by Ookla

Speedtest is the name most people know, with apps for every device and test servers all over the world. It picks a server near you, which is right for checking what your internet provider sells you. It also shows ads, and Ookla collects the results. LibreSpeed always tests to your server and shows no ads, on a Machine small enough to fit in Fly.io's Free plan. Pick Speedtest to check your provider. Pick LibreSpeed to check the way to your own apps.

### LibreSpeed vs Fast.com

Fast.com is Netflix's speed test: open the page and it shows one big number, measured to Netflix's servers. Nothing is simpler for a quick look. LibreSpeed shows upload, ping and jitter from the start, and measures to a place you choose. Pick Fast.com for a quick look at home. Pick LibreSpeed when it matters where the other end is.

### LibreSpeed vs OpenSpeedTest

OpenSpeedTest is another open source test, popular for checking the speed of a home network. LibreSpeed adds a stability test with a chart, and shows the visitor's internet provider next to the result. Pick OpenSpeedTest for Wi-Fi inside the house. Pick LibreSpeed for connections across the internet.

## Hosting LibreSpeed on Fly.io

A speed test needs bandwidth and a good location, and very little else. This template runs LibreSpeed on one small VM that stops when nobody uses it, which Fly.io calls a Machine, in a region of your choice. The next visit starts it again in a few seconds. It has no database and no disk, because results aren't kept unless you turn that on.

Each test moves real data, and Fly.io bills outbound data. For a few people that's cents. Share the link with those who need it, not with the whole internet.

## Why run LibreSpeed on Fly.io

- **Test where your apps live.** Pick the same region as your app, and the result covers the path your users take.
- **Try the world from one account.** Put one copy in Frankfurt and one in Singapore, and compare them in two browser tabs.
- **No bill for waiting.** A speed test is idle nearly all the time, and a stopped Machine isn't billed for CPU or memory.
- **A link that anyone can open.** The HTTPS address works on any phone or laptop, with no app and no account.

## After you deploy

1. Open the app and select Start.
2. Run the test again on another connection, and compare.
3. Send the link to a person whose connection you'd like to check.
4. Add your own title or the newer design, if clients will see the page.

The deploy notes below cover the look, keeping results, updates and more than one region.

## Questions

### Is LibreSpeed free?

Yes. It's open source under the LGPL, with no ads and no paid edition. On Fly.io you pay for the server while it runs and for the data that tests send.

### How much does it cost to host a speed test?

One very small Machine that stops between tests, plus outbound data, which grows with each test. This page shows the monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to LibreSpeed?

Speedtest by Ookla and Fast.com, if you want to check your internet provider. OpenSpeedTest, if you want another open source test to host.

### What does the result measure?

The path from the browser to Fly.io's nearest edge, and from there to the region your Machine is in. Someone far from that region sees a higher ping.

### Why is my result lower than on Speedtest?

Speedtest picks a server close to you, and this test uses yours. The longer the road, the more it slows down. Your own internet connection can still be fine.

### Can I test more than one region?

Yes. Deploy one app in each region and open them one after the other. Each copy stops when nobody uses it.

### Are results saved?

No, not at first. You can turn on saved results with a password and a disk, and the deploy notes show how.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. An address such as `speed.example.com` is easy to give to a customer on the phone.

## Deploy LibreSpeed on Fly.io

Choose Deploy, pick the region you want to test, and Fly.io creates the Machine and the HTTPS address. The next time somebody says it's slow, you'll have a link to send and a number to talk about.

## Links

- [LibreSpeed website](https://librespeed.org)
- [LibreSpeed source on GitHub](https://github.com/librespeed/speedtest)
- [Docker settings](https://github.com/librespeed/speedtest/blob/master/doc_docker.md)
- [Add a Volume to an app](https://docs.fly.io/launch/volume-storage)
- [Fly.io regions](https://docs.fly.io/reference/regions)
