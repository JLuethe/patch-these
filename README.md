# patch-these

A plain-English security briefing, updated every 4 hours from 6 AM to 10 PM Pacific. It looks for new issues on X, Bluesky and Mastodon, publishes unconfirmed leads as early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 30 November 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-11-30.md) · [Structured data](data/2026-11-30.json)

Coverage: 29–30 November 2026. Updated: 30 Nov 2026 · 10:00 PM PST.

### Early signals: not yet verified

- **Not yet verified. [CODESYS Control](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-codesys-control-127148):** Check whether you run CODESYS Control runtimes on PLCs or industrial PCs; keep them off untrusted networks and review CODESYS's security advisories for fixed versions. Source: [Discussed on Mastodon](https://infosec.exchange/@DailyCyberSecurity/117704621035810145) · [Discussed on Mastodon](https://infosec.exchange/@offseq/117704572292186246).
- **Not yet verified. [Apache Struts](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-apache-struts-133642):** Check whether your Java applications use Apache Struts and which version; review the Apache Struts security bulletins before planning an upgrade. Source: [Discussed on Mastodon](https://infosec.exchange/@DailyCyberSecurity/117705650340188227) · [Discussed on X](https://x.com/PrecursorUK/status/2127380881266315558).
- **Not yet verified. [Apache Unomi](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-apache-unomi-126628):** Check whether you run Apache Unomi and whether its GraphQL endpoint is reachable from untrusted networks; watch the Apache Unomi security page for the fixed release. Source: [Discussed on X](https://x.com/UpwindMDR/status/2127377446185898053) · [Discussed on X](https://x.com/arquitech01/status/2127394900958158908).
- **Not yet verified. [Apache OpenMeetings](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-apache-openmeetings-80257):** Check whether you host Apache OpenMeetings and which version; review the Apache OpenMeetings security page before upgrading. Source: [Discussed on Mastodon](https://infosec.exchange/@DailyCyberSecurity/117704175365972172) · [Discussed on X](https://x.com/Daily_CyberSec/status/2127301482022060064).
- **Not yet verified. [React Server Components / Next.js](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-react2keys-react2shell-55182):** Check whether any React Server Components or Next.js server you run was unpatched for CVE-2025-55182 in November; if so, investigate it for compromise and plan to rotate the secrets stored on it. Source: [Discussed on X](https://x.com/breachbytes/status/2127457266521547133) · [Discussed on X](https://x.com/TrustMountAI/status/2127456178699714817).
- **Not yet verified. [N-able N-central](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-n-able-n-central-125958):** Check which N-central version you run and whether N-able has published a fix for CVE-2026-125958; limit network access to the N-central appliance meanwhile. Source: [Discussed on X](https://x.com/rapid7/status/2127443537319088210) · [Discussed on Mastodon](https://infosec.exchange/@AAKL/117706568209967450).
- **Not yet verified. [Reprise License Manager](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-reprise-rlm-119224):** Check whether you run Reprise RLM license servers (often bundled with engineering software) and keep their web and license ports off the internet; look for a Reprise or vendor advisory. Source: [Discussed on Bluesky](https://bsky.app/profile/cve.skyfleet.blue/post/ito6ylqeiigmb) · [Discussed on X](https://x.com/CVEnew/status/2127435116737687892).
- **Not yet verified. [ASUS Control Center Express](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-asus-control-center-express-114202):** Check whether you run ASUS Control Center Express and which version; review the ASUS security advisory page. Source: [Discussed on Mastodon](https://mastodon.social/@windowsfaq/117706291015792634) · [Discussed on Bluesky](https://bsky.app/profile/windowsfaq.bsky.social/post/3n3k4z2wqu22x).
- **Not yet verified. [Composer](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-composer-vendor-dir-bypass):** Check which Composer version your developer machines and CI runners use, and avoid running Composer on untrusted fork pull requests until you confirm the advisory. Source: [Discussed on X](https://x.com/EmunaEliran/status/2127447137973645449) · [CISA KEV catalog feed, catalogVersion 2026.11.27](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).
- **Not yet verified. [Red Hat OpenShift Container Platform](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-openshift-140094):** If you run OpenShift 4, check Red Hat's advisory for CVE-2026-140094 and review who can create templates until you confirm the fixed openshift-apiserver release. Source: [Discussed on X](https://x.com/cvedotnow/status/2127641946046833123) · [Discussed on X](https://x.com/darkradarcom/status/2127617610850185298).
- **Not yet verified. [Windows Server (LDAP signing)](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-windows-ldap-signing-70229):** Check that your domain controllers have Microsoft's update for CVE-2026-70229 and review Microsoft's guidance on LDAP signing and channel binding. Source: [Discussed on X](https://x.com/Daily_CyberSec/status/2127559613562446090) · [Discussed on infosec.exchange](https://infosec.exchange/@DailyCyberSecurity/117708151050221697).
- **Not yet verified. [FreeIPA](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-freeipa-108122):** If you run FreeIPA or Red Hat Identity Management, check the Red Hat advisories for these CVEs and plan to apply updated packages when your distribution ships them. Source: [Discussed on X](https://x.com/cvedotnew/status/2127580745870856634) · [Discussed on X](https://x.com/BreachBeacon/status/2127580034399371730).
- **Not yet verified. [389 Directory Server / Red Hat Directory Server](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-389-ds-115422):** If you run 389 Directory Server or Red Hat Directory Server, check Red Hat's advisory for CVE-2026-115422 and watch for updated packages. Source: [Discussed on X](https://x.com/darkradarcom/status/2127579335800582512) · [Discussed on infosec.exchange](https://infosec.exchange/@DailyCyberSecurity/117708489866048996).
- **Not yet verified. [Vite](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-vite-140097):** Check whether any Vite dev server is reachable beyond localhost, and review the Vite GitHub security advisory for the fixed versions. Source: [Discussed on X](https://x.com/sotongshi/status/2127570090799603776) · [Discussed on X](https://x.com/ozapon_jp/status/2127566742293745818).
- **Not yet verified. [Pion DTLS (Go WebRTC library)](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-pion-dtls-135388):** Check whether your Go services depend on github.com/pion/dtls and which major version, and review the GitHub advisory for fixed versions. Source: [Discussed on X](https://x.com/PrecursorUK/status/2127562776021229642) · [Discussed on infosec.exchange](https://infosec.exchange/@offseq/117708464896889593).
- **Not yet verified. [Dell Secure Connect Gateway](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-dell-secure-connect-gateway-81068):** Check whether you run Dell Secure Connect Gateway and its version; review Dell's security advisory for the fixed release. Source: [Discussed on Mastodon](https://infosec.exchange/@offseq/117705280063345754) · [Discussed on Bluesky](https://bsky.app/profile/offseq.bsky.social/post/3n3jooeqqcd2p).
- **Not yet verified. [Tenda CP3 Pro camera and AX9 router](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-tenda-cp3-ax9-138392):** Check whether you use a Tenda CP3 Pro camera or AX9 router; keep their management off the internet and watch Tenda's support site for firmware updates. Source: [Discussed on Mastodon](https://infosec.exchange/@offseq/117704218106660383) · [Discussed on Bluesky](https://bsky.app/profile/offseq.bsky.social/post/3n3j7lh6ytu2p).
- **Not yet verified. [TOTOLINK N350RT router](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-totolink-n350rt-138424):** Check whether you use a TOTOLINK N350RT router; keep its web management off the internet and watch TOTOLINK's site for a firmware update. Source: [Discussed on X](https://x.com/cvedotnew/status/2127401816702820501) · [Discussed on X](https://x.com/cvedotnow/status/2127390290029760606).
- **Not yet verified. [Beetel 777VR1 broadband router](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-beetel-777vr1-138407):** Check whether you use a Beetel 777VR1 router; change its admin password, keep remote management off and watch for a firmware update from Beetel or your ISP. Source: [Discussed on Bluesky](https://bsky.app/profile/stackflag.bsky.social/post/3n3jhwnjrpw2p) · [Discussed on Bluesky](https://bsky.app/profile/aiuto-ch.bsky.social/post/3n3jgcyg75245).
- **Not yet verified. [D-Link R15 and DI-8100 routers](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-dlink-r15-di8100-138416):** Check whether you use a D-Link R15 or DI-8100; keep web management off the internet and watch D-Link's support site for firmware or end-of-life notices. Source: [Discussed on Bluesky](https://bsky.app/profile/cve.skyfleet.blue/post/e4hmtkyzqsoie) · [Discussed on X](https://x.com/cvedotnew/status/2127385211126108308).
- **Not yet verified. [EYE-SV600 (EyeM4 logger)](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-eye-sv600-80304):** Check whether you run EYE-SV600 loggers; keep their web interface off untrusted networks and contact the vendor for fixed firmware. Source: [Discussed on Bluesky](https://bsky.app/profile/cve.skyfleet.blue/post/4lnw3cfq57ah4) · [Discussed on Bluesky](https://bsky.app/profile/cve.skyfleet.blue/post/435obost457gr).
- **Not yet verified. [VikBooking WordPress plugin](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-vikbooking-85127):** Check whether your WordPress sites use VikBooking and which version; confirm the fixed release on the plugin's changelog. Source: [Discussed on X](https://x.com/HugoValters/status/2127377352598725102) · [Discussed on Mastodon](https://mastodon.social/@hugovalters/117705395601849532).
- **Not yet verified. [RubyGems.org](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-rubygems-org-ghsa-7h7w):** Check whether you publish gems; review your RubyGems.org API keys and watch for any RubyGems.org notice about abuse or required key rotation. Source: [Discussed on X](https://x.com/UpwindMDR/status/2127369702867374215) · [Discussed on X](https://x.com/thblockwirenews/status/2127396644652028397).
- **Not yet verified. [TastyIgniter](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-tastyigniter-rce-4-3-1):** Check whether you run TastyIgniter and which version; review the project's release notes and limit admin access to trusted staff. Source: [Discussed on Mastodon](https://mastodon.social/@laravelukraine/117705686713131609) · [Discussed on Bluesky](https://bsky.app/profile/laravelukraine.bsky.social/post/3n3juhecztn2j).
- **Not yet verified. [EDK II (UEFI firmware)](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-edk2-pxe-97631):** Check whether your servers use PXE network boot and watch for firmware updates from your hardware vendors that mention CVE-2026-97631. Source: [Discussed on X](https://x.com/aiunpacks/status/2127453832166727925) · [Discussed on X](https://x.com/malexc_ai/status/2127439779700871592).
- **Not yet verified. [Apache Camel](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-apache-camel-105968):** Check whether your integrations use Apache Camel's netty-http, undertow or spring-ws components and which Camel version; review the Apache Camel security advisories. Source: [Discussed on X](https://x.com/ll685998568638/status/2127446922466353165) · [Discussed on Bluesky](https://bsky.app/profile/suriq.io/post/3n3kaf2yrri2b).
- **Not yet verified. [Linux kernel (USB mass storage)](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-linux-usb2shell-98232):** Check that your Linux distribution has shipped a kernel update for CVE-2026-98232, and avoid plugging in untrusted USB storage devices. Source: [Discussed on infosec.exchange](https://infosec.exchange/@technotenshi/117708520746676272) · [Discussed on Bluesky](https://bsky.app/profile/technotenshi.bsky.social/post/3n3l4qf5zzc2e).
- **Not yet verified. [PyTables (tables on PyPI)](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-pytables-134019):** Check whether your Python code uses PyTables to open HDF5 files from untrusted sources, and watch the PyTables GitHub advisory for a fix. Source: [Discussed on X](https://x.com/PrecursorUK/status/2127562758983962735) · [Discussed on X](https://x.com/BreachBeacon/status/2127534184356835465).
- **Not yet verified. [GPT-SoVITS](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-gpt-sovits-140281):** If you run GPT-SoVITS, make sure its API is not reachable from untrusted networks and check the project for a fix. Source: [Discussed on Bluesky](https://bsky.app/profile/cvesentinel.bsky.social/post/7pwfm4oytkj5j) · [Discussed on X](https://x.com/EnclaveRadar/status/2127576493194715492).
- **Not yet verified. [Docker Sandboxes](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-docker-sandboxes-136998):** If you use Docker Sandboxes for AI agents, check Docker's advisory for CVE-2026-136998 and only run agent kits you trust. Source: [Discussed on Bluesky](https://bsky.app/profile/r-netsec.bsky.social/post/3n3kuv4v7na2i) · [Discussed on X](https://bsky.app/profile/arc-codex.com/post/3n3kuedovlf2n).

### For everyone

No items for this audience in this edition.

### For app and server owners

- **[Rejetto HTTP File Server (HFS)](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-rejetto-hfs-61500) — Act now / Update:** Update HFS to 3.4.2 or later (3.2.1 is the first fixed release), and keep its admin interface off the internet.
- **[TYPO3 CMS](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-typo3-form-125160) — Act now / Update:** Update TYPO3 to 14.3.12 LTS or 13.4.40 LTS or later (12.4.52, 11.5.57 or 10.4.63 ELTS or later on those branches), and serve the form upload folder with a restrictive Content-Security-Policy.
- **[Movable Type](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-movable-type-125615) — Act now / Update:** Update Movable Type to 9.3.2, 9.0.12 or 8.8.8 or later on your branch; if you cannot update right away, delete mt-wizard.cgi.
- **[Traefik proxy](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-traefik-forwardauth) — Act soon / Update:** If ForwardAuth (or Ingress NGINX auth-url) points at an NTLM or Negotiate authentication server, upgrade Traefik to 2.11.60 or later on v2, or 3.7.16 or later on v3 (newest releases: 2.11.64, 3.7.20 and 3.8.0). Users on end-of-life v3.0 to v3.6 must move to one of those lines.
- **[cross-spawn (npm)](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-cross-spawn-137199) — Act soon / Update:** Upgrade cross-spawn to 7.1.0 or later (or 6.0.7 or later on the 6.x line), including copies pulled in as transitive dependencies, in anything that runs on Windows.
- **[React Router (npm react-router)](https://jluethe.github.io/patch-these/digests/2026-11-30/#item-react-router-139995) — Act soon / Update:** Upgrade react-router to 7.18.5 or later on v7, or 8.5.1 or later on v8, for any app using Framework Mode or the RSC modes.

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
