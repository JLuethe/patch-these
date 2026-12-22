# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 21 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-21.md) · [Structured data](data/2026-12-21.json)

Coverage: 21 December 2026. Updated: 21 Dec 2026 · 4:37 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. Exploitation report. [ClickDimensions (Microsoft Dynamics 365 / Entra ID integration)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-clickdimensions-entra-app-secret-abuse):** Revoke the Entra ID client secret used for ClickDimensions, audit the affected app's sign-in logs and secrets, enforce MFA on the app owner account, and wait for ClickDimensions' guidance before creating a replacement secret. Source: [Huntress (@HuntressLabs) on X (2/6): Unauthorized abuse of ClickDimensions Entra ID app secrets across 18 tenants](https://x.com/HuntressLabs/status/2135096055909773632) · [Huntress (@HuntressLabs) on X (6/6): Remediation guidance for ClickDimensions customers](https://x.com/HuntressLabs/status/2135096512036454419).
- **Not yet verified. Independence unconfirmed. New report. [ZLMediaKit](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-zlmediakit-rtmp-h264-overflow-path-traversal):** Restrict unauthenticated RTMP ingest access on ZLMediaKit servers, inspect your build against upstream commits 29055ee and 4a1b5f4, and watch ZLMediaKit for a tagged release or formal advisory. Source: [@vulnessai on X: ZLMediaKit RTMP H.264 SPS/PPS stack buffer overflow](https://x.com/vulnessai/status/2134903338613481787) · [@vulnessai on X: ZLMediaKit RTMP stream-name path traversal](https://x.com/vulnessai/status/2134903375192097146).
- **Not yet verified. Single source. New report. [ArcKit (tractorjuice/arc-kit)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-arckit-pages-doc-leak-ghsa-f8vj):** If you publish ArcKit GitHub Pages sites from private repositories, inspect your published docs/manifest.json and site health files for sensitive document text, pull the fix from PR #1287 once released, and watch for GHSA-f8vj-r9wv-68p7. Source: [tractorjuice/arc-kit PR #1287: security fix for GHSA-f8vj-r9wv-68p7](https://github.com/tractorjuice/arc-kit/pull/1287).
- **Not yet verified. Independence unconfirmed. New report. [Pimcore](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-pimcore-twig-mail-sandbox-ghsa-934g-388r):** Watch for Pimcore's upcoming security release and published advisories (GHSA-934g-8qhj-739j, GHSA-388r-77x5-wxjw), restrict who can edit Twig templates or supply Email document params, and plan to upgrade as soon as patched releases ship. Source: [pimcore/pimcore PR #19875: Block rendering of document editables in sandboxed templates (GHSA-388r-77x5-wxjw)](https://github.com/pimcore/pimcore/pull/19875) · [pimcore/pimcore PR #19832: Render mail params as literal text in Email documents (GHSA-934g-8qhj-739j)](https://github.com/pimcore/pimcore/pull/19832).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [Apple macOS (ImageIO SGI reader)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-apple-imageio-sgi-patch-bypass-20634-20675):** Keep macOS updated to the latest supported release (macOS 27.x if eligible), treat untrusted SGI/image files cautiously on macOS 26 and macOS 14, and watch Apple security updates for follow-up ImageIO fixes. Source: [George Karchemsky: One Format, Two Vulnerabilities, Four Fixes (ImageIO SGI reader)](https://gkarchemsky.com/posts/one-format-two-vulnerabilities-four-fixes/) · [Apple Security Releases HT126346 (original Feb 2026 ImageIO fixes)](https://support.apple.com/en-us/126346).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [Apple Safari, iOS, iPadOS, macOS, and visionOS](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-apple-safari-webkit-poc-145404):** Check whether your Apple devices (iOS, iPadOS, macOS, Safari, visionOS) are already running 27.3 (or iPadOS 26.7.4) while monitoring for independent confirmation of the reported public PoC. Source: [Apple Security Releases HT150141 (CVE-2026-145404)](https://support.apple.com/en-us/150141) · [Apple Security Releases HT150142 (CVE-2026-145404)](https://support.apple.com/en-us/150142).
- **Not yet verified. Single source. New exploit or fix bypass. [Minecraft Bedrock Edition](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-minecraft-bedrock-quickjs-escape-1-26-71):** Update Minecraft Bedrock Edition to version 1.26.71 or later before loading third-party worlds, add-ons, or behavior packs. Source: [theaddonn: A QuickJS Sandbox Escape in Minecraft Bedrock (patched in 1.26.71)](https://theaddonn.dev/writing/mcbe-qjs2shell/).
- **Not yet verified. Single source. New exploit or fix bypass. [Google Messages (Android)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-google-messages-rcs-zeroclick-rce):** Ensure Google Messages on Android is updated to the latest version via Google Play (build 329290063 or later). Source: [Tower of Hanoi: From RCS Path Traversal to Zero-Click RCE in Google Messages](https://towerofhanoi.it/writeups/google-messages-rcs-rce/).
- **Not yet verified. Single source. New report. [cli-mcp-server (PyPI)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-cli-mcp-server-allowed-dir-bypass):** Point ALLOWED\_DIR at a dedicated directory whose name is not a prefix of any sibling directory, keep secrets and backups out of sibling paths, and isolate cli-mcp-server in a container. Source: [@infrastack\_ai on X reporting cli-mcp-server ALLOWED\_DIR prefix bypass](https://x.com/infrastack_ai/status/2135099656430621052).
- **Not yet verified. Single source. New report. [VectorCraft](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-vectorcraft-windows-plugin-path-toctou):** If you run VectorCraft on Windows with automation read roots or script file gates, avoid loading untrusted plug-in directories until a release incorporating PR #13160 is published. Source: [storytold/vectorcraft PR #13160: Check opened plug-in file by real path on Windows](https://github.com/storytold/vectorcraft/pull/13160).

### For everyone

- **[lighter-points-mcp (PyPI)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-lighter-points-mcp-malicious-pypi-ghsa-3734) — Act now / Replace:** Immediately uninstall lighter-points-mcp 1.0.0 and 1.0.1, audit affected Windows developer and CI hosts for compromise, and rotate any exposed credentials.
- **[Apple iOS, iPadOS, macOS, watchOS, tvOS, visionOS, Safari, and HomePod (27.3.1)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-apple-ios-27-3-1-145459) — Act now / Update:** Install iOS 27.3.1, iPadOS 27.3.1, and the corresponding December 21 Apple OS updates on all supported Apple devices immediately.
- **[D-Link DIR-1260](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-dlink-dir-1260-156215) — Act soon / Mitigate:** Disable WAN/remote management on D-Link DIR-1260 routers, restrict admin interface access to trusted local hosts, and monitor D-Link for a firmware fix or replace end-of-life devices.
- **[D-Link DCS-933L](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-dlink-dcs-933l-156354) — Act soon / Mitigate:** Remove D-Link DCS-933L cameras from direct internet exposure, isolate them on a restricted local VLAN, and plan replacement if the hardware is end-of-life.
- **[Linksys Velop LN1100](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-linksys-velop-ln1100-156238) — Act soon / Mitigate:** Disable remote management on Linksys Velop LN1100 nodes, restrict local network access to trusted devices, and monitor Linksys for a firmware update.
- **[JupyterLab and Jupyter Notebook](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-jupyterlab-settings-import-156100) — Act soon / Update:** Upgrade JupyterLab to 4.6.7+ (or 4.7.0rc0+) and Jupyter Notebook to 7.6.6+ (or 7.7.0rc0+), and avoid importing untrusted settings files.
- **[FFmpeg](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-ffmpeg-morpho-heap-oob-156414) — Act soon / Update:** Apply upstream FFmpeg fix commit c9d616f7de73bc318f705b845616e70b1ce4e2c1 or update FFmpeg packages once your OS or media pipeline ships the patched build.
- **[Overwolf for Windows](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-overwolf-windows-updater-lpe-156319) — Act soon / Update:** Update Overwolf for Windows to version 0.314.1.1 or later.
- **[Cursor](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-cursor-git-markdown-rce-156671) — Act soon / Update:** Update Cursor past version 3.35.11 to the latest release.
- **[PDF24 Creator](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-pdf24-creator-webview-rce-144859-144860) — Act soon / Update:** Update PDF24 Creator for Windows to version 11.31.0 or later.
- **[OpenWrt (uhttpd / LuCI)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-openwrt-25-12-7-uhttpd-rce) — Act soon / Update:** Upgrade OpenWrt routers and appliances to 25.12.7 and ensure LuCI/uhttpd is never exposed to untrusted networks or WAN interfaces.
- **[Interceptor (Hacker Valley Media)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-interceptor-ws-origin-156789) — Act soon / Update:** Upgrade Interceptor to version 2.1.2 or later immediately.
- **[FIT (File Sync Plugin)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-fit-encrypted-sync-traversal-156784) — Act soon / Update:** Update the FIT plugin to a release containing upstream commits c887a57d and 8301f258, and avoid syncing untrusted shared GitHub repositories in the meantime.
- **[HKUDS nanobot (nanobot-ai)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-hkuds-nanobot-webui-rebinding-156859) — Act soon / Update:** Upgrade HKUDS nanobot (nanobot-ai) to version 0.3.0 or later.
- **[Continue CLI](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-continue-cli-search-cmdi-156922) — Act soon / Mitigate:** Do not run Continue CLI against untrusted repositories or disable the Search tool until a patched release incorporating PR #13597 ships.

### For app and server owners

- **[lighter-points-mcp (PyPI)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-lighter-points-mcp-malicious-pypi-ghsa-3734) — Act now / Replace:** Immediately uninstall lighter-points-mcp 1.0.0 and 1.0.1, audit affected Windows developer and CI hosts for compromise, and rotate any exposed credentials.
- **[Ivanti IT Service Management (ITSM) Cloud](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-ivanti-itsm-cloud-security-incident) — Act now / Check applicability:** Review Microsoft Entra ID service principal sign-ins for Ivanti application integrations, check for unauthorized credential additions, rotate potentially exposed application secrets, and monitor Ivanti's security incident advisory.
- **[CAREL boss, boss one, boss micro, and boss mini](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-carel-boss-149358) — Act now / Update:** Update CAREL boss, boss one, and boss micro to Service Pack 1.15.0 (and boss mini to Service Pack 1.15.0 hotfix 20260501) immediately, and isolate web management interfaces from untrusted networks.
- **[Drupal Core (JSON:API / GraphQL)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-drupal-core-sa-core-2026-020-psa-1221) — Act now / Update:** Update Drupal Core to 12.0.1, 11.5.1, 11.4.15, or 10.6.24 immediately (or disable JSON:API if you cannot patch right away), inspect logs for exposed config entities, and rotate any potentially exposed secrets or API keys.
- **[D-Link DIR-1260](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-dlink-dir-1260-156215) — Act soon / Mitigate:** Disable WAN/remote management on D-Link DIR-1260 routers, restrict admin interface access to trusted local hosts, and monitor D-Link for a firmware fix or replace end-of-life devices.
- **[TOTOLINK A950RG](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-totolink-a950rg-156340) — Act soon / Mitigate:** Disable WAN/remote management on TOTOLINK A950RG routers, restrict admin access to trusted local networks, and watch TOTOLINK for patched firmware or replace end-of-life units.
- **[rConfig Core &amp; Pro](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-rconfig-core-admin-takeover-156016-156017-156018) — Act soon / Update:** Upgrade rConfig Core to 8.3.6 or later (and rConfig Pro to 8.5.1 or later), and audit SMTP settings, .env files, and admin password reset logs.
- **[Portabase](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-portabase-master-key-156026) — Act soon / Update:** Upgrade Portabase to 1.38.0 or later and rotate the instance master encryption key and existing agent edge keys.
- **[Dolibarr ERP CRM](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-dolibarr-webdav-authz-156009) — Act soon / Update:** Apply the upstream fix from Dolibarr PR #44581 (commit 5fc49da) or upgrade once a patched release is published, and disable WebDAV if unused.
- **[Wasmtime](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-wasmtime-spectre-bulk-memory-156175) — Act soon / Update:** Upgrade Wasmtime to 36.0.24, 48.0.11, 50.0.4, or 51.0.1 (or later) in any deployment running untrusted WebAssembly modules.
- **[TerriaJS Server (terriajs-server)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-terriajs-server-ssrf-34583) — Act soon / Update:** Upgrade terriajs-server to 5.0.0-alpha.2 or later and enforce network-level egress controls on the proxy host.
- **[Drupal JSON:API Resources](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-drupal-jsonapi-resources-154272) — Act soon / Update:** Update the Drupal JSON:API Resources module per SA-CONTRIB-2026-0417 and apply the current Drupal core security update in the same cycle.
- **[Yealink MeetingBar A40 and CTP25](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-yealink-meetingbar-a40-ctp25-156447) — Act soon / Update:** Upgrade Yealink MeetingBar A40 units to firmware 289.320.0.106 or later and CTP25 touch panels to firmware 311.320.0.137 or later, and keep conferencing devices on an isolated management VLAN.
- **[D-Link DCS-933L](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-dlink-dcs-933l-156354) — Act soon / Mitigate:** Remove D-Link DCS-933L cameras from direct internet exposure, isolate them on a restricted local VLAN, and plan replacement if the hardware is end-of-life.
- **[TOTOLINK A950RG](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-totolink-a950rg-156347) — Act soon / Mitigate:** Disable WAN/remote management and cloud-update features if configurable, restrict administrative access to trusted local hosts, and replace unsupported TOTOLINK A950RG units.
- **[Linksys Velop LN1100](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-linksys-velop-ln1100-156238) — Act soon / Mitigate:** Disable remote management on Linksys Velop LN1100 nodes, restrict local network access to trusted devices, and monitor Linksys for a firmware update.
- **[Hashview](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-hashview-command-injection-156325) — Act soon / Update:** Deploy the upstream fix (commit 7817ac7f4ff8af98a36ce21293cd1d9423ad9c16) on Hashview servers and agents, and restrict Hashview user accounts to trusted operators.
- **[JupyterLab and Jupyter Notebook](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-jupyterlab-settings-import-156100) — Act soon / Update:** Upgrade JupyterLab to 4.6.7+ (or 4.7.0rc0+) and Jupyter Notebook to 7.6.6+ (or 7.7.0rc0+), and avoid importing untrusted settings files.
- **[OpenPanel](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-openpanel-rce-156532-156530) — Act soon / Update:** Upgrade OpenPanel to 3.38.0 or later immediately and restrict external access to OpenPanel API endpoints.
- **[Pydantic Logfire Python SDK](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-pydantic-logfire-template-injection-156488-156489) — Act soon / Update:** Upgrade the Pydantic Logfire Python SDK (logfire) to 6.0.1 or later.
- **[Apache Syncope](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-apache-syncope-jwt-groovy-152139-137900) — Act soon / Update:** Upgrade Apache Syncope to version 4.1.5 or 4.2.0, and audit Microsoft Entra SSO logins, Groovy Implementations, and delegated role changes.
- **[FFmpeg](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-ffmpeg-morpho-heap-oob-156414) — Act soon / Update:** Apply upstream FFmpeg fix commit c9d616f7de73bc318f705b845616e70b1ce4e2c1 or update FFmpeg packages once your OS or media pipeline ships the patched build.
- **[Mysoft Dijital Kargo CRM](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-mysoft-kargo-crm-sqli-19236) — Act soon / Update:** Upgrade Mysoft Dijital Kargo CRM to version 04.0266 or later.
- **[Apache Roller](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-apache-roller-6-1-8-134176) — Act soon / Update:** Upgrade Apache Roller to version 6.1.8 immediately, and restrict access to installer and authoring pages until patched.
- **[Webmin](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-webmin-pam-auth-bypass-156569) — Act soon / Update:** Apply the upstream Webmin fix commits (or upgrade as soon as the next packaged release ships) and restrict Webmin's administrative port to trusted networks.
- **[gpt4free](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-gpt4free-mcp-rce-156570) — Act soon / Mitigate:** Configure a strong G4F\_API\_KEY immediately, disable or block access to the /mcp endpoint on untrusted networks, and monitor upstream issue #3652 for a patched release.
- **[Alerta](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-alerta-authz-bypass-156577) — Act soon / Update:** Upgrade Alerta to version 9.1.1 immediately, or disable ALLOW\_READONLY until you can upgrade.
- **[WGDashboard](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-wgdashboard-auth-race-156555) — Act soon / Update:** Upgrade WGDashboard to version 4.3.5 and restrict the management dashboard to trusted administrative networks.
- **[Daptin](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-daptin-olric-auth-bypass-156554) — Act soon / Update:** Upgrade Daptin to version 0.13.85 and verify that the Olric cache port is not reachable from untrusted networks.
- **[Nginx UI](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-nginx-ui-stepup-bypass-156548) — Act soon / Update:** Upgrade Nginx UI to version 2.9.0.
- **[Rapid7 Velociraptor](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-velociraptor-org-escalation-149145) — Act soon / Update:** Upgrade Velociraptor servers to version 0.77.5, especially in multi-org or MSSP deployments.
- **[Guard Core (Python)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-guard-core-auth-bypass-156537) — Act soon / Update:** Upgrade guard-core to version 3.13.0 and redeploy affected Python services.
- **[LobeHub LobeChat](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-lobechat-checkauth-156250) — Act soon / Mitigate:** Place self-hosted LobeChat instances behind an authenticated reverse proxy or restrict access to TTS/STT and OpenAI API routes immediately, and rotate OpenAI API keys if your instance was publicly exposed.
- **[Ubuntu krb5 (MIT Kerberos 5)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-ubuntu-krb5-usn-9887-1) — Act soon / Update:** Update krb5 packages on affected Ubuntu systems to the USN-9887-1 versions (or upgrade upstream MIT Kerberos 5 deployments to 1.22.5 or later) and restart Kerberos services.
- **[Sonatype Nexus Repository 3](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-sonatype-nexus-repo3-154392) — Act soon / Update:** Upgrade Sonatype Nexus Repository 3 to 3.99.0 or later, and avoid reusing deleted local usernames until upgraded.
- **[JoomCCK (Joomla extension)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-joomcck-joomla-rce-sqli-privesc-154683) — Act soon / Update:** Update JoomCCK to version 6.4.5 immediately and audit Joomla user accounts for unauthorized Super Users.
- **[Elysia](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-elysia-aot-false-bypasses-156669-156670) — Act soon / Update:** Upgrade Elysia to 1.4.31 or later, especially for services instantiated with aot:false.
- **[TrendAI Vision One Service Gateway](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-trendai-vision-one-service-gateway-147596-147597) — Act soon / Update:** Upgrade TrendAI Vision One Service Gateway to 3.0.39 or later and disable optional support access when not actively needed.
- **[Axios](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-axios-proxy-hijack-144328) — Act soon / Update:** Upgrade the axios npm package to 1.22.0 (or 0.36.0 on the 0.x branch).
- **[Eclipse Ditto](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-eclipse-ditto-sandbox-authz-xss-155500) — Act soon / Update:** Upgrade Eclipse Ditto to 3.9.12 or 3.8.17.
- **[yaronf/httpsign](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-httpsign-content-digest-bypass-156187) — Act soon / Update:** Update the github.com/yaronf/httpsign Go dependency to v0.7.1 or later and rebuild.
- **[OpenWrt (uhttpd / LuCI)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-openwrt-25-12-7-uhttpd-rce) — Act soon / Update:** Upgrade OpenWrt routers and appliances to 25.12.7 and ensure LuCI/uhttpd is never exposed to untrusted networks or WAN interfaces.
- **[Centreon Web, Open Tickets, and AWIE](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-centreon-awie-web-opentickets-111104) — Act soon / Update:** Apply the December 21, 2026 Centreon updates for centreon-awie, centreon-open-tickets, and centreon-web across all Centreon monitoring servers.
- **[Google Cloud Dataproc / Dataproc Metastore](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-gcp-dataproc-metastore-85269) — Act soon / Update:** Upgrade self-managed Google Cloud Dataproc 2.3 clusters to image version 2.3.42 or later and restrict network access to Thrift metastore endpoints.
- **[Authlib joserfc](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-authlib-joserfc-156781) — Act soon / Update:** Upgrade joserfc to version 1.8.0 or later in all Python services verifying JOSE/JWT tokens.
- **[mcp-python-interpreter](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-mcp-python-interpreter-155815) — Act soon / Mitigate:** Do not expose mcp-python-interpreter HTTP/SSE port 8000 to untrusted networks; bind to localhost only, place strong authentication in front of it, or use stdio transport inside an isolated sandbox.
- **[Interceptor (Hacker Valley Media)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-interceptor-ws-origin-156789) — Act soon / Update:** Upgrade Interceptor to version 2.1.2 or later immediately.
- **[Plane](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-plane-account-prehijack-156785) — Act soon / Update:** Update Plane to a build containing PR #10533 (commit 7fe3e20e) and audit existing API tokens and recently registered accounts.
- **[hostapd](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-hostapd-mld-reconf-156770) — Act soon / Update:** Apply upstream hostap fixes (commits f13d98a4 and 9bfffbeb) or install your OS/router vendor's updated hostapd package.
- **[Symfony UX Upload (symfony/ux-upload)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-symfony-ux-upload-152723) — Act soon / Update:** Upgrade symfony/ux-upload to 3.9.1 or later, and rotate APP\_SECRET if you suspect prior token tampering.
- **[WebPros Sitejet Builder for cPanel](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-sitejet-builder-cpanel-rce-152738) — Act soon / Update:** Update Sitejet Builder for cPanel to version 4.15.6-1 or later immediately.
- **[AWS Serverless MCP Server (aws-serverless-mcp-server)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-aws-serverless-mcp-server-155803) — Act soon / Update:** Upgrade awslabs.aws-serverless-mcp-server to 0.2.5 or later, and audit existing CloudFormation stacks, IAM roles, and CloudFront Functions if the server was run with write access enabled.
- **[Anchore Enterprise](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-anchore-enterprise-cmdi-146849) — Act soon / Update:** Upgrade Anchore Enterprise to version 6.4.0 or later.
- **[HKUDS nanobot (nanobot-ai)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-hkuds-nanobot-webui-rebinding-156859) — Act soon / Update:** Upgrade HKUDS nanobot (nanobot-ai) to version 0.3.0 or later.
- **[Tanium (Automate, Patch, Comply, Reveal, Cloud Workloads)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-tanium-dec21-modules-140259-155264-155931) — Act soon / Update:** Apply the patched Tanium module updates referenced in TAN-2026-228, TAN-2026-211, TAN-2026-184, TAN-2026-197, and TAN-2026-154.
- **[PasswordFree WordPress Plugin](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-wordpress-passwordfree-auth-bypass-86704) — Act soon / Update:** Update the PasswordFree WordPress plugin to version 1.1.8 or later, or disable it until updated.
- **[WooCommerce Live Preview WordPress Plugin](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-wordpress-woocommerce-live-preview-87751) — Act soon / Update:** Update WooCommerce Live Preview to version 3.0.0 or later, or deactivate the plugin until updated.
- **[Khoj (Self-Hosted)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-khoj-exposed-vnc-default-156964) — Act soon / Update:** Upgrade self-hosted Khoj to version 2.0.0 or later and immediately block external access to VNC port 5900.
- **[SModelS](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-smodels-databaseserver-eval-rce-156935) — Act soon / Update:** Upgrade SModelS to version 3.3.0 or later and restrict network access to the optional databaseServer socket.
- **[Ikaros](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-ikaros-actuator-unauth-156925) — Act soon / Update:** Upgrade Ikaros to version 1.2.7 or later, block public access to /actuator/\*\*, and rotate admin credentials if an affected instance was exposed.
- **[Fireshare](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-fireshare-ldap-injection-155389) — Act soon / Update:** Upgrade Fireshare to version 1.7.8 or later.
- **[TOTOLINK A3700R](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-totolink-a3700r-156584) — Act soon / Mitigate:** Disable WAN/remote management access to TOTOLINK A3700R immediately, isolate the admin interface to trusted LAN hosts, or replace unsupported hardware.
- **[Hatena mackerel-agent (Linux)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-mackerel-agent-linux-154848) — Act soon / Update:** Upgrade mackerel-agent on Linux hosts to version 0.89.0 or later and restart the mackerel-agent service.
- **[Docker Engine (Moby)](https://jluethe.github.io/patch-these/digests/2026-12-21/#item-docker-engine) — Act soon / Update:** Upgrade Docker Engine to 29.8.2 or later (newest release 29.10.2). Go projects using github.com/moby/moby/v2 should upgrade to v2.0.0-beta.25 or later, and projects using github.com/docker/docker &lt;= 28.5.2 should migrate to patched github.com/moby/moby/v2.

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
