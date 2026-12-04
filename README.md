# patch-these

An early-warning security briefing in plain English, updated every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads right away as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 3 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-03.md) · [Structured data](data/2026-12-03.json)

Coverage: 2–3 December 2026. Updated: 3 Dec 2026 · 6:12 PM PST.

### Early signals: not yet verified

- **Not yet verified. [IBM Financial Transaction Manager (FTM)](https://jluethe.github.io/patch-these/digests/2026-12-03/#item-ibm-ftm-18168):** Check whether you run an affected IBM FTM version and read IBM's security bulletin for the fix or interim fix that applies. Source: [NVD CVE-2026-18168 (CNA description)](https://nvd.nist.gov/vuln/detail/CVE-2026-18168) · [NVD CVE-2026-18155 (CNA description)](https://nvd.nist.gov/vuln/detail/CVE-2026-18155).
- **Not yet verified. Single source. [PyPI packages mailreader, confext, colook, basic-crypt, webreader, pafer, resion, pafex](https://jluethe.github.io/patch-these/digests/2026-12-03/#item-pypi-devgating-backdoor):** Check whether any environment or CI runner installed one of these packages; if so, investigate it as possibly compromised while the report is confirmed. Source: [Discussed on X](https://x.com/infrastack_ai/status/2128550700171067562).
- **Not yet verified. [Zimbra Collaboration Suite (OnlyOffice integration)](https://jluethe.github.io/patch-these/digests/2026-12-03/#item-zimbra-onlyoffice-93646):** Check whether your Zimbra servers run the OnlyOffice integration and which ZCS version; watch Zimbra's security advisories for a complete fix. Source: [Discussed on X](https://x.com/zafept/status/2128513695152066640) · [Discussed on X](https://x.com/UpwindMDR/status/2128510790768402816).
- **Not yet verified. [Apache Knox (gateway)](https://jluethe.github.io/patch-these/digests/2026-12-03/#item-apache-knox):** Check whether you run an Apache Knox gateway and which version; watch the Apache Knox security announcement and apply its fixed release once confirmed. Source: [Discussed on X](https://x.com/vulnipulse/status/2128459003818807641) · [Discussed on X](https://x.com/vulnipulse/status/2128458992183882158).
- **Not yet verified. [Apache OFBiz](https://jluethe.github.io/patch-these/digests/2026-12-03/#item-apache-ofbiz-24-09-09):** Check whether you run Apache OFBiz and read the Apache OFBiz security page and 24.09.09 release notes before planning an upgrade. Source: [Discussed on X](https://x.com/Daily_CyberSec/status/2128652568708485188) · [Discussed on Bluesky](https://bsky.app/profile/securityonline.bsky.social/post/3n3sivc22lb22).
- **Not yet verified. Single source. [iTerm2 (macOS terminal)](https://jluethe.github.io/patch-these/digests/2026-12-03/#item-iterm2-kitty-graphics-rce):** If you use iTerm2 on macOS, check your version and watch iTerm2's release notes for the 3.7.9 security fix; avoid printing untrusted files in the terminal meanwhile. Source: [Discussed on X](https://x.com/iototsecnews/status/2128656512428167380).
- **Not yet verified. Single source. [Open Cluster Management (OCM) / Red Hat Advanced Cluster Management hub](https://jluethe.github.io/patch-these/digests/2026-12-03/#item-open-cluster-management-hub-takeover):** If you run OCM or Red Hat Advanced Cluster Management as a hub, check your version against the project's advisory and watch for confirmation of the public exploit. Source: [Discussed on X](https://x.com/infrastack_ai/status/2128525110181294415).
- **Not yet verified. [Apache Camel (camel-netty-http)](https://jluethe.github.io/patch-these/digests/2026-12-03/#item-apache-camel-netty-http-115689):** Check whether your Camel applications use camel-netty-http with NettyHttpSecurityConfiguration; watch the Apache Camel security page for the fixed releases. Source: [Discussed on X](https://x.com/threatfeedapp/status/2128510334159749468) · [Discussed on X](https://x.com/JeffLiford/status/2128496296243642752).

### For everyone

No items for this audience in this edition.

### For app and server owners

- **[Acronis Backup plugin for cPanel &amp; WHM / extension for Plesk](https://jluethe.github.io/patch-these/digests/2026-12-03/#item-acronis-backup-cpanel-plesk-87887) — Act now / Update:** Update the cPanel &amp; WHM plugin to build 1.9.3.1031 or later (1.9.4 users: downgrade to 1.9.3.1031 until a fixed 1.9.4 build ships) and the Plesk extension to build 1.8.12-659 or later.
- **[Mitel MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI)](https://jluethe.github.io/patch-these/digests/2026-12-03/#item-mitel-micollab-mivb-svi-misa-2026-0015) — Act now / Mitigate:** Apply Mitel's KB000129466 hardening guidance and scripts to MiCollab and MiVB SVI now, starting with systems reachable from untrusted networks; no security update exists yet.
- **[CubeCart (self-hosted store software)](https://jluethe.github.io/patch-these/digests/2026-12-03/#item-cubecart) — Act now / Update:** Upgrade every CubeCart store to 6.8.7 or later now, then check the store for signs of compromise.
- **[Synology Central Management System (DSM package)](https://jluethe.github.io/patch-these/digests/2026-12-03/#item-synology-cms) — Act soon / Update:** Update the Central Management System package to 3.2.1-1259 or later on DSM 7.2 to 7.4, 3.1.2-1025 or later on DSM 7.1, or 2.1.5-0744 or later on DSM 6.2.
- **[Mastodon (self-hosted server)](https://jluethe.github.io/patch-these/digests/2026-12-03/#item-mastodon-server) — Act soon / Update:** Upgrade Mastodon servers to 5.0.0, 4.7.7, 4.6.13, 4.5.23 or 4.4.30 or a later release on the same branch.
- **[Langflow OSS (AI agent and flow builder)](https://jluethe.github.io/patch-these/digests/2026-12-03/#item-langflow-oss) — Act soon / Update:** Upgrade every Langflow OSS deployment to 1.13.1 or later.
- **[certifi (Python root certificate bundle)](https://jluethe.github.io/patch-these/digests/2026-12-03/#item-python-certifi-emsign-144304) — Act soon / Update:** Update certifi to 2026.10.18 or later in Python environments, containers and vendored copies that use it to verify TLS.
- **[Veeam Backup &amp; Replication](https://jluethe.github.io/patch-these/digests/2026-12-03/#item-veeam-backup-replication-108144) — Act soon / Update:** Upgrade Veeam Backup &amp; Replication 13 to 13.1.2 (build 13.1.2.57) or later; 13.0.x users must move to 13.1.2 or later.

<!-- END GENERATED EDITION -->

## How publication works

Each edition has one editable source: `data/YYYY-MM-DD.json`. JSON Schema and semantic validation check dates, evidence references, CVEs, priorities, and the relationship between fixes and vulnerabilities. The builder generates HTML, Markdown, the README edition block, structured downloads, and five Atom feeds from those same records.

The site is plain static HTML, CSS, and a small local script for optional filters. All briefing content and source links work without JavaScript. Saved products stay in the reader's browser; there are no accounts or installation scans. Page views are counted with [GoatCounter](https://www.goatcounter.com/), which sets no cookies and collects no personal data; it is the only third-party script, and the page's Content-Security-Policy allows nothing else.

Editions are updated in place every 2 hours, on the even hour Pacific time, with a corrections log. Each run reads the social platforms since the previous run, reads back any part a busy run could not finish, and checks the CVEs people mention against CISA KEV. Official sources arrive through a feed cache refreshed about every 30 minutes. A person still prepares the edition JSON; [CONTRIBUTING.md](CONTRIBUTING.md) defines that contract. The repository provides validation and publishing, plus a weekly link check. A link responding successfully does not by itself verify a claim.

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
| `/feeds/items.xml` | One entry per item, early signals included |
| `/feeds/act-now.xml` | One entry per verified Act now item |
| `/feeds/everyone.xml` | End-user and shared items, as Atom |
| `/feeds/operators.xml` | Application/server and shared items, as Atom |

Corrections retain stable edition IDs and advance `updated_at`, including in feeds. Schema version 2 changes the original version 1 field shapes; consumers should check `schema_version` before reading an edition.

## Scope and licenses

Curated, not complete. Unofficial. Not professional advice. Not affiliated with CISA, FIRST, or any vendor. Verify actions against the vendor advisory. EPSS is a probability, not a certainty.

Writing and editorial data are [CC BY 4.0](LICENSE). Software in `scripts/`, `assets/`, `tests/`, and workflow/configuration code is [MIT licensed](LICENSE-CODE). Attribute patch-these and link the edition when reusing its writing or data.
