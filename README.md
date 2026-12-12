# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 11 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-11.md) · [Structured data](data/2026-12-11.json)

Coverage: 10–11 December 2026. Updated: 12 Dec 2026 · 1:41 AM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. New report. [Apple iOS (sandbox escape named Hotd0g)](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-ios-hotd0g-sandbox-escape):** Keep iOS current and install the next Apple update as soon as it ships. Until then, install apps only from the App Store and remove apps you do not use. Treat this as a lead until Apple confirms it. Source: [Bluesky post (apple-adepts) on Hotd0g](https://bsky.app/profile/apple-adepts.bsky.social/post/3n4gq7fpsja25) · [X post (ridvanyagli) summarizing the researcher's disclosure](https://x.com/ridvanyagli/status/2131571684079452649).

### For everyone

- **[Ledger Bitcoin app before 2.6.0 (Taproot accounts)](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-ledger-bitcoin-app-taproot-nonce) — Act now / Mitigate:** If you have sent bitcoin from a Ledger Taproot (bc1p) account on a Bitcoin app older than 2.6.0, update the app to 2.6.0 and move the funds today.
- **[SiYuan Desktop](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-siyuan-149438) — Act soon / Update:** Update SiYuan Desktop to 3.9.0 and do not import .sy.zip files from untrusted sources.

### For app and server owners

- **[Vite dev server (npm vite, vite-plus)](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-vite-dev-server-140097) — Act now / Update:** Update Vite to 6.4.6, 7.3.8, 8.1.7, 8.2.5 or 8.3.7 (or a later release on the same branch), and vite-plus to 1.5.1 or later. Until then, stop exposing the dev server to the network.
- **[GP Populate Anything (Gravity Wiz) WordPress add-on](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-gp-populate-anything) — Act now / Update:** Update GP Populate Anything to 2.1.84 or later. Paid add-ons only update while the license is active, so check the installed version on each site directly.
- **[Magnolia DX Core and Magnolia CMS Community Edition](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-magnolia-cms-141170) — Act now / Update:** Update Magnolia to 6.2.78-sp1, 6.3.28-sp1 or 6.4.11-sp1 now, and check internet-facing instances with public forms or registration for signs of compromise.
- **[Apache Axis 1.x (end of life), SOAP engine embedded in Java applications](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-apache-axis1-90436) — Act now / Replace:** Find every application, appliance and bundled library that still uses Axis 1.x (look for axis-1.4.jar or org.apache.axis packages) and move it to a supported SOAP engine such as Axis2 or a vendor-supported build. Where that cannot happen yet, apply the patch Apache published (commit 41f3b4e) to your own build, restrict network access to the SOAP endpoints, and ask each product vendor whether they bundle Axis 1.
- **[pgAdmin 4 (server mode with Kerberos)](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-pgadmin4) — Act soon / Update:** Upgrade pgAdmin 4 server deployments that use Kerberos to 9.20 or later.
- **[OpenNMS Horizon and Meridian (Hawtio console)](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-opennms-hawtio) — Act soon / Update:** Upgrade to Meridian 2024.3.16, 2025.0.13 or 2026.0.3, or Horizon 37.0.0 or newer, and keep OpenNMS off the public internet.
- **[Craft CMS (public GraphQL)](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-craft-cms) — Act soon / Update:** Update Craft CMS to 4.18.10, 5.12.6 or 6.0.0-beta.4. If you cannot update right away, disable the public GraphQL schema or block anonymous access to the GraphQL API.
- **[Samba (file server and Active Directory domain controller)](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-samba-4-25-3) — Act soon / Update:** Update Samba to 4.25.3, 4.24.10 or 4.23.14 (or your distribution's equivalent package). Prioritize Active Directory domain controllers and file servers reachable from many users.
- **[SolarWinds Web Help Desk](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-solarwinds-whd-2026-4) — Act soon / Update:** Update Web Help Desk to 2026.4. Until then, keep the web console off the internet and limit who can log in.
- **[CircleCI MCP server (@circleci/mcp-server-circleci)](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-circleci-mcp-server-95856) — Act soon / Update:** Update the CircleCI MCP server to 0.19.2 or later, which includes the earlier 0.16.1 and 0.19.1 fixes. If you run it as a shared remote service, do not expose it to untrusted networks and rotate the CircleCI token it uses.
- **[Dell ObjectScale](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-dell-objectscale-76112) — Act soon / Update:** Update Dell ObjectScale to 4.4.0.2 or later, and restrict network access to its management and API endpoints.
- **[Gogs (self-hosted Git service)](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-gogs-82401) — Act soon / Update:** Update Gogs to 0.14.4. If you cannot, restrict registration and pull request creation to trusted users.
- **[SiYuan Desktop](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-siyuan-149438) — Act soon / Update:** Update SiYuan Desktop to 3.9.0 and do not import .sy.zip files from untrusted sources.
- **[XWiki Platform (Panels.EditTranslations panel)](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-xwiki-editranslations-149710) — Act soon / Update:** Update XWiki to 16.10.18, 17.10.10, 18.4.1 or a later release on your branch. If you cannot update now, apply the page change described in the advisory or remove the EditTranslations panel.
- **[Quarkus HTTP security (quarkus-vertx-http) and Red Hat build of Keycloak authorization](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-quarkus-http-security-121840) — Act soon / Update:** Update Red Hat build of Quarkus to 3.40.1.SP1 or 3.33.4.SP4 (or later on the same stream). If you use community Quarkus, watch the Quarkus project's advisories for a matching release; until then use the mitigations below.
- **[Microsoft QUIC (MsQuic): Windows, .NET runtime and MsQuic NuGet packages](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-msquic-135352) — Act soon / Update:** Update Windows with the December 2026 cumulative update, update .NET to 10.0.16 or 11.0.1 and redeploy self-contained apps, and update any app that bundles the MsQuic NuGet package to 2.5.14 or 2.6.5 (or later); on Linux, use MsQuic OpenSSL 2.6.5 or later. If you cannot patch yet, block or disable inbound QUIC (UDP 443 and other QUIC ports) on exposed servers.
- **[Convex local backend (npm convex, anonymous mode)](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-convex-anonymous-mode-dns-rebinding) — Act soon / Update:** Update the npm convex package to 1.48.0 or later and restart 'npx convex dev'. Until then, avoid anonymous mode and sign in to a Convex account instead.
- **[@convex-dev/auth (npm, Convex Auth library)](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-convex-dev-auth-code-bruteforce) — Act soon / Update:** Update @convex-dev/auth to 0.0.98 or later and redeploy, even if you think your configuration is not exploitable. Then check function-call volume and sign-in logs for a spike in auth:signIn calls and failed attempts.
- **[convex-helpers (npm): stream and paginator helpers](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-convex-helpers-cursor-range-bypass) — Act soon / Update:** Update convex-helpers to 0.1.127 or later and redeploy. Convex says the update is the only way to be sure, including on cloud deployments.
- **[Enclave (@enclave-vm/core JavaScript sandbox)](https://jluethe.github.io/patch-these/digests/2026-12-11/#item-enclave-vm-103934) — Monitor / Update:** Update @enclave-vm/core to 2.15.1. Until then, do not run untrusted code in Enclave.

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
