# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 22 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-22.md) · [Structured data](data/2026-12-22.json)

Coverage: 22 December 2026. Updated: 22 Dec 2026 · 2:32 PM PST.

### Early signals: not yet verified

- **Not yet verified. Single source. New report. [D-Link R15 (AX1500) Wi-Fi 6 router (firmware v1.22)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-dlink-r15-dns-telnet-backdoor):** Do not expose D-Link R15 routers to untrusted networks, block inbound Telnet (TCP port 23) and DNS from untrusted interfaces, monitor D-Link for a firmware fix, or consider replacing the router. Source: [@thecybersecguru on Mastodon: D-Link R15 firmware v1.22 hidden DNS-triggered Telnet backdoor](https://infosec.exchange/@thecybersecguru/117830091107145448).
- **Not yet verified. Independence unconfirmed. New report. [Moodle](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-moodle-url-downloader-ssrf-2026-12):** Disable the URL Downloader repository plugin in Moodle site administration if not required, enforce network-layer egress filtering blocking loopback, RFC 1918, and cloud metadata endpoints, and monitor Moodle security advisories for an official fix. Source: [Unidade 37 Security Research (scallop): Moodle 5.3.2 authenticated SSRF via file parameter](https://scall0p.github.io/2026/12/22/moodle-ssrf.html) · [@sc4ll0p on X: Full-read SSRF in Moodle's URL Downloader file parameter](https://x.com/sc4ll0p/status/2135279966879141971).
- **Not yet verified. Independence unconfirmed. New report. [Deno](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-deno-node-vm-cacheddata-2-9-10):** Upgrade Deno to version 2.9.10 or later, especially on deployments executing untrusted code or using node:vm. Source: [Deno v2.9.10 Release Notes (#37410)](https://github.com/denoland/deno/releases/tag/v2.9.10) · [@revereintel on X: Deno 2.9.10 node:vm cachedData sandbox escape notice](https://x.com/revereintel/status/2135456649523634630).
- **Not yet verified. Single source. New report. [Swoole (PHP extension, including Laravel Octane)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-swoole-unauth-file-delete-silent-fix):** Upgrade Swoole (including Laravel Octane deployments) to 6.3.2, 6.2.7, or 6.1.14 or later, since composer audit will not flag this unannounced fix. Source: [@kikomanasijev on X: Swoole silent arbitrary file deletion fix disclosure](https://x.com/kikomanasijev/status/2135467895673303079).

### For everyone

- **[Apple iOS and iPadOS (27.3.1)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-apple-ios-27-3-1-145459) — Act now / Update:** Install iOS 27.3.1 and iPadOS 27.3.1 immediately on all supported iPhones and iPads, and complete CISA BOD 26-04 Forensics Triage Requirements by December 25, 2026.
- **[D-Link DIR-882 router (firmware 4.0.1)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-dlink-dir-882-tr069-156833) — Act soon / Mitigate:** Disable TR-069 / remote management if possible, block WAN access to router management services, or replace unsupported DIR-882 hardware.
- **[GL.iNet routers (GL-MT3000, GL-MT6000, GL-BE3600, GL-AX1800, GL-X3000 and 35+ models)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-glinet-routers-mqtt-authz-156898) — Act soon / Mitigate:** Check GL.iNet for firmware updates, disable remote/cloud management and MQTT services if not needed, and keep router management interfaces off untrusted networks.
- **[Hamlib (rigctld, rotctld, ampctld)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-hamlib-stack-overflow-157251-157252-157253) — Act soon / Update:** Upgrade Hamlib to version 4.7.0 or later and restrict rigctld, rotctld and ampctld TCP ports to localhost or trusted networks.
- **[DNF5](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-dnf5-local-root-144748-144981) — Act soon / Update:** Update dnf5 and libdnf5 to version 5.4.10.0 or later via your distribution's security updates (Fedora 44 and 45 updates are available).
- **[TP-Link M8200](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-tplink-m8200-unauth-config-155403) — Act soon / Mitigate:** Check TP-Link's M8200 support page for a firmware update newer than 1.0.2 Build 20261014 Rel.1016n, restrict who can connect to the router's Wi-Fi network, and rotate Wi-Fi and admin passwords after updating.
- **[BlueZ](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-bluez-avrcp-heap-overflow-156494) — Act soon / Mitigate:** Watch your Linux distribution's security updates for patched bluez packages, disable Bluetooth on servers or systems that do not need it, and keep Bluetooth non-discoverable.
- **[TP-Link Kasa EP25](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-tplink-kasa-ep25-150029-150028) — Act soon / Update:** Update TP-Link Kasa EP25 v2.6 smart plugs to firmware 1.4.1 Build 260924 or later via the Kasa app, and keep IoT devices on an isolated network segment.
- **[GL.iNet Routers (AstroWarp SD-WAN module)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-glinet-astrowarp-156901) — Act soon / Mitigate:** Restrict GL.iNet router management and API interfaces strictly to trusted LAN networks (disable WAN/remote admin access) and install the vendor firmware update as soon as GL.iNet publishes the listed fix release for your model.
- **[Edimax BR-6428nS V2 Router](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-edimax-br6428ns-156911-156912) — Act soon / Mitigate:** Disable WAN/remote management immediately, change default credentials, isolate the router's management interface from untrusted LAN clients, or replace the device with a supported router.
- **[Apache NimBLE](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-apache-nimble-ble-125417) — Act soon / Update:** Firmware and device maintainers using Apache NimBLE should upgrade to 1.11.0 and ship updated device firmware; end users should install firmware updates from device vendors as they become available.

### For app and server owners

- **[OpenEMR](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-openemr-148930-vulncheck-kev) — Act now / Update:** Upgrade OpenEMR to version 8.6.0 or later and review access logs for unauthorized reads of restricted patient records.
- **[PyPI malicious CI/CD helper packages (ci-warden, deploykite, qorin-ui, buildforge-cli, stagecraft-ci and related packages)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-pypi-ci-warden-piwheels-supply-chain-2026-12) — Act now / Check applicability:** Audit pip install logs, lockfiles and CI runner histories for ci-warden, deploykite, qorin-ui, buildforge-cli, stagecraft-ci and unfamiliar CI helper packages installed around Dec 21–22. If any host installed or built them from source, rebuild the host and rotate all tokens, SSH keys and cloud credentials it had access to.
- **[Microsoft .NET Framework / IIS (NemesIIS)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-microsoft-dotnet-nemesiis-142748) — Act now / Update:** Apply Microsoft's December 2026 .NET Framework security updates immediately on all IIS and Windows servers, hunt for webshells and post-exploitation artifacts, and rotate ASP.NET machine keys and reachable credentials on any internet-facing IIS host that was exposed unpatched.
- **[pymilvus (Milvus Python SDK)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-pymilvus-3-0-6-supply-chain-2026-12) — Act now / Replace:** Check all Python environments, lockfiles, container images, internal package mirrors, and CI caches for pymilvus 3.0.6 (or 3.1.0rc122), remove it immediately, pin pymilvus==3.0.5 with hashes, block 131.162.125.176, and check network logs for any outbound traffic to it.
- **[NextGen Healthcare Mirth Connect, Innovar BridgeLink, and Open Integration Engine](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-mirth-connect-128050) — Act now / Update:** Upgrade Mirth Connect to 4.7.0+ or BridgeLink to 26.3.1+ (and update Open Integration Engine past 4.6.0), rotate default admin credentials, remove API ports from public internet exposure, and hunt for compromise indicators.
- **[Nu HTML Checker (validator/validator, vnu-jar, Docker)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-nu-html-checker-rce-ghsa-h42g) — Act now / Update:** Upgrade Nu HTML Checker (nu.validator:validator, vnu-jar, vnu.war, or Docker image) to version 26.12.22 immediately. If you ran an exposed checker service prior to 26.12.22, audit logs and host credentials for signs of compromise.
- **[Forgejo (Forgejo Actions)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-forgejo-actions-unpatched-dec2026) — Act now / Mitigate:** Disable Forgejo Actions immediately on public or multi-user Forgejo instances by setting ENABLED=false under the \[actions\] section in app.ini and restarting Forgejo, then watch for an official security release.
- **[MongoDB Ops Manager](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-mongodb-ops-manager-155101) — Act now / Mitigate:** Disable self-registration on MongoDB Ops Manager immediately, restrict network access to trusted management networks, audit local and Global Owner account activity, and monitor MongoDB (CLOUDP-483114) for a patched release.
- **[ServiceNow AI Platform](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-servicenow-ai-platform) — Act now / Update:** Patch self-hosted and partner-hosted ServiceNow AI Platform instances immediately to Yokohama Patch 13 Hot Fix 5a or later, Zurich Patch 10 Hot Fix 4b / Patch 12 / Patch 12a / Patch 13 or later, Australia Patch 5 / 5a / 6 / 7 / 8 or later, or Brazil Patch 1 / 2 or later (KB3241765). Confirm hosted instances received ServiceNow's update and complete CISA BOD 26-04 Forensics Triage Requirements by December 25, 2026.
- **[Grafana OSS and Grafana Enterprise](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-grafana-sql-expressions-142621) — Act now / Update:** Upgrade Grafana OSS or Enterprise to 13.4.1, 13.3.4, 13.2.9, 13.1.13, 13.0.16, or 12.4.18 immediately. If you cannot upgrade right away, disable the sqlExpressions feature toggle.
- **[NPMplus](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-npmplus-avatar-cache-102738) — Act now / Update:** Upgrade NPMplus to 2026-07-23-r1 or later and rotate exposed JWT signing keys and DNS provider credentials if an affected version was internet-facing.
- **[Lucee](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-lucee-admin-cfc-rce-157914) — Act now / Update:** Upgrade Lucee to 5.4.4.22 or 6.0.1.1 (or later) immediately, and restrict external access to the Lucee administrator endpoints.
- **[Nextworld ScanWorkX (Cloud Inventory)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-nextworld-scanworkx-113805-113806) — Act now / Update:** Apply the vendor patch released by ScanWorkX in coordination with Rapid7's Dec 22 disclosure, and restrict network access to TCP port 20001 to trusted warehouse clients.
- **[ESnet iperf3](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-iperf3-oob-write-148288) — Act soon / Update:** Upgrade iperf3 to version 3.22.2 or apply distribution security updates, and avoid leaving iperf3 servers exposed to untrusted networks.
- **[doobidoo mcp-memory-service](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-mcp-memory-service-auth-157279) — Act soon / Update:** Upgrade mcp-memory-service to version 11.15.0 or later, keep HTTP/SSE listeners bound to loopback unless protected behind authenticated network controls, and configure MCP\_DCR\_REGISTRATION\_KEY when using OAuth.
- **[Axigen Mail Server](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-axigen-prng-157298) — Act soon / Update:** Upgrade Axigen Mail Server to version 10.6.43 (10.6 branch) or 10.7.6 (10.7 branch) or later.
- **[LibVNCServer](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-libvncserver-tight-157866) — Act soon / Update:** Apply upstream LibVNCServer fix commits 1183e8a628afaaf74ff9cb8f613352b6e3584f15 and ee369da52afde00b65ec71ba605f65a872190dbe (or install patched distribution packages as they ship), and avoid exposing VNC servers to untrusted networks.
- **[Proxmox VE spiceterm](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-proxmox-spiceterm-157312) — Act soon / Update:** Upgrade the spiceterm package on all Proxmox VE hosts to version 3.4.3 or later, and restrict VM.Console permissions to trusted administrators until patched.
- **[Docker Nestybox Sysbox container runtime (SyncJack, demonstrated on Daytona AI agent cloud)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-sysbox-syncjack-daytona-138002) — Act soon / Update:** Upgrade Sysbox to CE 0.7.2 / EE 0.7.10 and Docker Desktop to 4.101.0 or later. Daytona customers should rotate any secrets passed to sandboxes prior to October 5, 2026.
- **[ResourceSpace CMS](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-resourcespace-cms-sqli-133931) — Act soon / Check applicability:** Review CERT Polska's ResourceSpace CMS advisory and update to the latest patched ResourceSpace release.
- **[Red Hat OpenShift AI (odh-model-controller and TrustyAI LMEvalJob)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-redhat-openshift-ai-3122-3123) — Act soon / Check applicability:** Check Red Hat OpenShift AI advisory pages for CVE-2026-3122 and CVE-2026-3123, apply updates as released, and restrict namespace edit permissions.
- **[Red Hat insights-core](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-redhat-insights-core-lpe-85041) — Act soon / Update:** Apply Red Hat security errata RHSA-2026:121418 to update insights-core on affected RHEL hosts.
- **[QEMU (vhost-net and virtio-gpu)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-qemu-vhost-net-virtio-gpu-137688-157256) — Act soon / Check applicability:** Track and apply QEMU security updates from your Linux distribution (Red Hat and upstream QEMU) for virtualization hosts running untrusted guests.
- **[Hamlib (rigctld, rotctld, ampctld)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-hamlib-stack-overflow-157251-157252-157253) — Act soon / Update:** Upgrade Hamlib to version 4.7.0 or later and restrict rigctld, rotctld and ampctld TCP ports to localhost or trusted networks.
- **[SkyPilot API Server (skypilot)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-skypilot-api-server-rce-ghsa-7867) — Act soon / Update:** Upgrade SkyPilot to 0.15.0 (or skypilot-nightly 1.0.0.dev20261213 or later) and review shared API server audit logs.
- **[Ruby Grape API framework (grape gem)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-ruby-grape-auth-bypass-dec2026) — Act soon / Update:** Upgrade the grape gem to 3.3.8, 4.0.4, 4.1.3, or 4.2.4 (or later) and verify authentication enforcement on mounted and subclassed API routes.
- **[Red Hat OpenShift AI (RHOAI)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-redhat-openshift-ai-cluster-admin-134857-11599) — Act soon / Mitigate:** Restrict RBAC permissions for creating or editing LMEvalJob and InferenceService resources to trusted cluster administrators, constrain egress from odh-model-controller, audit OIDC display-name mutability in Models-as-a-Service tenants, and watch Red Hat errata for fixes.
- **[Red Hat OpenShift API for Data Protection (OADP)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-redhat-oadp-non-admin-rce-155128) — Act soon / Mitigate:** Disable OADP non-admin backups for untrusted tenants until a fix is released, or require administrator approval for non-admin backup storage locations and reject credential\_process directives in tenant-supplied AWS credential Secrets.
- **[kartik-v/yii2-grid (PHP Yii2 extension)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-yii2-grid-unauth-file-upload-151466-150101) — Act soon / Mitigate:** Disable or place authentication and access controls in front of the yii2-grid export download endpoint immediately, replace the default signing key, suppress verbose error output, and block PHP execution in writable web directories.
- **[Apereo openEQUELLA](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-openequella-unauth-file-read-138610) — Act soon / Update:** Upgrade Apereo openEQUELLA to version 2026.2.0 or later, and rotate database credentials or other secrets accessible to the service account if internet-exposed instances ran unpatched versions.
- **[DNF5](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-dnf5-local-root-144748-144981) — Act soon / Update:** Update dnf5 and libdnf5 to version 5.4.10.0 or later via your distribution's security updates (Fedora 44 and 45 updates are available).
- **[GeoServer](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-geoserver-wps-ssrf-file-read-120701-120706) — Act soon / Update:** Upgrade internet-facing and internal GeoServer instances immediately to 3.0.2, 2.28.6, or 2.27.7 (or disable WPS / WPS Download extensions if not required).
- **[PrefectHQ FastMCP](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-prefecthq-fastmcp-dec2026-advisories) — Act soon / Update:** Upgrade fastmcp, fastmcp-slim, and fastmcp-tasks immediately to 3.4.17 (3.x line) or 4.2.11 (4.x line).
- **[BlueZ](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-bluez-avrcp-heap-overflow-156494) — Act soon / Mitigate:** Watch your Linux distribution's security updates for patched bluez packages, disable Bluetooth on servers or systems that do not need it, and keep Bluetooth non-discoverable.
- **[XWiki Platform](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-xwiki-wikimanager-rce-152679) — Act soon / Update:** Upgrade XWiki Platform to 16.10.18, 17.10.9, or 18.4.0.
- **[WordPress BP Profile Search](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-wordpress-bp-profile-search-sqli-6436) — Act soon / Update:** Update the BP Profile Search WordPress plugin to version 5.9 or later.
- **[Twig](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-twig-sandbox-bypass-156287) — Act soon / Update:** Upgrade twig/twig to 3.32.1 or later via Composer.
- **[Knot DNS](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-knot-dns-dos-156850-156851-156852) — Act soon / Update:** Upgrade Knot DNS servers to 3.5.10 or 3.6.2 or later.
- **[GL.iNet Routers (AstroWarp SD-WAN module)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-glinet-astrowarp-156901) — Act soon / Mitigate:** Restrict GL.iNet router management and API interfaces strictly to trusted LAN networks (disable WAN/remote admin access) and install the vendor firmware update as soon as GL.iNet publishes the listed fix release for your model.
- **[Edimax BR-6428nS V2 Router](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-edimax-br6428ns-156911-156912) — Act soon / Mitigate:** Disable WAN/remote management immediately, change default credentials, isolate the router's management interface from untrusted LAN clients, or replace the device with a supported router.
- **[Sylius (Core, SyliusGridBundle, MCP Server Plugins, and Mollie Plugin)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-sylius-certpl-six-flaws-dec2026) — Act soon / Update:** Audit all installed Sylius core and plugin packages (especially SyliusGridBundle, MCP Server plugins, and Mollie Plugin) and update to the patched releases listed in CERT Polska's advisory.
- **[Pheditor (pheditor/pheditor)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-pheditor-auth-bypass-102659) — Act soon / Update:** Upgrade Pheditor to version 2.0.8 or later, ensure the default administrator password is changed, and restrict web access to trusted administrators.
- **[PiGallery2](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-pigallery2-oidc-157907) — Act soon / Update:** Upgrade PiGallery2 to version 4.0.0 or later if OpenID Connect authentication is enabled.
- **[Apache NimBLE](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-apache-nimble-ble-125417) — Act soon / Update:** Firmware and device maintainers using Apache NimBLE should upgrade to 1.11.0 and ship updated device firmware; end users should install firmware updates from device vendors as they become available.
- **[NVIDIA Dynamo for Linux](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-nvidia-dynamo-rce-67467) — Act soon / Update:** Upgrade NVIDIA Dynamo for Linux to version 1.6.0 or later and restrict network exposure of Dynamo endpoints.
- **[pnpm (v12)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-pnpm-global-virtual-store-145650) — Act soon / Update:** Upgrade pnpm to version 12.10.0 or later on developer workstations and CI/CD runners.
- **[Apache CouchDB](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-apache-couchdb-rce-147198) — Act soon / Update:** Upgrade Apache CouchDB to version 3.5.4 or later and restrict admin interface access.
- **[Amazon Deep Java Library (DJL)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-amazon-djl-bundled-classes-158040) — Act soon / Update:** Upgrade Amazon Deep Java Library (DJL) to version 0.39.0 or later and load model packages only from trusted sources.
- **[BookStack](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-bookstack-saml2-mitm-149109) — Act soon / Update:** Upgrade BookStack to version 26.12.1 or later.
- **[Red Hat OpenStack Platform 18.0 (openstack-operator)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-redhat-openstack-operator-156546) — Act soon / Update:** Apply the Red Hat OpenStack Platform 18.0 updates referenced in RHSB-2026-022 and restrict who can create OpenStack custom resources across cluster namespaces.
- **[axios (npm)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-axios) — Act soon / Update:** Upgrade axios to version 1.21.0 or later in JavaScript and Node.js projects.
- **[pypdf (Python PDF library)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-pypdf) — Act soon / Update:** Upgrade pypdf to version 7.2.0 or later in Python applications that parse untrusted PDFs.
- **[chrome-devtools-axi (npm)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-chrome-devtools-axi) — Act soon / Update:** Upgrade chrome-devtools-axi to version 0.1.27 or later and restart any running local bridge instances.
- **[Hanko](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-hanko-oauth-account-takeover-157933) — Act soon / Update:** Upgrade Hanko to version 3.1.0 or later.
- **[Proxmox VE (vncterm and spiceterm)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-proxmox-vncterm-spiceterm-157310-157311) — Act soon / Update:** Update Proxmox VE host packages to vncterm 1.9.3 or later and spiceterm 3.4.3 or later.
- **[@fastify/jwt (npm)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-fastify-jwt-verify-bypass-157213) — Act soon / Update:** Upgrade @fastify/jwt to version 10.2.10 or later.
- **[Vercel eve (self-hosted, npm)](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-vercel-eve-workflow-rce) — Act soon / Update:** Upgrade self-hosted eve deployments to version 0.83.0 or later, restrict external access to /.well-known/workflow/v1/flow, and audit recent workflow runs for unexpected activity.
- **[NixOS services.writefreely module](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-nixos-writefreely-static-admin-pw) — Act soon / Update:** Change the WriteFreely admin password immediately on existing NixOS deployments, update to the patched NixOS Unstable or 26.11 channel, and configure initialPasswordFile for new deployments.
- **[Apache NimBLE](https://jluethe.github.io/patch-these/digests/2026-12-22/#item-apache-nimble-le-audio-125428) — Act soon / Update:** Upgrade Apache NimBLE to version 1.11.0 or later in affected firmware builds.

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
