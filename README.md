# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 14 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-14.md) · [Structured data](data/2026-12-14.json)

Coverage: 13–14 December 2026. Updated: 14 Dec 2026 · 10:18 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [Python fastcore (untar\_dir, through 2.2.44)](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-fastcore-untar-dir-65320):** If your code or CI calls fastcore's untar\_dir on archives you do not fully trust, stop doing that or extract with your own path-checked code until a fixed release ships. Check which of your projects pull in fastcore (including through nbdev), pin the version, and watch the fastcore repository for a release. Treat this as a lead until the maintainer confirms. Source: [GitHub issue #974 on fastcore: tar slip in untar\_dir()](https://github.com/AnswerDotAI/fastcore/issues/974) · [BleepingComputer report](https://www.bleepingcomputer.com/news/security/critical-python-fastcore-flaw-unpatched-5-months-after-disclosure/).
- **Not yet verified. Independence unconfirmed. New report. [MacroView CCTV recorders and white-label versions (firmware 2017 to 2021)](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-macroview-cctv-preauth-rce):** Check whether you have CCTV recorders from MacroView or one of the brands SSD lists. Keep their web interfaces off the internet and untrusted networks, and watch for a vendor statement. Treat this as a lead until the vendor or a CERT confirms. Source: [SSD Secure Disclosure: MacroView Pre-auth RCE (December 14, 2026)](https://ssd-disclosure.com/macroview-pre-auth-rce/) · [Bluesky r/netsec post: New MacroView Pre-auth RCE](https://bsky.app/profile/r-netsec.bsky.social/post/3n4ntun5jux24).
- **Not yet verified. Independence unconfirmed. Exploitation report. [Pods plugin for WordPress (3.3.9 and earlier, per MBSD)](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-wp-pods-19598):** If any of your WordPress sites use the Pods plugin, check the installed version and confirm it is current against the plugin's official release notes. Review the site's administrator accounts and recent password or email changes for accounts you did not expect. Source: [MBSD-SOC detection trends for November 2026 (Japanese)](https://www.mbsd.jp/research/20261215/202611-mbsd-soc/) · [MBSD post on X announcing the report](https://x.com/mbsdnews/status/2132672669242048803).
- **Not yet verified. Independence unconfirmed. New report. [gVisor, PostgreSQL and other cloud components (ZeroDay.Cloud 2026 zero-days)](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-zeroday-cloud-2026-12-zero-days):** No patch to apply yet. If you run gVisor or PostgreSQL, keep PostgreSQL (port 5432) off untrusted networks, restrict who can reach it, and watch the vendors' security announcements for fixed releases and CVE ids over the coming weeks. Treat this as a lead until the vendors publish advisories. Source: [Wiz blog: ZeroDay.Cloud 2026 results](https://www.wiz.io/blog/zeroday-cloud-2026-hacking-competition-results) · [X post on the ZeroDay.Cloud results](https://x.com/threadlinqs/status/2132556772606947330).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [Apple iOS 27.0.1 to 27.2.1 (Terminus kernel exploit)](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-ios-27-terminus-kernel-rw):** Check that your iPhones and iPads are on the latest iOS release Apple offers for them. Watch for an Apple security note that names this bug or confirms which release fixes it. Source: [The CyberSec Guru: Terminus and the state of iOS kernel exploitation](https://thecybersecguru.com/exploits/terminus-ios-27-kernel-exploit/) · [Mastodon post announcing the Terminus report](https://infosec.exchange/@thecybersecguru/117788839010064506).

### For everyone

- **[Mailbird Next for Windows 4.38.2 (installer and in-app update)](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-mailbird-next-4-38-2-compromise) — Act now / Update:** If you use Mailbird on Windows, update to 4.39.1 or later now and watch for its in-app security alert. Then update your antivirus and run a full scan. If the alert or the scan finds malware, change your email and other important passwords from a different, trusted device, sign out other sessions, turn on multi-factor authentication, and consider reinstalling Windows.
- **[Apple iOS, iPadOS, macOS, Safari, tvOS, watchOS and visionOS (December 14, 2026 updates)](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-apple-27-3-december-2026) — Act soon / Update:** Update your iPhone and iPad to iOS/iPadOS 27.3 (or 26.7.4 on older devices), your Mac to macOS 27.3, 26.7.4 or 15.8.4, and your Apple TV, Apple Watch and Vision Pro to 27.3. Turn on automatic updates if they are off.

### For app and server owners

- **[Popup Maker WordPress plugin (Core 1.17.1 through 1.24.0)](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-popup-maker-notice-feed-compromise) — Act now / Update:** If you run Popup Maker, update Core to 1.25.0 without opening wp-admin: use your hosting control panel or WP-CLI, or deactivate the plugin outside wp-admin. Then clear the cached plugin notice and check for hidden administrators and unknown plugins from outside wp-admin. If you find any, treat the site as compromised: remove them, rotate WordPress and hosting credentials, and regenerate the authentication keys and salts.
- **[F5 AI Guardrails and AI Red Team](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-f5-ai-guardrails-ssrf-144435) — Act soon / Update:** Upgrade F5 AI Guardrails and AI Red Team to 10.160.5.1 or later. Until then, keep the web interface off untrusted networks, limit and review administrator accounts, and confirm the private-URL workflow setting is disabled. Check for unexpected internal requests from the appliance and follow CISA's forensic triage guidance if you ran an affected version.
- **[Grafana (OSS and Enterprise)](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-grafana-signup-88965) — Act soon / Update:** Update Grafana to a fixed version for your branch (12.4.17, 13.0.15, 13.1.12, 13.2.8, 13.3.3 or 13.4.0). If you cannot update yet, turn user signup off and review pending organization invitations and recently created accounts.
- **[OpenVPN 2 (community edition)](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-openvpn-udp-preauth-dos-142094) — Act soon / Update:** Update OpenVPN to 2.7.10. Distribution packages may lag: check your distribution's fix status. Until you can update, use TCP or a point-to-point setup with --remote where possible, and make sure your service restarts automatically.
- **[Question2Answer (Q2A)](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-question2answer-reset-151064) — Act soon / Mitigate:** If you run Question2Answer, check the project's issue #1019 and releases for a fix, and update when one appears. Meanwhile consider disabling notification and unsubscribe emails, make administrators change passwords and review recent logins and email changes.
- **[Hestia Control Panel (HestiaCP)](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-hestiacp-restic-root-137009) — Act soon / Update:** Update HestiaCP to 1.9.8 or later. Until then, limit panel accounts to people you trust and review recent restore-schedule activity and unexpected root-owned processes or files.
- **[Node.js 22.x, 24.x and 26.x](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-nodejs-dec-2026-security-releases) — Act soon / Update:** Update Node.js to 22.24.0, 24.24.0 or 26.15.0 (or later in your line) and restart every service and container image that bundles Node.js. Move off end-of-life lines. Check the exposure of your own code: HTTP/2 servers that use file responses, servers that authenticate TLS clients by certificate, and code that parses untrusted PEM keys.
- **[Progress ShareFile Storage Zones Controller](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-sharefile-szc-wopi-133833) — Act soon / Update:** Find every customer-managed Storage Zones Controller and upgrade 6.x installs to 6.1.0 or later and 5.x installs to 5.12.8 or later. Until then, restrict internet access to the controller and to unused connector endpoints. After patching, review the web root and copy-job logs for files you did not put there.
- **[Trellix HX Console (Endpoint Security) 10.0.5 and earlier](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-trellix-hx-console-13403) — Act soon / Mitigate:** Find your Trellix HX Console servers and check their version. Make sure the console is not reachable from the internet or untrusted networks, and read Trellix knowledge base article 000015975 for the fix or workaround that applies to you.
- **[@convex-dev/auth v1 (npm, Convex Auth library)](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-convex-auth-v1-0-0-99) — Act soon / Update:** Update @convex-dev/auth to 0.0.99 or later and redeploy, including if you already moved to 0.0.98 for the December 11 advisory. Then check function-call volume for an unusual spike in auth:signIn calls.
- **[Payara Server (Enterprise and Community)](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-payara-server-144879) — Act soon / Update:** Update Payara Server to 7.5.0, 6.43.0, 5.92.0 or 4.1.2.191.60 (Community: 7.2026.12 or later). Until then, keep the Administration Console off untrusted networks and limit who can sign in to it.
- **[Anti-Malware Security and Brute-Force Firewall WordPress plugin](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-wp-anti-malware-103698) — Act soon / Update:** Update the Anti-Malware Security and Brute-Force Firewall plugin to 4.23.91 or later. If the site ever quarantined malicious files, check that they are still quarantined or deleted after updating.
- **[ecdsa Rust crate 0.17.0 (P-521 prehash signing)](https://jluethe.github.io/patch-these/digests/2026-12-14/#item-rust-ecdsa-p521-rustsec-2026-0675) — Monitor / Update:** If your Rust project uses the ecdsa crate 0.17.0 with P-521, update to 0.17.1 or later (cargo update -p ecdsa). Treat P-521 keys that signed prehashed messages with an affected version as possibly exposed and plan to rotate them.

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
