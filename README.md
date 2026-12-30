# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 29 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-29.md) · [Structured data](data/2026-12-29.json)

Coverage: 29 December 2026. Updated: 29 Dec 2026 · 10:32 PM PST.

### Early signals: not yet verified

- **Not yet verified. Single source. Exploitation report. [Roblox (Windows client)](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-roblox-windows-client-rce-2026-12):** Check that Roblox on Windows has been fully closed and restarted so it runs the latest client. Tell young players not to join playtest or test games sent by strangers on Discord or in Roblox chat, and watch for a statement from Roblox. Source: [X (@RobloxDevLog): reports of an actively used Roblox Windows client RCE (Dec 29, 2026)](https://x.com/RobloxDevLog/status/2138018497393299520).

### For everyone

- **[GNU C Library (glibc)](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-glibc-output-charset-lpe-136270) — Act soon / Update:** Install your distribution's glibc security update on every Linux machine with more than one user or any untrusted local code. On Ubuntu that means 2.35-0ubuntu3.19 or later on 22.04, 2.39-0ubuntu8.13 or later on 24.04, 2.43-2ubuntu2.8 or later on 26.04 and 2.44-1ubuntu2.2 or later on 26.10; on other distributions, use the vendor's glibc update for CVE-2026-136270. Ubuntu lists 20.04 and older as still vulnerable, so on those systems limit who can run local commands until a fix ships. Rebuild container images that include translations, such as the official postgres images, on a patched base.

### For app and server owners

- **[Apache Syncope](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-apache-syncope-connid-cmd-149407) — Act now / Update:** Upgrade Apache Syncope to 4.1.5 or 4.2.0. On every version, including after the upgrade, check that the CMD connector bundle JAR is not in the configured bundles directory, remove it if it is, and restart all Core instances. Review who has connector create or update rights, and replace any shared or default administrator credentials.
- **[Laravel Livewire](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-livewire-paginated-rce-ghsa-cj62) — Act now / Update:** Upgrade livewire/livewire to 4.4.14 or later and redeploy. Check composer.lock in every Laravel app, including ones that pull Livewire in indirectly. If an app may have been targeted before the upgrade, rotate APP\_KEY and any credentials stored in its configuration (database, mail, third-party services).
- **[mailcow: dockerized (SOGo)](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-mailcow-sogo-unauth-file-read-2026-12b) — Act now / Update:** Update mailcow to 2026-12b now. If you set DOVECOT\_MASTER\_PASS in mailcow.conf, change it after the update. If you cannot update yet, use one of the workarounds in the release notes (turning off SOGo with SKIP\_SOGO=y, which disables webmail, CalDAV/CardDAV and ActiveSync, or the provided nginx rules) and restart. Other suites that bundle SOGo should watch for a SOGo release with this fix.
- **[Mitel MiCollab (AWV conferencing component)](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-mitel-micollab-mivb-svi-misa-2026-0015) — Act now / Check applicability:** Keep MiCollab on 10.3 HF1 (10.3.0.105) or later and restrict outside access to the AWV component. Even if already patched, check MiCollab servers and nearby firewall and gateway logs back to early November 2026 for web shells, new services or scheduled tasks and unusual outbound traffic, and change any credentials stored on or used from the appliance.
- **[Nu HTML Checker (validator/validator, vnu-jar, Docker)](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-nu-html-checker-rce-ghsa-h42g) — Act now / Update:** Upgrade Nu HTML Checker (nu.validator:validator, vnu-jar, vnu.war, or Docker image) to version 26.12.22 immediately. If you ran an exposed checker service prior to 26.12.22, audit logs and host credentials for signs of compromise.
- **[GLPI GenericObject](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-glpi-genericobject-rce-52728) — Act now / Update:** Upgrade the GLPI GenericObject plugin to version 2.14.15 or later.
- **[CAREL boss, boss one, boss micro, and boss mini](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-carel-boss-149358) — Act now / Update:** Update CAREL boss, boss one, and boss micro to Service Pack 1.15.0 (and boss mini to Service Pack 1.15.0 hotfix 20260501) immediately, and isolate web management interfaces from untrusted networks.
- **[GLPI (Teclib IT asset management and helpdesk)](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-glpi-core-file-exposure-kev-15175) — Act now / Update:** Make sure every GLPI server runs a currently supported release (9.5.2 or later at the very least). If an old version was exposed to the internet, check it for signs of tampering and reset administrator sessions and passwords.
- **[PKP Open Journal Systems, Open Monograph Press, Open Preprint Systems](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-pkp-ojs-omp-ops-reviewer-privesc-139821) — Act soon / Update:** Update OJS, OMP or OPS to 3.3.0-24, 3.4.0-12 or 3.5.0-6, depending on your branch. Review the site administrator accounts for any that were created recently or that you do not recognize.
- **[XWiki Platform](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-xwiki-guest-rce-161903-161908) — Act soon / Update:** Upgrade XWiki to 16.10.18, 17.10.10 or 18.4.2 or later. That covers these two flaws and the other XWiki fixes disclosed the same day. If you cannot upgrade soon, restrict guest (unauthenticated) view access on internet-facing wikis.
- **[REDCap](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-redcap-auth-bypass-113588) — Act soon / Update:** Upgrade REDCap to 17.5.1 or later. Check with Vanderbilt's REDCap community for the matching long-term-support release if you run that track. Review recent user-rights changes, data exports and Control Center configuration changes on internet-facing instances.
- **[Pulumi MCP Server (@pulumi/mcp-server)](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-pulumi-mcp-server-http-rce-82515) — Act soon / Update:** Upgrade @pulumi/mcp-server to 0.3.0 or later. Until then, run it only in local stdio mode or keep the HTTP port off untrusted networks, and rotate the Pulumi token and cloud credentials if the HTTP transport was reachable by others.
- **[Cube (@cubejs-backend database drivers)](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-cube-db-drivers-sql-injection-161194) — Act soon / Update:** Update the affected Cube drivers and their Cube backend dependencies to 1.7.12 or a later 1.7.x release, 1.6.70 or a later 1.6.x release, or 1.4.4 or a later 1.4.x release. Deployments already on the releases recommended for Cube on December 22 (1.4.5, 1.6.73 or 1.7.24 or later) are past these fixed versions.
- **[node-forge (npm)](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-node-forge) — Act soon / Update:** Update node-forge to 1.4.5 or later, including copies pulled in as a dependency, then rebuild and redeploy services that verify certificates or run TLS with it.
- **[ReactNative Run reactnative-esm (rnrun, self-hosted)](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-rnrun-reactnative-esm-161965) — Act soon / Update:** Upgrade rnrun to 0.4.0 or later (0.4.36 is the newest npm release). Until you can, set ignore-scripts=true in the service user's .npmrc and firewall port 5200 from all external interfaces.
- **[SQLite (FTS5)](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-sqlite-fts5-heap-overflow-154740) — Act soon / Update:** On Ubuntu, install the sqlite3/libsqlite3-0 updates from USN-9927-1 with a standard system update and restart applications that use SQLite. Elsewhere, do not open untrusted SQLite databases or allow untrusted SQL against FTS5 tables in SQLite 3.55.0 or earlier, and watch for your distribution's or SQLite's next security release.
- **[Linux kernel (IPv4/IPv6 network stack)](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-linux-confusedtcp-icmp-157840) — Act soon / Mitigate:** Watch for your distribution's kernel update for CVE-2026-157840 and install it and reboot as soon as it ships, starting with internet-facing servers. Until then, filtering inbound ICMP error messages at the network edge may reduce exposure where that is practical.
- **[GNU C Library (glibc)](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-glibc-output-charset-lpe-136270) — Act soon / Update:** Install your distribution's glibc security update on every Linux machine with more than one user or any untrusted local code. On Ubuntu that means 2.35-0ubuntu3.19 or later on 22.04, 2.39-0ubuntu8.13 or later on 24.04, 2.43-2ubuntu2.8 or later on 26.04 and 2.44-1ubuntu2.2 or later on 26.10; on other distributions, use the vendor's glibc update for CVE-2026-136270. Ubuntu lists 20.04 and older as still vulnerable, so on those systems limit who can run local commands until a fix ships. Rebuild container images that include translations, such as the official postgres images, on a patched base.
- **[DrayTek VigorAP](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-draytek-vigorap-drayos5-89014-89015) — Act soon / Update:** Update DrayTek VigorAP 805, 905 and 962C access points to DrayOS5 firmware 5.1.2 or later. Until then, make sure the web management interface cannot be reached from the internet or from untrusted networks such as guest Wi-Fi.
- **[musl libc](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-musl-regcomp-overflow-107891-incomplete-fix) — Act soon / Mitigate:** Watch for and install your distribution's musl update that includes the December 2026 patches for CVE-2026-162324 and CVE-2026-162325, such as Alpine's musl package, and rebuild container images and statically linked programs on it. If you build musl yourself, apply the maintainer's follow-up patches from the musl and oss-security lists. Until then, avoid passing untrusted regular expressions to regcomp in musl-based services, and don't grant CAP\_NET\_ADMIN to containers that don't need it.
- **[ScyllaDB Scylla Cloud](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-scylla-cloud-breach-dec2026) — Act soon / Rotate credentials:** If you use Scylla Cloud, follow the steps in ScyllaDB's notification email: change the password of every database user you own, review your allowed IP list and remove any address you do not recognize, and remove any database users, roles or permissions you did not create. If your cluster runs in your own cloud account, review the ScyllaCloud role's activity in your audit logs from December 16 00:00 to December 18 10:00 UTC and send the export to ScyllaDB support. Create new Scylla Cloud API tokens, since ScyllaDB revoked the old ones.
- **[Penpot (self-hosted)](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-penpot-importer-sqli-ghsa-hj6w) — Act soon / Update:** Upgrade self-hosted Penpot to 2.20.2. If you cannot upgrade right away, disable open registration so that only trusted users can sign in.
- **[Vite+ (vite-plus CLI, npm)](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-vite-plus-pm-registry-162118-162142) — Act soon / Update:** Update Vite+ to 1.12.0 or later (1.12.0 is the newest npm release), which fixes both flaws. Until then, avoid launching Vite+ through npm or running pnpm through Vite+ in untrusted repositories.
- **[Star Micronics TSP100](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-star-micronics-tsp100-hardcoded-creds-161538) — Act soon / Mitigate:** Keep TSP100 printers off the internet and off guest or other untrusted networks. Block Telnet (port 23) and the web management port to the printers from everything except the point-of-sale systems that need them, and turn off Telnet in the printer settings if you don't use it. Watch Star Micronics for a firmware update.
- **[TP-Link Omada Controller](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-tplink-omada-controller-126502) — Act soon / Update:** Update Omada Software Controller to 6.4.0.53 or later, and OC220, OC300 and OC400 hardware controllers to the December 2026 firmware TP-Link lists (for example OC300 1.37.12). Until then, make sure the controller's cluster and management ports cannot be reached from the internet or untrusted networks. After updating, consider changing the controller administrator password, since older versions stored it unsalted and logged session data.
- **[rsync](https://jluethe.github.io/patch-these/digests/2026-12-29/#item-rsync-daemon-auth-users-155834-155835) — Monitor / Update:** If you run an rsync daemon with \`auth users\` rules that use @group entries, update to rsync 3.5.3 (or your distribution's patched package when it ships). Until then, avoid accounts that share a UID and review deny and read-only rules for case-insensitive account lookups.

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
