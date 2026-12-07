# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 6 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-06.md) · [Structured data](data/2026-12-06.json)

Coverage: 5–6 December 2026. Updated: 6 Dec 2026 · 10:26 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [Linux kernel (eBPF verifier)](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-linux-bpf-verifier-untrusted-pointer):** Check whether your Linux servers run a kernel that includes the upstream eBPF verifier fix, and watch your distribution, AlmaLinux and RHEL in particular, for an advisory or kernel update. Source: [Posted on X (Japanese)](https://x.com/hacker_infra/status/2129566029760410058) · [Posted on X (follow-up, says it was reported to AlmaLinux)](https://x.com/hacker_infra/status/2129573324900679961).
- **Not yet verified. Independence unconfirmed. Exploitation report. [Valve Source engine games (Team Fortress 2, Portal 2, Garry's Mod, Left 4 Dead, Counter-Strike: Source and others)](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-source-engine-rce-claims-2026-12):** If you or your kids play Source engine games such as Team Fortress 2, Portal 2, Garry's Mod or Left 4 Dead, check Valve's and the game's official news before joining community multiplayer servers, and consider staying off them until Valve comments. Keep Steam and the games updated. Source: [Discussed on Bluesky (quotes the Discord claim)](https://bsky.app/profile/eeeeeeeeee000.bsky.social/post/3n3yfevmiok2e) · [Discussed on Bluesky](https://bsky.app/profile/popittart.bsky.social/post/3n3xyrrj6ms2l).
- **Not yet verified. Independence unconfirmed. New report. [RongYuan unified keyboard driver (sold under Akko, Epomaker, MonsGeek, AJAZZ and other brands)](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-rongyuan-keyboard-driver-web-macro-injection):** Check whether a RongYuan-based keyboard driver (Akko, Epomaker, MonsGeek, AJAZZ and similar) runs in your system tray; if it does, quit it after setting up the keyboard, turn off its auto-start, and review stored macros for anything you did not create. Keep your browser's local network access setting on Ask or Block, and watch for a driver update from your keyboard brand. Source: [Netsec101: RongYuan keyboard driver lets web pages rewrite macros, researcher says (December 6, 2026)](https://netsec101.com/2026/12/06/rongyuan-keyboard-driver-cswsh-macro-injection/) · [Discussed on X](https://x.com/Netsec101Com/status/2129483619840451044).
- **Not yet verified. Independence unconfirmed. Exploitation report. [iPhone and Android: UltraMob spyware ("MySupport" app, "Smart Scan" APK)](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-ultramob-ios-spyware-2026-12):** Check that your iPhone runs the latest iOS release and that an app called MySupport is not installed. On Android, check for an app called Smart Scan and never turn off Google Play Protect or sideload an app because a support page tells you to. Source: [The Hacker News: Commercial iPhone spyware UltraMob went undetected on Apple's App Store for six months (December 5, 2026)](https://thehackernews.com/2026/12/commercial-iphone-spyware-ultramob-went.html) · [Discussed on X](https://x.com/pbssubhash/status/2129481948364185991).
- **Not yet verified. Independence unconfirmed. New report. [Zoom desktop and mobile clients (ZLT video codec)](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-zoom-zlt-codec-unpatched):** Keep Zoom set to update automatically and install the next Zoom update as soon as it appears. Watch Zoom's security bulletin for a fix. Source: [MrBruh: Finding a zero-day RCE in Zoom's custom video codec](https://mrbruh.com/zoom/) · [Posted on Bluesky](https://bsky.app/profile/cybersecurity.page/post/3n3zhrwa2i42u).
- **Not yet verified. Independence unconfirmed. Exploitation report. [NVIDIA GPU drivers on shared container and GPU cloud hosts](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-nhn-cloud-nvidia-gpu-driver-2026-12):** If you run GPU containers for other people or untrusted workloads, install NVIDIA's latest GPU driver and container toolkit security updates, and check NVIDIA's security bulletins for a matching fix. Check network logs for contact with the two addresses NHN Cloud published, 84.32.70.155 and 66.165.226.43. Source: [The Kyunghyang Shinmun: NHN Cloud's Gwangju data center hacked](https://www.khan.co.kr/en/article/202612070906007) · [Posted on X](https://x.com/moftahlmabry/status/2129816676430643395).

### For everyone

- **[BN254 elliptic curve (Tornado Cash, RAILGUN, Privacy Pools and other SNARK-based systems)](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-bn254-curve-warning) — Act soon / Mitigate:** If you have Tornado Cash deposits, withdraw them calmly over the coming weeks to a wallet you control, and never give your note to anyone; if you run a rollup, bridge or app that verifies BN254 proofs, review your exposure now.
- **[TeamViewer Full Client, Host and Portable](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-teamviewer-tv-2026-1015) — Act soon / Update:** Update TeamViewer to 15.84 or later on every computer that has it installed, including unattended Host installs. If you are on a legacy branch, install the fixed legacy build listed in the bulletin. Until then, only connect to devices you trust.
- **[MediaTek-powered phones and devices (modem)](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-mediatek-modem-2026-12) — Act soon / Update:** Install your phone or tablet's latest security update, and check that the security patch level reaches December 2026 once your maker ships it. If your device no longer gets updates, plan to replace it.

### For app and server owners

- **[Microsoft Exchange Server Subscription Edition](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-exchange-se-145693) — Act now / Mitigate:** Make sure the Exchange Emergency Mitigation (EM) Service is enabled on Exchange SE servers running the June 2026 update or later, and confirm the mitigation is applied with the Exchange Health Checker. If you can't use the EM Service, apply the mitigation manually with Microsoft's Exchange on-premises Mitigation Tool (EOMT), as Microsoft's advisory describes. Have users stop opening Outlook on the web in Internet Explorer or Edge IE mode, which the mitigation does not protect. Install the permanent update when Microsoft releases it.
- **[Kubio AI Page Builder and other ExtendThemes WordPress plugins](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-extendthemes-kubio-supply-chain) — Act now / Check applicability:** If you run Kubio or another ExtendThemes plugin, check now for administrator accounts you do not recognize (including in the database, since one is hidden), the wp-object-cache-ext plugin folder and unexpected must-use plugins; block or deactivate the plugin until a fixed version can be downloaded.
- **[Shibboleth Service Provider (OpenSAML C++ library)](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-shibboleth-sp-opensaml) — Act soon / Update:** If you run the Shibboleth Service Provider, update the OpenSAML C++ library to 3.3.2 or later (on Windows, Service Provider 3.6.1 or later) and restart shibd; if you cannot patch yet, disable or block inbound ECP as the Shibboleth wiki describes.
- **[pnpm package manager (v12)](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-pnpm) — Act soon / Update:** If you use pnpm 12 with enable-global-virtual-store turned on, update pnpm to 12.10.0 or a later 12.x release (12.26.0 is current) on developer machines and CI runners.
- **[FireBox popup builder plugin for WordPress](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-firebox-wp-142640) — Act soon / Update:** If your WordPress site uses FireBox, update it to 3.1.18 or later, then check for administrator accounts or changes you do not recognize.
- **[BN254 elliptic curve (Tornado Cash, RAILGUN, Privacy Pools and other SNARK-based systems)](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-bn254-curve-warning) — Act soon / Mitigate:** If you have Tornado Cash deposits, withdraw them calmly over the coming weeks to a wallet you control, and never give your note to anyone; if you run a rollup, bridge or app that verifies BN254 proofs, review your exposure now.
- **[WooCommerce Multilingual &amp; Multicurrency plugin for WordPress](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-woocommerce-multilingual-141060) — Act soon / Update:** If your WordPress store uses WooCommerce Multilingual &amp; Multicurrency, update it to 5.9.2 or later now.
- **[undici (Node.js HTTP client)](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-undici-141996-141997) — Act soon / Update:** Update undici in your Node.js services and lockfiles to 6.29.2, 7.30.4 or 8.14.1 or later. If you use the redirect interceptor with a TLS servername and cannot update yet, follow the record's workaround: compose the dns interceptor inside the redirect interceptor, or follow redirects in your own code. If you use EnvHttpProxyAgent and cannot update yet, pass the same TLS options as both requestTls and connect.
- **[TeamViewer Full Client, Host and Portable](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-teamviewer-tv-2026-1015) — Act soon / Update:** Update TeamViewer to 15.84 or later on every computer that has it installed, including unattended Host installs. If you are on a legacy branch, install the fixed legacy build listed in the bulletin. Until then, only connect to devices you trust.
- **[GitHub Enterprise Server](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-github-enterprise-server-135458) — Act soon / Update:** Upgrade GitHub Enterprise Server to 3.19.18, 3.20.14, 3.21.12, 3.22.7 or 3.23. Until you can, limit who has accounts on the appliance and restrict network access to it.
- **[Genians Genian ZTNA](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-genian-ztna-103639) — Act soon / Update:** Update Genian ZTNA to the fixed revision for your release: 6.0.26 LTS Revision 151669, 6.0.35 LTS Revision 151668, 6.0.47 Revision 151667, 6.0.48 Stable Revision 151665 or 6.0.49 Revision 151664. Until you can, keep its administrator and CWP interfaces off the internet.
- **[Apache Submarine](https://jluethe.github.io/patch-these/digests/2026-12-06/#item-apache-submarine-129817) — Monitor / Replace:** If you still run Apache Submarine, move to a supported alternative. Until then, allow only trusted users and networks to reach it.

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
