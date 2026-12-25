Get a photo from your phone to your laptop in seconds, even when one is an iPhone and the other runs Windows. PairDrop is AirDrop for every device, in the browser. Open the same page on both, tap the other device and choose a file. There is no app to install, no account and no cable, and the files go straight from one device to the other.

This template runs your own PairDrop on Fly.io, at your own HTTPS address. It stops when nobody uses it, and there is nothing to set up.

## What you can do with PairDrop

- **Move photos off your phone.** Send a whole selection to your computer at full quality.
- **Mix any devices.** Apple, Android, Windows, Linux and a borrowed tablet all work, because each only needs a browser.
- **Send a link or a note.** Text goes as easily as a file, so a long URL gets from phone to desktop without typing.
- **Pair the devices you own.** Do it once with a code or a QR code, and they find each other away from home too.
- **Share in a group.** Open a public room, read out its five letters, and everyone in the workshop can send files.

## PairDrop compared with other tools

### PairDrop vs AirDrop

AirDrop is quick and built in, as long as everyone has an Apple device. PairDrop needs a page open on both sides, and in return it doesn't care who made them. Pick AirDrop between an iPhone and a Mac. Pick PairDrop when an Android phone or a Windows computer joins.

### PairDrop vs LocalSend

LocalSend is a free app for phones and computers that sends files over your local network, even without the internet. You install it on each device. PairDrop is a web page, so it also works on a guest's phone or a computer where you can't install things. Pick LocalSend for your own devices at home. Pick PairDrop for everyone else's.

### PairDrop vs Snapdrop

Snapdrop is the project that PairDrop grew from. LimeWire bought it, and snapdrop.net is now LimeWire's service. PairDrop is still open source and adds device pairing, public rooms and many fixes. If you liked Snapdrop, this is where to go.

### PairDrop vs WeTransfer

WeTransfer stores your file on its servers and gives you a link to send, so the other person can fetch it tomorrow. PairDrop stores nothing, and both devices have to be there at the same time. Pick a link service for someone who isn't around. PsiTransfer does that on your own server, and Fly.io has a template for it too.

## Pairdrop.net or self-hosting

You can use PairDrop for free at pairdrop.net, and for a quick transfer that is a fine choice. It has one extra, a relay server that helps when strict networks block a direct connection.

Your own copy has your own address, on a server small enough to fit in Fly.io's Free plan. Give it to an office, a school or a family without sending them to a public site. PairDrop's docs say that you have to trust the server that introduces the devices, and here that server is yours. You can add a relay of your own later.

## Hosting PairDrop on Fly.io

PairDrop needs HTTPS for its best features, and it has to see each visitor's real address, because it shows devices on the same network to each other. Both often go wrong behind a home-made proxy. This template has them right. It runs PairDrop on one VM that stops when nobody uses it, which Fly.io calls a Machine, with no disk of its own. There is no database, no password and no setting to fill in.

## Why run PairDrop on Fly.io

- **Costs close to nothing at rest.** The Machine stops when the last tab closes, and there is no disk to pay for.
- **Files go straight across.** Current browsers send them directly to each other, encrypted, so a large video doesn't use your server's data.
- **Always the same address.** Save it to the home screen of each device, and it opens like an app.
- **Nothing to back up or leak.** The server keeps no files and no accounts.

## After you deploy

1. Open the address on two devices on the same Wi-Fi.
2. Tap the other device and choose a file.
3. Pair the devices you own, so they find each other on other networks.
4. Add the page to your phone's home screen.

The deploy notes below cover IPv6 networks, the fallback for old browsers and updates.

## Questions

### Is PairDrop free?

Yes. It is free and open source under the GPL-3.0 license, with no paid plan and no ads. Fly.io bills for the server while it runs.

### How much does it cost to self-host PairDrop?

The software costs nothing, so the cost is one small Machine, and only while somebody has PairDrop open. This page shows the most it costs in a month before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to PairDrop?

AirDrop, between Apple devices. LocalSend, for an app on your own devices. PsiTransfer or WeTransfer, for a link that somebody opens later. Syncthing, for folders that should always match.

### Is PairDrop safe?

Files are encrypted between the two browsers, and you have to accept each one. Only a browser that lacks WebRTC, or has it blocked, sends them through your server, which can read them. Anyone on your network who opens the page can see your device's nickname, so on hotel or office Wi-Fi accept files only from a device you expect.

### Does it work between two different networks?

Often, if you pair the devices or join the same room. Some mobile and company networks block direct connections, and then the other device doesn't show up. A relay server, called TURN, solves that, and PairDrop can use one that you run or rent.

### Is there a file size limit?

PairDrop sets none on most devices. iPhones refuse a transfer of about 200 MB or more, so send large videos in smaller groups.

### Why can't my devices see each other?

They are probably on different networks, for example when the phone uses mobile data. Join the same Wi-Fi, or pair them with a code.

## Deploy PairDrop on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine and the HTTPS address. A minute or two later you open it on your phone and your laptop and send the first photo.

## Links

- [PairDrop website](https://pairdrop.net)
- [PairDrop source on GitHub](https://github.com/schlagmichdoch/PairDrop)
- [PairDrop FAQ](https://github.com/schlagmichdoch/PairDrop/blob/master/docs/faq.md)
- [Encryption, STUN and TURN in PairDrop](https://github.com/schlagmichdoch/PairDrop/blob/master/docs/technical-documentation.md)
- [Fly.io's Free plan](https://docs.fly.io/about/free-plan)
