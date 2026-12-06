# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 5 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-05.md) · [Structured data](data/2026-12-05.json)

Coverage: 4–5 December 2026. Updated: 5 Dec 2026 · 8:22 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. Exploitation report. [OpenHands Cloud (hosted AI coding agent service)](https://jluethe.github.io/patch-these/digests/2026-12-05/#item-openhands-cloud):** Check whether you or your team use OpenHands Cloud and look for OpenHands' December incident email. If you connected LLM keys, Git tokens, MCP variables or other secrets, the notice recommends rotating them; also review those providers' usage logs for activity you don't recognize. Source: [Hacker News: post quoting OpenHands' December 3 incident email](https://news.ycombinator.com/item?id=50770897) · [OpenHands Cloud status page](https://statuspage.incident.io/openhands/).
- **Not yet verified. Independence unconfirmed. Exploitation report. [The Events Calendar (WordPress plugin by StellarWP)](https://jluethe.github.io/patch-these/digests/2026-12-05/#item-the-events-calendar-rce):** Check whether any of your WordPress sites run The Events Calendar and which version, using the plugin's own changelog and Wordfence's advisory. If a site has been on an old version, review it for new admin accounts, unknown plugins and changed files. Source: [System Force IT: Events Calendar plugin flaws exploited](https://systemforce.co.uk/blog/2026/12/05/events-calendar-plugin-cve-2026-78006-78159-rce-exploited/) · [CVE-2026-78006 record (CNA: Wordfence)](https://www.cve.org/CVERecord?id=CVE-2026-78006).
- **Not yet verified. Independence unconfirmed. New report. [pyparserdecode / py-parsedecode (malicious PyPI packages behind a fake Telegram Desktop exploit repository)](https://jluethe.github.io/patch-these/digests/2026-12-05/#item-pyparserdecode-fake-poc):** Check developer and research machines for the pyparserdecode or py-parsedecode packages, and do not run unvetted exploit repositories outside an isolated machine. If either package was installed on Windows, treat the machine as compromised and rotate browser-saved passwords, session tokens and wallet keys from a clean device. Source: [SafeDep: Fake Telegram CVE exploit installs Epsilon Stealer](https://safedep.io/blog/pyparserdecode-fake-telegram-cve-epsilon-stealer) · [Posted on X](https://x.com/redsolpl/status/2129140001304899922).
- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [Essential Widgets (WordPress plugin by Catch Themes)](https://jluethe.github.io/patch-these/digests/2026-12-05/#item-essential-widgets):** Check whether any of your WordPress sites run Essential Widgets and which version. If it is 3.2.1 or older, look on the plugin's WordPress.org page and in Wordfence's advisory for a fixed release, and disable the plugin until you can update. Source: [CVE-2026-142685 record (CNA: Wordfence)](https://www.cve.org/CVERecord?id=CVE-2026-142685) · [CISA KEV catalog (2026.12.04)](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [osTicket (open-source help desk)](https://jluethe.github.io/patch-these/digests/2026-12-05/#item-osticket):** Check whether you run osTicket and which version, and compare it with the releases named in the CVE record and on osTicket's GitHub releases page. Until you have confirmed you are on a fixed release, review the admin and staff accounts for ones you did not create. Source: [CVE-2026-144337 record (CNA: VulnCheck)](https://www.cve.org/CVERecord?id=CVE-2026-144337) · [CISA KEV catalog (2026.12.04)](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [runc (container runtime used by Docker, containerd and Kubernetes)](https://jluethe.github.io/patch-these/digests/2026-12-05/#item-runc-criu-restore):** Check whether any of your hosts checkpoint and restore containers (CRIU, Podman or Kubernetes checkpointing). If they do, find the fixed runc release in runc's GitHub security advisory or your distribution's update, and avoid restoring checkpoints built from images you do not trust. Source: [CVE-2026-119101 record (CNA: Red Hat)](https://www.cve.org/CVERecord?id=CVE-2026-119101) · [CISA KEV catalog (2026.12.04)](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. Independence unconfirmed. Exploitation report. [GL.iNet routers and KVM devices managed through GoodCloud](https://jluethe.github.io/patch-these/digests/2026-12-05/#item-glinet-goodcloud):** If you use a GL.iNet router or KVM with GoodCloud, check it with GL.iNet's incident instructions and the community scanner it links, and install the latest security firmware. If a device looks compromised, keep evidence, reinstall firmware without restoring old settings, and rotate passwords and keys it held. Source: [BleepingComputer: GL.iNet admits using reverse shells on routers during breach response (Dec 5)](https://www.bleepingcomputer.com/news/security/glinet-admits-using-reverse-shells-on-routers-during-breach-response/) · [BleepingComputer: Hackers exploit GL.iNet cloud flaw to infect routers, KVM devices (Nov 22)](https://www.bleepingcomputer.com/news/security/hackers-exploit-glinet-cloud-flaw-to-infect-routers-kvm-devices/).
- **Not yet verified. Independence unconfirmed. Exploitation report. [Mixpanel (product analytics platform)](https://jluethe.github.io/patch-these/digests/2026-12-05/#item-mixpanel-incident-2026-12):** If you use Mixpanel, check for a direct notice from Mixpanel, create new service-account credentials for export or query integrations, reconnect any third-party OAuth apps, and watch for phishing emails asking for credentials or payment. Source: [BleepingComputer: Mixpanel discloses new security breach impacting customers (December 5, 2026)](https://www.bleepingcomputer.com/news/security/mixpanel-discloses-new-security-breach-impacting-customers/) · [Mixpanel status: authentication issues affecting query/export endpoints (resolved December 5, 2026)](https://www.mixpanelstatus.com/).

### For everyone

No items for this audience in this edition.

### For app and server owners

- **[Pipedream (workflow and API integration platform)](https://jluethe.github.io/patch-these/digests/2026-12-05/#item-pipedream-incident-2026-12) — Act now / Rotate credentials:** If you use Pipedream, rotate the static API keys and tokens stored in your workspaces now, even if Pipedream has not contacted you, and review the connected services' logs for calls you don't recognize since December 2.
- **[Xen hypervisor (x86)](https://jluethe.github.io/patch-these/digests/2026-12-05/#item-xen-xsa-543) — Act soon / Update:** If you run x86 Xen hosts with HVM or PVH guests, install your vendor's or distribution's Xen update that includes XSA-543 as soon as it is available, then reboot the host into the patched hypervisor.
- **[Mbed TLS (TLS client)](https://jluethe.github.io/patch-these/digests/2026-12-05/#item-mbed-tls-115490) — Act soon / Update:** If you build or run software that uses Mbed TLS as a TLS client, update to Mbed TLS 3.6.8, 4.1.2 or 4.3.0 (or a later maintained release), or install the vendor or distribution update that includes it.
- **[LiteLLM proxy (BerriAI), Enterprise-licensed deployments](https://jluethe.github.io/patch-these/digests/2026-12-05/#item-litellm-145672) — Act soon / Update:** If you run a LiteLLM proxy with an Enterprise license, update to 1.103.10, 1.104.8, 1.105.6 or 1.106.5 or later, then rotate the master key and provider API keys if the proxy was reachable by untrusted clients.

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
