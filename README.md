# Fly.io app templates

These are the templates in [Fly.io's template gallery](https://fly.io/templates). Each folder is one template: an app set up to run on Fly.io, with the database, storage and secrets it needs.

## Deploy a template

1. Open [fly.io/templates](https://fly.io/templates) and pick a template. Its page says what the app does and what it costs.
2. Choose the deploy button and sign in to Fly.io.
3. Fill in what the template asks for, and deploy.
4. Follow the first steps that the page shows at the end, such as making your admin account.

The app runs in your own Fly.io organization, on its own hardware-isolated computer: a [Fly Machine](https://docs.fly.io/machines) or a [Sprite](https://docs.fly.io/sprites). When a template uses Postgres or Redis, the app reaches it over your organization's private network. Everything it creates is yours to configure and destroy.

## What a template holds

- `fly-template.toml`: what the first launch creates, generates and asks for, and the first steps it shows at the end.
- `README.md`: what the template creates, its cost, its known limits, how to update it and back it up, and its last test.
- `about.md`: the text of the template's page in the gallery.
- `logo.svg` or `logo.png`: the app's logo.
- `fly.toml`: the app's configuration, when it runs on a Machine.
- `containers.json`: the app's containers, when it needs more than one image.
- `sprite/setup.sh`: the script that installs the app, when it runs on a Sprite.

[FORMAT.md](FORMAT.md) has the full format.

## Suggest or add a template

To suggest an app, [open an issue](https://github.com/superfly/templates/issues). To add one yourself, follow [CONTRIBUTING.md](CONTRIBUTING.md). It covers choosing an app, writing its folder, testing it and opening the pull request.

## Get help

Ask in the [Fly.io community forum](https://community.fly.io). If a template itself is broken, open an issue here.

## License

The templates are under the [Apache License 2.0](LICENSE). Each app, its name and its logo belong to the app's own project, under that project's license.
