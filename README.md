# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 20 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-20.md) · [Structured data](data/2026-12-20.json)

Coverage: 20 December 2026. Updated: 20 Dec 2026 · 2:26 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. Exploitation report. [Feast Feature Server](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-feast-feature-server-23537):** Check whether you run Feast Feature Server exposing /save-document, verify the reported VulnCheck KEV exploitation status, and evaluate upgrading to Feast 0.59.0 or restricting access to /save-document. Source: [Red Hat CVE-2026-23537: Feast Feature Server /save-document arbitrary file write](https://access.redhat.com/security/cve/CVE-2026-23537) · [NVD CVE-2026-23537 (CVSS 3.1 9.1 Critical)](https://nvd.nist.gov/vuln/detail/CVE-2026-23537).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [TRENDnet TEW-921DAP](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-trendnet-tew-921dap-155980-155981):** Isolate TRENDnet TEW-921DAP management interfaces from untrusted networks and the internet, restrict HTTP/HTTPS access to trusted management VLANs, and monitor TRENDnet for firmware updates. Source: [CVE-2026-155980: TRENDnet TEW-921DAP ezmesh\_connect.lua OS command injection (VulDB CNA)](https://www.cve.org/CVERecord?id=CVE-2026-155980) · [CVE-2026-155981: TRENDnet TEW-921DAP get\_func.lua OS command injection (VulDB CNA)](https://www.cve.org/CVERecord?id=CVE-2026-155981).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [D-Link AQUILA PRO AI M60](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-dlink-aquila-m60-152164):** Disable WAN/remote administration on D-Link AQUILA PRO AI M60 routers, restrict management access to trusted LAN devices, and monitor D-Link for firmware updates. Source: [CVE-2026-152164: D-Link AQUILA PRO AI M60 flupl OS command injection (VulDB CNA)](https://www.cve.org/CVERecord?id=CVE-2026-152164) · [X alert by @SaifuddinAmri on public PoC for CVE-2026-152164](https://x.com/SaifuddinAmri/status/2134556910611271714).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [Linksys LN1400 / MBE7000 / MX6200](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-linksys-ln1400-mbe7000-mx6200-155219):** Disable remote management on Linksys LN1400, MBE7000, and MX6200 routers, isolate administration interfaces to trusted LAN hosts, and watch Linksys for patched firmware. Source: [CVE-2026-155219: Linksys LN1400/MBE7000/MX6200 JNAP OS command injection (VulDB CNA)](https://www.cve.org/CVERecord?id=CVE-2026-155219) · [X alert by @SaifuddinAmri on public PoC for CVE-2026-155219](https://x.com/SaifuddinAmri/status/2134556910611271714).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [Netis NC63](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-netis-nc63-152160):** Disable WAN/remote management on Netis NC63 routers, restrict management access to trusted LAN devices, and monitor Netis for a firmware update. Source: [CVE-2026-152160: Netis NC63 Wake-on-LAN/WPS-PIN OS command injection (VulDB CNA)](https://www.cve.org/CVERecord?id=CVE-2026-152160) · [X alert by @SecAlertsCo on public PoC for CVE-2026-152160](https://x.com/SecAlertsCo/status/2134554156769681489).
- **Not yet verified. Single source. New report. [Apple devices (27.3 silent fix, no CVE)](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-apple-27-3-silent-fix-remote-compromise):** Ensure Apple devices are updated to the latest 27.3 release and watch for Stefan Esser's upcoming writeup or an Apple security advisory update clarifying affected models and components. Source: [Stefan Esser (@i0n1c) on X: upcoming writeup on uncredited Apple 27.3 remote-compromise bug](https://x.com/i0n1c/status/2134568151816003709).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [Linksys MR6350](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-linksys-mr6350-155988-155989):** Disable remote WAN management on Linksys MR6350 routers, restrict local administrative access to trusted devices, and monitor Linksys support channels for patched firmware. Source: [CVE-2026-155988: Linksys MR6350 offline-notifier.cron OS command injection (VulDB CNA)](https://www.cve.org/CVERecord?id=CVE-2026-155988) · [CVE-2026-155989: Linksys MR6350 sct\_server OS command injection (VulDB CNA)](https://www.cve.org/CVERecord?id=CVE-2026-155989).
- **Not yet verified. Independence unconfirmed. New report. [sigplus for Joomla](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-sigplus-joomla-path-traversal-1-5-0-310):** Update the sigplus Joomla extension to version 1.5.0.310 immediately. Source: [mySites.guru: sigplus 1.5.0.310 quietly fixes a gallery path traversal in Joomla](https://mysites.guru/blog/sigplus-1-5-0-310-security-release/) · [mySites.guru on X: sigplus 1.5.0.310 silent path traversal fix](https://x.com/mysitesguru/status/2134621697798005219).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [Symetrix Edge Audio DSP](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-symetrix-edge-dsp-156191):** Isolate Symetrix Edge Audio DSP management interfaces on a dedicated, non-routable AV/control VLAN and monitor Symetrix support for a firmware fix. Source: [CVE-2026-156191: Symetrix Edge Audio DSP arc\_mix\_cgi stack-based buffer overflow (VulDB CNA)](https://www.cve.org/CVERecord?id=CVE-2026-156191) · [OffSeq on Mastodon: Symetrix Edge Audio DSP CVE-2026-156191 alert](https://infosec.exchange/@offseq/117818526021076115).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [Fanvil i16S](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-fanvil-i16s-cmdi-151104):** Segment Fanvil i16S VoIP devices onto an isolated voice VLAN, block external access to their web/diagnostic endpoints, and check Fanvil support for a firmware update. Source: [CVE-2026-151104: Fanvil i16S /customer/bin/I10V OS command injection (VulDB CNA)](https://www.cve.org/CVERecord?id=CVE-2026-151104) · [SecAlertsCo on X: public PoC alert for Fanvil i16S CVE-2026-151104](https://x.com/SecAlertsCo/status/2134614532181901459).
- **Not yet verified. Single source. New exploit or fix bypass. [TOTOLINK A720R](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-totolink-a720r-156196):** Ensure TOTOLINK A720R routers do not expose management interfaces to the WAN, restrict local administration access, and plan replacement if no supported firmware update is issued. Source: [CVE-2026-156196 (VulDB CNA record)](https://www.cve.org/CVERecord?id=CVE-2026-156196).
- **Not yet verified. Single source. New exploit or fix bypass. [TOTOLINK N600R](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-totolink-n600r-156197):** Disable remote management on TOTOLINK N600R routers, segment them away from untrusted networks, and replace unsupported units if no vendor firmware fix is forthcoming. Source: [CVE-2026-156197 (VulDB CNA record)](https://www.cve.org/CVERecord?id=CVE-2026-156197).
- **Not yet verified. Single source. Published CVE, not yet checked. [Tenda W18E](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-tenda-w18e-151302):** Ensure Tenda W18E routers do not expose management interfaces to the WAN, restrict local administration access to trusted networks, and plan replacement if Tenda does not issue a patched firmware release. Source: [CVE-2026-151302 (VulDB CNA record)](https://www.cve.org/CVERecord?id=CVE-2026-151302).
- **Not yet verified. Single source. New exploit or fix bypass. [TOTOLINK X5000R](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-totolink-x5000r-156211):** Disable WAN/remote management on TOTOLINK X5000R routers, restrict local admin access, and plan hardware replacement if TOTOLINK does not issue a firmware fix. Source: [CVE-2026-156211 (VulDB CNA record)](https://www.cve.org/CVERecord?id=CVE-2026-156211).
- **Not yet verified. Single source. New exploit or fix bypass. [TOTOLINK A7100RU](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-totolink-a7100ru-156212):** Disable WAN/remote management on TOTOLINK A7100RU routers, restrict local admin access, and plan hardware replacement if TOTOLINK does not issue a firmware fix. Source: [CVE-2026-156212 (VulDB CNA record)](https://www.cve.org/CVERecord?id=CVE-2026-156212).
- **Not yet verified. Single source. New report. [Kimai](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-kimai-saml-replay-pr6411):** If you run Kimai with SAML authentication enabled, monitor Kimai releases for the next version including PR #6411 and ensure SAML assertions use short validity windows and strict TLS. Source: [kimai/kimai PR #6411: Prevent SAML replay attacks](https://github.com/kimai/kimai/pull/6411).
- **Not yet verified. Single source. New exploit or fix bypass. [D-Link DAP-2310](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-dlink-dap2310-156216):** Isolate D-Link DAP-2310 management interfaces from untrusted networks and the internet, and replace the access point if it is end-of-life with no vendor firmware fix. Source: [CVE-2026-156216 (VulDB CNA record)](https://www.cve.org/CVERecord?id=CVE-2026-156216).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [Linksys WRT320N](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-linksys-wrt320n-156218-156219):** Disable remote/WAN management on Linksys WRT320N routers and replace legacy hardware that no longer receives security firmware updates. Source: [CVE-2026-156218 (VulDB CNA record)](https://www.cve.org/CVERecord?id=CVE-2026-156218) · [CVE-2026-156219 (VulDB CNA record)](https://www.cve.org/CVERecord?id=CVE-2026-156219).
- **Not yet verified. Independence unconfirmed. New report. [Phoca Download (Joomla)](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-phoca-download-6-1-9-silent-fix):** Update Joomla 6 sites to Phoca Download 6.1.9 immediately; on Joomla 3, 4, or 5 sites running Phoca Download, audit sensitive files and restrict or disable the extension until a fix is available or you migrate to Joomla 6. Source: [mySites.guru: Phoca Download 6.1.9 quietly closes a guest file list leak](https://mysites.guru/blog/phoca-download-6-1-9-guest-file-disclosure/) · [X post by @mysitesguru announcing Phoca Download &lt; 6.1.9 silent fix](https://x.com/mysitesguru/status/2134770030982172853).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [TOTOLINK A3700R](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-totolink-a3700r-156232):** Disable WAN/remote management on TOTOLINK A3700R routers, restrict management interfaces to trusted LAN hosts, and monitor TOTOLINK for a firmware fix. Source: [CVE-2026-156232: TOTOLINK A3700R UploadCustomModule unrestricted file upload (VulDB CNA)](https://www.cve.org/CVERecord?id=CVE-2026-156232) · [X post by @EnclaveRadar flagging TOTOLINK A3700R unauthenticated file write (CVE-2026-156232)](https://x.com/EnclaveRadar/status/2134764892234166361).

### For everyone

- **[ComfyUI-Manager](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-comfyui-manager-cred-leak-156189) — Act soon / Update:** Update ComfyUI-Manager to 3.43.2 or later (3.x custom node) or 4.4.2 or later (4.x package; current tag 4.7), rotate any Matrix, YouML, OpenArt, or ComfyWorkflows credentials previously saved on exposed instances, and keep ComfyUI bound to localhost or behind authentication.

### For app and server owners

- **[GitHub Actions &amp; Vercel/Netlify Preview Builds (massimotest2028 fork-PR campaign)](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-github-fork-pr-ci-secret-theft-massimotest2028) — Act now / Rotate credentials:** Immediately rotate any CI, preview-build, Vercel/Netlify, or cloud OIDC secrets visible to fork PR builds on December 18–19, delete leaked public Actions artifacts, and require maintainer approval before running fork PR builds.
- **[Canonical LXD](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-canonical-lxd-restricted-project-153047-153051-153056) — Act soon / Update:** Upgrade Canonical LXD to 4.0.18, 5.0.14, 5.21.12, or 6.10.4 (or later) immediately, especially on multi-tenant hosts using restricted projects or OVN.
- **[ZITADEL](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-zitadel-cross-org-impersonation-155597) — Act soon / Update:** Upgrade ZITADEL deployments to version 4.20.8 or later immediately; no configuration workaround is available.
- **[Eclipse Vert.x (vertx-auth-ldap)](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-eclipse-vertx-auth-ldap-153857) — Act soon / Update:** Upgrade io.vertx:vertx-auth-ldap to 4.5.38 (4.x) or 5.2.5 (5.x) and ensure LDAP directories disallow unauthenticated binds.
- **[GuruxDLMS.c](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-gurux-dlms-c-oob-write-155680) — Act soon / Update:** Upgrade GuruxDLMS.c to release 9.0.2608.1701 or apply commit 4046d8bfc70807992b6d310db24b8be2b307312f, and restrict network exposure of DLMS/COSEM endpoints.
- **[VoidAuth](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-voidauth-totp-mfa-bypass-155599) — Act soon / Mitigate:** Block or disable public passkey enrollment during password reset (/api/public/reset\_password/passkey/\*) at your reverse proxy until VoidAuth ships a patched release beyond v1.19.4, and monitor for unexpected passkey enrollments.
- **[XWiki Platform (JCaptcha Application)](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-xwiki-jcaptcha-rce-154997) — Act soon / Update:** Upgrade XWiki Platform to 16.10.18 or later, 17.10.10 or later, 18.4.2 or later, or 18.6.0-rc-1 or later.
- **[Monoscope](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-monoscope-sqli-154827) — Act soon / Update:** Upgrade Monoscope deployments to version 0.6.32 or later immediately.
- **[Xen Project Hypervisor (x86)](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-xen-xsa537-iommu-119786) — Act soon / Update:** Update x86 Xen hosts to the tip of your stable branch and apply xsa537.patch (Xen 4.20.x / xen-unstable) or xsa537-4.19.patch (Xen 4.17.x-4.19.x), or install your distribution's patched Xen packages.
- **[Backup and Staging by WP Time Capsule (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-wp-time-capsule-rce-107236) — Act soon / Update:** Update Backup and Staging by WP Time Capsule to version 1.22.30 or later before December 25, and remove any leftover restore helper files from the web root.
- **[useSend](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-usesend-signin-ato-155010) — Act soon / Update:** Upgrade self-hosted useSend deployments to version 1.11.1 or later and review recent sign-in logs for anomalous authentication attempts.
- **[Front End Users (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-wp-front-end-users-ato-83529) — Act soon / Update:** Update the Front End Users WordPress plugin to version 3.2.36 or later and audit WordPress administrator accounts for unauthorized changes.
- **[Red Hat Kernel Module Management Operator for OpenShift](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-redhat-openshift-kmm-155139) — Act soon / Mitigate:** Review Red Hat Security Bulletin RHSB-2026-022 and KB 7151436, restrict RBAC permissions to create or modify BootModuleConfig and Module custom resources to cluster administrators only, and apply Red Hat's remediation guidance.
- **[Canonical LXD](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-canonical-lxd-pki-mac-153038-153039) — Act soon / Update:** Upgrade Canonical LXD to 4.0.18, 5.0.14, 5.21.12, or 6.10.4 (or later) and verify PKI CRLs are kept current.
- **[SigNoz](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-signoz-clickhouse-sqli-155143) — Act soon / Update:** Upgrade SigNoz to version 0.156.0 or later.
- **[Sonatype Nexus Repository 3](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-sonatype-nexus-repo3-150117) — Act soon / Update:** Upgrade Sonatype Nexus Repository 3 to 3.98.0 or later, and review anonymous read permissions on Docker proxy repositories.
- **[XWiki File Manager Application](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-xwiki-filemanager-rce-155102) — Act soon / Update:** Upgrade the XWiki File Manager Application extension to version 2.1 or later via the XWiki Extension Manager.
- **[Floci (local AWS emulator)](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-floci-docker-host-takeover-156316-156317) — Act soon / Update:** Upgrade Floci to version 2.7.0 or later and bind port 4566 to localhost only so untrusted networks cannot reach the emulator.
- **[IBM ContextForge MCP Gateway](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-ibm-contextforge-mcp-gateway-127068) — Act soon / Update:** Upgrade IBM ContextForge MCP Gateway to v1.1.2 immediately, or set MCPGATEWAY\_ELICITATION\_ENABLED=false as a temporary workaround.
- **[HeadlessX](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-headlessx-default-creds-156301) — Act soon / Update:** Upgrade HeadlessX to v2.2.0, bind PostgreSQL and Redis ports to localhost only, set strong credentials, and rotate any exposed API keys.
- **[User Forms (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-wp-user-forms-privesc-115234) — Act soon / Update:** Update the User Forms WordPress plugin to version 1.3 or later and audit WordPress administrator accounts for unauthorized additions.
- **[WP Roster (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-wp-roster-ato-115238) — Act soon / Update:** Update the WP Roster WordPress plugin to version 2.35 or later and verify administrator email addresses.
- **[Photo &amp; Video Reviews for WooCommerce — PVR Media Reviews (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-wp-pvr-media-reviews-rce-128900) — Act soon / Update:** Update Photo &amp; Video Reviews for WooCommerce — PVR Media Reviews to version 1.3.8 or later and inspect upload directories for unexpected PHP files.
- **[Chat AI with Dispatcher (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-wp-chat-ai-dispatcher-file-delete-115258) — Act soon / Update:** Update Chat AI with Dispatcher to version 2.3 or later, or disable the public chat widget until patched.
- **[ComfyUI-Manager](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-comfyui-manager-cred-leak-156189) — Act soon / Update:** Update ComfyUI-Manager to 3.43.2 or later (3.x custom node) or 4.4.2 or later (4.x package; current tag 4.7), rotate any Matrix, YouML, OpenArt, or ComfyWorkflows credentials previously saved on exposed instances, and keep ComfyUI bound to localhost or behind authentication.
- **[Laminar](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-laminar-shared-eval-sqli-156142) — Act soon / Update:** Upgrade Laminar to v0.3.5 or later (latest release is v0.3.6).
- **[Portkey AI Gateway](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-portkey-ai-gateway-156320) — Act soon / Mitigate:** Restrict network access to the Portkey AI Gateway port and /log/stream immediately, build from main with commit 669825cbe89ee51569918b8f78a9db486fd69dd4, and rotate any LLM provider API keys if the gateway port was exposed.
- **[Oracle OpenGrok](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-oracle-opengrok-127465) — Act soon / Update:** Update Oracle OpenGrok from 1.15.0 to 1.15.1 and restrict HTTP access to trusted networks.
- **[TrustLynx SignBox (DMSS)](https://jluethe.github.io/patch-these/digests/2026-12-20/#item-trustlynx-signbox-128971) — Act soon / Update:** Update TrustLynx SignBox archive-file-system to 26.4.0.3 and ensure port 8096 is blocked from untrusted networks.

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
