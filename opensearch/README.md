# OpenSearch

[OpenSearch®](https://opensearch.org) is a search engine and a store for logs, with vectors and a REST API. OpenSearch Dashboards is its web interface. This template runs both official images.

## What it creates

- **One Machine:** `shared-cpu-8x` with 4 GB, always on. It runs two containers, `opensearch` and `dashboards`.
- **One volume:** 10 GB at `/usr/share/opensearch/data`, for the indexes, users and dashboards. It grows by 10 GB each time it is 70% full, up to 100 GB. Fly.io takes a snapshot of it each day and keeps it for 5 days.
- **An HTTPS address for Dashboards.** Every page with data needs a sign-in.
- **A private address for the REST API,** port 9200. Your other apps reach it over your organization's network, and you reach it through a tunnel. It isn't on the internet.
- **Two users,** each with its own generated password: `admin`, who can do everything, and `kibanaserver`, which only Dashboards uses. The sample users of the image, with their public passwords, are not there.
- **Settings for one small server:** 1.5 GB of memory for Java, no copies of the indexes, a stop for searches after 60 seconds, and the `vm.max_map_count` that OpenSearch asks for, set by `kernel_args` in `fly.toml`.

## Monthly cost

About $31.06 in Ashburn (`iad`): $29.56 for the Machine and $1.50 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev`, and sign in as `admin` with the password from the launch. To read it again: `fly ssh console -a <app> --container opensearch -C "printenv OPENSEARCH_INITIAL_ADMIN_PASSWORD"`
2. Choose the tenant **Global**. Dashboards that you save there are for everyone who can sign in. **Private** ones are only for you.
3. Choose **Add sample data**, and add one of the sets. It comes with finished dashboards.
4. Open **Dev Tools** from the menu, and search it:

```
GET opensearch_dashboards_sample_data_logs/_search
{ "query": { "match": { "message": "firefox" } } }
```

## Connect your app

**From another app in the same Fly.io organization,** use `http://<app>.internal:9200`, without TLS. The network encrypts the traffic.

**From your computer,** open a tunnel and leave it running: `fly proxy 9200 -a <app>`. Then:

```sh
curl -u admin -H "Content-Type: application/json" "http://127.0.0.1:9200/books/_doc?refresh=true" \
  -d '{"title": "The Left Hand of Darkness", "year": 1969}'

curl -u admin -H "Content-Type: application/json" "http://127.0.0.1:9200/books/_search?pretty" \
  -d '{"query": {"match": {"title": {"query": "darknes", "fuzziness": "AUTO"}}}}'
```

**Give each app its own user** that can reach only its own indexes. In Dev Tools, as `admin`:

```
PUT _plugins/_security/api/roles/shop
{ "cluster_permissions": ["cluster_composite_ops"],
  "index_permissions": [{ "index_patterns": ["books*"], "allowed_actions": ["crud", "create_index"] }] }

PUT _plugins/_security/api/internalusers/shop
{ "password": "<a long password>", "opendistro_security_roles": ["shop"] }
```

Use an [OpenSearch client](https://docs.opensearch.org/latest/clients/). New Elasticsearch clients refuse to work with OpenSearch.

## Known limits

- **One Machine only.** The data is on one volume, with no copy on a second server. A restart or a deploy stops OpenSearch for one to two minutes.
- **A search that needs too much memory gets the error `circuit_breaking_exception`,** and the server goes on. Other searches can get the same error at that moment, so let your app try again.
- **A few extreme searches don't stop after 60 seconds,** such as a chart per minute for each of 50,000 paths. They use the processors until they end. `fly apps restart <app>` stops them.
- **The processors are shared.** Short bursts are fast, and hours of full load are slowed down. For that, choose a `performance` size in `fly.toml`.
- **Anyone can open the sign-in page,** and OpenSearch doesn't limit wrong passwords. Keep the generated one, and give your own users long ones.
- **Everyone in your Fly.io organization can reach port 9200.** The passwords protect it.
- **Dashboards can sign you out while the server is overloaded.** Sign in again when it is free.
- Not tested: alerts by email or Slack, single sign-on, machine learning models, and more than a few million documents.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it. The settings of both containers are in its `machine_config` line.
- **Back up:** run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it as created. It can take several minutes.
- **Update:** make a backup. Pick a version from the [release notes](https://opensearch.org/artifacts/), and change both images to the same minor version: OpenSearch in the `image` line of `fly.toml`, Dashboards in `machine_config`. Change each `@sha256` digest too, because a new tag with the old digest deploys the old version. Then run `fly deploy`. OpenSearch can't go back to an older version with the same volume.
- **More memory:** change `memory` in `fly.toml`, and set `OPENSEARCH_JAVA_OPTS` in `machine_config` to a little under half of it. Then run `fly deploy`. Keep the `kernel_args` line.
- **Change the password of `admin`:** in Dashboards, open the menu at the top right and choose **Reset password**. The secret `OPENSEARCH_INITIAL_ADMIN_PASSWORD` counts only at the first start.

## Troubleshooting

- **`max virtual memory areas vm.max_map_count [65530] is too low` in the log.** The `kernel_args` line is missing from `fly.toml`. Put it back and run `fly deploy`.
- **A search fails with `task_cancelled_exception`.** It took more than 60 seconds. Ask for less, or change `search.cancel_after_time_interval` in the cluster settings.
- **Everything is slow.** In Dev Tools, `GET _cat/tasks?v&actions=*search*` shows the searches that run now. If one runs for minutes, restart the app.
- **An app can't connect.** It must be in the same Fly.io organization, use `http` and not `https`, and send a user and a password.
- **`fly proxy` says that port 9200 is in use.** Run `fly proxy 19200:9200 -a <app>`, and use port 19200.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 56 s |

The setup went as the steps say. The server took in 1.6 million log lines in 50 seconds, and answered every one of 33,000 searches at the same time. Searches that asked for too much memory got an error, and the server stayed up. A vector search found the right neighbor among 6,000. The seven sample users and passwords that the image is known for were refused, on the API and in Dashboards. Data, users and dashboards survived a restart, a redeploy and an update from 3.9.0.

The logo is [`opensearch_mark_default.svg`](https://github.com/opensearch-project/project-website/blob/d54242c1fabc7c13151fb04c1f60752d774a3acc/assets/brand/SVG/Mark/opensearch_mark_default.svg) from the OpenSearch website's repository. OpenSearch is a registered trademark of LF Projects, LLC.
