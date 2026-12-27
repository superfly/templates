# Amp Orbs on Sprites

[Amp Orbs](https://docs.sprites.dev/integrations/amp-orbs) give coding agents persistent Linux workspaces. This template runs the dispatcher (revision [70e8919](https://github.com/superfly/amp-orbs-on-sprites/commit/70e891943e6d7457f4bb82f56acb0ef977a3ecab)) that connects Amp to your Fly organization. For guided registration and credential management instead, use the [existing installer](https://github.com/superfly/amp-orbs-on-sprites#readme). Choose one path per provider. Existing installations don't need to migrate.

## What it creates

- One always-on `shared-cpu-1x` Machine with 1 GB of RAM. It connects outbound to Amp. It has no public address or sign-in page.
- One encrypted 1 GB volume at `/data` for ownership records and connection status. Each new Orb gets a separate Sprite for its files. Sprites sleep when idle.
- Four Fly secrets: two tokens, the organization slug and the Sprite prefix. The template generates no credentials.

Delete Orbs in Amp before destroying the Fly app. Destroying the app removes the dispatcher and its volume, but leaves the Amp provider, any remaining Sprites and the credentials. Remove the provider and revoke the tokens separately.

## Monthly cost

About $6.85 in Ashburn (`iad`): $6.70 for the Machine and $0.15 for the volume. Sprites, outbound traffic and Amp usage cost extra.

## First sign-in

1. In [Amp Settings → Orbs](https://ampcode.com/settings/orbs), choose **Add Provider** for yourself or **Add Orb Provider** in workspace settings as an admin. Save the one-time provider token. Don't reuse a running dispatcher's token.
2. Choose a Fly organization with billing and Sprites 2 enabled. Reserve a unique prefix of 1–20 lowercase letters, digits or hyphens starting with a letter. Follow the [token instructions](https://docs.sprites.dev/integrations/amp-orbs#launch-from-the-fly-app-template) or ask your admin to issue a restricted token in **that same organization**. For `amp-team`, scope the token to `amp-team-`, including the extra hyphen.

   For a macaroon, allow only `read`, `create`, `exec`, `start`, `stop`, `destroy` and `services` on matching Sprites, with `mint_ttl` zero. For an opaque token, require `policy.name_prefix`, `policy.expires_at` and only `sprite.full_access`. Verify the prefix and expiry with `GET /v1/tokens/self` and confirm `GET /v1/tokens` returns 403 with this credential. Record its ID and expiry. Never supply a root or Fly login token.
3. **Dashboard:** choose the issuing organization, enter its slug, the prefix without the extra hyphen and both tokens, then deploy. Skip to step 5. **Manual launch:** use Bash and [flyctl](https://fly.io/docs/flyctl/install/) in a copy of this folder. Replace the example names and create the app once.

   ```bash
   app=my-amp-dispatcher
   org=my-org
   prefix=amp-team
   fly auth login
   fly apps create "$app" --org "$org"
   ```

4. Confirm the app is the one you created in the intended organization. Stop if the name belongs to another app. If the import fails, retry just this block after confirming ownership again.

   ```bash
   fly apps list --org "$org" --quiet | grep -Fxq -- "$app" && (
     set +x
     read -rsp 'Amp provider token: ' amp_token && echo
     read -rsp 'Restricted Sprites token: ' sprite_token && echo
     [[ -n $amp_token && -n $sprite_token ]] || exit 1
     printf '%s\n' "SPRITE_ORG=$org" "SPRITES_PROVIDER_ID=$prefix" \
       "AMP_ORB_PROVIDER_TOKEN=$amp_token" "SPRITE_TOKEN=$sprite_token" |
       fly secrets import --stage -a "$app"
   )
   ```

   Only after a successful import, deploy one Machine. The mount creates the volume on first deploy.

   ```sh
   fly deploy -a "$app" --primary-region iad --ha=false
   ```

5. Check the provider in Amp Settings → Orbs. With flyctl and SSH access, you can also run `fly ssh console -a APP_NAME -C 'cat /data/provider-status.json'`. Look for `connected` with an `observedAt` after the latest deployment. This records the Amp connection only. Start a thread on the provider and ask it to run `hostname`. Confirm a new Sprite with your prefix appears in the right organization. To make the provider your default, select it under **Default Orb**.

## Known limits

Keep the prefix, organization and volume together. Don't scale out or attach an empty volume to an existing provider. The dispatcher downloads and verifies the Amp CLI at startup. The image pin covers the dispatcher, not the CLI.

Rotation is manual. Request a replacement Sprites token with the same restrictions before expiry (90 days or sooner if the parent expires first). Replace only `SPRITE_TOKEN` in the Fly dashboard, wait for `connected`, test a new Orb and then revoke the old token by ID. If you replace the Amp provider token, update `AMP_ORB_PROVIDER_TOKEN` too. The installer's `--rotate-credential` and `--destroy` need local installation records that this template doesn't create.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** pick a newer version from [the dispatcher's images](https://github.com/superfly/amp-orbs-on-sprites/pkgs/container/amp-orbs-on-sprites), change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy --ha=false`. Check that the provider shows as connected in Amp.
- **Back up:** the volume holds only the dispatcher's records of its Sprites. Fly.io takes a snapshot each day and keeps it for 5 days. The work itself is on each Orb's Sprite, so push it to Git.
- **Renew the Sprites token** before it expires, in 90 days or less. The steps are in Known limits.

## Troubleshooting

- **The Machine restarts.** Check `fly logs -a "$app"` and `fly secrets list -a "$app"`. Confirm all four names are present and the organization is on Sprites 2.
- **Amp connects but can't start an Orb.** Check the Sprites token expiry and scope. The token needs the trailing hyphen after the prefix, while `SPRITES_PROVIDER_ID` omits it.

## Last tested

| Target | Date | flyctl | Region | Time to connected |
|---|---|---|---|---|
| Published image and config | Dec 21, 2026 | 0.5.38 | Local | Not measured |

Strict config validation passed. Pulled the public Linux x86-64 image anonymously by digest, matched it to the release tag and checked status writes and the verified Amp CLI download locally. A Fly deployment and a live Orb remain unverified. For the live test, write a marker in the Orb, record its Sprite ID and the dispatcher's volume ID, then restart the Machine and redeploy separately. After each operation, resume the same Orb and confirm both IDs and the marker are unchanged.

The logo is [Amp's favicon](https://ampcode.com/favicon.svg?v=2). The Amp name and logo belong to Amp. This template is not made or endorsed by Amp.
