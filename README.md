# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 16 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-16.md) · [Structured data](data/2026-12-16.json)

Coverage: 15–16 December 2026. Updated: 16 Dec 2026 · 10:17 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. Exploitation report. [Acronis Backup plugin for cPanel &amp; WHM](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-acronis-backup-cpanel-plugin):** If you run this plugin, open Acronis's advisory database and confirm the fixed build. Per the report, update 1.9.3 to build 1.9.3.1036 now and downgrade 1.9.4 to 1.9.3 as Acronis instructs. Then look for unexpected changes to protection plans and unknown pre- or post-commands in Backup Options, and if you suspect compromise, replace the plugin's API client credentials. Source: [Help Net Security: Two more Acronis Backup plugin vulnerabilities exploited in targeted attacks](https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/) · [ScyScan on X: Acronis says two more cPanel &amp; WHM plugin flaws are exploited](https://x.com/ScyScan/status/2133184671517466900).
- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [PHP (all supported versions)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-php-security-release-dec17):** Inventory where you run PHP and which versions, including WordPress, Drupal and other PHP apps, and plan to upgrade promptly once the December 17 releases are out. Source: [php.net: Upcoming Critical PHP Security Release (16 Dec 2026)](https://www.php.net/) · [Post on X: Upcoming Critical PHP Security Release](https://x.com/Dinosn/status/2133302454338965590).

### For everyone

- **[Apple iOS, iPadOS, macOS, tvOS and watchOS](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-apple-ios-macos) — Act now / Check applicability:** Make sure Apple devices run a currently supported OS with all updates installed. Devices stuck on releases older than the fixed versions should be retired or isolated.
- **[Google Chrome (desktop)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-chrome-desktop) — Act now / Check applicability:** Make sure Chrome and other Chromium-based browsers are on the current release and restart them to apply updates.
- **[Bosch Smart Home Controller II (SHC2) Matter Bridge](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-bosch-smart-home-controller) — Act soon / Update:** If you have a Bosch Smart Home Controller II, install the latest controller update from the Bosch Smart Home app (10.37.6271-6215 or later); if you cannot update yet, keep untrusted devices off the network the controller is on.
- **[HP business notebooks: Fortemedia APO Control Service (Realtek audio driver)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-hp-fortemedia-apo-service) — Act soon / Update:** If you use an HP business notebook, install the audio driver SoftPaq HP lists for your model in HPSBHF04174, or a newer audio driver from HP's Software and Driver Downloads site.

### For app and server owners

- **[Cisco Secure Firewall ASA and Secure Firewall Threat Defense (FTD) Software](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-cisco-asa-ftd-vpn-rce-131524) — Act now / Update:** If your ASA or FTD devices have SSL VPN or IKEv2 remote access VPN enabled, upgrade now to a fixed release from Cisco's companion SSL VPN advisory or the Cisco Software Checker (for example ASA 9.20.4.54, 9.22.3.50 or 9.24.10.3, or the listed FTD hot fixes). Releases 9.18 and earlier, 9.23, FTD 7.2 and earlier, 7.7 and 10.0 must migrate to a fixed train. There is no workaround; review VPN devices for signs of compromise.
- **[cPanel &amp; WHM and WP Squared](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-cpanel-whm-41940-shellpanel) — Act now / Update:** Make sure every cPanel &amp; WHM server is on a patched build (for example 11.136.0.5, 11.134.0.20, 11.132.0.29 or later on your branch) or WP Squared 136.1.7 or later. If a server was unpatched at any point, rotate the credentials, API keys and database passwords stored on it. GitHub account owners should check their repositories for workflows they did not add.
- **[SAP NetWeaver AS ABAP and ABAP Platform (SAML 2.0 single sign-on)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-sap-netweaver-saml) — Act now / Update:** Apply SAP Security Note 3849308 now. Block /sap/saml2/ endpoints from the internet on systems that don't use SAML single sign-on, lock or harden SAP\* and DDIC, and check systems that were reachable and unpatched since November 10 for signs of compromise.
- **[Trellix HX Console (endpoint security management)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-trellix-hx-console) — Act now / Update:** Install Trellix's HX Console hotfix (Trellix article 000015975), keep the console's management interface off the internet on a separate management network, and review it for unexpected uploaded files.
- **[VMware Tools (guest VMs on ESXi)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-vmware-tools) — Act now / Update:** Update VMware Tools in every guest VM to 12.2.5 or later (VMware recommends 12.2.6 on Windows VMs upgrading from 12.2.0), or 10.3.26 or later for older Linux guests on the 10.3.x branch, and treat any unexplained ESXi root access as an incident.
- **[Fortinet FortiWeb](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-fortiweb-gui-auth-bypass-142383) — Act now / Update:** Update FortiWeb to 8.0.6, 7.6.10, 7.4.14 or 7.2.13 (or a later release on the same branch) now. Until then, keep the management GUI off the internet.
- **[Veeam Service Provider Console](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-veeam-vspc-58072) — Act now / Update:** Update every Veeam Service Provider Console server to 9.3.0.35057 or a later build now, and limit which networks can reach it.
- **[Claris FileMaker Server](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-claris-filemaker-server) — Act now / Check applicability:** Check whether you run FileMaker Server with Web Publishing reachable from untrusted networks, and update to the fixed release in Claris's advisory (the CVE record names 26.0.3). Until then, restrict access to the Web Publishing Engine.
- **[F5 BIG-IP (iControl REST)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-f5-big-ip-icontrol-rest) — Act now / Check applicability:** Check F5 article K000160916 for the fixed BIG-IP release on your branch and apply it. Until then, limit iControl REST and the management interface to trusted networks and review which accounts hold Manager or higher roles.
- **[Adobe Experience Manager](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-adobe-experience-manager) — Act now / Check applicability:** Confirm your AEM instances run a release newer than the affected range in Adobe bulletin APSB25-90, and apply Adobe's current service pack if not.
- **[Grafana](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-grafana) — Act now / Check applicability:** Check that every Grafana instance runs a release newer than the affected range in Grafana's CVE-2025-4123 advisory, and update if not. Until then, turn off anonymous access.
- **[Vercel Next.js](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-nextjs) — Act now / Check applicability:** Check that self-hosted Next.js apps run a release newer than the affected range on their branch, and update if not. If you can't update right away, the CVE record advises blocking external requests that carry the x-middleware-subreq header.
- **[Apache HTTP Server (mod\_rewrite)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-apache-httpd-mod-rewrite) — Act now / Check applicability:** Confirm every Apache httpd server, including distribution packages, has a release newer than 2.4.59 or the distribution's patched build, and update if not.
- **[Apache Tomcat](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-apache-tomcat) — Act now / Check applicability:** Confirm every Tomcat instance, including ones bundled inside other products, runs a release newer than the affected range on its branch, and update if not.
- **[Argo CD](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-argo-cd) — Act now / Check applicability:** Confirm Argo CD runs a release newer than the affected range on its branch, and update if not. Keep the Argo CD API off the public internet where possible.
- **[Liferay Portal and Liferay DXP](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-liferay-portal-dxp) — Act now / Check applicability:** Check your Liferay Portal or DXP version against each CVE's affected range in Liferay's known-vulnerabilities pages and update to a release past all three.
- **[ADOdb (PHP library)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-adodb) — Act now / Check applicability:** Find PHP applications that bundle ADOdb (check composer.lock and vendored copies) and make sure they use a release newer than the affected range.
- **[Zyxel firewalls (USG/ZyWALL, USG FLEX, ATP, VPN, NSG)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-zyxel-firewalls) — Act now / Check applicability:** Confirm Zyxel firewalls run firmware newer than the affected range in Zyxel's advisory, update if not, and restrict the web management interface to trusted networks. Replace devices that no longer get firmware updates.
- **[Windows http.sys (IIS)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-iis2bleed-http-sys-145705) — Act now / Update:** Install the December 2026 cumulative update on Windows servers running IIS, internet-facing hosts first. After patching, check servers for signs of compromise and rotate machineKeys and credentials stored in web.config, since leaked memory can include them.
- **[Drupal core (JSON:API module)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-drupal-core-sa-core-2026-020) — Act now / Update:** Update Drupal core to 12.0.1, 11.5.1, 11.4.15 or 10.6.24 now. If you can't update right away, uninstall the JSON:API module until you can. Sites using GraphQL or another web services module should also install that module's latest security updates.
- **[Barracuda Email Security Gateway (ESG)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-barracuda-esg-151754) — Act now / Update:** Confirm patch BNSF-40690 is applied; it installs automatically when automatic patching is on. Appliances on 9.1.x or earlier must upgrade to firmware 9.4.0.033. Restrict the web interface to trusted networks.
- **[Gravity Forms (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-gravity-forms) — Act soon / Update:** Update Gravity Forms to 3.2.3 or later. If you can't update right away, turn off the legacy v1 REST API or replace its default keys.
- **[User Frontend (WordPress plugin by weDevs)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-wp-user-frontend) — Act soon / Update:** If a site uses the User Frontend plugin, update it to 4.3.16 or later, then review recently created Editor accounts and frontend-submitted posts for anything you did not expect.
- **[PgBouncer (PostgreSQL connection pooler)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-pgbouncer) — Act soon / Update:** Update PgBouncer to 1.26.2. If you can't right away, review auth\_query setups for roles with expired or empty passwords and make sure PgBouncer isn't reachable from untrusted networks.
- **[Linux kernel (kernel TLS module, "Dirty Wrap")](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-linux-kernel-ktls) — Act soon / Update:** Install your distribution's kernel update that includes the fix for CVE-2026-145930 and reboot, starting with shared multi-user and container hosts. Until then, block the tls module from loading as the researcher describes.
- **[Kiro Crew (AWS open-source AI agent framework)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-kiro-crew) — Act soon / Update:** Upgrade Kiro Crew to 0.8.0 or later, then follow AWS's post-upgrade steps if your gateway ran an older version. If you can't upgrade yet, turn off agents that process external content automatically and keep the dashboard local.
- **[Immich (self-hosted photo and video server)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-immich-exiftool-rce-2026-12) — Act soon / Update:** Update Immich to v3.4.3 or later now, or to v4.0.0-rc.3 if you run the v4 release candidates. Until you can, limit who can upload to the server and keep it off the public internet.
- **[Redis (packages.redis.io APT and RPM repositories, Redis Cloud entry-level backups)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-redis-ci-compromise-2026-12) — Act soon / Rotate credentials:** If you install or update Redis from packages.redis.io, remove the old signing key and configure the replacement key before your next install or update, following Redis's APT or RPM instructions. If you installed or updated Redis on or after December 14, follow the guidance in Redis's incident post.
- **[Veeam Backup &amp; Replication, Veeam Software Appliance and other Veeam Linux-based components](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-veeam-linux-kernel-98432) — Act soon / Update:** Install Veeam Backup &amp; Replication 12.3.2 P5 or move to Veeam Data Platform 13.2, then redeploy persistent Linux helper appliances. Update 13.1 appliances through Veeam Updater and follow the per-component table in Veeam KB4966.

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
