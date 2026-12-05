# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 4 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-04.md) · [Structured data](data/2026-12-04.json)

Coverage: 3–4 December 2026. Updated: 4 Dec 2026 · 10:28 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. Exploitation report. [G.SKILL software downloads (gskill.com), including Trident Z Lighting Control](https://jluethe.github.io/patch-these/digests/2026-12-04/#item-gskill-website-downloads):** Check whether anyone downloaded G.SKILL software from gskill.com in recent days and look for a 'TechMaxliteTechSoft' folder or unfamiliar startup apps; if found, treat the PC as compromised and change passwords from a clean device. Avoid G.SKILL downloads until the company responds. Source: [BleepingComputer: G.SKILL website hacked to distribute malware in software downloads](https://www.bleepingcomputer.com/news/security/gskill-website-hacked-to-distribute-malware-in-software-downloads/) · [Discussed on Bluesky](https://bsky.app/profile/bleepingcomputer.com/post/3n3us2s7odk2u).

### For everyone

- **[Bito AI Code Reviews extension for VS Code and Cursor](https://jluethe.github.io/patch-these/digests/2026-12-04/#item-bito-ai-extension) — Act soon / Mitigate:** If you or your developers use the Bito extension in VS Code or Cursor, disable or uninstall it until Bito ships a fix.
- **[Mercurial (hg)](https://jluethe.github.io/patch-these/digests/2026-12-04/#item-mercurial) — Act soon / Update:** Upgrade Mercurial to 7.2.6 or your distribution's patched package; on servers, also turn off web.archivesubrepos.
- **[ClamAV (and Cisco Secure Endpoint Connector)](https://jluethe.github.io/patch-these/digests/2026-12-04/#item-clamav-2026-11) — Act soon / Update:** Update ClamAV to 1.5.5 or later, or 1.4.7 or later on the 1.4 line (or your distribution's patched package); update Cisco Secure Endpoint Connector to 8.6.4 (Windows), 1.29.3 (Linux) or 1.27.5 (Mac) or later.

### For app and server owners

- **[Acquia Cloud Platform and related Acquia services (Drupal hosting)](https://jluethe.github.io/patch-these/digests/2026-12-04/#item-acquia-incident-2026-11) — Act now / Rotate credentials:** If you host on Acquia, delete and reissue every credential stored in or readable from your Acquia environments now, following Acquia's customer action page.
- **[OpenEMR (self-hosted electronic health records)](https://jluethe.github.io/patch-these/digests/2026-12-04/#item-openemr) — Act now / Update:** Update OpenEMR to 8.5.0 or later now; if a server was reachable from the internet while unpatched, check it for webshells and unknown SSH keys and rotate its credentials.
- **[Istio service mesh (istiod, ztunnel)](https://jluethe.github.io/patch-these/digests/2026-12-04/#item-istio) — Act soon / Update:** Upgrade Istio to 1.32.1, 1.31.5 or 1.30.9 or later. If you use ambient mode with trust-domain conditions in AuthorizationPolicy, review those policies first, because the fix changes how they match traffic. Until you upgrade, keep istiod ports 15010 and 15012 reachable only from the mesh.
- **[L-Soft LISTSERV (self-hosted)](https://jluethe.github.io/patch-these/digests/2026-12-04/#item-listserv-17-5-2026a) — Act soon / Update:** Upgrade self-hosted LISTSERV servers to 17.5-2026a now.
- **[ManageEngine Applications Manager](https://jluethe.github.io/patch-these/digests/2026-12-04/#item-manageengine-applications-manager) — Act soon / Update:** Update Applications Manager to build 182900 or later (or 182006 to 182009 on that series) using the latest service pack, and keep the server off untrusted networks until it is updated.
- **[Mercurial (hg)](https://jluethe.github.io/patch-these/digests/2026-12-04/#item-mercurial) — Act soon / Update:** Upgrade Mercurial to 7.2.6 or your distribution's patched package; on servers, also turn off web.archivesubrepos.
- **[Ktor (Kotlin web framework)](https://jluethe.github.io/patch-these/digests/2026-12-04/#item-ktor) — Act soon / Update:** Update Ktor to 3.6.2 or later. If you must stay on the 3.5 or 3.4 line, 3.5.3 or 3.4.4 fixes only some of these flaws, so plan the move to 3.6.2.
- **[ClamAV (and Cisco Secure Endpoint Connector)](https://jluethe.github.io/patch-these/digests/2026-12-04/#item-clamav-2026-11) — Act soon / Update:** Update ClamAV to 1.5.5 or later, or 1.4.7 or later on the 1.4 line (or your distribution's patched package); update Cisco Secure Endpoint Connector to 8.6.4 (Windows), 1.29.3 (Linux) or 1.27.5 (Mac) or later.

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
