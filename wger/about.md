Plan the week, log every set, and see the numbers go up. [wger](https://wger.de) is an open source fitness tracker that you host yourself, and a self-hosted alternative to Hevy, Strong and MyFitnessPal. Workout routines, a training log, meal plans, body weight, measurements and progress photos are in one place. No ads, no paid tier, no limit on routines, and nobody else reads your weight.

This template runs wger on Fly.io with its own database, an HTTPS address and more than 800 exercises already in it, so you can build your first routine before the next session.

## What you can do with wger

- **Build routines that progress.** Set the days, sets, reps, weight and rest, and tell wger how to raise the weight from week to week.
- **Log each set at the gym.** Open today's workout in your phone's browser and type in what you lifted. The log keeps every session.
- **See the trend, not one bad day.** Charts show body weight, volume and strength over weeks and months.
- **Plan meals by the numbers.** Put foods in a meal plan and see calories, protein, carbs and fat for the day. Then log what you really ate.
- **Measure what the scale misses.** Track waist, arms, body fat or anything else you name, and keep progress photos by date.
- **Find the right exercise.** Search by muscle or by equipment, from a barbell to only a mat, and add your own exercises.
- **Take your data anywhere.** wger has an API for all of it, so a script can read your log or add your weight.

## wger compared with other tools

### wger vs Hevy

Hevy has a fast phone app and a feed where friends follow your workouts. Its free plan has a limit on routines and custom exercises, and shows a part of your history. wger has no such limits, adds meal plans, and keeps everything on your own server. Pick Hevy if training with friends keeps you going, and you want an app with a rest timer on your watch. Pick wger if you want your full history, for free, for as long as you train.

### wger vs Strong

Strong is a simple, quick notebook for lifters, on iPhone, Android and Apple Watch. The free version keeps a few routines, and the rest is a subscription. wger does more than lifting: food, weight and measurements are next to the workouts. Pick Strong if you only log lifts and want the fewest taps. Pick wger if you want training and food in one place, with no subscription.

### wger vs MyFitnessPal

MyFitnessPal is food first. It has a very large food list, and its paid plan scans barcodes and meals and removes the ads. wger is training first, with meal plans and about 177,000 foods that you load with one job. Pick MyFitnessPal if counting calories is the main goal and speed matters at each meal. Pick wger if you plan your meals for the week and care more about the workouts.

## wger.de or self-hosting

The makers of wger run a public server at [wger.de](https://wger.de), free for everybody. It is the quickest way to try wger, and wger's phone app works with it.

Hosting your own copy keeps your weight, your photos and your habits off a shared server. You choose who has an account, and you add your own exercises without a review. This template is for wger in the browser, on a computer or a phone. The phone app needs one more service that this template doesn't run. Hosting wger yourself normally means a server, Docker, a database, a web server for the pictures, HTTPS and backups. This template sets them up.

## Hosting wger on Fly.io

This template runs wger on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database and your photos. The database is Postgres. It runs next to wger in the same Machine and doesn't listen on the network. The launch installs the database, loads the exercises, makes the key that signs sessions, and sets the HTTPS address. You choose a region, and that is all.

## Why run wger on Fly.io

- **It opens when you do.** The Machine stays on, so the log is there between two sets and not after a loading screen.
- **It runs close to your gym.** Pick the region where you train, and pages open fast on phone data.
- **One price for the household.** One Machine serves you, your partner and your training group, each with their own log.
- **Password guessing gets stopped.** wger locks a visitor out for half an hour after ten wrong tries, and the template makes sure that it counts the visitor's real address.
- **Your streak has a daily copy.** Fly.io takes a snapshot of the Volume each day and keeps it for five days.

## After you deploy

1. Follow the first step, sign in as `admin`, and change the password at once.
2. Set your units, time zone and email in your preferences.
3. Build a routine, or start with one day and add the rest later.
4. Load the exercise pictures, and the foods if you plan meals. The deploy notes have the commands, which need [flyctl](https://docs.fly.io/flyctl/install) on your computer.

The deploy notes below cover updates, backups, exercise pictures, adding people, email and your own domain.

## Questions

### Is wger free?

Yes. wger is open source under the AGPL license, with every feature included. Fly.io bills the Machine and the Volume.

### How much does it cost to self-host wger?

{cost} The price covers one Machine that runs wger and its database, and a Volume for your data. It is the same for one person and for a small group.

### What are the alternatives to wger?

Hevy and Strong, if you want a phone app for lifting. MyFitnessPal, if you mostly count calories. If you want recipes and a meal calendar more than a training log, look at Mealie, and Fly.io has a template for it.

### Can I use wger on my phone?

Yes, in the browser. The pages fit a small screen, and you can add wger to your home screen. The wger app from the app stores works with wger.de, but not with this template.

### Can my family or training group use it?

Yes. Sign-up is off at the start, so strangers can't join. Turn it on for a day, let your people make their accounts, and turn it off again. People don't see each other's logs. Only the admin account can open them, as a trainer in a gym would.

### Does wger have a food database?

Yes, as a separate step, because it is large. One job loads about 177,000 foods with their calories, protein, carbs and fat. You can add your own foods too.

### Is my data safe?

Your data is on a Volume that is encrypted at rest, and the database accepts no connection from outside the Machine. Photos have long, random links that open without a sign-in, so share such a link with care. Snapshots go back five days, so download a copy now and then. The deploy notes have the commands.

## Deploy wger on Fly.io

Choose Deploy and pick a region. Fly.io creates the Machine, the database, the Volume and the HTTPS address. Sign in, change the password, and write down today's workout.

## Links

- [wger website](https://wger.de)
- [wger source on GitHub](https://github.com/wger-project/wger)
- [wger documentation](https://wger.readthedocs.io)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
