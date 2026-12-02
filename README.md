# patch-these

An early-warning security briefing in plain English, updated every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads right away as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 1 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-01.md) · [Structured data](data/2026-12-01.json)

Coverage: 30 November 2026 – 1 December 2026. Updated: 1 Dec 2026 · 10:00 PM PST.

### Early signals: not yet verified

- **Not yet verified. [HPE Networking Central On-Premises](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-hpe-central-on-prem-137285):** Check whether you run HPE Networking Central On-Premises; keep its management interfaces off untrusted networks and read HPE's security bulletin for fixed versions. Source: [Discussed on X](https://x.com/PrecursorUK/status/2127883647235567762) · [Discussed on X](https://x.com/EnclaveRadar/status/2127883181596512604).
- **Not yet verified. [ABB Ability Edgenius Gateway and Server](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-abb-edgenius-18377):** Check whether you run ABB Ability Edgenius Gateway or Server; keep it off untrusted networks and read ABB's advisory for fixed versions. Source: [Discussed on X](https://x.com/cvedotnew/status/2127852039686193318) · [Discussed on X](https://x.com/JeffLiford/status/2127858561833160941).
- **Not yet verified. Single source. [Deno runtime](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-deno-sandbox-escape-deno2shell):** Check whether you rely on Deno's permission sandbox to run untrusted code; until Deno responds, add another isolation layer and watch Deno's security advisories. Source: [Discussed on Bluesky](https://bsky.app/profile/cybersecurity.page/post/3n3mvhcwc6e2w).
- **Not yet verified. Single source. [Linux distributions (local privilege escalation)](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-ikotas-linux-lpe):** Watch your Linux distribution's security announcements for a coordinated fix, and limit untrusted local accounts on shared systems in the meantime. Source: [Discussed on X](https://x.com/ikotas00/status/2127583466770309381).
- **Not yet verified. [TOTOLINK X6000R router](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-totolink-x6000r-140263):** Check whether you use a TOTOLINK X6000R router; keep its web management off the internet and watch TOTOLINK's site for a firmware update. Source: [Discussed on X](https://x.com/cvedotnow/status/2127704865040179227) · [Discussed on X](https://x.com/agentprime_io/status/2127757992414130291).
- **Not yet verified. [phpMiniAdmin](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-phpminiadmin-129715):** Check whether you run phpMiniAdmin anywhere reachable; restrict access to it and watch for a fixed release. Source: [Discussed on X](https://x.com/kkaasolutions/status/2127741581109207211) · [Discussed on X](https://x.com/darkradarcom/status/2127745328552006122).
- **Not yet verified. [ZITADEL identity platform](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-zitadel-login-v2-140409):** Check whether you run self-hosted ZITADEL with Login V2, and confirm the fixed release in ZITADEL's own security advisory. Source: [Discussed on X](https://x.com/cvedotnow/status/2127795460328898784) · [Discussed on Bluesky](https://bsky.app/profile/euvd-bot.bsky.social/post/3n3mqbcj7up2j).
- **Not yet verified. [Adobe Connect](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-adobe-connect-121352):** Check whether your organization runs on-premises Adobe Connect and look for Adobe's security bulletin for this CVE. Source: [Discussed on X](https://x.com/CVEStormSiren/status/2127765556761862355) · [CISA KEV catalog feed, catalogVersion 2026.11.30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. [Oracle APEX and ORDS](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-oracle-apex-ords-114849):** Check whether you run Oracle APEX or ORDS reachable over HTTPS, and look up Oracle's advisory for the affected and fixed versions. Source: [Discussed on Mastodon](https://infosec.exchange/@errorbudget/117711792955276996) · [CISA KEV catalog feed, catalogVersion 2026.11.30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. [NextGen Mirth Connect, BridgeLink and related integration engines](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-mirth-connect-128050):** Check whether you run Mirth Connect or BridgeLink, make sure default credentials are changed and the API port is not exposed, and read CISA's advisory for fixed versions. Source: [Discussed on Bluesky](https://bsky.app/profile/malice.ai/post/3n3mpx7xba5ka) · [Discussed on Bluesky](https://bsky.app/profile/cyfar.ca/post/3n3mpwq6hqx2g).
- **Not yet verified. [PraisonAI (AI agent framework)](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-praisonai-140348):** Check whether you run a PraisonAI server reachable from untrusted networks, and confirm the fixed release in the project's advisory. Source: [Discussed on X](https://x.com/cvedotnow/status/2127780360821920056) · [Discussed on X](https://x.com/cvedotnew/status/2127788870506840544).
- **Not yet verified. [Joomla! CMS](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-joomla-cms-133347):** Check whether you run Joomla! and watch the Joomla! security announcements for this CVE and its fixed release. Source: [Discussed on Bluesky](https://bsky.app/profile/stackflag.bsky.social/post/3n3mrka5t452r) · [Discussed on X](https://x.com/echelongraph/status/2127811065274581386).
- **Not yet verified. [OpenSSL](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-openssl-4-1-1-120665):** Check which OpenSSL versions your servers and bundled applications use, and read the OpenSSL security advisory for the fixed releases. Source: [Discussed on X](https://x.com/superdoccimo/status/2127927821490102494) · [Discussed on Bluesky](https://bsky.app/profile/omo.bsky.social/post/3n3nfhpgji22g).
- **Not yet verified. [Exim](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-exim-141382):** Check whether you run Exim and watch for the Exim project's advisory and your distribution's update. Source: [Discussed on Bluesky](https://bsky.app/profile/dasgeldco.bsky.social/post/3n3nfbld5yw2k) · [Discussed on Bluesky](https://bsky.app/profile/kriptabiz.bsky.social/post/3n3nfbh7p4f2t).
- **Not yet verified. [Android](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-android-59024):** Check Settings for a December 2026 Android security update on your phone or tablet and watch for your device maker's patch. Source: [Discussed on X](https://x.com/JeffLiford/status/2127905448502169874) · [Discussed on Bluesky](https://bsky.app/profile/cvesentinel.bsky.social/post/2uzkyn2kcvpi2).
- **Not yet verified. [Language Servers for AWS (Amazon Q Developer IDE plugins)](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-aws-language-servers-137933):** Check which Language Servers for AWS version your Amazon Q Developer IDE plugin uses and read AWS bulletin 2026-206-aws. Source: [Discussed on X](https://x.com/Felixawet/status/2127927787923071381) · [Discussed on X](https://x.com/hoshino_popopo_/status/2127916656512962623).
- **Not yet verified. [Coolify](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-coolify-48739):** Check whether you run Coolify, especially with multiple teams or tenants, and read the Coolify security advisories for fixed versions. Source: [Discussed on X](https://x.com/Daily_CyberSec/status/2127944764221780163) · [Discussed on Mastodon](https://infosec.exchange/@DailyCyberSecurity/117714226495347616).
- **Not yet verified. [Windows InstallService](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-windows-installservice-119987):** Check that your Windows PCs and servers have the latest Microsoft security updates installed, and read Microsoft's entry for CVE-2026-119987. Source: [Discussed on X](https://x.com/Daily_CyberSec/status/2127930921458213172) · [Discussed on Bluesky](https://bsky.app/profile/securityonline.bsky.social/post/3n3nkhd6hqs2r).
- **Not yet verified. [IBM AIX and VIOS](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-ibm-aix-vios-121835):** Check whether you run IBM AIX or VIOS and read IBM's security bulletins for the affected levels and fixes. Source: [Discussed on X](https://x.com/Daily_CyberSec/status/2127935981516943555) · [Discussed on Mastodon](https://infosec.exchange/@DailyCyberSecurity/117714089388141207).
- **Not yet verified. [F5 BIG-IP (iRules / TMM)](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-f5-big-ip-irule-120292):** Check whether your BIG-IP virtual servers use iRules, and read F5's advisory for CVE-2026-120292 to see which commands and versions are affected. Source: [Discussed on Bluesky](https://bsky.app/profile/errorbudget.bsky.social/post/3n3nukc2zqi2v) · [Discussed on Mastodon](https://infosec.exchange/@errorbudget/117714700535914313).
- **Not yet verified. [Google Chrome](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-chrome-158-0-8127-107):** Check that Chrome shows version 158.0.8127.107 or newer in Settings &gt; About Chrome, and watch Google's Chrome Releases blog for the official notes. Source: [Discussed on X](https://x.com/darkradarcom/status/2128002156082962898) · [Discussed on X](https://x.com/darkradarcom/status/2127994605216174481).
- **Not yet verified. [Mozilla Firefox](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-firefox-sandbox-escape-135529):** Check that Firefox is on the newest version for your platform, and watch Mozilla's security advisories for CVE-2026-135529. Source: [Discussed on X](https://x.com/quaccws/status/2127989445693768086) · [CISA KEV catalog feed, catalogVersion 2026.11.30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. [Ultimate Member (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-ultimate-member-134481):** Check whether your WordPress sites run Ultimate Member, and confirm the fixed release in the plugin's changelog or a Patchstack or Wordfence advisory. Source: [Discussed on X](https://x.com/NexraOne98437/status/2127988377916223897) · [CISA KEV catalog feed, catalogVersion 2026.11.30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. [Danfoss AK-SM 8xxA system managers](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-danfoss-ak-sm-129713):** Check whether you operate Danfoss AK-SM 8xxA controllers, and read CISA's ICS advisory and Danfoss's guidance for this CVE. Source: [Discussed on X](https://x.com/DiarioBitcoin/status/2127979084881768535) · [CISA KEV catalog feed, catalogVersion 2026.11.30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. [Semtech AirLink OS (AirLink routers)](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-semtech-airlink-118856):** Check whether you run Semtech (Sierra Wireless) AirLink routers, and read Semtech's advisory for these CVEs before planning an update. Source: [Discussed on Bluesky](https://bsky.app/profile/kriptabiz.bsky.social/post/3n3nxexmjzp2h) · [Discussed on Bluesky](https://bsky.app/profile/offseq.bsky.social/post/3n3nwhj4fbn2c).
- **Not yet verified. [Zyxel GS1200v3 series switches](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-zyxel-gs1200v3-109102):** Check whether you use Zyxel GS1200v3 switches, and read Zyxel's security advisory for the fixed firmware. Source: [Discussed on X](https://x.com/__kokumoto/status/2127966107814560034) · [CISA KEV catalog feed, catalogVersion 2026.11.30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. Single source. [iPhone (older iOS versions)](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-whatsapp-ios-older-web-attack):** Check that iPhones you and your family use run the newest iOS version Apple offers for them, and watch for an Apple or WhatsApp notice naming the flaw. Source: [Discussed on X](https://x.com/mohdkamil05/status/2127982799466762508).

### For everyone

- **[Flatpak](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-flatpak-133845) — Act soon / Update:** Update Flatpak to 1.18.6 or later (or 1.19.4 or later on the development branch), or install your distribution's patched Flatpak package.

### For app and server owners

- **[Puppet Enterprise and Puppet Core (Puppet Server)](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-puppet-enterprise-115731) — Act now / Update:** Upgrade Puppet Enterprise to 2026.0.2, 2025.12.2 or 2023.8.14 or a later release on the same branch, or Puppet Core to 9.1.4 or 8.22.3 or later; the first fixed releases are PE 2026.0.1, 2025.12.1 and 2023.8.13 and Core 9.1.3 and 8.22.1.
- **[FreeSWITCH (SignalWire)](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-freeswitch-116779) — Act now / Update:** Update FreeSWITCH to 1.11.4 or later (1.11.3 is the first fixed release); until then set enable-chat=false on every SIP profile that does not need inbound chat.
- **[Palo Alto Networks Idira on-premises products (Java CVE-2026-114938)](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-paloalto-idira-java-114938) — Act soon / Update:** Upgrade each affected Idira on-premises product to the vendor's fixed release or later; PAN-OS firewalls and Panorama need no action for this CVE.
- **[Seamless Donations WordPress plugin (GiveWP)](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-seamless-donations-141091) — Act soon / Mitigate:** If you run Seamless Donations 5.3 or earlier, deactivate it or block it with a web application firewall rule until a fixed release appears.
- **[Weidmueller u-link VPN-Client](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-weidmueller-u-link-vpn-108044) — Act soon / Update:** Update the u-link VPN-Client to 3.0.31 or later, including any 2.0.x installs.
- **[PHP session handling (and Cisco products that bundle PHP)](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-php-session-files) — Act soon / Update:** Upgrade PHP to 8.2.36, 8.3.37, 8.4.28 or 8.5.13 or later on your branch (or your distribution's patched package). Upgrade Cisco Duo Access Gateway to 3.3.0 or later, and plan Expressway upgrades for X15.5.23 or later when Cisco releases it.
- **[node-tar (npm tar package)](https://jluethe.github.io/patch-these/digests/2026-12-01/#item-node-tar) — Act soon / Update:** Update the tar package to 8.0.2 or later (8.0.0 fixes these three flaws) in projects and tools that extract untrusted archives, and check lockfiles for older tar versions pulled in as dependencies.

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
