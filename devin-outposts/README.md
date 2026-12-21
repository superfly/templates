# Devin Outposts

[Devin Outposts](https://docs.devin.ai/cloud/outposts/overview) let your team run Devin's commands, edits and Git operations on infrastructure you control. This template runs the [Sprites dispatcher](https://github.com/superfly/sprites-devin-outposts) (version 0.1.0). Each session gets its own Sprite and keeps its files across sleep. Devin runs the agent and model in its cloud.

## Before you launch

1. In Devin, open **Settings → Environment → Outposts** and create a shared Linux outpost. Enter its name and token in the launch form.
2. With [flyctl](https://fly.io/docs/flyctl/install/) v0.5.34 or later, replace `my-org` with your [Sprites 2 organization](https://docs.sprites.dev/sprites-2/overview#get-access) and run:

   ```sh
   fly tokens create sprites --org my-org --name devin-outposts --name-prefix outpost-
   ```

3. Paste the result into **Restricted Sprites token**. Reserve `outpost-` for this dispatcher. The token lets it manage every Sprite with that prefix.

Prefer to build from source? Follow the [manual setup guide](https://docs.sprites.dev/integrations/devin-outposts) instead.

## What it creates

One always-on `shared-cpu-1x` Machine with 256 MB of memory watches the queue and renews claims. It needs no public ports or volume. Fly stores all three inputs as app secrets.

The dispatcher prepares `outpost-template` and forks `outpost-<session id>` for each session. Destroying the Fly app leaves the Sprites and both tokens behind. Remove any Sprites you no longer need and revoke the tokens separately.

## Monthly cost

About $2.19 for the Machine in Ashburn (`iad`). Sprites usage, outbound data and your Devin plan cost extra.

## First session

Look for `serving outpost` in the app logs. In Devin Cloud, choose the outpost under **Configuration → Virtual environment** and start a session. Ask Devin to run `hostname`. Expect a name starting with `outpost-`.

## Known limits

Keep exactly one Machine. A second would claim sessions under the same identity. The dispatcher serves up to 10 concurrent sessions by default and can delete inactive session Sprites after 24 hours. See the [configuration guide](https://docs.sprites.dev/integrations/devin-outposts#configuration) to change those defaults.

## Troubleshooting

If the dispatcher can't prepare `outpost-template`, check that the token belongs to a Sprites 2 organization and that its prefix includes the trailing hyphen in `outpost-`. If it can't find the outpost, check the name and the Devin token's **Outposts write** permission.

## Last tested

No live Fly deployment yet.

## Logo

[Devin's website icon](https://devin.ai/favicon.svg).
