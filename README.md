# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 15 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-15.md) · [Structured data](data/2026-12-15.json)

Coverage: 14–15 December 2026. Updated: 15 Dec 2026 · 10:23 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [iCloud Private Relay on iOS 27.3 (Safari/WebKit WebTransport)](https://jluethe.github.io/patch-these/digests/2026-12-15/#item-ios-27-3-private-relay-webtransport-leak):** If you rely on iCloud Private Relay to hide your IP address on iOS 27.3, assume websites may still see it until Apple ships a fix; use a trusted VPN for browsing where your IP matters. Watch for an Apple security update that mentions Private Relay or WebTransport. Source: [Mysk on X: iOS 27.3 Private Relay regression](https://x.com/mysk_co/status/2132572645149270119) · [AppleInsider: iCloud Private Relay is leaky again in iOS 27.3](https://appleinsider.com/articles/26/12/15/icloud-private-relay-is-leaky-again-in-ios-273).

### For everyone

- **[Google Chrome (desktop)](https://jluethe.github.io/patch-these/digests/2026-12-15/#item-chrome-desktop) — Act soon / Update:** Update Chrome to 159.0.8154.107 or later (Menu &gt; Help &gt; About Google Chrome), then relaunch. Chromium-based browsers such as Edge, Brave and Opera need their own matching updates.

### For app and server owners

- **[WHMCS billing and automation platform](https://jluethe.github.io/patch-these/digests/2026-12-15/#item-whmcs-138269) — Act now / Update:** Update WHMCS to 8.13.9, 9.0.11, 9.1.3 or later now. Then review recent orders and invoices for the signs WHMCS lists: orders with a $0.00 or negative total, invoices marked Paid with no matching payment transaction, and an Unpaid invoice with a negative total next to invoices paid after it.
- **[DEUTZ SerDia diagnostic software updater (DeutzUpdateTool) for Windows](https://jluethe.github.io/patch-these/digests/2026-12-15/#item-deutz-serdia-updater-compromise) — Act now / Check applicability:** Find every Windows device with the DEUTZ SerDia updater (DeutzUpdateTool.exe) and block or disable the updater until DEUTZ publishes verified recovery guidance. On devices that received the payload, remove persistence and rotate credentials from a clean device, following the Microsoft and Field Effect guidance.
- **[@exchangedevlab/check npm package](https://jluethe.github.io/patch-these/digests/2026-12-15/#item-npm-exchangedevlab-check-malware) — Act now / Rotate credentials:** Search your projects, lockfiles and developer machines for @exchangedevlab/check. If it was installed or run, treat that computer as compromised: from a different, clean computer, rotate every password, token and key stored on it, then remove the package and rebuild or reimage the machine.
- **[VMware vCenter Server and VMware Cloud Foundation](https://jluethe.github.io/patch-these/digests/2026-12-15/#item-vmware-vcenter-123903-kev) — Act now / Update:** Update vCenter to 9.1.2, 9.0.2.0300 or 8.0 U3m (VCF 5.2.5) now. If the vCenter was reachable from untrusted networks before you patched, look for unexpected directory or SSO account changes, following CISA's forensics triage guidance.
- **[ONLYOFFICE Workspace (self-hosted, Linux/Mono)](https://jluethe.github.io/patch-these/digests/2026-12-15/#item-onlyoffice-workspace-142119-kev) — Act now / Update:** Upgrade self-hosted ONLYOFFICE Workspace to 12.9.0 or later now. If you can't, take the sign-in page off the internet until you can. If it was exposed while unpatched, check the server for unexpected processes, files or accounts. The same upgrade also fixes the default token-signing key flaw from the December 7 edition.
- **[XTENTO PDF Customizer for Magento 2, Adobe Commerce and Mage-OS](https://jluethe.github.io/patch-these/digests/2026-12-15/#item-xtento-pdf-customizer) — Act now / Update:** If your Magento 2, Adobe Commerce or Mage-OS store uses XTENTO PDF Customizer (look for xtento/pdfcustomizer in composer.lock), update to 2.18.7 now, or apply XTENTO's free patch for 2.17.0 to 2.18.6. If you cannot do either today, turn the extension off until you can. Then check web server logs back to December 13 for unusual PDF requests, and check for admin accounts you don't recognize.
- **[Keycloak (upstream), Red Hat build of Keycloak and Red Hat Single Sign-On 7](https://jluethe.github.io/patch-these/digests/2026-12-15/#item-keycloak) — Act now / Update:** If you run Keycloak or Red Hat build of Keycloak with any external identity provider (social login, SAML or OIDC brokering), update now: Keycloak 26.8.3, Red Hat build of Keycloak 26.4.19, or Red Hat SSO 7.6 18.0.22. Red Hat says no workable mitigation is available, so if you can't update right away, consider turning off identity brokering until you can, and check admin account sign-ins for logins that came through a broker flow.
- **[Oracle JD Edwards EnterpriseOne Tools (bundled Brotli)](https://jluethe.github.io/patch-these/digests/2026-12-15/#item-jd-edwards-enterpriseone) — Act now / Update:** Apply the December 2026 JD Edwards EnterpriseOne Tools patch from Oracle's Patch Availability Document. If you can't do that right away, keep One-Click Provisioning off untrusted networks. If you run Oracle Communications Performance Intelligence Center, apply its December patch too.
- **[GitLab Community and Enterprise Edition (self-managed)](https://jluethe.github.io/patch-these/digests/2026-12-15/#item-gitlab-exiftool-151084) — Act soon / Update:** Upgrade self-managed GitLab to 19.6.4, 19.5.11, 19.4.13 or later now. Official Linux packages and container images include the patched ExifTool; for self-compiled installs, also make sure the system ExifTool is 13.68 or later. Other software that runs ExifTool 13.20 to 13.67 on untrusted files should update ExifTool too.
- **[Cisco Secure Firewall Management Center (FMC) Software](https://jluethe.github.io/patch-these/digests/2026-12-15/#item-cisco-fmc-20079-20316) — Act soon / Update:** If you run on-premises Cisco Secure FMC, confirm it is on a fixed release from Cisco's advisory (for example 7.4.8, 7.6.6 or 7.7.13 on those branches) and that the fix for CVE-2026-20316 is applied too. If the management interface was ever reachable from the internet before you patched, check the device against Cisco's and Sophos's indicators of compromise and contact Cisco TAC if anything matches; upgrading alone does not remove an implant.
- **[Apache Grails Spring Security REST plugin](https://jluethe.github.io/patch-these/digests/2026-12-15/#item-grails-spring-security-rest-129701) — Act soon / Update:** If your Grails application uses Spring Security REST with useEncryptedJwt enabled, update to 7.0.18, 7.1.8, 7.2.5, 8.0.1 or later. Users of the older org.grails.plugins:spring-security-rest plugin (1.5.0.M3 through 7.0.0-M3) should move to a fixed Apache Grails Spring Security REST release.
- **[mcp-atlassian (MCP server for Jira and Confluence)](https://jluethe.github.io/patch-these/digests/2026-12-15/#item-mcp-atlassian-152979) — Act soon / Update:** If you run mcp-atlassian with the SSE or streamable-http transport, update to 0.24.8 or later, which fixes both issues. If you cannot update right away, stop exposing the SSE transport to untrusted networks and turn off ALLOW\_GLOBAL\_CRED\_FALLBACK.
- **[rsyslog (omusrmsg output module)](https://jluethe.github.io/patch-these/digests/2026-12-15/#item-rsyslog) — Act soon / Update:** On Linux servers that let other people log in (shared hosts, SSH users), update rsyslog to 8.2612.16 or your distribution's fixed package once it ships. Until then, remove or comment out omusrmsg rules such as \*.emerg :omusrmsg:\*, or send them to named users only (for example :omusrmsg:root), then restart rsyslog.
- **[Oracle Database Server (XML DB)](https://jluethe.github.io/patch-these/digests/2026-12-15/#item-oracle-database) — Act soon / Update:** Apply the December 2026 database patch: release update 19.33 for 19c or 23.26.4 for 23ai, or the December patch from Oracle's Patch Availability Document for 21c. Until then, make sure the XML DB HTTP/HTTPS listener is not reachable from untrusted networks, and turn it off if you don't use it.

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
