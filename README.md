# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 31 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-31.md) · [Structured data](data/2026-12-31.json)

Coverage: 31 December 2026. Updated: 31 Dec 2026 · 10:18 PM PST.

### Early signals: not yet verified

- **Not yet verified. Single source. Exploitation report. [Foxit PDF SSO app in Microsoft Entra ID tenants](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-foxit-pdf-sso-entra-app-secret-sign-ins-2026-12):** Check whether your Entra ID tenant has a Foxit PDF SSO enterprise application. If it does, review its service-principal sign-in logs for December 31 (around 07:18 to 07:34 UTC) and later, check what permissions it holds, and disable it or remove its credentials until Foxit explains what happened. Watch for a Foxit or Microsoft notice. Source: [Huntress on X: mass malicious sign-ins to Foxit PDF SSO apps (thread, Dec 31, 2026)](https://x.com/HuntressLabs/status/2138679669461287066).

### For everyone

- **[Apple iOS and iPadOS (Safari)](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-apple-ios-27-d0wnp0ur-exploit-kit-132519) — Act now / Update:** Update every iPhone and iPad on iOS or iPadOS 27 to 27.3.1 or later now (Settings &gt; General &gt; Software Update). iPads that stay on iPadOS 26 need 26.7.4 or later.
- **[iTerm2 (macOS terminal)](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-iterm2-ssh-integration-command-injection-160199) — Act soon / Update:** Update iTerm2 to 3.7.11 (iTerm2 &gt; Check for Updates). Until then, avoid splitting or duplicating sessions connected to servers you do not trust.

### For app and server owners

- **[HaloPSA (Halo core application)](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-halopsa-halo2shell-api-tickets) — Act now / Update:** If you run HaloPSA yourself and have not patched, take it offline, preserve logs and a database backup, then update to 2.250.115 (stable) or 2.264.9 (beta) or later. Run Halo's compromise checks even if you already patched, make sure Halo's SQL Server account lacks sysadmin and xp\_cmdshell is disabled, enforce SSO or MFA for agents, and remove unused or over-privileged API applications. If you find signs of compromise, isolate the server and contact Halo Support.
- **[TeamSpeak 3 Server](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-teamspeak-3-server-dos-exploited-3-15-0) — Act now / Update:** Update TeamSpeak 3 Server to 3.15.0 now (website download, Docker image teamspeaksystems/teamspeak3-server v3.15.0, or GitHub release). Back up the database first: servers upgrading from 3.13 face breaking configuration and database changes (schema version 35), and ServerQuery interfaces are disabled by default after the upgrade, so read doc/server\_upgrade.txt before restarting.
- **[Milvus Docker images (milvusdb on Docker Hub)](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-milvus-docker-latest-credential-stealer-2026-12) — Act now / Rotate credentials:** Check whether any system, CI job, mirror or Kubernetes cluster pulled a milvusdb image by latest or with no tag between December 22 and 31 (UTC), using the image checks in the Milvus advisory and your pull and deployment logs. If so, or if you cannot rule it out, stop those containers, delete the cached and mirrored images, redeploy from an explicit version tag such as milvusdb/milvus:v3.0.8, and rotate every credential the containers could reach: cloud keys, Kubernetes service account tokens and Secrets, API keys and database passwords. Pin images to version tags or digests from now on.
- **[MikoPBX](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-mikopbx-cdr-playback-path-traversal-160790) — Act now / Update:** Upgrade MikoPBX to 2026.12.32, the same release that fixes the dialplan injection listed in this edition. Keep the web interface off the internet or behind a VPN. If it was reachable before you upgraded, assume the configuration was read: change SIP trunk, extension and admin passwords, and check call records for fraud.
- **[OAuth2 Proxy](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-oauth2-proxy-skip-auth-bypass-162896) — Act soon / Update:** Upgrade OAuth2 Proxy to 7.15.5. If you cannot upgrade right away, review and narrow any --skip-auth-route or --skip-auth-regex rules, and make sure the protected application does its own authorization where possible.
- **[Kroki diagram server (self-hosted)](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-kroki-tikz-rce-162920) — Act soon / Update:** Upgrade Kroki to 0.37.1 (or the matching container image). Until then, disable the TikZ renderer or keep the Kroki service off the internet and away from untrusted users.
- **[MikoPBX](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-mikopbx-dialplan-injection-162911) — Act soon / Update:** Upgrade MikoPBX to 2026.12.32. Restrict which SIP trunks and peers can reach the PBX, and check call and system logs for unexpected caller numbers or recordings.
- **[ShortPixel Image Optimizer (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-shortpixel-image-optimizer-rce-159389) — Act soon / Update:** Update ShortPixel Image Optimizer to 6.6.4 or later on every WordPress site, or deactivate it until you can.
- **[ICP DAS U-7526M industrial controller firmware](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-icp-das-u7526m-firmware-128800) — Act soon / Update:** Update U-7526M devices to firmware 16.0.3.0. Keep the web management interface off the internet and off untrusted networks, behind a firewall or VPN. ICP DAS UA-2200 and UA-5200 have no known fix: allow management access only from trusted hosts and watch for a vendor update.
- **[PrivateContent (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-privatecontent-wordpress-account-takeover-84255) — Act soon / Update:** Update Private Content to 9.11.0 or later and PrivateContent Free to 1.6.0 or later. Then review administrator accounts and recent logins for anything you do not recognize.
- **[Komento comments extension for Joomla](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-komento-joomla-4-0-9-incomplete-update-2025-54294) — Act soon / Update:** Update every Joomla site running Komento to 4.0.9, including sites already on 4.0.8, and confirm Joomla shows 4.0.9. Review Super User accounts for any you do not recognize.
- **[Easy Content Restriction (ECR) plugin for Joomla](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-easy-content-restriction-joomla-second-security-update-2026-12) — Act soon / Update:** Update every Joomla site running Easy Content Restriction to 6.1.1.2 (Joomla 6) or 5.2.2.3 (Joomla 5), including sites updated on December 26. Then, logged out, check that protected content and password pages still ask for a password and public pages still open, and rebuild the Smart Search index if the update asks you to.
- **[Ruby (CRuby interpreter)](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-ruby-case-conversion-heap-overflow-3-4-13) — Act soon / Update:** Upgrade Ruby to 4.0.10, 3.4.13 or 3.3.14, then rebuild and redeploy apps and container images that bundle Ruby. If your Ruby comes from a distribution or platform, install its updated package or image. Move anything on Ruby 3.2 or earlier to a supported version, because those releases get no fix. There is no workaround.
- **[Craft CMS](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-craft-cms-graphql-unauth-rce-163604) — Act soon / Update:** Update Craft CMS 5 to the newest 5.x release after 5.12.8 (a Japanese security account cites 5.12.9 as fixed; confirm in Craft's release notes), or 6.x betas to 6.0.0-beta.7 or later. Until you can update, restrict or disable public access to the GraphQL API (/actions/graphql/api) if your site does not need it.
- **[ws (Node.js WebSocket library)](https://jluethe.github.io/patch-these/digests/2026-12-31/#item-ws-nodejs-websocket-dos-162250-162251) — Act soon / Update:** Update ws to 8.23.4 or later (or 7.5.16, 6.2.9, 5.2.10 on older lines), including copies pulled in as a dependency: check your lockfile with npm ls ws, then rebuild and redeploy. Version 8.23.2 is not enough.

<!-- END GENERATED EDITION -->

## How publication works

Each edition has one editable source: `data/YYYY-MM-DD.json`. JSON Schema and semantic validation check dates, evidence references, CVEs, priorities, and the relationship between fixes and vulnerabilities. The builder generates HTML, Markdown, the README edition block, structured downloads, six Atom feeds, and JSON Feed from those same records.

The site is plain static HTML, CSS, and a small local script for optional filters. All briefing content and source links work without JavaScript. Saved products stay in the reader's browser; there are no accounts or installation scans. The site includes [GoatCounter](https://www.goatcounter.com/) for aggregate visit counts. Its counter sets no cookies; its [privacy policy](https://www.goatcounter.com/help/privacy) explains the visit information it processes. It is the only third-party script allowed by the page's Content-Security-Policy. An installed script alone does not establish that the analytics account is active or receiving visits.

Editorial checks are scheduled every 2 hours, on the even hour Pacific time, with a corrections log for published changes. Collection uses checkpoints and a backfill queue for unread results; provider search visibility is limited, and an incomplete query is not complete coverage. `lead_signals.py discover` keeps a separate durable queue for security leads without a CVE, so formal identifiers are not required for triage. Official feeds have a separate 30-minute schedule; actual runs can be delayed or missed. An editor prepares the edition JSON; [CONTRIBUTING.md](CONTRIBUTING.md) defines that contract. The repository provides validation and publishing, plus a weekly link check. A link responding successfully does not by itself verify a claim.

The X provider budget is 800 calls per UTC day, with 60 of those reserved for targeted lookups and feed wakes. Twelve scheduled runs at up to 55 calls each use at most 660 calls before additional work. Every X call, including retries, must first pass `python scripts/x_budget.py reserve --calls 1 --reason scan` (or `lookup`/`wake`). The locked ledger charges before the call and survives failed requests; all runners must share the same durable `PT_STATE_DIR`. Direct calls outside this protocol are not controlled by the repository.

## Develop and publish an edition

Use Python 3.12 or later.

```sh
python -m venv .venv
. .venv/bin/activate
pip install -r requirements-dev.txt
python scripts/build_site.py --write-generated
python -m pytest
python scripts/build_site.py --check
python scripts/check_links.py --report _reports/link-check.json
```

The normal build, `python scripts/build_site.py`, only writes `_site/`. Use `--write-generated` when you want to refresh the committed digest Markdown and the marked README block. Do not hand-edit those generated views.

GitHub Actions tests pull requests and builds the site. Merges to `main` deploy to GitHub Pages after **Settings → Pages → Build and deployment → Source: GitHub Actions** is enabled. The workflow pins its actions and keeps deployment permissions out of the build job.

The shared social preview is authored in `assets/social-card.svg`. After editing it, regenerate the PNG with `rsvg-convert assets/social-card.svg -o assets/social-card-v2.png` (librsvg), and use a new image filename in `scripts/patchthese/rendering.py` so future shares request the new image.

## Data and feeds

Schema version 2 is defined in [data/schema.json](data/schema.json). It separates exploitation reports, KEV membership, urgency, action type, and fixed releases by component, platform, branch, and CVE. A missing value means unknown, not safe. Source checks and score dates remain visible, including missing historical check times.

Published endpoints:

| Endpoint | Contents |
| --- | --- |
| `/latest.json` and `/data/latest.json` | Newest edition |
| `/data/YYYY-MM-DD.json` | A specific edition |
| `/data/schema.json` | JSON Schema for consumers |
| `/feed.xml` | All items, one entry per edition, as Atom |
| `/feeds/items.xml` | One current entry per stable finding, early signals included |
| `/feeds/early-signals.xml` | Current unverified leads; follow the all-item feed for subsequent promotions |
| `/feeds/act-now.xml` | One entry per verified Act now item |
| `/feeds/everyone.xml` | End-user and shared items, as Atom |
| `/feeds/operators.xml` | Application/server and shared items, as Atom |
| `/feed.json` | Current findings as JSON Feed |

Corrections retain stable edition IDs and advance `updated_at`. Item feeds preserve stable entry IDs through promotion and use item-scoped correction times where recorded, so an unrelated correction need not refresh every finding. Schema version 2 changes the original version 1 field shapes; consumers should check `schema_version` before reading an edition.

## Scope and licenses

Curated, not complete. Unofficial. Not professional advice. Not affiliated with CISA, FIRST, or any vendor. Verify actions against the vendor advisory. EPSS is a probability, not a certainty.

Writing and editorial data are [CC BY 4.0](LICENSE). Software in `scripts/`, `assets/`, `tests/`, and workflow/configuration code is [MIT licensed](LICENSE-CODE). Attribute patch-these and link the edition when reusing its writing or data.
