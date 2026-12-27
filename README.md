# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 26 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-26.md) · [Structured data](data/2026-12-26.json)

Coverage: 26 December 2026. Updated: 26 Dec 2026 · 10:22 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. Exploitation report. [ILIAS](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-ilias-shibboleth-lti-rce-80428):** Treat as urgent if you run ILIAS: verify you are on 9.22, 10.10, 11.3, or later, and review logs for unexpected requests to LTI authentication and Shibboleth logout endpoints while awaiting CISA KEV confirmation. Source: [ExploitPulse: ILIAS CVE-2026-80428 listed in VulnCheck KEV (2026-12-26)](https://exploitpulse.com/event/ilias-ilias-2026-12-26) · [MITRE CVE-2026-80428 record](https://www.cve.org/CVERecord?id=CVE-2026-80428).
- **Not yet verified. Independence unconfirmed. Exploitation report. [Tenda RX3 router](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-tenda-rx3-cmdi-136549):** Disable remote web management (WAN access to /goform/SetRemoteWebCfg) immediately, restrict router administration to trusted LAN hosts, check for unauthorized configuration changes, and monitor Tenda for a firmware update or replace the router if unsupported. Source: [ExploitPulse: Tenda RX3 CVE-2026-136549 listed in VulnCheck KEV (2026-12-26)](https://exploitpulse.com/event/tenda-rx3-firmware-2026-12-26) · [MITRE CVE-2026-136549 record](https://www.cve.org/CVERecord?id=CVE-2026-136549).
- **Not yet verified. Independence unconfirmed. Exploitation report. [SEPPmail GINA](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-seppmail-gina-self-reg-exploitation-dec2026):** Check SEPPmail's official incident notice and status page immediately if you operate SEPPmail GINA on-premises appliances: verify whether GINA HTTPS port 443 should remain closed and confirm hotfix 15.1.2.2 availability directly with SEPPmail before re-enabling the portal. Source: [SMTPedia: SEPPmail Shuts Its GINA Encrypted Email Portal After Attackers Exploit a Self-Registration Flaw](https://smtpedia.com/seppmail-gina-encrypted-email-portal-disabled-self-registration-flaw/) · [Bluesky post by @smtpedia.bsky.social](https://bsky.app/profile/smtpedia.bsky.social/post/3n5kxnewgus27).
- **Not yet verified. Independence unconfirmed. New report. [Linux kernel](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-linux-kernel-net-sched-qdisc-regraft-lpe-dec2026):** On multi-tenant, shared, or exposed Linux servers and workstations, restrict unprivileged user namespaces (for example via kernel.unprivileged\_userns\_clone=0, user.max\_user\_namespaces=0, or AppArmor userns restrictions where compatible with your workloads) and monitor your Linux distribution for kernel updates incorporating the net/sched qdisc re-graft patch. Source: [Linux netdev mailing list: \[PATCH\] net/sched: reject re-grafting existing qdiscs onto another TX queue (Alexis Guerin, 2026-12-26)](https://lore.kernel.org/all/7A-L0Vts7lD_c6_kIqAQGoW8RGKzQuxep8SUXWWuK09qoRSjTYP5xUEJ1MXu4r2g5pjlQlepGd_voPVshvTt4YrIlkDbPXfRDnI679Hiw5s=@proton.me/) · [X post by @nasm\_re disclosing Linux LPE 0-day and netdev patch](https://x.com/nasm_re/status/2136881720917995699).
- **Not yet verified. Single source. New report. [D-Link DCS-6501LH camera](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-dlink-dcs6501lh-cmdi-160176):** Keep D-Link DCS-6501LH cameras isolated on a segmented local network with no direct internet exposure, check D-Link support for firmware updates, or replace unsupported cameras. Source: [VulDB 465490: D-Link DCS-6501LH 3.03.02 OS command injection (CVE-2026-160176)](https://vuldb.com/vuln/465490).
- **Not yet verified. Independence unconfirmed. New report. [Gin (gin-gonic/gin)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-gin-security-fixes-dec27):** Check whether you run Gin, especially BasicAuth with configured accounts or trailing-slash redirects behind a proxy that sets X-Forwarded-Prefix; watch for a Gin release or advisory that includes these fixes. Source: [gin-gonic/gin PR #5053: reject colon in BasicAuth username to prevent credential collision (merged Dec 27, 2026)](https://github.com/gin-gonic/gin/pull/5053) · [gin-gonic/gin PR #4923: root the trailing-slash redirect after X-Forwarded-Prefix is sanitized (merged Dec 27, 2026)](https://github.com/gin-gonic/gin/pull/4923).

### For everyone

- **[epismo (npm)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-epismo-npm-malware-ghsa-h7vp) — Act now / Rotate credentials:** Check lockfiles, npm caches and developer machines for epismo@1.42.0; on any machine that installed or ran it, rotate all secrets and keys from a separate clean computer, remove the package, and rebuild or thoroughly audit the host.
- **[Samsung Magician](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-samsung-magician-ipc-rce-109079) — Act soon / Mitigate:** Check Samsung Semiconductor's download page for a Samsung Magician release newer than 9.0.1 on Windows and macOS, and avoid browsing untrusted websites while Magician is running until updated.
- **[MuseHub](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-musehub-windows-updater-lpe-160204) — Act soon / Update:** Update MuseHub on Windows to version 3.4.0 (2335) or later.
- **[Project Zomboid](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-project-zomboid-lua-sandbox-escape-160203) — Act soon / Update:** Update Project Zomboid clients and dedicated servers to Build 42.23 or later before loading community or third-party mods.
- **[Volumio](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-volumio-socketio-cmdi-160415) — Act soon / Update:** Update Volumio to 4.264 or later, and keep port 3000 off untrusted networks.
- **[AnyModelBot](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-anymodelbot-html-preview-cors-160108) — Monitor / Update:** Update AnyModelBot to version 0.1.44 or later.

### For app and server owners

- **[Apinizer API Gateway](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-apinizer-api-gw-auth-bypass-160189-160191) — Act now / Update:** Upgrade PruvaSoft Apinizer API Gateway to 2027.01.02 or later immediately, and restrict network access to the API Gateway Manager and Cache Module interfaces while patching.
- **[AsyncSSH](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-asyncssh-x509-auth-bypass-ghsa-hpxj) — Act now / Update:** Upgrade asyncssh to 2.25.0 or later immediately. If you cannot upgrade yet and do not need X.509 certificates, uninstall pyOpenSSL; otherwise set x509\_trusted\_certs=None on clients and remove X.509 cert-authority and subject= entries from server authorized\_keys.
- **[epismo (npm)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-epismo-npm-malware-ghsa-h7vp) — Act now / Rotate credentials:** Check lockfiles, npm caches and developer machines for epismo@1.42.0; on any machine that installed or ran it, rotate all secrets and keys from a separate clean computer, remove the package, and rebuild or thoroughly audit the host.
- **[translate5](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-translate5-obsolete-worker-api-105084) — Act soon / Update:** Upgrade translate5 to 7.40.6 or the latest 7.49.x release, and restrict network access to internal worker endpoints.
- **[OCO-Server](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-oco-server-deploy-rule-authz-160090) — Act soon / Update:** Upgrade OCO-Server to 1.3.0 or later and audit recent deployment rules created by non-admin users.
- **[OpenStack Glance](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-openstack-glance-ssrf-ossa-2026-038) — Act soon / Update:** Upgrade OpenStack Glance to 30.2.1 (2025.1/epoxy), 31.1.1 (2025.2/flamingo), or 32.0.1 (2026.1/gazpacho), and configure explicit import\_filtering\_opts host restrictions if using web-download or HTTP stores.
- **[WordPress Webcomic plugin](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-wordpress-webcomic-unauth-poi-132059) — Act soon / Mitigate:** Disable and remove the Webcomic plugin if not strictly required, or apply virtual patching/WAF rules until an official fix is released.
- **[VikBooking Hotel Booking Engine &amp; PMS (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-wordpress-vikbooking-csrf-158759) — Act soon / Update:** Update the VikBooking Hotel Booking Engine &amp; PMS WordPress plugin to version 1.8.25 or later.
- **[Moyasar Payments (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-moyasar-payments-callback-bypass-160083) — Act soon / Update:** Update the Moyasar Payments WordPress plugin to 8.4.4 or later and audit recent WooCommerce orders for mismatched or reused Moyasar payment IDs.
- **[Text To Speech TTS Accessibility (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-wordpress-text-to-audio-poi-158772) — Act soon / Update:** Update the Text To Speech TTS Accessibility (text-to-audio) WordPress plugin to 2.4.5 or later.
- **[Order Limit for WooCommerce (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-wordpress-wc-order-limit-csrf-159023) — Act soon / Update:** Update the Order Limit for WooCommerce (wc-order-limit-lite) WordPress plugin to 4.0.2 or later.
- **[Kroki](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-kroki-v0-39-0-rce-security-fixes) — Act soon / Update:** Upgrade Kroki server and all companion container images to v0.39.0 promptly, especially on internet-facing or multi-tenant diagram rendering instances.
- **[MySqlConnector](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-mysqlconnector-tls-cert-validation-160212) — Act soon / Update:** Upgrade .NET applications using MySqlConnector to version 3.1.0 or later, and review connection strings if you rely on MariaDB zero-configuration TLS (which now requires explicitly setting DeferCertificateValidation=True).
- **[dots.ocr](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-dots-ocr-gradio-demo-rce-160205) — Act soon / Mitigate:** Do not expose demo/demo\_gradio\_batch.py on untrusted networks; bind server\_name to 127.0.0.1, place it behind authentication, or disable the script panel until an upstream fix is released.
- **[Project Zomboid](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-project-zomboid-lua-sandbox-escape-160203) — Act soon / Update:** Update Project Zomboid clients and dedicated servers to Build 42.23 or later before loading community or third-party mods.
- **[Ycode](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-ycode-verifyapiauth-bypass-160235) — Act soon / Update:** Update Ycode to version 1.43.0 or later and rotate any API keys if an affected instance was exposed.
- **[PGYER CodeFever](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-pgyer-codefever-resetpassword-ato-160227) — Act soon / Update:** Update PGYER CodeFever to commit 21078db (PR #240) or later and audit recent password-reset activity.
- **[Kotori](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-kotori-get-timedelta-eval-rce-160222) — Act soon / Update:** Deploy Kotori with commit dc2984d7 (or the next release after 0.29.1) and restrict network access to the Kotori HTTP export API.
- **[Engine.IO](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-engine-io-websocket-upgrade-dos-160211) — Act soon / Update:** Update Engine.IO 3.x deployments to 3.6.3; for 4.x–6.x deployments, watch for the next Engine.IO release past 6.6.13 (or apply commit 6bc7358f) and ensure process supervision is in place.
- **[Kener](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-kener-manualupdate-privesc-160206) — Act soon / Update:** Update Kener to version 4.3.2 or later.
- **[rustguac](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-rustguac-token-privesc-160239-160240) — Act soon / Update:** Update rustguac to version 1.15.5 or later and audit existing API tokens.
- **[Ryot](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-ryot-public-profile-authz-160231) — Act soon / Update:** Update Ryot to version 10.7.1 or later and rotate integration credentials and API tokens if public profiles or shared links were enabled.
- **[WordPress Smart Admin Assistant](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-wordpress-smart-admin-assistant-csrf-159325) — Act soon / Update:** Update the Smart Admin Assistant WordPress plugin to version 2.4.6 or later.
- **[Apache MINA SSHD](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-apache-mina-sshd-2-21-0-auth-dos-dec2026) — Act soon / Update:** Upgrade Apache MINA SSHD dependencies in Java SSH servers and clients to 2.21.0 or 3.0.0-M8.
- **[EasyDiscuss (Joomla extension)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-joomla-easydiscuss-sqli-156692) — Act soon / Update:** Update EasyDiscuss for Joomla to version 5.0.21 or later immediately.
- **[JS Jobs (Joomla extension)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-joomla-js-jobs-sqli-authz-156691) — Act soon / Update:** Upgrade JS Jobs for Joomla to version 1.6.0 or later, ensure PHP is updated to a supported 8.1+ release, and review applicant/resume records for unauthorized modifications.
- **[BreezingForms NG (Joomla extension)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-joomla-breezingforms-ng-codei-156694-156695) — Act soon / Update:** Upgrade BreezingForms NG for Joomla to version 6.1.5 or later and audit existing HTML5 upload directories for exposed visitor files.
- **[eventsource (npm)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-eventsource-tls-cert-validation-54430) — Act soon / Update:** Upgrade the eventsource npm dependency to 3.0.0 or later (or explicitly set rejectUnauthorized: true if temporarily constrained to 2.x).
- **[Masteriyo - LMS (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-wordpress-masteriyo-lms-csrf-152341) — Act soon / Update:** Update the Masteriyo - LMS WordPress plugin to version 3.5.3 or later.
- **[HikaShop (Joomla extension)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-hikashop-joomla-privesc-ato-157922-156700) — Act soon / Update:** Update HikaShop for Joomla to version 6.8.6 or later.
- **[Dozzle (Docker log viewer)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-dozzle-notifications-csrf-160333) — Act soon / Update:** Update Dozzle to version 11.6.0 or later, and review notification rules and webhook dispatchers for entries you did not create.
- **[BwPostman (Joomla extension)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-bwpostman-joomla-subscriber-idor-156699) — Act soon / Update:** Update BwPostman for Joomla to version 4.4.0 or later.
- **[Ash (Elixir framework)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-ash) — Act soon / Update:** Update Ash to 3.43.0 or later. The advisories recommend setting config :ash, :keyset\_signing\_secret so keysets are encrypted.
- **[pnpm package manager](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-pnpm) — Act soon / Update:** Update pnpm to 10.34.10, 11.28.0 or 12.7.0 or later on your release line. Until then, avoid running pnpm install in repositories you do not trust, and if you did, rotate registry tokens that were in the environment.
- **[OpenSign](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-opensign-default-password-160414) — Act soon / Mitigate:** If you run OpenSign, restrict access to the login page and the Parse API to trusted networks until a fixed release is published, and watch for unexpected contact logins or password changes.
- **[xmlseclibs (PHP XML security library)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-xmlseclibs-empty-hmac-160417) — Act soon / Update:** Update robrichards/xmlseclibs to 3.2.1 or later on the 3.x line, or 5.0.3 or later on the 4.x/5.x line, and confirm the application always loads a non-empty verification key before checking signatures.
- **[Dify](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-dify-execution-bindings-path-traversal-160079) — Act soon / Mitigate:** If you self-host Dify, keep the Execution Bindings component off untrusted networks and watch the Dify releases for a fix for CVE-2026-160079.
- **[JoomRecipe (Joomla extension)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-joomrecipe-security-releases-6-11-1) — Act soon / Update:** Update JoomRecipe to 6.11.1 or later, including sites already updated to 6.11.0.
- **[SIGE - Simple Image Gallery Extended (Joomla extension)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-sige-joomla-image-access-6-3-0-0) — Act soon / Update:** On Joomla 6, update to SIGE 6.3.0.0 or later first, then SIGE Editor Button 6.1.0.0 or later. On Joomla 5, update to SIGE 5.3.1.3 or later and SIGE Editor Button 5.2.2.2 or later. After updating on Joomla 6, check the new Allowed image folders setting.
- **[Apache ActiveMQ Classic](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-apache-activemq-websocket-rce-149118) — Act soon / Update:** Upgrade Apache ActiveMQ to 5.19.13 or later on the 5.x line, or 6.4.1 or later on the 6.x line. If you cannot upgrade yet, disable any WS or WSS connector you do not use.
- **[AshJsonApi (ash\_json\_api)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-ash-json-api) — Act soon / Update:** Update ash\_json\_api to 1.9.0 or later.
- **[supunfernando-bail (npm)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-supunfernando-bail-npm-malicious) — Act soon / Check applicability:** Check lockfiles, node\_modules and build logs for supunfernando-bail (0.0.27 or 0.0.28); if it was installed, remove it and review which WhatsApp newsletter channels the linked account follows.
- **[APITable](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-apitable-automation-ssrf-160390) — Act soon / Update:** Update APITable to 1.14.0-beta.1 or later, and review automation robots and their run history for requests to internal or metadata addresses.
- **[fused-render](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-fused-render-dns-rebinding-160238) — Act soon / Update:** Update fused-render to 0.9.62 or later (0.9.64 is the newest release) on machines that run it locally.
- **[VaulTLS](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-vaultls-acme-revoke-160447) — Act soon / Update:** Update VaulTLS to 1.5.0 or later, and check for certificates that were revoked unexpectedly.
- **[Portabase](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-portabase-legacy-restore-master-key-160449) — Act soon / Update:** Update Portabase to 1.39.3 or later; if an untrusted organization manager could restore backups on an affected version, rotate stored database passwords and channel secrets.
- **[DBMail](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-dbmail-cram-md5-auth-bypass-159221) — Act soon / Update:** Update DBMail to 3.5.7 or later, and disable CRAM-MD5 or stop storing cleartext passwords where possible.
- **[Schmitech ORBIT](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-schmitech-orbit-sqli-160230) — Act soon / Update:** Update Schmitech ORBIT to 2.3.7 or later (2.4.2 is the newest release), and review operator accounts and admin sessions.
- **[Dagu](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-dagu-agent-session-authz-160115) — Act soon / Update:** Update Dagu to 2.27.0 or later (2.32.0 is the newest release), and review workspace members with viewer access.
- **[Homelable](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-homelable-unifi-credential-disclosure-160103) — Act soon / Update:** Update Homelable to 4.0.0 or later, and rotate the UniFi controller credentials if an untrusted user could reach an older version.
- **[Mouthful](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-mouthful-oauth-password-login-160445) — Act soon / Mitigate:** Check whether you run Mouthful 1.1.1 through 1.2.0; until a fix is released, keep the admin login endpoint off the public internet or restrict it.
- **[DoraCMS](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-doracms-users-route-authz-160145) — Act soon / Mitigate:** Check whether you self-host DoraCMS 1.1.0 or 1.1.1; no vendor fix is available, so restrict access to the users route until one is.
- **[MeTube](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-metube-ffmpeg-ssrf-ghsa-4ww3) — Monitor / Update:** Update self-hosted MeTube containers to alexta69/metube:2026.12.24 (or ghcr.io/alexta69/metube:2026.12.24) or later, and keep ALLOW\_PRIVATE\_ADDRESSES disabled unless needed.
- **[MCP Inspector (@modelcontextprotocol/inspector)](https://jluethe.github.io/patch-these/digests/2026-12-26/#item-mcp-inspector-focus-hijack-ghsa-xxr8) — Monitor / Update:** Update @modelcontextprotocol/inspector to 2.21.0 or later (or 1.0.10 on v1, which reaches end of support on January 1, 2027), clear stale npx caches, and avoid pasting API keys into Inspector while untrusted MCP Apps are open.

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
