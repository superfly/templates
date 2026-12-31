# Devin Outposts

[Devin Outposts](https://docs.devin.ai/cloud/outposts/overview) let your team run Devin's commands, edits and Git operations on infrastructure you control. This template runs the [Sprites dispatcher](https://github.com/superfly/sprites-devin-outposts) (version 0.1.0). Each session gets its own Sprite and keeps its files across sleep. Devin runs the agent and model in its cloud.

## Before you launch

You need a Devin plan with Outposts (Pro, Max or Teams). An account admin or someone with **Outposts write** permission can create a shared outpost.

1. In Devin, open **Settings → Environment → Outposts** and create a shared Linux outpost. Save its name or ID.
2. Create a [Devin v3 service-user token](https://docs.devin.ai/cloud/outposts/reference#authentication) with **Outposts write** permission. The dispatcher needs it to read the queue and claim sessions.
3. With [flyctl](https://fly.io/docs/flyctl/install/) v0.5.34 or later, replace `my-org` with your [Sprites 2 organization](https://docs.sprites.dev/sprites-2/overview#get-access) and run:

   ```sh
   fly tokens create sprites --org my-org --name devin-outposts --name-prefix outpost-
   ```

Reserve `outpost-` for this dispatcher. The token lets it manage every Sprite with that prefix.

## Launch the dispatcher

Open the [Devin Outposts launch form](https://fly.io/templates/devin-outposts/deploy). Choose your organization, app name and region. Enter the outpost name or ID, the Devin service-user token and the restricted Sprites token, then select **Deploy**.

### Deploy with flyctl instead

From a checkout of [superfly/templates](https://github.com/superfly/templates), run these commands in Bash. Replace `my-app` with a unique app name, `my-org` with your Fly organization and `iad` with your region. The prompts keep tokens out of your shell history.

```bash
(
  set -e
  cd devin-outposts
  read -rp 'Outpost name or ID: ' outpost
  read -rsp 'Devin Outposts token: ' devin; echo
  read -rsp 'Restricted Sprites token: ' sprites; echo
  test -n "$outpost" && test -n "$devin" && test -n "$sprites" || exit 1
  fly apps create my-app --org my-org
  printf 'OUTPOST="%s"\nDEVIN_OUTPOSTS_TOKEN="%s"\nSPRITE_TOKEN="%s"\n' "$outpost" "$devin" "$sprites" |
    fly secrets import --stage -a my-app
  fly deploy -a my-app --primary-region iad --ha=false
)
```

To build the dispatcher from source, follow the [Sprites guide](https://docs.sprites.dev/integrations/devin-outposts) instead.

## What it creates

One always-on `shared-cpu-1x` Machine with 256 MB of memory watches the queue and renews claims. It needs no public ports or volume. Fly stores all three inputs as app secrets.

The dispatcher prepares `outpost-template` and forks `outpost-<session id>` for each session. Destroying the Fly app leaves the Sprites and both tokens behind. Remove any Sprites you no longer need and revoke the tokens separately.

## Monthly cost

About $2.19 for the Machine in Ashburn (`iad`). Sprites usage, outbound data and your Devin plan cost extra.

## First session

Run `fly logs -a my-app` with your app name. The dispatcher logs `serving outpost` after it prepares the template Sprite, before it checks the queue. To verify the whole setup, choose the outpost under **Configuration → Virtual environment** in Devin Cloud and start a session. Ask Devin to run `hostname`. Expect a name starting with `outpost-`.

## Known limits

Keep exactly one Machine. A second would claim sessions under the same identity. The dispatcher serves up to 10 concurrent sessions by default and can delete inactive session Sprites after 24 hours. See the [configuration guide](https://docs.sprites.dev/integrations/devin-outposts#configuration) to change those defaults.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** pick a newer version from [the dispatcher's images](https://github.com/superfly/sprites-devin-outposts/pkgs/container/sprites-devin-outposts), change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy --ha=false`. Check `fly logs` for `serving outpost`.
- **Nothing to back up.** The dispatcher has no volume. The work is on each session's Sprite, which is deleted when the session ends or stays unused for a day, so let Devin push it to Git.
- **Change the settings:** set `MAX_CONCURRENT_SESSIONS`, `IDLE_SPRITE_TTL_HOURS` or `TEMPLATE_SETUP` as the [configuration guide](https://docs.sprites.dev/integrations/devin-outposts#configuration) shows, then deploy.
- **Replace a token:** `fly secrets import -a <app>`, then type `SPRITE_TOKEN=<new>` or `DEVIN_OUTPOSTS_TOKEN=<new>` and press Ctrl-D.

## Troubleshooting

If the dispatcher can't prepare `outpost-template`, check that the token belongs to a Sprites 2 organization and that its prefix includes the trailing hyphen in `outpost-`.

If sessions stay queued, check the outpost name or ID. If `queue watch failed` or `reconcile failed` includes a 401 or 403 from Devin, check that the service-user token is valid and has **Outposts write** permission for the right account.

## Last tested

December 21, 2026: validated the dashboard inputs and Machine configuration with the dashboard catalog and flyctl v0.5.38. Pulled the published Linux amd64 image anonymously and ran its dispatcher with simulated Devin and Sprites APIs through outpost lookup, checkpoint lookup and queue watch. No live Fly deployment or Devin session yet.

## Logo

[Devin's website icon](https://devin.ai/favicon.svg), [copy captured December 21, 2026](https://github.com/superfly/templates/blob/bb55032273813be2d34651c10a5759ca4569c6e7/devin-outposts/logo.svg). The Devin name and logo belong to Cognition. This template is not made or endorsed by Cognition.
