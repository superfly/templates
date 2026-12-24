PairDrop sends files and messages between devices in the browser, like Apple's AirDrop, on phones, tablets and computers of any make. It is for people who move files between their own devices, or hand one to someone nearby. It is an open source fork of Snapdrop, under the GPLv3 license.

## What you can do with PairDrop

- Send photos from a phone to a laptop with no app, account or cable.
- Send a link or a piece of text to another device.
- Pair two of your devices once, with a code or QR code, so they find each other on other networks that allow direct connections.
- Open a temporary public room and give its five-letter code to the people you want to share with.

## Hosting PairDrop on Fly.io

PairDrop is one Node.js process with no database. The server introduces the devices, and then the files go from browser to browser over WebRTC, encrypted, and not through the server. It must see each visitor's own IP address, because it shows devices with the same one to each other.

This template runs PairDrop on one VM that stops when nobody uses it, which Fly.io calls a Machine, with no disk of its own. It turns on PairDrop's fallback: if a browser has no WebRTC, its transfers go through the server.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app on two devices on the same network, select the other device and choose a file.
2. If they don't see each other, they may use IPv6, where each device has an address of its own. Add `IPV6_LOCALIZE = "4"` to `[env]` in `fly.toml` and deploy, or pair them.
3. Under Edit paired devices, turn on auto-accept only for devices you own.
4. The server can read what goes through the fallback. To turn it off, set `WS_FALLBACK` to `"false"` in `fly.toml` and deploy. Browsers without WebRTC then can't use the app.
5. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. There is nothing to back up.

## Why run PairDrop on Fly.io

- **HTTPS from the first deploy.** Some browsers need it to save pairings and show notifications.
- **You choose the server you trust.** PairDrop's docs say you must trust the server that introduces the devices.
- **A stop loses nothing.** The server keeps no files, and the browsers save the pairings. An open PairDrop tab keeps the Machine running and billed.

## Questions

### Who can see my device?

Devices with the same public IP address, devices you paired, and anyone in the same public room. On office or hotel Wi-Fi, that can include strangers. PairDrop has no accounts or password, so anyone with the URL can use it. Grouping by address isn't a security check, so accept files only from a device you expect.

### Can I send files between two different networks?

Only if both networks allow a direct connection, and you pair the devices or join a public room. If a network blocks it, the other device doesn't appear. The fallback doesn't help, because it is only for browsers without WebRTC. Those networks need a TURN server, which passes the encrypted data on. You run or rent one, add its details as a JSON file with `[[files]]` in `fly.toml`, and set `RTC_CONFIG` to the file's path. Everyone who opens the app can read those details.

### Is there a file size limit?

PairDrop sets none, except that an iPhone refuses 200 MB or more at once. A direct transfer uses no space or bandwidth on your server.

### How is it different from pairdrop.net?

It is the same app, but pairdrop.net has a TURN server and yours doesn't until you add one. Your copy also finds only devices that open your copy.

### Does anything go to another company?

By default, each browser asks a Google STUN server for its own public address, so Google sees that address. It gets no files.

## Links

- [PairDrop website](https://pairdrop.net)
- [PairDrop source on GitHub](https://github.com/schlagmichdoch/PairDrop)
- [PairDrop FAQ](https://github.com/schlagmichdoch/PairDrop/blob/master/docs/faq.md)
- [Settings for your own instance](https://github.com/schlagmichdoch/PairDrop/blob/master/docs/host-your-own.md)
- [Encryption, STUN and TURN in PairDrop](https://github.com/schlagmichdoch/PairDrop/blob/master/docs/technical-documentation.md)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
