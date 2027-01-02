# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 2 January 2027

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2027-01-02.md) · [Structured data](data/2027-01-02.json)

Coverage: 2 January 2027. Updated: 2 Jan 2027 · 10:26 AM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. New report. [MantisBT (bug tracker)](https://jluethe.github.io/patch-these/digests/2027-01-02/#item-mantisbt-unpatched-flaw-almalinux-tracker-breach-2027-01):** Check whether you run MantisBT on the open internet and, until a fix is published, consider limiting access to it (VPN, single sign-on proxy or IP allowlist); if you had an AlmaLinux tracker account, set a new password at accounts.almalinux.org and change it anywhere you reused it. Source: [Gladiacteur (Jan 2, 2027): intrusion takes AlmaLinux's bug tracker offline; MantisBT flaw reported privately](https://gladiacteur.com/une-intrusion-met-hors-ligne-le-site-de-signalement-du-systeme-linux-almalinux/) · [infrastack\_ai on X: AlmaLinux tracker breached via unreported MantisBT flaw](https://x.com/infrastack_ai/status/2139244691619258684).
- **Not yet verified. Independence unconfirmed. Exploitation report. [Zbtlink WG3526 / Z8103AX](https://jluethe.github.io/patch-these/digests/2027-01-02/#item-zbtlink-155818-exploitation-attempts-2027-01):** Check whether you have a Zbtlink WG3526 or Z8103AX (go by model number) and make sure its web interface cannot be reached from the internet; watch Zbtlink for fixed firmware. Source: [Decoyra (Jan 2, 2027): Zbtlink routers under attack, CVE-2026-155818](https://decoyra.net/news/2027-01-02-zbtlink-router-command-injection) · [CISA KEV catalog (version 2026.12.31): CVE-2026-155818 not listed](https://www.cisa.gov/known-exploited-vulnerabilities-catalog).
- **Not yet verified. Independence unconfirmed. New report. [shim (UEFI Secure Boot first-stage loader)](https://jluethe.github.io/patch-these/digests/2027-01-02/#item-shim-secure-boot-bypass-oss-security-2027-01):** No action is needed yet beyond normal protection of administrator access. Watch your Linux distribution and the shim project for an update or revocation. Source: [oss-security: Secureboot bypass using shim &gt;=15.7 (Jan 2, 2027)](https://www.openwall.com/lists/oss-security/2027/01/02/2) · [chuiho.net on Bluesky: report of a shim Secure Boot bypass](https://bsky.app/profile/chuiho.net/post/3n64ytumrby2k).

### For everyone

- **[Plaud AI note-taker (cloud workspaces)](https://jluethe.github.io/patch-these/digests/2027-01-02/#item-plaud-aws-storage-breach-2026-12) — Monitor / Check applicability:** If you use Plaud, check for an email from Plaud saying whether your workspace was affected, and be wary of messages that refer to your recordings or impersonate Plaud.

### For app and server owners

- **[Dagster (PyPI packages)](https://jluethe.github.io/patch-these/digests/2027-01-02/#item-dagster-pypi-credential-stealer-2027-01) — Act now / Rotate credentials:** Check Python environments, lock files, container images, package mirrors and build logs from 14:11 UTC on January 2, 2027 for the 1.13.36 or 0.29.36 versions and for \_dagster\_runtime.pth or \_dagster\_runtime.py in site-packages, without running Python in a suspect environment. If any system installed them, isolate it, revoke and replace every credential it could reach from a clean machine, review cloud, source-control and registry logs, and rebuild from scratch with 1.13.35 or 0.29.35.
- **[Apache TomEE](https://jluethe.github.io/patch-these/digests/2027-01-02/#item-apache-tomee-87756-eu-kev) — Act soon / Update:** Check whether your TomEE servers enable the system applications and a remote EJB endpoint; if so, update to TomEE 10.3.0 or later (or 11.0.0-M2 or later on the 11.0 milestones) and keep the EJB endpoint off untrusted networks.
- **[InspIRCd](https://jluethe.github.io/patch-these/digests/2027-01-02/#item-inspircd-sa-2027-01-server-command-bypass) — Act soon / Update:** Update InspIRCd servers to v4.13.0 or later. If you cannot update yet, the project advises temporarily unloading the sasl and whoisnotice modules and any third-party modules that provide server commands.
- **[MailEnable](https://jluethe.github.io/patch-these/digests/2027-01-02/#item-mailenable-smtp-scripting-rce-164079) — Monitor / Update:** If you run MailEnable, update to 10.63 or later (or the matching version 8 or 9 update). Until then, turn off SMTP inbound scripting if you use it.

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
