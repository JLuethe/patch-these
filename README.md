# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 17 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-17.md) · [Structured data](data/2026-12-17.json)

Coverage: 17 December 2026. Updated: 17 Dec 2026 · 10:29 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [WALLIX Bastion](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-wallix-bastion-libsashimi-rce):** Upgrade WALLIX Bastion to 12.0.27 (12.0 branch) or 12.5.0 now, confirming the version in WALLIX's security alerts. Until then, restrict access to the Bastion SSH proxy port to trusted admin networks, and review the appliance for unexpected processes or accounts. Source: [Synacktiv advisory: WALLIX Bastion remote code execution](https://www.synacktiv.com/en/advisories/wallix-bastion-remote-code-execution) · [Synacktiv on Bluesky: unauthenticated RCE in WALLIX Bastion](https://bsky.app/profile/synacktiv.com/post/3n4uh6xukxs2r).
- **Not yet verified. Independence unconfirmed. Exploitation report. [Android phones (GhostBroker malware) and iPhones (DarkSwordBroker malware)](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-eset-ghostbroker-darkswordbroker):** Install the latest Android security update for your phone (the 2026-11-05 security patch level or later) and keep iOS up to date. Do not install investment or VPN apps from links or websites a contact sends you; use official app stores only. If you installed apps from AuroraEx or a VPN called AuraTunnel, treat the phone as compromised: back up personal data, factory reset, and move crypto funds and change passwords from a clean device. Source: [ESET Research: GhostBroker roots Android devices, DarkSwordBroker targets iOS](https://www.eset.com/blog/en/research/trading-trouble-ghostbroker-roots-android-devices-darkswordbroker-targets-ios/) · [ESET press release (GlobeNewswire), December 17, 2026](https://www.globenewswire.com/news-release/2026/12/17/3423302/0/en/ghostbroker-roots-android-devices-and-darkswordbroker-targets-ios-eset-research-discovers.html).

### For everyone

- **[WeChat for Android](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-wechat-android-badfriend-candiru) — Act soon / Update:** Update WeChat for Android to 8.0.80 or later from your app store, and keep automatic app updates on.
- **[Google Chrome (desktop)](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-chrome-desktop) — Act soon / Update:** Update Google Chrome to 159.0.8154.112/.113 on Windows and macOS or 159.0.8154.112 on Linux (Stable channel), or to 156.0.8078.159 on Windows and macOS if managed on the Extended Stable channel (Settings &gt; About Chrome), and restart the browser to apply the fixes.

### For app and server owners

- **[Regular Labs Library plugin for Joomla 3](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-regular-labs-library-j3-149344) — Act now / Mitigate:** Plan to move Joomla 3 sites to Joomla 5 or 6 with a current Regular Labs Library (26.x). Until then, apply one of the stopgaps in mySites.guru's write-up (a one-line patch, a guard plugin or server rules), and check sites for webshells and unexpected PHP files.
- **[SonicWall SMA 1000 Series (12.4.x firmware)](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-sonicwall-sma1000-152654) — Act now / Update:** Upgrade SMA 1000 appliances on 12.4.x to 12.4.3-04052 (platform-hotfix) or later. Until then, allow the management interface (TCP 8443) and SSH (TCP 22) only from trusted admin networks at an upstream firewall. Check the indicators SonicWall lists, such as management API requests with no admin login, unexpected config exports, SSH setting or key changes, and new accounts.
- **[Ping Identity PingAM (self-hosted, including ForgeOps)](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-pingam-self-registration-133146) — Act now / Mitigate:** Apply the fix or mitigation in Ping Identity advisory SECADV202609. Until then, turn off self-service registration in the top-level realm or move it to a subrealm, and harden the deployment. Look for accounts registered with names that match reserved or administrative identities and for unexpected admin activity.
- **[ServiceNow AI Platform](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-servicenow-ai-platform) — Act now / Update:** For self-hosted or partner-hosted ServiceNow AI Platform instances, apply the appropriate security patch now: Yokohama Patch 13 Hot Fix 5a or later, Zurich Patch 10 Hot Fix 4b / Patch 12 / Patch 12a / Patch 13 or later, Australia Patch 5 / 5a / 6 / 7 / 8 or later, or Brazil Patch 1 / 2 or later (see KB3241765). Confirm hosted instances received ServiceNow's update and check for any direct vendor notification.
- **[Meta Box AIO, MB Frontend Submission, and MB User Profile (WordPress)](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-meta-box-aio-13355) — Act now / Update:** Update Meta Box AIO to 3.12.0 or later immediately (or update standalone MB Frontend Submission to 4.6.1 and MB User Profile to 2.7.0) and audit WordPress Administrator accounts and recently modified pages.
- **[PHP (all supported versions)](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-php-security-release-dec17) — Act soon / Update:** Update PHP to 8.2.37, 8.3.38, 8.4.29, 8.5.14 or 8.6.1 or later, or install your distribution's or host's patched package when it ships. Start with servers that run PHP as an Apache module, use OPcache JIT, or connect to MySQL with the gb18030 charset.
- **[VMware ESX, vCenter, Workstation, Fusion and Remote Console](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-vmware-vmsa-2026-0012) — Act soon / Update:** Update ESX to 9.1.2.0, 9.0.2.0200 or 8.0 U3m, and Workstation and Fusion to 26H2. Update vCenter 9.1 to 9.1.2.0100 and vCenter 8.0 to 8.0 U3n. Start with hosts that run VMs you don't fully trust or that have 3D graphics acceleration enabled.
- **[Node.js 26 (and 27 alpha)](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-nodejs-26-json-parse-143945) — Act soon / Update:** Upgrade every Node.js 26 install to 26.15.1 or later (27 alpha users to 27.0.0-alpha.0.4.0), then restart all Node.js processes. Rebuild containers whose base images bundle an older Node.js 26. Node.js 22 and 24 need no action.
- **[Nagios XI](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-nagios-xi) — Act soon / Update:** Upgrade Nagios XI to 2026R2.1.1 or later.
- **[Wasmtime (Bytecode Alliance)](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-wasmtime-cranelift-spillslot-escape) — Act soon / Update:** Upgrade Wasmtime to 36.0.24, 48.0.11, 50.0.4, or 51.0.1 (or later), prioritizing deployments and CLIs that execute untrusted, user-uploaded, or third-party WebAssembly modules.
- **[Google Chrome (desktop)](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-chrome-desktop) — Act soon / Update:** Update Google Chrome to 159.0.8154.112/.113 on Windows and macOS or 159.0.8154.112 on Linux (Stable channel), or to 156.0.8078.159 on Windows and macOS if managed on the Extended Stable channel (Settings &gt; About Chrome), and restart the browser to apply the fixes.
- **[Apache SpamAssassin](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-apache-spamassassin-4-0-3) — Act soon / Update:** Upgrade Apache SpamAssassin mail servers to 4.0.3, or apply your Linux distribution's backported security packages as they become available.
- **[Apache Pinot](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-apache-pinot-138352) — Act soon / Update:** Upgrade all Apache Pinot components to 1.6.1. If you use the Protobuf codegen decoder, configure pinot.protobuf.codegen.decoder.allowed.jar.locations on each Pinot Server, and ensure the Controller management API requires authentication.
- **[Vercel Next.js](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-nextjs) — Act soon / Update:** Upgrade Next.js applications to 16.5.2 (Active LTS) or 15.5.31 (Maintenance LTS). If your application relied on Proxy/middleware for authorization, move authorization checks into Server Components, Server Actions, Route Handlers, or your data access layer.
- **[Tenable Identity Exposure](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-tenable-identity-exposure-119314) — Act soon / Update:** Upgrade on-premises Tenable Identity Exposure deployments to version 3.93.6 or 3.77.18 from the Tenable Downloads Portal.
- **[Tenable Security Center](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-tenable-security-center-131888) — Act soon / Update:** Upgrade Tenable Security Center to version 6.10.0.
- **[Apache CXF](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-apache-cxf-135912) — Act soon / Update:** Upgrade Apache CXF to 3.6.14, 4.1.10, or 4.2.5 and rebuild affected Java services that use the CXF JMS transport.
- **[Perl Net::SAML2](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-perl-net-saml2-151127) — Act soon / Update:** Upgrade the Perl Net::SAML2 module to version 0.90 or later and restart services using it for SAML authentication.
- **[MariaDB Server](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-mariadb-server-mdev-41496) — Act soon / Update:** Upgrade MariaDB Server to 10.11.20, 11.4.14, 11.8.10, 12.3.4, or 13.1.2 (or later) and restart the server.
- **[Open WebUI](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-open-webui-terminal-preview-rce) — Act soon / Update:** Upgrade Open WebUI to version 0.13.5 or later.
- **[Cisco Secure Firewall ASA and Secure Firewall Threat Defense (FTD) Software](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-cisco-asa-ftd-vpn-authbypass-131525) — Act soon / Update:** Upgrade affected Cisco Secure Firewall ASA appliances to 9.20.4.54, 9.22.3.50, or 9.24.10.3, and FTD appliances to hot fix 7.4.12-HZ-3, 7.6.10-ES-1, or 10.1.1-F-2 (Secure Firewall 200 Series) / 10.1.1-E-1 (all other platforms). Migrate off older branches (ASA 9.18/9.23; FTD 7.2/7.7/10.0).
- **[AWS Media Resource Manager](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-aws-media-resource-manager-152803) — Act soon / Update:** Upgrade AWS Media Resource Manager to version 1.0.4 and redeploy the solution (patching any forked code), then audit the deployment for unauthorized password resets, user creations, or workstation changes.
- **[Spring LDAP](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-spring-ldap-59484-59455) — Act soon / Update:** Upgrade Spring LDAP to OSS 4.2.1, 4.1.4, or 4.0.8 (or Enterprise Support releases 3.3.11, 3.2.21, 2.4.8), and firewall or avoid running EmbeddedLdapServer on shared networks.
- **[Spring Integration](https://jluethe.github.io/patch-these/digests/2026-12-17/#item-spring-integration-123882) — Act soon / Update:** Upgrade Spring Integration to OSS 7.2.1, 7.1.4, or 7.0.9 (or the corresponding Enterprise Support release for 6.5/6.4/5.5).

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
