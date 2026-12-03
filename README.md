# patch-these

An early-warning security briefing in plain English, updated every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads right away as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 2 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-02.md) · [Structured data](data/2026-12-02.json)

Coverage: 1–2 December 2026. Updated: 2 Dec 2026 · 9:56 PM PST.

### Early signals: not yet verified

- **Not yet verified. [Dolibarr ERP CRM](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-dolibarr-142691):** If you run Dolibarr, check whether the public WebDAV directory is enabled and review Dolibarr's advisory for the fixed release before upgrading. Source: [Discussed on X](https://x.com/yuutanman/status/2128296991709147292) · [Discussed on Bluesky](https://bsky.app/profile/thehackerwire.bsky.social/post/3n3q5qds3gr25).
- **Not yet verified. [ARTEX Docker Hub image (unofficial)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-artex-docker-image-backdoor):** If you use ARTEX, check where your image came from and stop any container built from the unofficial Docker Hub image while you investigate. Source: [Discussed on X](https://x.com/michabbb/status/2128298003173880231) · [Discussed on Bluesky](https://bsky.app/profile/michabbb.bsky.social/post/3n3q4adcibw2d).
- **Not yet verified. [Linux kernel](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-linux-kernel-assoc-array-99567):** Check your distribution's security tracker for CVE-2026-99567 and plan kernel updates for multi-user and container hosts once a fixed package is listed. Source: [Discussed on Bluesky](https://bsky.app/profile/securityonline.bsky.social/post/3n3q3gbnaht2u) · [Discussed on Mastodon](https://infosec.exchange/@DailyCyberSecurity/117719688390289171).
- **Not yet verified. [Linux kernel SCTP (Red Hat)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-linux-sctp-53246):** Check whether any hosts load the SCTP module or run SCTP services, and review Red Hat's errata and your distribution's tracker for CVE-2026-53246 and CVE-2026-53224. Source: [Discussed on X](https://x.com/_TK_YM_/status/2128303727589359869) · [Discussed on X](https://x.com/ll685998568638/status/2128283392341160310).
- **Not yet verified. Single source. [LiteLLM proxy](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-litellm-136539):** Check whether your LiteLLM proxy deployments use pass-through endpoints, and review LiteLLM's GitHub security advisory for affected and fixed versions before upgrading. Source: [Discussed on X](https://x.com/VibeIncidents/status/2128262999777398858).
- **Not yet verified. Single source. [N-able N-central](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-n-able-n-central-18577):** If you run N-able N-central, check N-able's security advisories for CVE-2026-18577 and the fixed release, and limit internet exposure of the console until you know. Source: [Discussed on X](https://x.com/integ_sec/status/2128259177386570081).
- **Not yet verified. [Johnson Controls Frick Quantum HD](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-frick-quantum-hd-21654):** If you operate Frick Quantum HD controllers, find the CISA ICS advisory and the Johnson Controls advisory and confirm which units are affected, and make sure the controllers are not reachable from untrusted networks. Source: [Discussed on X](https://x.com/threadlinqs/status/2128273619482505309) · [Discussed on Bluesky](https://bsky.app/profile/threadlinqs.bsky.social/post/3n3pws7c4hy2a).
- **Not yet verified. Single source. [CKAN MCP Server](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-ckan-mcp-server-76812):** If you run CKAN MCP Server over HTTP, review the project's GitHub advisory and confirm the fixed version before upgrading, and keep the endpoint off untrusted networks. Source: [Discussed on X](https://x.com/superdoccimo/status/2128259436128928141).
- **Not yet verified. [ActivityPub plugin for WordPress](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-wordpress-activitypub-131965):** If your WordPress sites use the ActivityPub plugin, check the plugin's changelog and the CVE record for the affected and fixed versions. Source: [Discussed on X](https://x.com/WebsecCL/status/2128270499046187104) · [Discussed on Bluesky](https://bsky.app/profile/pulse-wp.com/post/3n3pxsuaze22f).
- **Not yet verified. [netkit telnetd (Linux distributions)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-netkit-telnetd-141380):** Check whether any host runs telnetd (inetutils or netkit) and is reachable from untrusted networks; disable it or restrict access while this is investigated, and watch your distribution's security tracker for a fixed package. Source: [Discussed on Mastodon](https://infosec.exchange/@DailyCyberSecurity/117717231226996253) · [Discussed on Bluesky](https://bsky.app/profile/infosec.skyfleet.blue/post/ddalwi27db3xx).
- **Not yet verified. Single source. [WatchGuard Fireware OS (Firebox)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-watchguard-fireware-112709):** Check whether your Firebox uses Active Directory authentication and which Fireware version it runs, and look for the WatchGuard PSIRT advisory before planning an update. Source: [Discussed on X](https://x.com/vpn_replacement/status/2128150049284649092).
- **Not yet verified. [CodeIgniter4](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-codeigniter4-142150):** Check which CodeIgniter4 version your applications use and whether they use named bind placeholders, and review the project's GitHub security advisory before upgrading. Source: [Discussed on X](https://x.com/JeffLiford/status/2128156838877151426) · [Discussed on X](https://x.com/EnclaveRadar/status/2128155145884053567).
- **Not yet verified. [Electrum-LTC (Litecoin light wallet)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-electrum-ltc-fee-bump):** Check whether you use Electrum-LTC and which version; until the Litecoin Foundation names a fixed release, do not bump or cancel suspicious pending transactions and verify the full recipient address before signing. Source: [The Crypto Times: Litecoin Foundation warns Electrum-LTC users of active exploit](https://www.cryptotimes.io/2026/12/02/litecoin-foundation-warns-electrum-ltc-users-of-active-exploit-stealing-ltc-through-fee-bumps/) · [Discussed on X](https://x.com/News_crypto/status/2128078665879560637).
- **Not yet verified. [Redis Open Source (cluster mode)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-redis-cluster-bus-uaf):** Check whether you run Redis in cluster mode and whether the cluster bus port is reachable from anything other than cluster peers; restrict it with firewall rules while this is investigated. Source: [Discussed on X](https://x.com/2logics/status/2128122408536064003) · [Discussed on X](https://x.com/zerodaywire/status/2128113061101760858).
- **Not yet verified. [Docker MCP Gateway](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-docker-mcp-gateway-76092):** Check whether you run Docker MCP Gateway in container mode with its HTTP endpoints reachable from other hosts; restrict network access to it and watch Docker's GitHub security advisory for confirmed fixed versions. Source: [Discussed on Bluesky](https://bsky.app/profile/aisecguru.bsky.social/post/3n3p5qiiom72v) · [Discussed on X](https://x.com/EnclaveRadar/status/2128175526921601513).
- **Not yet verified. [vBulletin (self-hosted)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-vbulletin-137330):** Check whether you run a self-hosted vBulletin forum and which version and patch level it is on; watch vBulletin's security announcement and apply its patch level once confirmed. Source: [Discussed on X](https://x.com/PrecursorUK/status/2128183181824201016) · [Discussed on Bluesky](https://bsky.app/profile/stackflag.bsky.social/post/3n3pd4vrhyt2j).
- **Not yet verified. [WatchGuard Endpoint Security (Windows)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-watchguard-endpoint-138716):** Check whether your Windows endpoints run WatchGuard Endpoint Security and which build they are on; confirm the fixed build in WatchGuard's PSIRT advisories before rolling out an update. Source: [Discussed on X](https://x.com/vulnipulse/status/2128170831503401268) · [Discussed on Bluesky](https://bsky.app/profile/exploitpulse.bsky.social/post/3n3p7rbsfcf2b).
- **Not yet verified. Single source. [funcdesc (PyPI package)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-pypi-funcdesc):** Check whether funcdesc appears in your Python environments, lockfiles or CI images; if it does, treat the host as possibly exposed and watch for a PyPI or maintainer notice naming the bad versions. Source: [Discussed on X](https://x.com/infrastack_ai/status/2128157541465244139).
- **Not yet verified. [Veeam Service Provider Console](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-veeam-vspc-58072):** Check whether you run Veeam Service Provider Console and which build it is on; confirm Veeam's fixed build and the Cyber Centre report before relying on the version in posts. Source: [Discussed on X](https://x.com/PrecursorUK/status/2128200141270040758) · [CISA KEV catalog feed, catalogVersion 2026.11.30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. [JetBrains TeamCity On-Premises](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-teamcity-136858):** Check whether you run TeamCity On-Premises and which version; read JetBrains' security bulletin and plan the update or security patch plugin it names. Source: [Discussed on X](https://x.com/teamcity/status/2128211885329932378) · [Discussed on X](https://x.com/DarkWebInformer/status/2128196956438790543).
- **Not yet verified. [Fortra GoAnywhere MFT](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-goanywhere-mft-18543):** Check whether you run GoAnywhere MFT and whether its admin interface or web client login is exposed to the internet; read Fortra's advisory for the fixed release before planning an update. Source: [Discussed on X](https://x.com/ParameterWatch/status/2128219035049553971) · [Discussed on X](https://x.com/JeffLiford/status/2128219418563895639).
- **Not yet verified. [Devolutions Server](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-devolutions-server-138114):** Check whether you run Devolutions Server and which version; limit who can reach its login page and read Devolutions' security advisory for the fixed release. Source: [Discussed on X](https://x.com/EnclaveRadar/status/2128243237831737805) · [Discussed on X](https://x.com/JeffLiford/status/2128247823992774971).
- **Not yet verified. Single source. [Joinly MCP server](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-joinly-mcp-142487):** If you run Joinly, check your version and review the project's advisory for the fixed release before upgrading. Source: [Discussed on Bluesky](https://bsky.app/profile/stemshop.bsky.social/post/3n3py7hlmty2k).
- **Not yet verified. Single source. [CyberPanel](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-cyberpanel-142505):** If you host sites on CyberPanel, check your version and review CyberPanel's release notes for CVE-2026-142505 before upgrading. Source: [Discussed on X](https://x.com/yuutanman/status/2128296899350495279).
- **Not yet verified. [Swoole (PHP extension)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-swoole-142096):** Check whether you use Swoole's built-in Redis server and whether it is reachable from untrusted clients, and review the Swoole release notes or advisory before upgrading. Source: [Discussed on X](https://x.com/ParameterWatch/status/2128128423969391038) · [Discussed on Bluesky](https://bsky.app/profile/thehackerwire.bsky.social/post/3n3owg5uy7i2o).
- **Not yet verified. Single source. [Docker Desktop](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-docker-desktop-133304):** Check which Docker Desktop version you run and look for Docker's release notes or security announcement for CVE-2026-133304 before acting. Source: [Discussed on X](https://x.com/ll685998568638/status/2128152935209259136).
- **Not yet verified. [Linux kernel SMB client (cifs.upcall / cifs.spnego, "CIFSwitch")](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-linux-cifs-spnego-cifswitch):** Check whether your Linux hosts have cifs-utils installed and whether your distribution's current kernel includes the fix for CVE-2026-46243; watch your distribution's advisory. Source: [Discussed on X](https://x.com/kl_secservices/status/2128055704304947293) · [NVD: CVE-2026-46243](https://nvd.nist.gov/vuln/detail/CVE-2026-46243).
- **Not yet verified. [NVIDIA GPU Display Driver (open kernel module Resource Server)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-nvidia-gpu-driver-47597):** Check which NVIDIA driver branches your GPU hosts and container nodes run and compare them with NVIDIA's security bulletin for CVE-2026-47597. Source: [Discussed on X](https://x.com/HardwareBusters/status/2128065286972772669) · [NVD: CVE-2026-47597](https://nvd.nist.gov/vuln/detail/CVE-2026-47597).
- **Not yet verified. [Listdom business directory plugin for WordPress](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-listdom-126756):** If you run Listdom, check your version and the plugin's changelog for a fix for CVE-2026-126756; until one is confirmed, consider disabling guest registration and front-end image uploads or deactivating the plugin. Source: [Discussed on X](https://x.com/exploitgrid/status/2128119010235679009) · [Discussed on X](https://x.com/kkaasolutions/status/2128111269651616022).
- **Not yet verified. [Linux kernel (NVMe over RDMA target, nvmet-rdma)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-linux-nvmet-rdma-99858):** Check whether any host exports storage as an NVMe over Fabrics RDMA target; if so, watch your distribution's kernel advisories for a fixed package. Source: [Discussed on X](https://x.com/TheHackerWire/status/2128194990820262336) · [CISA KEV catalog feed, catalogVersion 2026.11.30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. [Ping Identity PingIDM](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-pingidm-80325):** Check whether you run PingIDM and whether it was upgraded rather than freshly installed; read Ping Identity's advisory for the configuration change it calls for. Source: [Discussed on X](https://x.com/JeffLiford/status/2128247808926884122) · [CISA KEV catalog feed, catalogVersion 2026.11.30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. [Zimbra Collaboration Suite](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-zimbra-rapid7-93627):** Check whether you run Zimbra Collaboration Suite and which version; read Rapid7's write-up and Zimbra's security center for which of the nine flaws are fixed. Source: [Discussed on Bluesky](https://bsky.app/profile/cyfar.ca/post/3n3pklpg3bs2h) · [Discussed on X](https://x.com/_TK_YM_/status/2128243194576171064).

### For everyone

No items for this audience in this edition.

### For app and server owners

- **[Laravel framework (laravel/framework)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-laravel-framework) — Act soon / Update:** Update laravel/framework to 13.38.0 or later on 13.x, or 12.74.0 or later on 12.x; apps on older major versions should move to a fixed 12.x or 13.x release.
- **[TastyIgniter PayRegister extension (Stripe payments)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-tastyigniter-payregister) — Act soon / Mitigate:** If your TastyIgniter store takes Stripe payments, set the Stripe webhook secret for both test and live modes so webhook signatures are verified, and check recent paid orders against your Stripe dashboard.
- **[Atlassian Jira Software Data Center](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-jira-software-data-center) — Act soon / Update:** Upgrade Jira Software Data Center 11.3.12 to 11.3.13 or later and 10.3.26 to 10.3.27 or later; Atlassian recommends moving to the latest release.
- **[Spring Boot (Actuator and web security)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-spring-boot) — Act soon / Update:** Upgrade Spring Boot to 4.1.3 or later (or 4.0.10 or later on the 4.0 line); 3.5, 3.4 and 2.7 fixes are Enterprise Support releases.
- **[Spring AI (Redis semantic cache)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-spring-ai) — Act soon / Update:** Upgrade Spring AI to 2.0.3 or later and define a SemanticCacheScopeResolver that takes the scope from the authenticated user or tenant.
- **[Wren:AM (Wren Security access management)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-wren-am-142005) — Act soon / Update:** Upgrade Wren:AM to 15.3.1 or later. Until you can, block the legacy JATO pages (/ui/ and the legacy admin console paths) at your reverse proxy or WAF.
- **[Django (web framework, including GeoDjango)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-django-2026-12-02) — Act soon / Update:** Upgrade Django to 6.1.4 or later, 6.0.11 or later, or 5.2.20 or later on your branch, then clear any caches built by Django's cache middleware or cache\_page().
- **[Synology MailPlus Server](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-synology-mailplus-server) — Act soon / Update:** Update MailPlus Server to 4.0.1-31663 or later on DSM 7.3, or 4.0.1-21663 or later on DSM 7.2.1 and 7.2.2. Synology lists no mitigation, so update before relying on network restrictions.
- **[IBM Db2 Mirror for i](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-ibm-db2-mirror-for-i) — Act soon / Update:** Apply the IBM PTF for your release: SJ11954 on IBM i 7.6, SJ11955 on 7.5, or SJ11956 on 7.4.
- **[IBM Aspera HTTP Gateway](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-ibm-aspera-http-gateway) — Act soon / Update:** Upgrade IBM Aspera HTTP Gateway to 2.3.6 or later.
- **[Spring LDAP (spring-ldap-test embedded LDAP server)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-spring-ldap-test) — Monitor / Update:** Upgrade spring-ldap-test to 4.1.3 or later (or 4.0.7 or later), and keep embedded test LDAP ports off shared or untrusted networks.
- **[MikroTik RouterOS (outbound SSH client)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-mikrotik-routeros) — Monitor / Update:** Upgrade RouterOS to 7.25 or later, and until then avoid scripts or admins using /system ssh or ssh-exec from the router with password logins.
- **[Rapid7 Velociraptor (DFIR server)](https://jluethe.github.io/patch-these/digests/2026-12-02/#item-velociraptor-130319) — Monitor / Update:** Upgrade Velociraptor servers to 0.77.4 or later, and review which accounts hold the investigator role until you do.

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
