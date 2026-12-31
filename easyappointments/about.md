Send people one link and let them book a time with you. [Easy!Appointments](https://easyappointments.org) is a free, open source booking page that you host yourself: customers pick a service, a person and an open slot, and the appointment lands in your calendar. If you like Calendly but don't want to pay for each seat, or you want your customer list on your own server, start here.

This template sets up the booking page, its admin calendar and its database on Fly.io. You fill in one form, change the sample service to your own, and share the address.

## What you can do with Easy!Appointments

- **Take bookings day and night.** Customers see only the times that are free, in their own time zone, and book without making an account.
- **Give each person their own calendar.** Add your stylists, doctors, tutors or advisors, and set the services, working hours and breaks for each one. Customers can choose a person or take anyone who's free.
- **Let customers fix their own plans.** The confirmation email has a calendar file and a link to move or cancel the booking, so you answer fewer calls.
- **Fill a class.** Let several people book the same slot for a yoga session, a workshop or a tour.
- **Put it on your website.** Link to the booking page or embed it in a page you already have. There is a WordPress plugin too.
- **Make it look like your business.** Add your name, logo and color, and choose from more than 40 languages.
- **Connect the rest of your tools.** Sync with Google Calendar or a CalDAV calendar, send webhooks, or use the REST API.

## Easy!Appointments compared with other tools

### Easy!Appointments vs Calendly

Calendly is polished, sends reminders and connects to a long list of apps. Its free plan covers one event type and one calendar, and the paid plans charge for each person who hosts meetings. Easy!Appointments has no seats to count: add as many people, services and bookings as you like. It's built around services and staff, which fits a salon or a clinic better than a page of meeting links does. Pick Calendly for sales calls and its integrations. Pick Easy!Appointments for a business that books services, or a team that keeps growing.

### Easy!Appointments vs Acuity Scheduling

Acuity Scheduling, from Squarespace, takes payments, sells packages and sends reminders. It has no free plan, and each plan includes a set number of calendars. With Easy!Appointments you add a calendar for every person on staff and pay nothing extra. Pick Acuity if customers must pay when they book. Pick Easy!Appointments if they pay at the counter.

### Easy!Appointments vs Cal.com

Cal.com has a free plan for one person and charges teams for each user. It's a strong choice for meetings, with routing and video links. Easy!Appointments is smaller and simpler, with a front desk in mind: one calendar shows everyone's day, and a secretary account can manage bookings for several people. Pick Cal.com for meetings. Pick Easy!Appointments for appointments.

## Managed hosting or self-hosting

The maker of Easy!Appointments sells [managed hosting](https://easyappointments.org/services/managed-hosting/), billed once a year, with setup, updates and backups done for you. It suits anyone who never wants to see a server. Self-hosting gives you the same open source app, and you decide when to update and who can read the database. This template does the setup part for you.

## Hosting Easy!Appointments on Fly.io

A booking page has to answer at any hour, so it runs on a VM that stays on, which Fly.io calls a Machine. Easy!Appointments needs a MySQL database, and this template runs one next to it on the same Machine. Only the app can reach it.

Your bookings, customers and settings live on a disk of their own, a Fly Volume. They stay there when you restart or update the app.

## Why run Easy!Appointments on Fly.io

- **No server to set up.** PHP, Apache and MySQL are already in place, with passwords generated for you.
- **An address to share right away.** You get a `fly.dev` name with HTTPS, and you can add your own, such as `book.example.com`.
- **Daily snapshots.** Fly.io takes a snapshot of the disk each day and keeps it for five days.
- **Customer details kept safe.** Volumes are encrypted at rest, and Fly.io keeps your secrets encrypted in a vault.
- **Close to your customers.** Pick the region nearest you in North America, Europe or Asia, so the page opens fast on a phone.
- **Room to grow.** Start on a small Machine and give it more memory when you need it.

## After you deploy

1. Open the address right away and create your admin account, because the first visitor can.
2. Change the sample service and the sample provider, Jane Doe, to your own.
3. Set your working hours and breaks.
4. Book a test appointment from your phone, then find it in the admin calendar.
5. Share the link, or add it to your website.

Have a mail server's name, username and password ready if you want booking emails from the first day. You can also add them later. The deploy notes below say how, and cover updates, backups and your own domain.

## Questions

### Is Easy!Appointments free?

Yes. It's open source under the GPL-3.0 license, free for business use, with no limit on staff, services or bookings. The maker sells hosting, support and custom work on the side. You pay Fly.io for the server.

### How much does it cost to self-host Easy!Appointments?

{cost} The price covers the Machine and the disk for the database. It stays the same whether you have one calendar or ten.

### What are the alternatives to Easy!Appointments?

Calendly, Acuity Scheduling, Cal.com and SimplyBook.me are the best-known hosted ones. SimplyBook.me counts bookings: each plan includes a set number a month. Easy!Appointments is the one to pick if you want to own the page and the customer list.

### Is there a self-hosted alternative to Calendly?

Easy!Appointments is one. It gives you a public booking page, a calendar for each person and confirmation emails, on your own server. The main things you give up are built-in reminders and Calendly's big list of integrations.

### Does Easy!Appointments work with Google Calendar?

Yes. Each person on staff can link their own Google Calendar, so new bookings show up on their phone. You make a set of Google credentials once, and the project's [guide](https://github.com/alextselegidis/easyappointments/blob/main/docs/google-calendar-sync.md) shows each step.

### Can I add it to my WordPress site?

Yes. Install the [Easy!Appointments plugin](https://wordpress.org/plugins/easyappointments/), give it the address of your booking page, and place the booking form on any page. On another kind of site, embed the page or add a button that links to it.

### Can customers pay when they book?

Not out of the box. You can show a price for each service, and customers pay you in person or by invoice. If you need payment at booking time, Acuity is a better fit, or the project's maker can build it for you.

## Deploy Easy!Appointments on Fly.io

Add your mail server if you have one, and deploy. In about a minute your booking page is online. Put in your services and hours, book a test appointment, and send the link to your first customer.

## Links

- [Easy!Appointments website](https://easyappointments.org)
- [Easy!Appointments documentation](https://easyappointments.org/documentation)
- [Easy!Appointments on GitHub](https://github.com/alextselegidis/easyappointments)
- [WordPress plugin](https://wordpress.org/plugins/easyappointments/)
- [Volume snapshots on Fly.io](https://docs.fly.io/volumes/snapshots)

The [Easy!Appointments logo](https://github.com/alextselegidis/easyappointments#license) is by Alex Tselegidis, under the [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) license.
