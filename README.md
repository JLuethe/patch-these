# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 19 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-19.md) · [Structured data](data/2026-12-19.json)

Coverage: 19 December 2026. Updated: 19 Dec 2026 · 8:21 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. Exploitation report. [Apple iOS / WebKit (Lavazza "God's Seagull" watering-hole campaign)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-apple-ios-lavazza-gods-seagull-43529):** Update iPhones and iPads to iOS/iPadOS 26.2 (or 18.7.3 on the iOS 18 branch) immediately, and avoid visiting affected Lavazza regional sites on unpatched devices until remediation is confirmed. Source: [Scott Helme (@Scott\_Helme): Lavazza websites serving God's Seagull iPhone exploit kit](https://x.com/Scott_Helme/status/2134303842607026262) · [Scott Helme (@Scott\_Helme): DarkSword/Coruna and CVE-2025-43529 payload breakdown](https://x.com/Scott_Helme/status/2134306125566947618).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [GL.iNet Flint 2 (GL-MT6000) Wi-Fi router](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-glinet-flint2-piskuit-bypass):** Do not rely on GL.iNet firmware 4.11.5 alone to secure Flint 2 Wi-Fi networks: isolate wireless clients from sensitive LAN hosts and router administration interfaces, watch for a further GL.iNet/MediaTek driver update, or consider mainline OpenWrt using the open-source mt76 driver if supported by your setup. Source: [Mohammed al-Ramadany: PiSKuit — WPA2/WPA3 Bypasses on GL.iNet's Fixed MediaTek Driver (4.11.5)](https://subjective.work/blog/piskuit/en.html) · [TheCyberSecGuru on X: GL.iNet Flint 2 firmware 4.11.5 PiSKuit bypass](https://x.com/thecybersecguru/status/2134188870527078401).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [DrayTek Vigor2960](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-draytek-vigor2960-155968):** Restrict management interface access on DrayTek Vigor2960 routers from untrusted networks and check DrayTek's official firmware portal for version 1.5.1.7 or later. Source: [CVE-2026-155968 (VulDB CNA): DrayTek Vigor2960 OS command injection](https://www.cve.org/CVERecord?id=CVE-2026-155968) · [OffSeq on Mastodon: DrayTek Vigor2960 CVE-2026-155968 alert](https://infosec.exchange/@offseq/117816402601656140).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [QEMU (usb-ccid / USB device emulation)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-qemu-hostfall-vm-escape-18204):** Disable unused usb-ccid and emulated USB devices on QEMU/KVM guests running untrusted workloads, and monitor QEMU and Linux distribution advisories for patches. Source: [CVE-2026-18204: QEMU usb-ccid host heap leak via OOB read](https://www.cve.org/CVERecord?id=CVE-2026-18204) · [QEMU GitLab issue #4086 (usb-ccid)](https://gitlab.com/qemu-project/qemu/-/issues/4086).

### For everyone

- **[Tenda HG9 and HG10 routers](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-tenda-hg9-hg10-155217) — Act now / Mitigate:** Block external WAN and untrusted LAN access to management and ATE factory service ports on Tenda HG9/HG10 devices immediately, isolate affected units, and contact Tenda or your ISP for updated firmware or replacement hardware.
- **[TOTOLINK X6000R Wi-Fi router](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-totolink-x6000r-155294-155295) — Act soon / Mitigate:** Disable WAN/remote administration on TOTOLINK X6000R routers immediately, restrict management access to trusted LAN devices only, and monitor TOTOLINK for patched firmware.
- **[FreeRDP (client and freerdp-proxy)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-freerdp-3-34-0-156035-91978) — Act soon / Update:** Update FreeRDP clients and freerdp-proxy deployments to version 3.34.0 or later.
- **[libexpat (XML parser library)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-libexpat-doprolog-oob-154165) — Act soon / Mitigate:** Disable external DTD / parameter entity parsing in applications using libexpat where possible, or backport upstream PR #1575 until the next libexpat release and OS distro packages ship.
- **[Tenda AC6 Wi-Fi router](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-tenda-ac6-httpd-cmdi-153349) — Act soon / Mitigate:** Disable WAN/remote web administration on Tenda AC6 routers immediately, restrict management access to trusted LAN devices, and monitor Tenda for a firmware update (or replace the router if end-of-life).
- **[Caido (web security auditing toolkit)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-caido-0-60-1-security-poc) — Act soon / Update:** Update Caido CLI and Desktop installations to version 0.60.1 or later.
- **[JetBrains Rider &amp; DataGrip](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-jetbrains-rider-datagrip-2026-3-2) — Act soon / Update:** Update JetBrains Rider and JetBrains DataGrip to 2026.3.2 or later.
- **[JetBrains IntelliJ IDEA &amp; PyCharm](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-jetbrains-intellij-pycharm-2026-3-2) — Act soon / Update:** Update IntelliJ IDEA to 2026.3.2 (or 2026.2.7 / 2026.1.5.3 / 2025.3.6.4 / 2025.2.6.6 on older branches) and PyCharm to 2026.3.2 or later.
- **[WatchGuard Agent (Windows)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-watchguard-agent-lpe-139946-139962) — Act soon / Update:** Update WatchGuard Agent on Windows endpoints and servers to version 1.25.15.0000 or later.
- **[Docker Desktop (Enhanced Container Isolation)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-docker-desktop-eci-152995) — Act soon / Update:** Update Docker Desktop to version 4.103.0 or later.

### For app and server owners

- **[Mogh Tech Komodo Periphery (self-hosted Docker management)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-komodo-periphery-110631) — Act now / Mitigate:** Immediately verify that Komodo Periphery port 8120 is not exposed to untrusted networks, configure explicit core\_public\_keys or passkeys, upgrade to the latest Komodo release, and inspect managed hosts for unauthorized container or terminal activity.
- **[PyPI packages qorin-ui and qorin-widgets (malicious supply-chain packages)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-pypi-qorin-ui-qorin-widgets) — Act now / Rotate credentials:** Check Python environments, build logs, and lockfiles for qorin-ui or qorin-widgets; if installed, remove the packages, check for ~/.cache/.p\_qorinui, and immediately rotate any exposed .env secrets, SSH keys, npm/git tokens, and cryptocurrency wallets.
- **[Tenda HG9 and HG10 routers](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-tenda-hg9-hg10-155217) — Act now / Mitigate:** Block external WAN and untrusted LAN access to management and ATE factory service ports on Tenda HG9/HG10 devices immediately, isolate affected units, and contact Tenda or your ISP for updated firmware or replacement hardware.
- **[WordPress Pods – Custom Content Types and Fields plugin](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-wordpress-pods-3-3-9-3) — Act soon / Update:** Update the Pods WordPress plugin to 3.3.9.3 (or the corresponding 2.7+ backported security release) immediately.
- **[gRPC Python (grpcio) AsyncIO server](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-grpcio-asyncio-149818) — Act soon / Update:** Upgrade grpcio to 1.84.5, 1.85.5, or 1.86.1 (or later) on all services running grpc.aio AsyncIO servers.
- **[Ruflo MCP Bridge](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-ruflo-mcp-bridge-59726) — Act soon / Update:** Upgrade Ruflo to 3.16.3 or later, ensure port 3001 is not exposed externally, and rotate any provider API keys that were present in exposed containers.
- **[HeadlessX](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-headlessx-api-proxy-154738) — Act soon / Update:** Upgrade HeadlessX to 2.2.0 or later and rotate DASHBOARD\_INTERNAL\_API\_KEY and any generated API keys if the dashboard was exposed.
- **[libEtPan mail library (GnuTLS backend)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-libetpan-gnutls-152982) — Act soon / Mitigate:** Audit mail clients and server tools built against libEtPan with GnuTLS; build against the OpenSSL backend with strict certificate verification or apply the upstream fix from PR #474 until a new release ships.
- **[WordPress VikAppointments Services Booking Calendar plugin](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-wordpress-vikappointments-145201) — Act soon / Mitigate:** Check whether a patched release beyond 1.2.24 is available from the vendor; if not, deactivate the plugin or block unauthenticated access to its AJAX upload endpoints via WAF/server rules immediately.
- **[Weblate (web-based continuous localization platform)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-weblate-backup-rce-4145567) — Act soon / Check applicability:** Update Weblate to the latest available release, restrict permissions for creating projects and importing project backups to trusted administrators, and review recent project backup imports for unexpected files or modifications.
- **[Gravity Forms (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-gravity-forms-118130) — Act soon / Check applicability:** Check Gravity Forms immediately for a patch beyond 3.2.2, disable script execution in WordPress upload directories, and audit public forms that accept file uploads.
- **[TemPlaza TZ Portfolio+ / TZ Portfolio (Joomla extension)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-tz-portfolio-plus-146805) — Act soon / Update:** Update TZ Portfolio+ to 2.7.5 and complete its post-install setup wizard immediately (or upgrade TZ Portfolio 4 to 5.0.0), and check Joomla access logs for suspicious shownIds requests.
- **[Laminas laminas/laminas-db (PHP database library)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-laminas-db-lp-2026-12) — Act soon / Update:** Upgrade laminas/laminas-db to version 2.22.2 via Composer and validate that application code rejects unexpected array values before passing user input to insert or update calls.
- **[EticSoft SanalPosPRO PrestaShop Payment Module](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-sanalpospro-prestashop-138673) — Act soon / Update:** Update the SanalPosPRO PrestaShop Payment Module to version 10.1.1 or later and review recent payment module transactions and admin logs for unauthorized activity.
- **[qcadoo MES (Manufacturing Execution System)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-qcadoo-mes-155809) — Act soon / Update:** Upgrade qcadoo MES to version 3.2.3 or later and audit installed plugins for unauthorized additions.
- **[IBM Netezza Appliance (CallHome, NPS, Cyclops, Platform)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-ibm-netezza-128888) — Act soon / Check applicability:** Review IBM Security Bulletin 7301139 and apply the vendor's recommended patches or permission remediations across affected Netezza Appliance components.
- **[Slim Framework (PHP)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-slim-framework-xml-dos-2026-12) — Act soon / Update:** Upgrade Slim 4 applications to 4.16.2 and Slim 3 applications to 3.13.3 (ensuring the PHP dom extension is installed if you parse XML), or upgrade libxml to 2.13+ / register a custom XML parser that rejects DOCTYPE entity declarations.
- **[HPE Integrated Lights-Out 7 (iLO 7)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-hpe-ilo7-fum-155716) — Act soon / Mitigate:** Review HPE security bulletin hpesbhf05210en\_us for the fixed iLO 7 firmware release, strictly limit iLO 7 management network access and privileged accounts, and apply the HPE firmware update once available.
- **[PackageKit (classic DNF backend on RHEL and Linux)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-packagekit-dnf-lpe-13085) — Act soon / Mitigate:** On multi-user RHEL and Linux servers where PackageKit is not required, mask packagekit.service or restrict PackageKit UpgradeSystem actions via Polkit until your distribution ships a patched PackageKit package.
- **[WsgiDAV (Python WebDAV server)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-wsgidav-auth-bypass-150378) — Act soon / Update:** Upgrade WsgiDAV to version 4.4.0 or later immediately and restart your WSGI/WebDAV service.
- **[WP Rocket WordPress plugin](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-wordpress-wp-rocket-147316) — Act soon / Update:** Update WP Rocket to version 3.24.4 or later across all WordPress sites.
- **[PublishPress Revisions WordPress plugin](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-wordpress-publishpress-revisions-152498) — Act soon / Update:** Update PublishPress Revisions to version 4.4.2 or later.
- **[Inductive Automation Ignition Gateway](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-inductive-automation-ignition-146833) — Act soon / Update:** Upgrade Ignition Gateway to version 8.3.11 or later, and ensure OT/SCADA database connections follow least-privilege permissions.
- **[django-helpdesk](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-django-helpdesk-152128) — Act soon / Update:** Upgrade django-helpdesk to version 2.4.1 or later.
- **[Acronis Backup plugin for cPanel &amp; WHM and Plesk extension](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-acronis-cpanel-plesk-155513-152080) — Act soon / Update:** Update the Acronis Backup plugin for cPanel &amp; WHM to build 1.9.3.1040 or later, and the Acronis Backup extension for Plesk to build 1.8.13.666 or later.
- **[ellite Wallos (self-hosted subscription tracker)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-wallos-sqlite-disclosure-156015) — Act soon / Update:** Upgrade Wallos to version 5.11.3 or later and verify that HTTP access to db/wallos.db is blocked.
- **[ZITADEL (identity infrastructure)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-zitadel-project-takeover-155592-155594) — Act soon / Update:** Upgrade ZITADEL to version 4.22.1 or later (or at least 4.20.8 on the 4.20 line for CVE-2026-155594).
- **[TOTOLINK X6000R Wi-Fi router](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-totolink-x6000r-155294-155295) — Act soon / Mitigate:** Disable WAN/remote administration on TOTOLINK X6000R routers immediately, restrict management access to trusted LAN devices only, and monitor TOTOLINK for patched firmware.
- **[AWS aws-c-mqtt (MQTT5 client library)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-aws-c-mqtt-154223) — Act soon / Update:** Update aws-c-mqtt (and any AWS IoT Device SDKs bundling it) to version 1.1.2 or later.
- **[Nerves nerves\_ssh (Elixir embedded SSH library)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-nerves-ssh-timing-154286) — Act soon / Update:** Upgrade nerves\_ssh to version 1.3.2 or later and prefer SSH public-key authentication over passwords on embedded Nerves devices.
- **[XWiki Platform (VFS API)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-xwiki-vfs-xss-154029) — Act soon / Update:** Upgrade XWiki Platform to version 16.10.18 (16.10 LTS) or 17.10.9 or later.
- **[Eclipse Grizzly (Java NIO/HTTP2 framework)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-eclipse-grizzly-http2-dos-77712) — Act soon / Update:** Upgrade Eclipse Grizzly to version 4.1.0 (4.x) or 5.0.3 (5.x) or later.
- **[WordPress Media Sweep – WordPress Media Cleaner plugin](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-wordpress-media-sweep-152352) — Act soon / Update:** Update the Media Sweep WordPress plugin to version 1.4.1 or later.
- **[Xen Orchestra and Xen Orchestra Appliance (XOA)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-xen-orchestra-91974-91976-91975) — Act soon / Update:** Update Xen Orchestra Appliance xoa-updater to 0.53.0 or later, update xo-server-auth-ldap to 0.10.14 or later, and rotate the xoa SSH password after patching.
- **[N-able ProSpamFilter add-on for cPanel and DirectAdmin](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-nable-prospamfilter-156209-156210) — Act soon / Update:** Update the N-able ProSpamFilter cPanel add-on to v3.0.1797600620 or later and the DirectAdmin add-on to 4.0.1797661647 or later.
- **[XWiki Platform (Attachment Application)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-xwiki-attachmentselector-rce-154961) — Act soon / Update:** Upgrade XWiki Platform to 16.10.18, 17.10.9, or 18.4.0 (or later) immediately.
- **[FreeRDP (client and freerdp-proxy)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-freerdp-3-34-0-156035-91978) — Act soon / Update:** Update FreeRDP clients and freerdp-proxy deployments to version 3.34.0 or later.
- **[WWBN AVideo (self-hosted video platform)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-wwbn-avideo-29-11-0-156045) — Act soon / Update:** Upgrade WWBN AVideo to version 29.11.0 or later and invalidate active user sessions.
- **[Slim-Psr7 and Slim 3 (PHP web framework)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-slim-psr7-1-9-0-slim-3-13-4) — Act soon / Update:** Update slim/psr7 to 1.9.0 or later and slim/slim 3.x applications to 3.13.4 or later via Composer.
- **[libexpat (XML parser library)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-libexpat-doprolog-oob-154165) — Act soon / Mitigate:** Disable external DTD / parameter entity parsing in applications using libexpat where possible, or backport upstream PR #1575 until the next libexpat release and OS distro packages ship.
- **[Tenda AC6 Wi-Fi router](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-tenda-ac6-httpd-cmdi-153349) — Act soon / Mitigate:** Disable WAN/remote web administration on Tenda AC6 routers immediately, restrict management access to trusted LAN devices, and monitor Tenda for a firmware update (or replace the router if end-of-life).
- **[MIT krb5 (Kerberos 5)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-mit-krb5-kadmind-155441) — Act soon / Update:** Upgrade MIT krb5 1.22.4 deployments running kadmind to version 1.22.5 or apply the upstream fix commit.
- **[Gitea (self-hosted Git platform)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-gitea-28-5-0-security) — Act soon / Update:** Upgrade Gitea instances to version 28.5.0 or later and rotate any credentials stored in Terraform state for public users or organizations.
- **[Grokability Snipe-IT](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-snipe-it-remote-user-156125) — Act soon / Update:** Upgrade Snipe-IT to version 8.8.1 or later and verify that any reverse proxy strips untrusted remote-user headers.
- **[ToolJet](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-tooljet-ssrf-ipv6-156112) — Act soon / Update:** Upgrade ToolJet to version 4.0.6-LTS or later and block egress to internal services and cloud metadata endpoints.
- **[BerriAI LiteLLM](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-litellm-gemini-ssrf-156181) — Act soon / Update:** Upgrade LiteLLM to 1.108.25, 1.112.2, 1.113.0rc2, or the latest patched branch releases (1.108.33, 1.112.9, 1.113.7, or 1.114.1, which also fix the Dec 18 critical advisories).
- **[Canonical LXD](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-canonical-lxd-host-root-127164) — Act soon / Update:** Upgrade LXD servers to 5.0.14, 5.21.12, or 6.10.4 immediately, especially on multi-tenant hosts.
- **[8theme XStore WordPress Theme](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-wordpress-xstore-theme-152407) — Act soon / Update:** Update the XStore WordPress theme to version 9.7.12 or later immediately.
- **[Ruijie ReyeeOS](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-ruijie-reyeeos-easydiscovery-151156) — Act soon / Mitigate:** Restrict network access to Ruijie ReyeeOS management and EasyDiscovery interfaces to trusted administrative VLANs and monitor Ruijie for a patched firmware release.
- **[SUSE Rancher Fleet](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-suse-rancher-fleet-144838) — Act soon / Update:** Upgrade Rancher Fleet to 0.13.19, 0.14.14, 0.15.10, 0.16.5, or 0.17.1 depending on your branch.
- **[Red Hat Ansible Automation Platform Gateway](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-redhat-aap-gateway-151697) — Act soon / Update:** Apply the Red Hat AAP 2.6 and 2.7 gateway errata (RHSA-2026:118847, RHSA-2026:118860, RHSA-2026:118913) and audit role assignments after in-place upgrades.
- **[QICK (Quantum Instrumentation Control Kit)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-qick-pyro4-pickle-rce-ch2c) — Act soon / Mitigate:** Disable QICK's optional Pyro4 control server or restrict network access to the RFSoC control port to trusted hosts on an isolated lab network.
- **[Appcircle Git Clone Component](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-appcircle-git-clone-cmdi-85752) — Act soon / Update:** Update appcircle-git-clone-component to version 1.1.2 or later in your CI workflows.
- **[Canonical LXD](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-canonical-lxd-auth-cert-bypass-153053) — Act soon / Update:** Upgrade LXD servers to 4.0.18, 5.0.14, 5.21.12, or 6.10.4.
- **[Red Hat OpenShift Container Platform ORAN O2 IMS Operator](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-redhat-openshift-oran-o2ims-155066) — Act soon / Update:** Apply Red Hat errata RHSA-2026:118210 (OpenShift 4.22) or RHSA-2026:118192 (OpenShift 5.0) to update the ORAN O2 IMS operator.
- **[Red Hat Trusted Artifact Signer Policy Controller Operator](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-redhat-rhtas-policy-controller-156000) — Act soon / Update:** Apply Red Hat errata RHSA-2026:119421 to update the Policy Controller Operator on Red Hat Trusted Artifact Signer 1.5.
- **[Agentica (Python AI agent framework)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-agentica-sandbox-escape-154724) — Act soon / Update:** Upgrade the agentica Python package to 1.6.6 or later.
- **[Eclipse Grizzly &amp; Grizzly Memcached](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-eclipse-grizzly-hpack-140986-memcached-88821) — Act soon / Update:** Upgrade Eclipse Grizzly to 5.0.4+ and Eclipse Grizzly Memcached to 1.4.1+.
- **[Microchip eCos SDK &amp; Ethernet Switch Software (VSC6810/6812/6813/6815)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-microchip-ecos-switch-overflow-86568) — Act soon / Update:** Update Microchip switch software stacks to 2026.09 (or check OEM switch vendor firmware updates) and restrict management HTTP/HTTPS interfaces from untrusted networks.
- **[Justniffer (TCP packet sniffer)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-justniffer-ip-fragment-102528) — Act soon / Update:** Upgrade Justniffer to version 0.6.14 or later.
- **[wolfSSL](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-wolfssl-cert-auth-bypass-150191-150192) — Act soon / Mitigate:** Audit wolfSSL deployments for WOLFSSL object reuse via wolfSSL\_clear() or direct OPENSSL\_EXTRA wolfSSL\_X509\_verify\_cert() calls; backport upstream PRs #11834 and #11835 or avoid reusing WOLFSSL objects until the next release ships.
- **[http4k (org.http4k:http4k-format-fory)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-http4k-format-fory-deserialization-156111) — Act soon / Update:** Upgrade org.http4k:http4k-format-fory to 6.65.0.0-ee or later, or explicitly enable Fory class registration with an allowlist.
- **[Eclipse Vert.x PostgreSQL Client (io.vertx:vertx-pg-client)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-eclipse-vertx-pg-channel-binding-153824) — Act soon / Update:** Upgrade io.vertx:vertx-pg-client to version 5.2.5 or later and ensure strict TLS certificate and hostname verification are enabled.
- **[WatchGuard Agent (Windows)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-watchguard-agent-lpe-139946-139962) — Act soon / Update:** Update WatchGuard Agent on Windows endpoints and servers to version 1.25.15.0000 or later.
- **[Canonical LXD](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-canonical-lxd-nic-isolation-153050) — Act soon / Update:** Upgrade Canonical LXD hosts to 4.0.18, 5.0.14, 5.21.12, or 6.10.4 (or later).
- **[Craft CMS](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-craft-cms-inactive-account-156062) — Act soon / Update:** Upgrade craftcms/cms to version 5.12.0 or later.
- **[Dolibarr ERP CRM](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-dolibarr-website-php-injection-156008) — Act soon / Mitigate:** Apply upstream commit aec83b2fa08818a5d5b105380282c7d4d0290f00 (PR #44580) to htdocs/website/index.php or restrict website module write permissions until the next Dolibarr release ships.
- **[Nodemailer](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-nodemailer-attachdataurls-156110) — Act soon / Update:** Upgrade the nodemailer npm package to version 10.6.3 or later.
- **[DigitalOcean do-agent](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-digitalocean-do-agent-156263) — Act soon / Update:** Verify that DigitalOcean droplets are running do-agent 3.18.18 or later and manually upgrade any hosts where automatic updates are disabled.
- **[mikefarah/yq](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-yq-lua-scalar-injection-155915) — Act soon / Mitigate:** Avoid converting untrusted YAML/JSON into executed Lua with yq &lt;= 4.55.1, or build from commit 439064596bab0d4438dd228ca58b94407165b37a until the next yq release ships.
- **[Red Hat OpenShift Data Foundation &amp; Logging Operator](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-redhat-openshift-olmv0-154890-154329) — Act soon / Update:** Apply Red Hat's RHSB-2026-022 operator errata (including RHSA-2026:118845, 119024, 119025, 119352 for OpenShift Logging) and follow Red Hat's OLMv0 RBAC mitigation guidance for OpenShift Data Foundation 4.
- **[OpenTofu](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-opentofu-bastion-host-key-156109) — Act soon / Update:** Upgrade OpenTofu to 1.12.13 or 1.13.11 (or later) in any environment using SSH provisioners or connections through a bastion host.
- **[Etherpad (etherpad-lite)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-etherpad-multipart-dos-2026-12) — Act soon / Update:** Upgrade Etherpad (etherpad-lite) to version 3.3.29 or later.
- **[Mission Control (builderz-labs/mission-control)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-mission-control-cross-agent-156022) — Act soon / Update:** Upgrade Mission Control to version 2.4.1 or later and review agent API keys and configurations for unauthorized changes.
- **[Docker Desktop (Enhanced Container Isolation)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-docker-desktop-eci-152995) — Act soon / Update:** Update Docker Desktop to version 4.103.0 or later.
- **[Starlette (and FastAPI)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-starlette-fastapi-newline-route-155940) — Monitor / Update:** Upgrade Starlette to 1.11.1 or later and enforce authorization directly on application endpoints rather than relying solely on upstream path blocks.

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
