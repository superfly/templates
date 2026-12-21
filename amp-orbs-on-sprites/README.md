# Amp Orbs on Sprites

[Amp Orbs](https://docs.sprites.dev/integrations/amp-orbs) give coding agents persistent Linux workspaces. This template runs the dispatcher (revision `61879fe`) that connects Amp to your Fly organization. For guided registration and credential management instead, use the [existing installer](https://github.com/superfly/amp-orbs-on-sprites#readme). Choose one path per provider.

## What it creates

- One always-on `shared-cpu-1x` Machine with 1 GB of RAM. It connects outbound to Amp. It has no public address or sign-in page.
- One encrypted 1 GB volume at `/data` for ownership records and connection status. Each new Orb gets a separate Sprite for its files. Sprites sleep when idle.
- Four Fly secrets: two tokens, the organization slug and the Sprite prefix. The template generates no credentials.

Delete Orbs in Amp before destroying the Fly app. Destroying the app removes the dispatcher and its volume, but leaves the Amp provider, any remaining Sprites and the credentials. Remove the provider and revoke the tokens separately.

## Monthly cost

About $6.85 in Ashburn (`iad`): $6.70 for the Machine and $0.15 for the volume. Sprites, outbound traffic and Amp usage cost extra.

## First sign-in

If your organization has template access, launch from the Fly dashboard. Otherwise, use Bash and [flyctl](https://fly.io/docs/flyctl/install/) from a copy of this folder.

1. Run `fly auth login`. Choose an organization with billing and Sprites 2 enabled. Sign in to [Amp Settings → Orbs](https://ampcode.com/settings/orbs), register a new personal or workspace provider and save its provider token securely. Don't reuse a token from a running dispatcher.
2. Choose a unique Sprite prefix, 1–20 lowercase letters, digits or hyphens, starting with a letter. Ask your organization admin for a Sprites token restricted to that prefix **including a trailing hyphen**. For `amp-team`, scope the token to `amp-team-`. Allow `read`, `create`, `exec`, `start`, `stop`, `destroy` and `services` on those Sprites only. Deny token administration. Record the token ID and expiry. Never supply a Fly login token.
3. In the dashboard, choose that organization, enter its slug, the prefix without the trailing hyphen and both tokens, then deploy. Follow the connection check on the deployment page and skip to step 5. **For flyctl instead**, replace the example names below and enter each token at the hidden prompt.

   ```bash
   app=my-amp-dispatcher
   org=my-org
   prefix=amp-team
   fly apps create "$app" --org "$org" && (
     set +x
     read -rsp 'Amp provider token: ' amp_token && echo
     read -rsp 'Restricted Sprites token: ' sprite_token && echo
     [[ -n $amp_token && -n $sprite_token ]] || exit 1
     printf '%s\n' "SPRITE_ORG=$org" "SPRITES_PROVIDER_ID=$prefix" \
       "AMP_ORB_PROVIDER_TOKEN=$amp_token" "SPRITE_TOKEN=$sprite_token" |
       fly secrets import --stage -a "$app"
   )
   ```

4. After the import succeeds, deploy one Machine. The mount creates the volume on first deploy. Wait for `connected` in the status file.

   ```sh
   fly deploy -a "$app" --primary-region iad --ha=false
   fly ssh console -a "$app" -C 'cat /data/provider-status.json'
   ```

5. Start a new Amp thread with this provider. To make it your default, run `amp login` and `amp orb provider set-default NAME` with the Amp provider name. Workspace admins can add `--workspace NAMESPACE` for a workspace default.

## Known limits

Keep the prefix, organization and volume together. Don't scale out or attach an empty volume to an existing provider. The dispatcher downloads and verifies the Amp CLI at startup. The image pin covers the dispatcher, not the CLI.

Rotation is manual. Request a replacement Sprites token with the same restrictions before expiry (90 days or sooner if the parent expires first). Replace only `SPRITE_TOKEN` in the Fly dashboard, wait for `connected`, test a new Orb and then revoke the old token by ID. If you replace the Amp provider token, update `AMP_ORB_PROVIDER_TOKEN` too. The installer's `--rotate-credential` and `--destroy` need local installation records that this template doesn't create.

## Troubleshooting

- **The Machine restarts.** Check `fly logs -a "$app"` and `fly secrets list -a "$app"`. Confirm all four names are present and the organization is on Sprites 2.
- **Amp connects but can't start an Orb.** Check the Sprites token expiry and scope. The token needs the trailing hyphen after the prefix, while `SPRITES_PROVIDER_ID` omits it.

## Last tested

| Target | Date | flyctl | Region | Time to connected |
|---|---|---|---|---|
| Local image and config | Dec 21, 2026 | 0.5.38 | Local | Not measured |

Strict config validation passed. Locally checked the Linux x86-64 image, status writes and Amp CLI download. Image publication, a Fly deployment and a live Orb remain unverified.

The logo is [Amp's favicon](https://ampcode.com/favicon.svg?v=2).
