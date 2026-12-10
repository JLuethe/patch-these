# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 9 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-09.md) · [Structured data](data/2026-12-09.json)

Coverage: 8–9 December 2026. Updated: 9 Dec 2026 · 10:40 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [Adobe ColdFusion 2023 and 2025](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-adobe-coldfusion-130526):** If you run Adobe ColdFusion 2023 or 2025, check Adobe's bulletin APSB26-192 and see whether your servers have the December 8, 2026 update. Review internet-facing servers first, and limit access to the ColdFusion administrator interface to your management network. Source: [Adobe Security Bulletin APSB26-192: ColdFusion](https://www.adobe.com/trust/security/products/coldfusion/apsb26-192.html) · [Upwind on X: ColdFusion XXE unauthenticated RCE CVE-2026-130526](https://x.com/UpwindMDR/status/2130567305113334198).
- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [OpenSSH for Windows (Windows 10, 11 and Windows Server with the OpenSSH server running)](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-openssh-windows-125570):** Install the December 8, 2026 Windows security updates on every Windows host that runs the OpenSSH server (sshd), including Ansible and other automation targets, and prioritise hosts reachable from the internet or untrusted networks. If you cannot patch yet, restrict inbound SSH to your management network or stop the OpenSSH server on hosts that do not need it. Source: [Microsoft Security Response Center: CVE-2026-125570 OpenSSH for Windows Remote Code Execution Vulnerability](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125570) · [AzmyBlog on X: OpenSSH for Windows pre-auth RCE CVE-2026-125570](https://x.com/AzmyBlog/status/2130598998537060834).
- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [Erlang/OTP (inet\_drv TCP sockets)](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-erlang-otp-inet-drv-128875):** Check whether any of your Erlang or Elixir services listen on TCP with the read\_ahead socket option turned off (RabbitMQ, Phoenix and similar apps usually do not). If they do, read the Erlang/OTP advisory GHSA-2vvw-vjfq-f59r for the fixed releases and workaround. Source: [Erlang/OTP advisory GHSA-2vvw-vjfq-f59r: heap buffer overflow in inet\_drv TCP packet parsing](https://github.com/erlang/otp/security/advisories/GHSA-2vvw-vjfq-f59r) · [CISA Known Exploited Vulnerabilities catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog).

### For everyone

- **[WhatsApp for Android and WhatsApp Business for Android](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-whatsapp-android-ad-reply-23871) — Act now / Update:** Update WhatsApp and WhatsApp Business on Android to version 2.26.17.4 or later from Google Play, or your company's app store. Organizations that manage Android phones should push the update and check the installed version.

### For app and server owners

- **[Metabase](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-metabase-sqli-72898) — Act now / Update:** If you run Metabase, upgrade now to the fixed build for your release line (for example x.63.5, x.62.9 or x.61.11) and check the version afterwards. If the instance was reachable from the internet before you patched, treat it as possibly compromised: rotate the credentials of every connected database and review administrator accounts and recent configuration changes.
- **[Microsoft Exchange Server (Outlook Web Access)](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-exchange-xss-42897) — Act now / Update:** If you run on-premises Exchange, check the build number on every server and install the Microsoft update that brings it to the fixed build for your version listed above, or a later one. Until then, keep OWA away from the open internet where you can, and check that Exchange's emergency mitigation service is on.
- **[Cisco Secure Email Gateway (Anti-Spam engine)](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-cisco-esa-code-injection-131530) — Act now / Update:** Check your Anti-Spam engine version with antispamstatus ironport (or antispamstatus multiscan) and update to 3.13.3-118 or later now. Then run grep "System Security" system\_logs on each appliance, including every cluster member, and contact Cisco TAC if it reports a suspected compromise indicator. There is no workaround.
- **[GitLab Community Edition and Enterprise Edition](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-gitlab-file-read-85706) — Act now / Update:** If you run self-managed GitLab, update to the fixed release for your version line (18.11.12, 19.0.9, 19.1.8, 19.2.6 or 19.3.2, or later) and check the version afterwards. If the instance was reachable from the internet before updating, treat secrets stored on the server as possibly exposed and rotate them.
- **[F5 BIG-IP APM](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-f5-bigip-apm-145717) — Act now / Update:** If you run BIG-IP APM with a VDI profile, install the F5 engineering hotfix for your branch listed in K000163963 (build numbers above) now, and check the running build afterwards. If you cannot patch yet, take the VDI profile off internet-facing virtual servers and watch TMM for unexpected restarts or processes.
- **[F5 AI Guardrails and Red Team](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-f5-ai-guardrails-144435) — Act now / Update:** If you run F5 AI Guardrails and Red Team, upgrade to 10.160.5.1 or later and check the version afterwards. Check whether CAI\_MODERATOR\_ALLOW\_WORKFLOW\_PRIVATE\_URL is set to True and turn it back to the default if you do not need it. Review who holds administrator access to the web interface and what internal services it can reach.
- **[Linux kernel](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-linux-kernel-bpf-reuseport-52910) — Act now / Update:** Install your distribution's kernel update that includes this fix, or move to a stable kernel at or above the fixed version for your branch (5.10.259, 5.15.210, 6.1.176, 6.6.143, 6.12.94, 6.18.36 or 7.0.13), then reboot into it. Prioritize multi-user hosts, shared build systems, and container hosts, where untrusted users or workloads can run code locally. CISA's due date for US federal agencies is 2026-12-12.
- **[Fortinet FortiManager and FortiAnalyzer (including Cloud)](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-fortimanager-analyzer-147577) — Act now / Update:** Upgrade FortiManager and FortiAnalyzer to 8.0.3 or 7.6.9 or later. If you cannot upgrade today, limit who can reach the admin interface: add local-in policies that allow only administrator addresses, set trusted hosts for every administrator, or turn off HTTP and HTTPS administration. Check your devices for the indicators in Fortinet's advisory, and treat a match as a compromise. For the separate denial-of-service flaw (CVE-2026-149134), the non-cloud fixes 8.0.4 and 7.6.10 are not released yet: keep administrator access restricted as above, and plan to upgrade again when Fortinet publishes them.
- **[Palo Alto Networks PAN-OS (firewalls, Panorama) with SAML authentication](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-pan-os-saml-0342) — Act now / Update:** Check whether any SAML authentication profile is in use on your PAN-OS firewalls and Panorama. If so, upgrade to a fixed release listed in the advisory, such as 12.2.4-h5, 12.1.11-h1, 11.2.16-h4 or 10.2.18-h16 or later. Some other branches list fixes with an ETA of December 16. Until you can patch, limit access to the management interface and the User-ID Authentication Portal to trusted internal addresses.
- **[Microsoft Exchange Server Subscription Edition](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-exchange-se-139917) — Act soon / Update:** Install KB5133455 (build 15.02.2562.058) on Exchange Server Subscription Edition servers in your normal Exchange patch window, and check the build number afterwards. If you use federation trust, prioritize it. Follow Microsoft's update instructions for Exchange, including running the installer elevated.
- **[django CMS (Python package django-cms)](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-django-cms-ghsa-2026-12) — Act soon / Update:** If you run django CMS, upgrade django-cms to 5.0.12 or 5.1.3 (or later on your branch), which include both fixes. Versions older than 5.0 (3.x and 4.x) have no listed fix in these advisories: plan a move to 5.0.12 or later and review who holds delegated administrator rights meanwhile.
- **[Apache HTTP Server (mod\_http2 and mod\_ssl)](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-apache-httpd-2-4-72-137827) — Act soon / Update:** If you run Apache HTTP Server 2.4, update to 2.4.72 or the build your Linux distribution ships for it, then check the version. Until then, see whether your configuration enables HTTP/2 together with host name lookups, and turn the lookups off if you do not need them.
- **[Fortinet FortiWeb](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-fortiweb-gui-auth-bypass-142383) — Act soon / Update:** Upgrade FortiWeb to 8.0.6, 7.6.10, 7.4.14 or 7.2.13 or later. Until then, make sure the admin GUI is not reachable from the internet and allow only management addresses.
- **[NLnet Labs Unbound DNS resolver](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-unbound-doq-uaf-133569) — Act soon / Update:** If you run Unbound, check whether it was built with DoQ and has quic-port set. If so, upgrade to 1.26.3 or apply the vendor patch, or disable the quic-port until you can. Distribution packages may lag the source release.
- **[Linux kernel TCP/IP stack (Use-After-Rebirth)](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-linux-use-after-rebirth-143204) — Act soon / Check applicability:** Watch your Linux distribution's kernel security updates for CVE-2026-143204 and CVE-2026-143466 and install them when they appear, then reboot. On shared or container hosts, treat untrusted local users and workloads as the main risk until you are patched.
- **[ChromicPDF (Elixir library, chromic\_pdf)](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-chromic-pdf-cookie-rce-142369) — Act soon / Update:** If your Elixir app uses chromic\_pdf and ChromicPDF.Plug, upgrade to 1.18.0 and redeploy. Also update plug\_crypto if your lockfile pins an older version.
- **[Fortinet FortiManager and FortiAnalyzer (including Cloud)](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-fortimanager-analyzer-clusterd-149137) — Act soon / Update:** Upgrade FortiManager and FortiAnalyzer to 8.0.2, 7.6.8, 7.4.12 or 7.2.13 or later. If you are also fixing the exploited FortiManager authentication bypass, go to 8.0.3 or 7.6.9 so one upgrade covers both. Keep these management systems off the internet.
- **[PaperCut NG/MF](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-papercut-ngmf-xmlrpc-94182) — Act soon / Update:** Upgrade PaperCut NG/MF to 26.0.7 or later (25.0.14 covers this CVE on the 25.x branch). Apply the two Release Station configuration changes from the bulletin even if you do not use Release Stations. Keep the Application Server off the internet.
- **[OmniRoute (self-hosted AI gateway)](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-omniroute-acp-cmd-injection-149132) — Monitor / Update:** If you run OmniRoute, upgrade to 3.8.52 or later (confirm the exact fixed version in the vendor advisory) and keep the gateway off the open internet.
- **[Webmin and Usermin](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-webmin-usermin-extauth-149213) — Monitor / Update:** If you run Webmin or Usermin, update to Webmin 2.680 or Usermin 2.580 or later, and keep their ports closed to the internet. Check whether you use external authentication.
- **[nginx](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-nginx-document-root-memory-141133) — Monitor / Update:** Update nginx to 1.31.11 (mainline) or 1.30.9 (stable), or the vendor build that includes them. NGINX Plus customers should check F5's notice, since posts say no fix is listed for some Plus releases.
- **[Palo Alto Networks PAN-OS](https://jluethe.github.io/patch-these/digests/2026-12-09/#item-pan-os-rce-0343) — Monitor / Update:** Update PAN-OS to the fixed build for your branch (some are due 12/16). Until then, restrict the management interface to trusted internal addresses only.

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
