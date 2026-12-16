# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 16 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-16.md) · [Structured data](data/2026-12-16.json)

Coverage: 15–16 December 2026. Updated: 16 Dec 2026 · 10:18 AM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. Exploitation report. [Acronis Backup plugin for cPanel &amp; WHM](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-acronis-backup-cpanel-plugin):** If you run this plugin, open Acronis's advisory database and confirm the fixed build. Per the report, update 1.9.3 to build 1.9.3.1036 now and downgrade 1.9.4 to 1.9.3 as Acronis instructs. Then look for unexpected changes to protection plans and unknown pre- or post-commands in Backup Options, and if you suspect compromise, replace the plugin's API client credentials. Source: [Help Net Security: Two more Acronis Backup plugin vulnerabilities exploited in targeted attacks](https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/) · [ScyScan on X: Acronis says two more cPanel &amp; WHM plugin flaws are exploited](https://x.com/ScyScan/status/2133184671517466900).

### For everyone

- **[Bosch Smart Home Controller II (SHC2) Matter Bridge](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-bosch-smart-home-controller) — Act soon / Update:** If you have a Bosch Smart Home Controller II, install the latest controller update from the Bosch Smart Home app (10.37.6271-6215 or later); if you cannot update yet, keep untrusted devices off the network the controller is on.

### For app and server owners

- **[Cisco Secure Firewall ASA and Secure Firewall Threat Defense (FTD) Software](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-cisco-asa-ftd-vpn-rce-131524) — Act now / Update:** If your ASA or FTD devices have SSL VPN or IKEv2 remote access VPN enabled, upgrade now to a fixed release from Cisco's companion SSL VPN advisory or the Cisco Software Checker (for example ASA 9.20.4.54, 9.22.3.50 or 9.24.10.3, or the listed FTD hot fixes). Releases 9.18 and earlier, 9.23, FTD 7.2 and earlier, 7.7 and 10.0 must migrate to a fixed train. There is no workaround; review VPN devices for signs of compromise.
- **[cPanel &amp; WHM and WP Squared](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-cpanel-whm-41940-shellpanel) — Act now / Update:** Make sure every cPanel &amp; WHM server is on a patched build (for example 11.136.0.5, 11.134.0.20, 11.132.0.29 or later on your branch) or WP Squared 136.1.7 or later. If a server was unpatched at any point, rotate the credentials, API keys and database passwords stored on it. GitHub account owners should check their repositories for workflows they did not add.
- **[SAP NetWeaver AS ABAP and ABAP Platform (SAML 2.0 single sign-on)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-sap-netweaver-saml) — Act now / Update:** Apply SAP Security Note 3849308 now. Block /sap/saml2/ endpoints from the internet on systems that don't use SAML single sign-on, lock or harden SAP\* and DDIC, and check systems that were reachable and unpatched since November 10 for signs of compromise.
- **[Trellix HX Console (endpoint security management)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-trellix-hx-console) — Act now / Update:** Install Trellix's HX Console hotfix (Trellix article 000015975), keep the console's management interface off the internet on a separate management network, and review it for unexpected uploaded files.
- **[VMware Tools (guest VMs on ESXi)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-vmware-tools) — Act now / Update:** Update VMware Tools in every guest VM to 12.2.5 or later (VMware recommends 12.2.6 on Windows VMs upgrading from 12.2.0), or 10.3.26 or later for older Linux guests on the 10.3.x branch, and treat any unexplained ESXi root access as an incident.
- **[Gravity Forms (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-gravity-forms) — Act soon / Update:** Update Gravity Forms to 3.2.3 or later. If you can't update right away, turn off the legacy v1 REST API or replace its default keys.
- **[User Frontend (WordPress plugin by weDevs)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-wp-user-frontend) — Act soon / Update:** If a site uses the User Frontend plugin, update it to 4.3.16 or later, then review recently created Editor accounts and frontend-submitted posts for anything you did not expect.
- **[PgBouncer (PostgreSQL connection pooler)](https://jluethe.github.io/patch-these/digests/2026-12-16/#item-pgbouncer) — Act soon / Update:** Update PgBouncer to 1.26.2. If you can't right away, review auth\_query setups for roles with expired or empty passwords and make sure PgBouncer isn't reachable from untrusted networks.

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
