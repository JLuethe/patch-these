# patch-these

A plain-English security briefing, updated every 4 hours from 6 AM to 10 PM Pacific. It looks for new issues on X, Bluesky and Mastodon, publishes unconfirmed leads as early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 29 November 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-11-29.md) · [Structured data](data/2026-11-29.json)

Coverage: 28–29 November 2026. Updated: 29 Nov 2026 · 9:56 PM PST.

### Early signals: not yet verified

- **Not yet verified. [ToolJet](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-tooljet-137964):** Check whether you run a self-hosted ToolJet instance with SSO or CI/CD integration enabled, and watch ToolJet's GitHub security advisories and release notes to confirm fixed versions. Source: [Discussed on X](https://x.com/ThreatAft/status/2127231165518221594) · [Discussed on Bluesky](https://bsky.app/profile/threataft.bsky.social/post/3n3ipbgoths2e).
- **Not yet verified. [RabbitMQ](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-rabbitmq-oauth2-auth-bypass):** Check whether you run RabbitMQ with OAuth2 authentication or an exposed management interface, and watch RabbitMQ's security advisories and 4.4.1 release notes. Source: [Discussed on X](https://x.com/Daily_CyberSec/status/2127236129137070423) · [Discussed on Bluesky](https://bsky.app/profile/securityonline.bsky.social/post/3n3iqhesldy2m).
- **Not yet verified. [Cacti](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-cacti-ghsa-5x85):** Check whether you run Cacti, limit who holds user accounts and keep guest access off, and watch the Cacti GitHub advisory and releases for 1.2.32. Source: [Discussed on X](https://x.com/mspbrief/status/2127198430044811495) · [Discussed on X](https://x.com/OfficialAbijita/status/2127235320290668920).
- **Not yet verified. [D-Link R18 router](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-dlink-r18-138361):** Check whether you use a D-Link R18 router; keep its web management off the internet and watch D-Link's support site for a firmware update or end-of-life notice. Source: [Discussed on Bluesky](https://bsky.app/profile/cve.skyfleet.blue/post/ccigaolnb5aht) · [Discussed on Bluesky](https://bsky.app/profile/cve.skyfleet.blue/post/5rbaupyulza4y).
- **Not yet verified. [Apache HTTP Server (mod\_http2)](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-apache-httpd-mod-http2-119618):** Check whether your Apache httpd servers have HTTP/2 (h2 or h2c) enabled and confirm the fixed release in the Apache httpd security page before changing anything. Source: [Discussed on Bluesky](https://bsky.app/profile/errorbudget.bsky.social/post/3n3if76wvy72c) · [Discussed on X](https://x.com/iototsecnews/status/2127203840097427833).
- **Not yet verified. [F5 BIG-IP APM](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-f5-bigip-apm-123637):** Check whether you run BIG-IP with APM access policies reachable from untrusted networks, and read F5's advisory for CVE-2026-123637 for affected versions. Source: [Discussed on Bluesky](https://bsky.app/profile/errorbudget.bsky.social/post/3n3iiuqgjow2i) · [Discussed on Mastodon](https://infosec.exchange/@errorbudget/117702620077520093).
- **Not yet verified. [Umami analytics](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-umami-138445):** Check whether you self-host Umami 3.5.0 or earlier; review who holds share links or accounts and watch Umami's GitHub releases for a fix. Source: [Discussed on Bluesky](https://bsky.app/profile/offseq.bsky.social/post/3n3iggtr6gw2q) · [Discussed on X](https://x.com/Tink2hack/status/2127212483710517495).
- **Not yet verified. [D-Link DMS-3130 / DXS-3130 switches and R95 router](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-dlink-dms-3130-r95):** Check whether you use a D-Link DMS-3130, DXS-3130 or R95; keep their web management off the internet and watch D-Link's support site for firmware updates. Source: [Discussed on Bluesky](https://bsky.app/profile/offseq.bsky.social/post/3n3ilhqbybz23) · [Discussed on Bluesky](https://bsky.app/profile/stackflag.bsky.social/post/3n3ilyntyu72p).
- **Not yet verified. [Copeland/Dixell XWEB EVO and XWEB Pro](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-copeland-xweb-124002):** Check whether you run Copeland/Dixell XWEB EVO or XWEB Pro controllers and whether they are reachable from untrusted networks; review Copeland's security advisories for fixed versions. Source: [Discussed on X](https://x.com/everycve/status/2127153781125038457) · [Discussed on X](https://x.com/TheHackerWire/status/2127100282270081207).
- **Not yet verified. [Tenda AC10U router](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-tenda-ac10u-138090):** Check whether you use a Tenda AC10U router; make sure its web management is not exposed to the internet and watch Tenda's support site for firmware updates. Source: [Discussed on X](https://x.com/vuldb/status/2127144624737411537) · [CISA KEV catalog feed, catalogVersion 2026.11.27](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. [Linux KVM on AMD hosts (nested virtualization)](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-kvm-amd-nested-99312):** If you run KVM hosts on AMD CPUs, check whether nested virtualization is enabled for untrusted guests and watch your distribution's kernel advisories for this CVE. Source: [Discussed on X](https://x.com/sjandfun/status/2127130501899239893) · [CISA KEV catalog feed, catalogVersion 2026.11.27](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. [VMware ESX](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-vmware-esx-123910):** Check which ESX hosts you run and whether their management interfaces are reachable from untrusted networks; confirm fixed builds and the workaround in the Broadcom advisory. Source: [Discussed on Bluesky](https://bsky.app/profile/errorbudget.bsky.social/post/3n3glflbczx2f) · [Discussed on Mastodon](https://infosec.exchange/@errorbudget/117698294247804029).
- **Not yet verified. [Microsoft Windows (CLFS driver)](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-windows-clfs-signdrop):** Check for a Microsoft advisory on SignDrop or the CLFS driver, and keep CLFS security mitigations turned on in the meantime. Source: [Discussed on Bluesky](https://bsky.app/profile/hermes71.bsky.social/post/3n3gkbau6x42i) · [Discussed on X](https://x.com/NoBSTech42/status/2123915012079067364).
- **Not yet verified. [magic-api (ssssssss-team)](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-magic-api-138105):** Check whether you run magic-api and whether its web management interface is reachable from untrusted networks; restrict access to it until the project publishes a fix. Source: [Discussed on X](https://x.com/ProferoSec/status/2126967904461824206) · [Discussed on X](https://x.com/_TK_YM_/status/2126991297936343513).
- **Not yet verified. Single source. [Zammad (self-hosted helpdesk)](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-zammad-divd-zero-day):** Check whether you run a self-hosted Zammad instance reachable from the internet; watch for a Zammad security advisory and the DIVD statement. Source: [Discussed on Bluesky](https://bsky.app/profile/smtpedia.bsky.social/post/3n3guan4rsb2w).
- **Not yet verified. [kcp (Kubernetes control plane)](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-kcp-61682):** Check whether you run kcp with untrusted tenants; review the kcp GitHub advisory and restrict tenant access until a fix is confirmed. Source: [Discussed on Mastodon](https://mastodon.social/@hugovalters/117699497299427318) · [Discussed on Bluesky](https://bsky.app/profile/hugovalters.bsky.social/post/3n3h4imggwc2s).
- **Not yet verified. [Tenda AC6 router](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-tenda-ac6-138354):** Check whether you use a Tenda AC6 router; keep its web management off the internet and watch Tenda's site for a firmware update. Source: [Discussed on Bluesky](https://bsky.app/profile/cve.skyfleet.blue/post/g5ed4gbwkpect) · [Discussed on Bluesky](https://bsky.app/profile/cvesentinel.bsky.social/post/2gimnzepbwdg7).
- **Not yet verified. [Sparkle update framework (macOS apps)](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-sparkle-137938):** If you ship a Mac app that uses Sparkle, check the Sparkle project's releases for a fix for CVE-2026-137938; Mac users should keep apps updated. Source: [Discussed on X](https://x.com/HashgraphOnline/status/2127218556899397876) · [CISA KEV catalog feed, catalogVersion 2026.11.27](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. [Databasement](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-databasement-138223):** Check whether you self-host Databasement and review the project's release notes and advisory for this CVE. Source: [Discussed on X](https://x.com/everycve/status/2127153702658060488) · [Discussed on X](https://x.com/fc_vulns/status/2127100555507970306).
- **Not yet verified. [ComputerUseAgent AutoCua](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-autocua-138286):** Check whether you run AutoCua with its Telegram remote control enabled and review the project's advisory for this CVE. Source: [Discussed on X](https://x.com/cvedotnew/status/2127136838741868918) · [Discussed on X](https://x.com/kkaasolutions/status/2127126779462611320).
- **Not yet verified. Single source. [Hugging Face models](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-huggingface-malicious-models-1129):** Check whether your pipelines pulled new or unfamiliar Hugging Face models this weekend and avoid loading untrusted pickle-based model files. Source: [Discussed on X](https://x.com/attrc/status/2127137896079532423).
- **Not yet verified. Single source. [ntfs-3g](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-ntfs-3g-2026-11-23):** Check whether ntfs-3g is installed setuid root on your Linux systems and watch your distribution's security advisories for the ntfs-3g update. Source: [Discussed on X](https://x.com/InfiShark/status/2127148800854650990).
- **Not yet verified. [Apache Airflow providers](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-airflow-providers-120353):** Check which Airflow provider packages you run and confirm the fixed versions in the Apache Airflow security advisory. Source: [Discussed on X](https://x.com/UpwindMDR/status/2126963984725143725) · [Discussed on X](https://x.com/_TK_YM_/status/2127013600439230825).
- **Not yet verified. [D-Link R15, R95 and DIR-629 routers](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-dlink-routers-138165):** Check whether you use one of these D-Link models, keep its admin interface off the internet, and look for a D-Link support notice or a replacement if the model is no longer supported. Source: [Discussed on Bluesky](https://bsky.app/profile/fc-vulns.bsky.social/post/3n3gqsjr4uc2u) · [Discussed on Bluesky](https://bsky.app/profile/offseq.bsky.social/post/3n3gz6ekjkj2p).
- **Not yet verified. [D-Link DIR-X1860Z and DSL-2640B routers](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-dlink-dir-x1860z-dsl-2640b):** Check whether you use a D-Link DIR-X1860Z or DSL-2640B, keep its admin and telnet access off the internet, and look for a D-Link support notice. Source: [Discussed on Bluesky](https://bsky.app/profile/stackflag.bsky.social/post/3n3hh4fjmdh22) · [Discussed on Bluesky](https://bsky.app/profile/stackflag.bsky.social/post/3n3hjvs3zid2o).
- **Not yet verified. [Tenda FH1201 and W12 routers](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-tenda-fh1201-w12-auth):** Check whether you use a Tenda FH1201 or W12, keep its web management off the internet, and look for a Tenda firmware notice. Source: [Discussed on Bluesky](https://bsky.app/profile/stackflag.bsky.social/post/3n3hgkmathk2o) · [Discussed on Bluesky](https://bsky.app/profile/aiuto-ch.bsky.social/post/3n3hgmk6c2ykh).
- **Not yet verified. [Citrix NetScaler Console](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-netscaler-console-120869):** Check whether you run NetScaler Console, restrict who can reach its management interface, and read Citrix's security bulletin for the fixed build. Source: [Discussed on Mastodon](https://infosec.exchange/@errorbudget/117700096953637136) · [Discussed on Bluesky](https://bsky.app/profile/errorbudget.bsky.social/post/3n3hezeaiin2o).
- **Not yet verified. [tensorlake npm package](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-tensorlake-npm-0-5-144):** Check whether any project, CI runner or developer machine installed tensorlake 0.5.144, and watch for a maintainer or npm advisory before rotating tokens in a different order than it recommends. Source: [Discussed on X](https://x.com/infrastack_ai/status/2127070713152725298) · [Discussed on X](https://x.com/infrastack_ai/status/2127070371857994174).

### For everyone

No items for this audience in this edition.

### For app and server owners

- **[SAP NetWeaver Enterprise Portal](https://jluethe.github.io/patch-these/digests/2026-11-29/#item-sap-netweaver-portal-42884) — Act now / Update:** Apply SAP Security Note 3660969 (or a later support package that includes it) to NetWeaver Enterprise Portal 7.50 now, and keep the portal off the open internet until it is in.

<!-- END GENERATED EDITION -->

## How publication works

Each edition has one editable source: `data/YYYY-MM-DD.json`. JSON Schema and semantic validation check dates, evidence references, CVEs, priorities, and the relationship between fixes and vulnerabilities. The builder generates HTML, Markdown, the README edition block, structured downloads, and three Atom feeds from those same records.

The site is plain static HTML, CSS, and a small local script for optional filters. All briefing content and source links work without JavaScript. Saved products stay in the reader's browser; there are no accounts, analytics, or installation scans.

Editions are updated in place through the day, at 6 AM, 10 AM, 2 PM, 6 PM and 10 PM Pacific, with a corrections log. Official sources arrive through a feed cache refreshed about every 30 minutes. A person still prepares the edition JSON; [CONTRIBUTING.md](CONTRIBUTING.md) defines that contract. The repository provides validation and publishing, plus a weekly link check. A link responding successfully does not by itself verify a claim.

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
| `/feed.xml` | All items, as Atom |
| `/feeds/everyone.xml` | End-user and shared items, as Atom |
| `/feeds/operators.xml` | Application/server and shared items, as Atom |

Corrections retain stable edition IDs and advance `updated_at`, including in feeds. Schema version 2 changes the original version 1 field shapes; consumers should check `schema_version` before reading an edition.

## Scope and licenses

Curated, not complete. Unofficial. Not professional advice. Not affiliated with CISA, FIRST, or any vendor. Verify actions against the vendor advisory. EPSS is a probability, not a certainty.

Writing and editorial data are [CC BY 4.0](LICENSE). Software in `scripts/`, `assets/`, `tests/`, and workflow/configuration code is [MIT licensed](LICENSE-CODE). Attribute patch-these and link the edition when reusing its writing or data.
