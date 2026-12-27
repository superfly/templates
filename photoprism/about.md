Find any photo from the last twenty years by typing "beach" or a name, without giving your family album to Google. [PhotoPrism](https://www.photoprism.app) is a self-hosted alternative to Google Photos and iCloud Photos. It recognizes faces, labels what is in the picture and puts your trips on a map, and that work happens on your own server. Your originals stay ordinary files that you can copy away whenever you like.

This template runs PhotoPrism on Fly.io, always on, with a sign-in, a disk for your photos and an HTTPS address for every phone in the family.

## What you can do with PhotoPrism

- **Search without tagging.** Type "dog", "snow" or "birthday cake", and see the pictures.
- **Put a name to a face.** Name a person once, and PhotoPrism gathers the other photos of them.
- **Travel back on a map.** Pictures with a location appear where you took them.
- **Bring order to old folders.** Import years of camera cards, and they are sorted by date with duplicates left out.
- **Leave Google Photos.** Unpack a Google Takeout export, and PhotoPrism reads the dates, places and captions.
- **Share one album.** Send the grandparents a secret link that ends on a date you choose.

## PhotoPrism compared with other tools

### PhotoPrism vs Google Photos

Google Photos backs up your phone without a thought, and its search and editing are very good. Its free space is shared with Gmail and Drive, and after that you pay every month. Your pictures are with a company that knows a lot about you already. Pick Google Photos for comfort. Pick PhotoPrism if the photos should be yours alone, in files you can open without any app.

### PhotoPrism vs Immich

Immich is the other big self-hosted choice, and feels very close to Google Photos. It has its own phone apps with automatic backup. It is also made of several services, and its docs ask for at least 6 GB of memory. PhotoPrism has no backup app of its own and starts on a much smaller server. Pick Immich if phone backup is the main point. Pick PhotoPrism for pictures from cameras, folders and old disks.

### PhotoPrism vs iCloud Photos

iCloud Photos is the natural choice if everyone has an iPhone and a Mac. It gets harder when one person uses Android or Windows. PhotoPrism is a web page, and works the same for all of them.

### PhotoPrism vs a folder on Dropbox

A folder keeps files safe but tells you nothing about them. You scroll. PhotoPrism adds the search, the faces, the map and the albums, and leaves the files as they are.

## Hosting PhotoPrism on Fly.io

A photo library needs more than a web page. It needs memory for the AI models, a disk that can grow, and HTTPS, because you will open it from a phone. This template runs PhotoPrism on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the originals, the previews and the database. The launch makes the admin password. The Machine is a good size to start with, and you can give it more before a large import.

## Why run PhotoPrism on Fly.io

- **The work goes on without you.** Start an import, close the laptop, and the Machine goes on finding faces and labels.
- **Rent power for one weekend.** Move to a larger Machine for the first import, then back to the small one.
- **Open it at the dinner table.** The HTTPS address works on any phone, on any network.
- **Safe from a broken disk at home.** Photos are on an encrypted Volume with a snapshot every day, kept for 5 days. Keep one more copy of your own, as with all photos that matter.

## After you deploy

1. Save the admin password from the deploy and sign in as `admin`.
2. Upload a few hundred photos and look around while PhotoPrism works on them.
3. Open People and name the first faces.
4. Make the disk and the Machine larger before you bring in the whole archive.

The deploy notes below cover large imports, phone backup, updates and backups.

## Questions

### Is PhotoPrism free?

Yes, for the features most people need. The source code is open under the AGPL license, and a paid membership adds extras such as more maps and account roles. Fly.io bills for the server and the disk.

### What does a PhotoPrism membership add?

PhotoPrism is made by a small independent team and paid for by its members. A membership adds more map styles, more account roles and other extras, and you can turn it on later in the same installation. The [editions page](https://www.photoprism.app/editions/) compares them.

### How much does it cost to self-host PhotoPrism?

{cost} The cost is one Machine and a Volume the size of your photo collection, whatever the number of people who look at it. That is for the starting Volume, and each added gigabyte costs a little more.

### What are the alternatives to PhotoPrism?

Google Photos or iCloud Photos, for automatic phone backup with nothing to run. Immich, for a self-hosted server with its own phone apps. A synced folder, if you never search.

### How do I back up my phone to PhotoPrism?

With an app such as PhotoSync, for iPhone and Android, which sends new pictures to PhotoPrism over WebDAV. PhotoPrism itself has no backup app. Its web page can be added to the home screen for looking at photos.

### Does PhotoPrism send my photos to anyone?

No. Faces and labels are found on your server. To show maps and place names, it asks PhotoPrism's own service about the locations, and you can turn that off.

### Can my family have accounts?

Yes. In the free edition a person is either an admin, who sees everything, or a guest, who sees what you share. For many families, share links are enough.

### How many photos can it hold?

As many as the disk can. PhotoPrism's docs call the built-in database enough for a few thousand files. For a larger library, give the Machine more memory and connect a MariaDB database, which the docs recommend.

## Deploy PhotoPrism on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the password and the HTTPS address. A few minutes later you sign in, upload a holiday and search for "beach".

## Links

- [PhotoPrism website](https://www.photoprism.app)
- [PhotoPrism source on GitHub](https://github.com/photoprism/photoprism)
- [PhotoPrism docs](https://docs.photoprism.app)
- [Compare the PhotoPrism editions](https://www.photoprism.app/editions/)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
