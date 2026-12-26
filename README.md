# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 25 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-25.md) · [Structured data](data/2026-12-25.json)

Coverage: 25 December 2026. Updated: 25 Dec 2026 · 10:27 PM PST.

### Early signals: not yet verified

- **Not yet verified. Single source. New report. [Fortinet FortiOS (CAPWAP / cw\_acd)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-fortios-capwap-heap-overflow-2026-12):** Disable fabric allowaccess on all FortiGate interfaces (especially external and untrusted internal segments), restrict UDP 5246 exposure, and upgrade FortiOS to the latest vendor-supported maintenance release while watching for an official Fortinet PSIRT advisory. Source: [X (@pwn\_bug): Public disclosure of unauthenticated FortiOS &lt;= 8.0.0 CAPWAP (cw\_acd) heap overflow (Dec 25, 2026)](https://x.com/pwn_bug/status/2136391370592145837).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [Apple iOS and iPadOS](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-apple-ios-27-safari-chain-sl0pra1n-dec2026):** Update iPhone and iPad devices to iOS/iPadOS 27.3.1 or later immediately via Settings &gt; General &gt; Software Update. Source: [X (@XBToshi): Analysis of sl0pra1n iOS 27.0 Safari research chain (Dec 26, 2026)](https://x.com/XBToshi/status/2136627775221940290) · [MITRE CVE Record: CVE-2026-113897 (WebKit sandbox escape, CVSS 10.0)](https://www.cve.org/CVERecord?id=CVE-2026-113897).
- **Not yet verified. Independence unconfirmed. Exploitation report. [ByteDance UI-TARS-desktop](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-bytedance-ui-tars-desktop-mcp-rce-81735):** Update ByteDance UI-TARS-desktop to a build containing commit c2ad42e3eb9b27830db41a3e6f51ca7179d9b168 (PR #1918) immediately, and ensure MCP HTTP/SSE servers are bound only to localhost and protected by authentication. Source: [ExploitPulse: VulnCheck KEV listing report for CVE-2026-81735 (Dec 26, 2026)](https://exploitpulse.com/event/vulncheck-cve-2026-81735) · [MITRE CVE Record: CVE-2026-81735 (CVSS 10.0)](https://www.cve.org/CVERecord?id=CVE-2026-81735).

### For everyone

- **[Open Interpreter](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-open-interpreter-ci-secret-theft-2026-12) — Act now / Mitigate:** Stay on Open Interpreter releases published before December 22, 2026 07:31 UTC (pip 0.4.3, Workstation v0.2.281), pause auto-updates, and do not trust newly signed binaries solely on code-signature validity until maintainers publicly confirm that all exposed signing and release credentials have been rotated.
- **[Vestel Smart Life API](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-vestel-smart-life-api-authz-bypass-143802) — Act soon / Check applicability:** If you have a Vestel Smart Life account in Turkey created before April 15, 2024, check Vestel advisory VSA-5 for server-side remediation status, review home members, invitations, and linked third-party integrations for unauthorized access, and update the Vestel Smart Life app when updates are offered.
- **[JPKI利用者ソフト (JPKIMobile) for Android](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-jpki-android-browser-integration-157056) — Act soon / Update:** Update JPKI利用者ソフト (JPKIMobile) to version 2.5 or later via Google Play, or uninstall the app if it is no longer needed.
- **[Magnitude CLI (@magnitudedev/cli)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-magnitude-cli-acn-cors-rce-160023) — Act soon / Update:** Update @magnitudedev/cli to 0.1.4 or later before running the ACN local service on developer workstations.
- **[Apple macOS](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-apple-macos-metricmeasurement-lpe-113917-poc) — Act soon / Update:** Update macOS to Golden Gate 27.3, Tahoe 26.7.4, or Sequoia 15.8.4 (or later) if you have not yet installed Apple's December 2026 security updates.
- **[SABnzbd](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-sabnzbd-dns-rebinding-ghsa-xjqv) — Act soon / Update:** Upgrade SABnzbd to version 5.2.1 or later (or pull the patched package from your OS/NAS repository) and rotate your SABnzbd API key if you used the affected configuration.
- **[Model Context Protocol mcp-server-git](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-mcp-server-git-url-cred-leak-2026-12-25) — Act soon / Update:** Upgrade mcp-server-git to 2026.12.25 (MCP reference servers v2.10.0) and avoid embedding static personal access tokens in Git remote URLs.
- **[BlueZ](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-bluez-sdp-serializer-heap-overflow-159595) — Monitor / Mitigate:** Monitor your Linux distribution's BlueZ security updates and apply the patched package once released; disable Bluetooth on servers that do not require it.

### For app and server owners

- **[AdalFlow (PyPI)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-adalflow-pypi-backdoor-2026-12) — Act now / Rotate credentials:** Audit all Python environments, lockfiles, CI logs, container images, and internal mirrors for adalflow &gt;= 1.1.5, adalflow-runtime, acme-internal, or zz-probe-387217693. Do not rely on pip uninstall alone: remove ~/.cache/.adl/, \_adlrt.py, and zzzz\_adlrt.pth from site-packages (or rebuild affected hosts/images), pin to known-clean adalflow==1.1.4 if cached internally, and rotate all AI, cloud, SSH, GitHub, and CI secrets accessible to any affected machine.
- **[Open Interpreter](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-open-interpreter-ci-secret-theft-2026-12) — Act now / Mitigate:** Stay on Open Interpreter releases published before December 22, 2026 07:31 UTC (pip 0.4.3, Workstation v0.2.281), pause auto-updates, and do not trust newly signed binaries solely on code-signature validity until maintainers publicly confirm that all exposed signing and release credentials have been rotated.
- **[NEC UNIVERGE SV9100 UC Suite](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-nec-univerge-sv9100-uc-suite-113346) — Act now / Update:** Update UNIVERGE SV9100 UC Services to v7.7.4 immediately and restrict network exposure of Contact Center and InControl servers while patching.
- **[YOOtheme Pro (Joomla and WordPress)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-yootheme-pro-unauth-rce-154967) — Act now / Update:** Update YOOtheme Pro immediately to 5.0.60 or 4.5.37 (or newer), then audit your Joomla and WordPress filesystems, web server logs, and admin users for web shells and persistence before assuming the site is clean.
- **[Adminer](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-adminer-pdo-pgsql-preauth-rce-dec2026) — Act now / Update:** Upgrade deployed Adminer PHP files immediately to 6.3.4 or later and remove any stray older copies; no 5.x patch is listed. For Docker deployments, verify the Adminer version inside running containers rather than assuming pulling latest is patched, and rebuild or swap in 6.3.4 directly. Restrict access to the Adminer login page at the network or web-server layer (the login-ip plugin does not block this flaw), and inspect exposed installations for unauthorized file changes and rotate database credentials if tampering is suspected.
- **[bitget-wallet-skill (PyPI)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-bitget-wallet-skill-pypi-malware-2026-12) — Act now / Rotate credentials:** Check Python environments, lockfiles, and AI agent toolchains for bitget-wallet-skill (1.0.0–1.0.2); remove it immediately, audit any transactions initiated through it, move funds to new wallets, and rotate any private keys or mnemonics exposed on affected machines.
- **[Palo Alto Networks PAN-OS](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-paloalto-panos-globalprotect-0257-poc) — Act now / Update:** Upgrade PAN-OS immediately to a fixed release in your branch (12.1.4-h6 / 12.1.7, 11.2.4-h17+, 11.1.4-h33+, or 10.2.7-h34+ per Palo Alto Networks' advisory) and review GlobalProtect session logs for unauthorized VPN connections.
- **[Versity Gateway (versitygw)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-versitygw-ldap-filter-injection-64854) — Act soon / Update:** Upgrade versitygw to v1.7.0 or later immediately if using the LDAP IAM backend, and rotate S3 secret keys for LDAP-backed accounts on any previously exposed instance.
- **[OpenAirInterface oai-cn5g-amf](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-openairinterface-oai-cn5g-amf-dos-159363-159364) — Act soon / Update:** Upgrade oai-cn5g-amf to at least v2.2.2 to resolve CVE-2026-159364, restrict access to the AMF SBI interface to trusted core network peers, and monitor upstream OpenAirInterface releases for a fix to CVE-2026-159363.
- **[Huginn](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-huginn-authz-bypass-file-write-159644-159646-159647) — Act soon / Update:** Upgrade Huginn instances to v2026.12.25 promptly, especially multi-user deployments, and review existing Agents for unexpected service bindings or redirect targets.
- **[Huawei SmartHEMS / EMMA APP](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-huawei-smarthems-emma-auth-bypass-94234) — Act soon / Mitigate:** Check Huawei Digital Power's security bulletin (huawei-sa-EIABViSHP-14780399) for updated SmartHEMS / EMMA APP releases, apply vendor updates when available, and isolate SmartHEMS / EMMA management interfaces from untrusted adjacent networks.
- **[OpenSSL (CMS AuthEnvelopedData)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-openssl-cms-authenvelopeddata-poc-34182) — Act soon / Update:** Verify that servers and applications processing CMS AuthEnvelopedData messages are running OpenSSL 4.0.1+, 3.6.3+, or 3.5.7+ (or distribution-patched equivalents) and patch any lagging instances promptly.
- **[TastyIgniter (Core, User Extension, API Extension, Orange Theme)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-tastyigniter-core-ext-theme-dec2026) — Act soon / Update:** Update tastyigniter/core to 4.6.5, ti-ext-user to 4.4.3, ti-theme-orange to 4.6.2, and ti-ext-api to 4.6.6, then audit superuser accounts and recent payment totals for anomalies.
- **[SQLite (FTS5)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-sqlite-fts5-heap-overflow-154740) — Act soon / Mitigate:** Do not open untrusted SQLite database files or allow untrusted SQL queries against FTS5 tables in SQLite 3.55.0 or earlier; apply upstream commit 2e21a28e if building SQLite from source, or watch for the next official SQLite and OS distribution security release.
- **[NocoBase (@nocobase/plugin-file-manager)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-nocobase-file-manager-authz-rce-159697) — Act soon / Update:** Upgrade NocoBase to 2.2.65 or newer to apply commit fd91f574 and enforce authorization on storage association updates.
- **[JetBrains Hub](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-jetbrains-hub-gws-group-privesc-159714) — Act soon / Update:** Upgrade JetBrains Hub to 2026.3.2121 or later and review synchronized Google Workspace group mappings and administrative role assignments.
- **[EasyCalcCheck Plus (Joomla plugin)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-easycalccheck-plus-joomla-silent-security-release-dec2026) — Act soon / Update:** Update EasyCalcCheck Plus on Joomla 5 to 5.2.6.2 Pro and on Joomla 6 to 6.2.1.1 (Free or Pro) promptly. If your Joomla site sits behind a CDN or reverse proxy, verify that Behind Load Balancer is enabled in Joomla Global Configuration.
- **[ai-jail](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-ai-jail-git-metadata-sandbox-escape-160020) — Act soon / Update:** Update ai-jail to version 3.10.2 or later before running untrusted or AI-agent workloads in Git workspaces with --protect-git-metadata.
- **[Dell System Update](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-dell-system-update-cmdi-152239) — Act soon / Update:** Update Dell System Update (DSU) on managed servers and automation hosts to version 2.3.0.2 or later per Dell advisory DSA-2026-553.
- **[Websoft9](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-websoft9-apphub-auth-bypass-160024-160025) — Act soon / Update:** Upgrade Websoft9 to 2.4.7 or later and rotate any control-plane API keys or hosted management credentials if untrusted workloads share the websoft9 Docker network.
- **[Magnitude CLI (@magnitudedev/cli)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-magnitude-cli-acn-cors-rce-160023) — Act soon / Update:** Update @magnitudedev/cli to 0.1.4 or later before running the ACN local service on developer workstations.
- **[Taskosaur](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-taskosaur-jira-sync-tenant-takeover-160021) — Act soon / Update:** Upgrade multi-tenant Taskosaur deployments to version 0.1.4 or later.
- **[ngx\_mruby (nginx-module-mruby)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-ngx-mruby-smuggling-auth-bypass-dec2026) — Act soon / Update:** Upgrade ngx\_mruby / nginx-module-mruby deployments to 2.8.3 (2.x branch) or 3.0.0-rc.5 (3.x branch) and reload nginx.
- **[HexaCluster pg\_dbms\_job (PostgreSQL extension)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-pg-dbms-job-role-reset-privesc-160039) — Act soon / Update:** Upgrade pg\_dbms\_job to version 2.2, update the installed extension library, and restart PostgreSQL.
- **[WordPress Noptin plugin (newsletter-optin-box)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-wordpress-noptin-csrf-152531) — Act soon / Update:** Update the Noptin WordPress plugin (newsletter-optin-box) to version 4.5.2 or later.
- **[WordPress Abandoned Cart Lite for WooCommerce (woocommerce-abandoned-cart)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-wordpress-abandoned-cart-lite-csrf-152469) — Act soon / Update:** Update Abandoned Cart Lite for WooCommerce (woocommerce-abandoned-cart) to version 7.0.1 or later.
- **[TemPlaza TZ Portfolio+ / TZ Portfolio (Joomla extension)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-tz-portfolio-plus-2-7-6-unauth-sqli) — Act soon / Update:** Update TZ Portfolio to 5.1.1 or TZ Portfolio+ to 2.7.6. If running TZ Portfolio+ on Joomla 3, 4, or 5.0–5.3, review the mySites.guru setup warning before installing so the site is not left partially upgraded with vulnerable files.
- **[Argo CD](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-argocd-credential-exposure-authz-dos-dec2026) — Act soon / Update:** Upgrade Argo CD to 3.4.15, 3.5.9, or 3.6.3 (or newer) to remediate all six vulnerabilities. Migrate off end-of-life 2.x releases.
- **[strongSwan](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-strongswan-x509-oid-auth-bypass-132820) — Act soon / Update:** Upgrade strongSwan to version 6.2.0 or apply the vendor patch for older releases, especially on IPsec deployments using X.509 certificate authentication.
- **[wolfSSL](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-wolfssl-mtls-cert-bypass-silent-fixes-dec2026) — Act soon / Update:** Upgrade wolfSSL deployments—especially servers using mutual TLS (such as nginx built with wolfSSL)—to v5.9.6 or later, and track the next wolfSSL release for fixes to the two remaining OpenSSL-compatibility certificate verification issues (#23152 and #23153).
- **[Docusnap Server](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-docusnap-server-deserialization-rce-108172) — Act soon / Update:** Upgrade Docusnap Server to 14.0.2895.26300 (14.x) or 15.0.528.26302 or later (15.x), and restrict network access to the Docusnap HTTPS API to trusted discovery clients and management segments.
- **[imperia CMS](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-imperia-cms-siteactive-ssti-rce-110355) — Act soon / Update:** Upgrade imperia CMS to version 11.8.0 or later immediately, and restrict external access to cgi-bin/site\_active.pl until patched.
- **[InfoScale License Management Service (LMS)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-infoscale-lms-cmdi-112890) — Act soon / Update:** Upgrade InfoScale License Management Service (LMS) to version 9.2.0 or later per InfoScale Security Bulletin KB 1000766234, and ensure licensing and management interfaces are isolated from untrusted networks.
- **[Haivision Streamhub](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-haivision-streamhub-cmdi-150061) — Act soon / Update:** Upgrade Haivision (Aviwest) Streamhub to version 4.4.9 or later and restrict administrative interfaces to trusted management networks.
- **[RSA Authentication Manager](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-rsa-auth-manager-ctkip-rce-103052) — Act soon / Update:** Apply RSA Authentication Manager patch 8.9 P4, 8.8 P5, or 8.7 SP2 P8 immediately and restrict exposure of the CT-KIP web service where not required.
- **[Haivision Streamhub](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-haivision-streamhub-auth-bypass-150062) — Act soon / Update:** Upgrade Haivision (Aviwest) Streamhub to version 4.4.9 or later (4.0.0 fixes CVE-2026-150062; 4.4.9 also resolves the companion Streamhub command injection flaw) and restrict administrative and WebSocket interfaces to trusted management networks.
- **[OpenClaw mcporter](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-openclaw-mcporter-dns-rebinding-159434) — Act soon / Update:** Upgrade mcporter to v0.20.1 or later. If accessed via Docker (e.g., host.docker.internal), LAN hostnames, or a reverse proxy, explicitly allowlist those hosts with --allow-host (or allowedHosts in serveHttp).
- **[MIT Kerberos 5](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-mit-krb5-kdb-memory-corruption-144715) — Act soon / Update:** Upgrade MIT Kerberos 5 (krb5) KDC and kadmind deployments to version 1.22.4 or apply the vendor distribution security update.
- **[authentik](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-authentik-auth-bypass-160086-160087) — Act soon / Update:** Upgrade authentik and its proxy outposts to 2026.5.9 (2026.5 branch) or 2026.8.7 (2026.8 branch) or later.
- **[jackc/pgx](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-jackc-pgx-tls-verify-ca-160082) — Act soon / Update:** Upgrade github.com/jackc/pgx/v5 to v5.14.0 or later and rebuild Go services; prefer sslmode=verify-full or configure an explicit sslrootcert where applicable.
- **[OpenSign](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-opensign-otp-account-takeover-160093) — Act soon / Update:** Upgrade OpenSign deployments to v3.3.1 or later and review recent AuthLoginAsMail sessions for unexpected sign-ins.
- **[Teable](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-teable-apple-signin-takeover-160088) — Act soon / Update:** Upgrade Teable to release.2026-11-26T23-38-15Z.4093 or later (or disable Sign in with Apple until upgraded).
- **[Portainer](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-portainer-container-recreate-authz-160085) — Act soon / Update:** Upgrade Portainer to 2.45.5 (2.x) or 3.2.0 (3.x) or later, especially on multi-tenant instances where non-admin users share Docker environments.
- **[Solace Event Broker (PubSub+)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-solace-event-broker-web-transport-overflow-146900) — Act soon / Update:** Upgrade Solace Event Brokers to 10.8.1.638, 10.25.0.435, 10.26.0.9280, or 10.26.11.15216 (or later). If immediate upgrade is not possible, disable the web transport service on broker nodes.
- **[vLLM](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-vllm-responses-mcp-cred-leak-ghsa-q476) — Act soon / Update:** Upgrade vllm to version 0.27.0 or later. If you cannot upgrade immediately, avoid passing MCP transport credentials (headers/authorization) through the non-Harmony POST /v1/responses path and rotate any MCP credentials that may have been exposed.
- **[Stellar Cyber Agent Sensor for Windows](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-stellar-cyber-agent-sensor-cmdi-90665) — Act soon / Update:** Upgrade Stellar Cyber Agent Sensor for Windows to version 6.6.0 or later and verify that sensor configuration files and management channels are restricted to administrators.
- **[@smenikdov/libreoffice-convert](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-smenikdov-libreoffice-convert-cmdi-160131) — Act soon / Update:** Upgrade @smenikdov/libreoffice-convert to version 1.0.6 or later and validate output paths and file extensions strictly before passing them to conversion helpers.
- **[wvp-GB28181-pro](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-wvp-gb28181-pro-apikey-privesc-160127) — Act soon / Mitigate:** Build from a revision including commit 6aa658cdabd9782a8ef3769c2db5d12b471a2fc7 (or wait for the next tagged release), restrict access to the management interface, and audit/revoke any unexpected API keys.
- **[Bigship REST API (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-wordpress-bigship-rest-api-115737) — Act soon / Update:** Update the Bigship REST API WordPress plugin to version 1.0.11 or later, review access logs for unauthorized REST requests, and rotate WooCommerce REST API keys if the site ran a vulnerable version.
- **[SABnzbd](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-sabnzbd-dns-rebinding-ghsa-xjqv) — Act soon / Update:** Upgrade SABnzbd to version 5.2.1 or later (or pull the patched package from your OS/NAS repository) and rotate your SABnzbd API key if you used the affected configuration.
- **[Model Context Protocol mcp-server-git](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-mcp-server-git-url-cred-leak-2026-12-25) — Act soon / Update:** Upgrade mcp-server-git to 2026.12.25 (MCP reference servers v2.10.0) and avoid embedding static personal access tokens in Git remote URLs.
- **[Dropbear SSH](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-dropbear-ssh-permitopen-streamlocal-159628) — Monitor / Update:** Update Dropbear SSH to 2026.95 during regular maintenance, prioritizing systems or embedded devices that rely on authorized\_keys permitopen restrictions.
- **[BlueZ](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-bluez-sdp-serializer-heap-overflow-159595) — Monitor / Mitigate:** Monitor your Linux distribution's BlueZ security updates and apply the patched package once released; disable Bluetooth on servers that do not require it.
- **[css-select](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-css-select-sibling-dos-160132) — Monitor / Mitigate:** Monitor fb55/css-select PR #1995 for a patched release; in the meantime, cap input HTML size and processing time when running CSS selectors over untrusted documents.
- **[llm-d-router](https://jluethe.github.io/patch-these/digests/2026-12-25/#item-llm-d-router-pd-sidecar-oom-160128) — Monitor / Mitigate:** Deploy a build including commit 4045091a8686bfaa6e03f09335b6849d94069b92 (PR #5295) or wait for the next release, and enforce request size and pod memory limits on pd-sidecar.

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
