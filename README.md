# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 30 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-30.md) · [Structured data](data/2026-12-30.json)

Coverage: 30 December 2026. Updated: 30 Dec 2026 · 8:20 PM PST.

### Early signals: not yet verified

- **Not yet verified. Single source. Exploitation report. [Ollama (internet-exposed servers)](https://jluethe.github.io/patch-these/digests/2026-12-30/#item-ollama-exposed-server-g1307-stealer-2026-12):** Check whether any Ollama server you run can be reached from the internet. Keep its API on localhost or behind an authenticating proxy, do not run it as root, keep it on a current release, and look on exposed servers for unexpected files in system library directories, an /etc/ld.so.preload you did not create, or models you did not pull. Watch for an Ollama advisory. Source: [@ox0ffff on X: honeypot capture of an attack on an exposed Ollama server (Dec 30, 2026)](https://x.com/ox0ffff/status/2138201552103882804).
- **Not yet verified. Independence unconfirmed. Exploitation report. [RISC Zero zkVM (risc0-zkvm, risc0-circuit-rv32im, risc0-circuit-recursion, risc0-groth16)](https://jluethe.github.io/patch-these/digests/2026-12-30/#item-risc0-zkvm-forged-receipts-ghsa-2hwm):** Check whether any project you run or depend on verifies RISC Zero receipts or bundles the risc0 crates, and whether it uses the versions RISC Zero's advisory lists as fixed. Ask the vendor if you can't tell, and watch for a Bittensor incident report. Source: [@bootrootkitty on X: RISC Zero advisory and Bittensor not pulling the fix (Dec 30, 2026)](https://x.com/bootrootkitty/status/2138239071302352968) · [X post: Bittensor halted after about 229k TAO left five accounts (Dec 30, 2026)](https://x.com/Supreme_A1pha/status/2138246474383155641).
- **Not yet verified. Independence unconfirmed. Exploitation report. [PHP (sites using a legacy East Asian charset)](https://jluethe.github.io/patch-these/digests/2026-12-30/#item-php-128988-linux-vc2-botnet-exploit-2026-12):** Check whether any PHP site you run uses a GBK, GB18030, Big5 or Shift\_JIS charset and is still on a PHP build from before December 17, 2026; see the December 17 PHP security release item for the fixed versions. Watch for a CISA KEV listing. Source: [MalwareMustDie MMD-074-2026: Linux/VC2 ELF IoT botnet](https://blog.malwaremustdie.org/2026/12/mmd-074-2026-linuxvc2-yet-another-elf.html) · [CISA Known Exploited Vulnerabilities catalog (checked Dec 30, 2026)](https://www.cisa.gov/known-exploited-vulnerabilities-catalog).
- **Not yet verified. Single source. New report. [Bareos backup software (Bareos Enterprise)](https://jluethe.github.io/patch-these/digests/2026-12-30/#item-bareos-lpe-zero-day-claim-2026-12):** Check whether you run Bareos on any server or client and limit who has local accounts on those machines. Watch Bareos security advisories for a fix. Source: [Researcher @dennywise0 on X: Bareos local privilege escalation zero-day (Dec 30, 2026)](https://x.com/dennywise0/status/2138268125296464333).

### For everyone

- **[Ro Workspace, Rojo Desktop, ForgeGUI and Notus AI desktop store apps (Windows)](https://jluethe.github.io/patch-these/digests/2026-12-30/#item-unit42-roblox-dev-desktop-store-apps-malware-2026-12) — Act now / Check applicability:** Check Windows PCs, especially those used for Roblox development, for Ro Workspace, Rojo Desktop, ForgeGUI or Notus AI. If one was installed, uninstall it, treat the PC as compromised and check it with your security tools, then sign out of Roblox everywhere and change the Roblox password and other passwords used on that PC from a clean device.
- **[Ubiquiti UniFi OS (Cloud Keys, Dream Machines, Dream Routers, Cloud Gateways, NVRs, NAS, Enterprise Firewalls, Express 7, UniFi OS Server)](https://jluethe.github.io/patch-these/digests/2026-12-30/#item-ubiquiti-unifi-os-sab-075-162355-162357) — Act soon / Update:** Check the UniFi OS version on your UniFi console and update to 6.1.13 or later, 5.2.18 or later on Express 7, or 6.0.27 or later for UniFi OS Server. Until it's updated, keep the console's management pages off the internet and limit who has accounts on it.
- **[ASUS Touchpad driver (ASGCoInstaller) on older ASUS laptops](https://jluethe.github.io/patch-these/digests/2026-12-30/#item-asus-touchpad-asgcoinstaller-137719) — Act soon / Mitigate:** If you use one of the affected ASUS laptop models, follow ASUS's advice to stop using the affected touchpad driver, then download ASGCoInstallerRemediation.zip from the ASUS support notice, run the tool inside it and follow its steps to remove the vulnerable files. The CVE record lists every affected model and driver version.
- **[Zoho (customer records held by Zoho)](https://jluethe.github.io/patch-these/digests/2026-12-30/#item-zoho-customer-records-incident-2026-12) — Act soon / Mitigate:** If your organization uses Zoho, share Zoho's notice with your finance team and whoever manages your Zoho account. Verify any request to pay to a different bank account or by another payment method before paying, even when it mentions a real invoice or renewal date, and ignore unsolicited messages or calls that claim to be from Zoho. Zoho says it will never ask for your password, one-time code or backup code, ask you to approve a sign-in you did not start, or ask for payment to a personal account, by gift card or in cryptocurrency.

### For app and server owners

- **[Citrix NetScaler ADC and Gateway](https://jluethe.github.io/patch-these/digests/2026-12-30/#item-citrix-netscaler-19490-mass-exploitation) — Act now / Update:** Upgrade NetScaler ADC and Gateway to 14.1-73.64 or 13.1-64.43 or later, then end all active sessions, because a stolen session keeps working after the upgrade. If your gateway was on an unfixed build around December 24, look for sessions and configuration changes you can't explain.
- **[@ironwallet/mcp-server (npm)](https://jluethe.github.io/patch-these/digests/2026-12-30/#item-ironwallet-mcp-server-npm-malware-ghsa-mx29) — Act now / Rotate credentials:** Check MCP client configs, lockfiles and npm caches for @ironwallet/mcp-server 1.3.1 or 1.3.2. If either ran, treat the wallet as exposed: move funds to a new wallet with a new mnemonic, and rotate every token, API key and password that was in that machine's environment, from a clean computer. Then remove the package or pin a version the advisory does not list.
- **[VMware vCenter (including VMware Cloud Foundation and vSphere Foundation)](https://jluethe.github.io/patch-these/digests/2026-12-30/#item-vmware-vcenter-sendmail-149566-kev) — Act now / Update:** Update vCenter to 9.1.2.0100, 9.0.2.0400 or 8.0 U3n, whichever matches your branch (VCF 5.x: async patch to 8.0 U3n). Keep vCenter off the internet and limit administrator accounts. Because attacks need admin access, review vCenter admin logins and look for unexpected commands or accounts on the appliance.
- **[Cinc Server and Progress Chef Infra Server](https://jluethe.github.io/patch-these/digests/2026-12-30/#item-cinc-chef-server-oc-id-160458) — Act soon / Update:** Upgrade Cinc Server to 15.10.136 or later. If you can't upgrade right away, or you run Progress Chef Infra Server, apply the workaround in the Cinc advisory and make sure the /id/ pages cannot be reached from untrusted networks. After upgrading, follow the advisory's after-upgrade steps, and look for password or email changes you didn't make.
- **[Ubiquiti UniFi OS (Cloud Keys, Dream Machines, Dream Routers, Cloud Gateways, NVRs, NAS, Enterprise Firewalls, Express 7, UniFi OS Server)](https://jluethe.github.io/patch-these/digests/2026-12-30/#item-ubiquiti-unifi-os-sab-075-162355-162357) — Act soon / Update:** Check the UniFi OS version on your UniFi console and update to 6.1.13 or later, 5.2.18 or later on Express 7, or 6.0.27 or later for UniFi OS Server. Until it's updated, keep the console's management pages off the internet and limit who has accounts on it.
- **[Red Hat Enterprise Linux resource-agents (Pacemaker redis agent)](https://jluethe.github.io/patch-these/digests/2026-12-30/#item-rhel-resource-agents-redis-162399) — Act soon / Mitigate:** Check whether any Pacemaker cluster uses the redis resource agent to manage Redis or Valkey. If so, turn on authentication on the managed server (requirepass and masterauth, or access control lists) and limit access to its port to the cluster peers, as Red Hat advises, then install the resource-agents update when Red Hat ships it.
- **[Pangolin (fosrl), self-hosted tunneled reverse proxy](https://jluethe.github.io/patch-these/digests/2026-12-30/#item-pangolin-1-29-0-path-rule-bypass-ssh-ca-162435) — Act soon / Update:** Upgrade Pangolin to 1.29.0 or later. If your org uses Pangolin SSH certificate signing, rotate the org SSH CA as the advisory describes, because upgrading does not revoke forged certificates. Until you upgrade, remove path rules that bypass authentication in front of backends such as Tomcat.
- **[eProsima Fast DDS](https://jluethe.github.io/patch-these/digests/2026-12-30/#item-eprosima-fast-dds-static-edp-162631) — Act soon / Update:** Update Fast DDS to 2.6.13, 2.14.8, 3.2.6 or 3.6.3, whichever matches your branch, and rebuild or redeploy any software that bundles it. Where possible, keep DDS discovery traffic on trusted network segments.
- **[Zoho (customer records held by Zoho)](https://jluethe.github.io/patch-these/digests/2026-12-30/#item-zoho-customer-records-incident-2026-12) — Act soon / Mitigate:** If your organization uses Zoho, share Zoho's notice with your finance team and whoever manages your Zoho account. Verify any request to pay to a different bank account or by another payment method before paying, even when it mentions a real invoice or renewal date, and ignore unsolicited messages or calls that claim to be from Zoho. Zoho says it will never ask for your password, one-time code or backup code, ask you to approve a sign-in you did not start, or ask for payment to a personal account, by gift card or in cryptocurrency.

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
