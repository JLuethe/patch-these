# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 12 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-12.md) · [Structured data](data/2026-12-12.json)

Coverage: 11–12 December 2026. Updated: 12 Dec 2026 · 2:18 PM PST.

### Early signals: not yet verified

- **Not yet verified. Single source. New report. [MediaTek mt\_wifi Wi-Fi driver in home and small-office routers](https://jluethe.github.io/patch-these/digests/2026-12-12/#item-mediatek-mt-wifi-saenguine):** Check whether your router uses a MediaTek Wi-Fi chip and which brand's firmware it runs, and install firmware updates from the router maker as they appear. The researcher advises moving to the open-source Wi-Fi driver, for example by running OpenWrt on a router that supports it. Treat this as a lead until MediaTek or a router maker confirms it. Source: [Researcher's post on X announcing the write-up](https://x.com/Bedrovelsen/status/2131671491523792985).
- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [libdbus (D-Bus client library) on Linux systems](https://jluethe.github.io/patch-these/digests/2026-12-12/#item-libdbus-fakereply-143951):** Check whether your Linux servers and desktops use packages built on libdbus and whether your distribution has published a D-Bus update for CVE-2026-143951. Watch your distribution's security advisories. Treat this as a lead until the D-Bus project or your distribution confirms it. Source: [Ikotas Labs write-up on the libdbus flaw](https://ikotaslabs.com/news/2026-12-12/) · [CVE-2026-143951 record (CNA: Red Hat)](https://www.cve.org/CVERecord?id=CVE-2026-143951).
- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [MongoDB Server](https://jluethe.github.io/patch-these/digests/2026-12-12/#item-mongodb-repl-uaf-118383):** Check whether you run MongoDB replica sets and which version, then look at MongoDB's advisory for the fixed release for your line. Keep database ports off the open internet. Treat this as a lead until you confirm it with MongoDB. Source: [CVE-2026-118383 record](https://www.cve.org/CVERecord?id=CVE-2026-118383) · [CISA KEV catalog (local snapshot)](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [Apache Airflow FAB provider (apache-airflow-providers-fab)](https://jluethe.github.io/patch-these/digests/2026-12-12/#item-airflow-fab-nul-password-120352):** Check whether you run Airflow with the FAB provider and its version, and read Apache's advisory for the fixed provider release. Consider treating tokens issued before an upgrade as live until they expire. Treat this as a lead until confirmed with Apache. Source: [CVE-2026-120352 record](https://www.cve.org/CVERecord?id=CVE-2026-120352) · [CISA KEV catalog (local snapshot)](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [nginx (F5 NGINX Open Source and NGINX Plus)](https://jluethe.github.io/patch-these/digests/2026-12-12/#item-nginx-subrequest-137663):** Check which nginx version you run and whether you use SSI, mirror, auth\_request or addition, then read F5's advisory for the fixed release. Treat this as a lead until confirmed with F5. Source: [CVE-2026-137663 record](https://www.cve.org/CVERecord?id=CVE-2026-137663) · [CISA KEV catalog (local snapshot)](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [PostgreSQL Anonymizer extension (Dalibo)](https://jluethe.github.io/patch-these/digests/2026-12-12/#item-pg-anonymizer-136494):** If you use the Anonymizer extension for masking data, check the installed version and the Dalibo release notes for the fixed version. Review which roles can connect to those databases. Treat this as a lead until confirmed with the maintainers. Source: [CVE-2026-136494 record](https://www.cve.org/CVERecord?id=CVE-2026-136494) · [CVE-2026-136498 record](https://www.cve.org/CVERecord?id=CVE-2026-136498).
- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [GitLab CE/EE](https://jluethe.github.io/patch-these/digests/2026-12-12/#item-gitlab-mr-pipeline-109113):** If you self-host GitLab, check your version and GitLab's release notes for the patched release, and review who has Developer access to projects with protected CI/CD variables. Treat this as a lead until confirmed with GitLab. Source: [CVE-2026-109113 record](https://www.cve.org/CVERecord?id=CVE-2026-109113) · [CISA KEV catalog (local snapshot)](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [Microsoft Tunnel VPN Gateway (Intune)](https://jluethe.github.io/patch-these/digests/2026-12-12/#item-ms-tunnel-gateway-145700):** If you run Microsoft Tunnel Gateway, check the build on every gateway server and read Microsoft's advisory for the fixed build for your deployment. Treat this as a lead until you confirm it with Microsoft. Source: [CVE-2026-145700 record](https://www.cve.org/CVERecord?id=CVE-2026-145700) · [CISA KEV catalog (local snapshot)](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. Independence unconfirmed. New report. [GNU Emacs](https://jluethe.github.io/patch-these/digests/2026-12-12/#item-emacs-vhdl-149590):** If you or your developers use Emacs, treat project files from untrusted tarballs or repositories with care until a fixed release is out, and watch for Emacs 31.2 or your distribution's update. Treat this as a lead until you confirm it against the Emacs project's release notes. Source: [oss-security post: CVE-2026-149590 in Emacs](https://www.openwall.com/lists/oss-security/2026/12/12/6) · [X post summarizing the oss-security report](https://x.com/2logics/status/2131864458037469349).
- **Not yet verified. Independence unconfirmed. Exploitation report. [SailPoint IdentityIQ](https://jluethe.github.io/patch-these/digests/2026-12-12/#item-sailpoint-iiq-85253):** If you run SailPoint IdentityIQ, check your version against SailPoint's advisory, limit who can reach the application, and review web and Tomcat logs and file changes for anything unexpected. Treat the exploitation claim as a lead until a second source or SailPoint confirms it. Source: [X post reporting ARTEX exploitation](https://x.com/0xPEMB/status/2131850674048503815) · [SailPoint advisory (linked from the CVE record)](https://www.sailpoint.com/security-advisories/sailpoint-identityiq-authorization-bypass-and-path-traversal-vulnerability-cve-2026-85253).

### For everyone

No items for this audience in this edition.

### For app and server owners

- **[PostHog (cloud analytics service, US and EU regions)](https://jluethe.github.io/patch-these/digests/2026-12-12/#item-posthog-intrusion-2026-12) — Act now / Rotate credentials:** If PostHog emailed you, follow the steps in that email and replace any AI provider key it lists in the provider's own console. Even if it did not, replace any AI provider key saved in PostHog AI Observability settings, remove personal API keys you no longer use, and never put secrets in prompts, events or traces.
- **[tedious (Node.js SQL Server driver, npm)](https://jluethe.github.io/patch-these/digests/2026-12-12/#item-tedious-sql-injection) — Act soon / Update:** If you use tedious, upgrade to 20.4.2 or later and never build bulk-load column names from user input.
- **[OpenID Connect Generic Client (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-12/#item-wordpress-openid-connect-generic) — Act soon / Update:** If your WordPress site uses this plugin, update it to 3.11.7 or later.
- **[wollomatic socket-proxy (Docker socket proxy)](https://jluethe.github.io/patch-these/digests/2026-12-12/#item-wollomatic-socket-proxy) — Act soon / Update:** If you use socket-proxy to limit Docker API access, upgrade to 1.13.0 or later. Until then, treat every client that can create containers as able to reach the host.
- **[Incus (container and VM manager)](https://jluethe.github.io/patch-these/digests/2026-12-12/#item-incus) — Act soon / Update:** If you run Incus, upgrade to 7.7.0 or later. On the 6.0 LTS branch, apply 6.0.8 when it is released and limit who can create or edit instances until then.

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
