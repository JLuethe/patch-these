# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 18 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-18.md) · [Structured data](data/2026-12-18.json)

Coverage: 18 December 2026. Updated: 18 Dec 2026 · 9:13 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [Dell System Update (DSU)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-dell-system-update-128955):** If you run Dell System Update (DSU) on servers or workstations, check Dell advisory DSA-2026-324 and upgrade to DSU 2.3.0.2 or later. Source: [The Hacker News on X: Dell DSA-2026-324 / CVE-2026-128955](https://x.com/TheHackersNews/status/2133838903325143522) · [Dell DSA-2026-324: Security update for Dell System Update (DSU) Vulnerabilities](https://www.dell.com/support/kbdoc/en-us/000515843/dsa-2026-324-security-update-for-dell-system-update-dsu-vulnerabilities).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [DrayTek Vigor2960](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-draytek-vigor2960-155181):** If you operate DrayTek Vigor2960 routers, restrict management interface access from untrusted networks and check DrayTek's official firmware portal for version 1.5.1.7 or later. Source: [CVE-2026-155181 (VulDB CNA)](https://www.cve.org/CVERecord?id=CVE-2026-155181) · [CVE-2026-155182 (VulDB CNA)](https://www.cve.org/CVERecord?id=CVE-2026-155182).
- **Not yet verified. Independence unconfirmed. Exploitation report. [Comrex IP Audio Codecs (ACCESS, BRIC-Link, FieldLink)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-comrex-ip-codecs-crx-2026-005):** Immediately update affected Comrex ACCESS and BRIC-Link codecs to firmware 5.5-p6 (via Comrex Disco or Comrex support), eliminate default passwords, restrict internet-facing management services, and monitor FieldLink units until Comrex releases a patch. Source: [Radio World: Comrex Issues Urgent Security Advisory for IP Codecs (CRX-2026-005)](https://www.radioworld.com/news-and-business/headlines/comrex-issues-urgent-security-advisory-for-ip-codecs) · [X (@w2njl): Comrex IP audio codec Dropbear SSH malware compromise alert](https://x.com/w2njl/status/2134020445808591313).
- **Not yet verified. Independence unconfirmed. New report. [1Password Browser Extension (Chromium)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-1password):** Check that your 1Password browser extension is updated to the latest version (at least 8.12.50.20) and turn off email and username matching in autofill suggestions while watching for a 1Password advisory or default-setting change. Source: [BleepingComputer: Side-channel attack could leak 1Password vault data to any site](https://www.bleepingcomputer.com/news/security/side-channel-attack-could-leak-1password-vault-data-to-any-site/) · [Mastodon report (@adamhotep@infosec.exchange) on 1Password side-channel](https://infosec.exchange/@adamhotep/117809295999531571).

### For everyone

- **[DCN DCME-720 gateways and Tenda AC18 routers (VShell campaign)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-fortiguard-vshell-dcn-tenda) — Act now / Mitigate:** Remove DCN DCME-720 and Tenda AC18 management interfaces from internet exposure, check for unauthorized boot persistence or unexpected binaries, and replace unsupported or unpatched edge hardware.
- **[Netis Systems MW5360 Router](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-netis-mw5360-144285) — Act soon / Mitigate:** Disable WAN/internet exposure of the MW5360 web management interface immediately, isolate affected routers behind a trusted firewall or management VLAN, and plan replacement with a supported router if vendor firmware is not provided.
- **[JetBrains PyCharm and IntelliJ Platform](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-jetbrains-pycharm-intellij-dec18) — Act soon / Update:** Update JetBrains PyCharm and IntelliJ-based IDEs to 2026.3.2 (or the patched PyCharm maintenance branch: 2026.2.7, 2026.1.5.3, 2025.3.6.4, or 2025.2.6.5) via JetBrains Toolbox or IDE updates.
- **[Google ChromeOS / ChromeOS Flex](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-chromeos) — Act soon / Update:** Update ChromeOS and ChromeOS Flex devices on the Stable channel to OS version 16868.42.0 (Browser version 158.0.8127.138) or later via Settings &gt; About ChromeOS &gt; Check for updates, then restart to apply.
- **[Microsoft Edge (Chromium-based)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-microsoft-edge) — Act soon / Update:** Update Microsoft Edge on the Stable channel to 159.0.4402.72 or later (at minimum 159.0.4402.70) via Menu (...) &gt; Help and feedback &gt; About Microsoft Edge, then restart the browser.
- **[WeeChat](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-weechat-relay-86036) — Act soon / Update:** Upgrade WeeChat to version 4.9.4 or later immediately on any host running the WeeChat relay plugin, or disable/firewall the relay port until upgraded.

### For app and server owners

- **[Mitel MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-mitel-micollab-mivb-svi-misa-2026-0015) — Act now / Update:** Upgrade MiCollab to 10.3 HF1 (10.3.0.105) or later and MiVB SVI to R2.1.0.9-06 or later immediately, prioritizing internet-facing systems, and perform forensics triage before assuming systems are clean.
- **[Acronis Backup plugin for cPanel &amp; WHM](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-acronis-backup-cpanel-plugin) — Act now / Update:** Update Acronis Backup plugin for cPanel &amp; WHM on Linux to build 1.9.3.1039 (1.9.3 HF5) or later immediately, in line with vendor instructions and CISA BOD 26-04 (federal deadline January 1, 2027).
- **[Gravity Forms (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-gravity-forms) — Act now / Update:** Update Gravity Forms to version 3.1.0.3 or later immediately (or the latest 3.2.x release), and audit server logs for unauthorized file downloads.
- **[HPE Integrated Lights-Out (iLO 5, 6, 7)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-hpe-ilo-155706) — Act now / Update:** Update HPE iLO firmware to iLO 7 v1.27 or later, iLO 6 v1.79 or later, or iLO 5 v3.22 or later, and ensure iLO management interfaces and IPMI-over-LAN remain restricted to isolated management networks.
- **[DCN DCME-720 gateways and Tenda AC18 routers (VShell campaign)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-fortiguard-vshell-dcn-tenda) — Act now / Mitigate:** Remove DCN DCME-720 and Tenda AC18 management interfaces from internet exposure, check for unauthorized boot persistence or unexpected binaries, and replace unsupported or unpatched edge hardware.
- **[XWiki Platform](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-xwiki-platform-children-rce-152762) — Act soon / Update:** Upgrade XWiki Platform to 18.4.1, 17.10.9 or 16.10.18, or apply the upstream patch commit if you cannot upgrade right away.
- **[Istio service mesh (istiod, ztunnel)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-istio) — Act soon / Update:** Upgrade Istio to 1.32.2, 1.31.6 or 1.30.10.
- **[AWS SageMaker Python SDK (sagemaker)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-aws-sagemaker-python-sdk-149929) — Act soon / Update:** Upgrade the sagemaker Python package to 3.22.1 or later, and confirm that your AWS account owns the default SageMaker S3 bucket in every region you use.
- **[Valkey](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-valkey-lua-debugger-125943) — Act soon / Update:** Upgrade Valkey to 9.2.2 (on the 9.2 branch) or 9.1.5 (on the 9.1 branch), and restrict SCRIPT DEBUG access via ACLs if you cannot patch immediately.
- **[LiteLLM Proxy](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-litellm-proxy-dec18) — Act soon / Update:** Upgrade LiteLLM Proxy to 1.114.1, 1.113.7, 1.112.9, or 1.108.33 (or later) and rotate exposed proxy credentials and virtual keys if the proxy was reachable by untrusted callers.
- **[Apache Traffic Server](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-apache-traffic-server-150543) — Act soon / Update:** Upgrade Apache Traffic Server 9.x deployments to 9.2.17 or later, and 10.1.x/10.2.x deployments to 10.2.2 or later.
- **[@remix-run/data-table (Remix)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-remix-data-table-154719) — Act soon / Update:** Upgrade @remix-run/data-table to 1.1.0 or later (or upgrade remix to 3.3.0 or update your lockfile so @remix-run/data-table resolves to 1.1.0+).
- **[WordPress Ultra Addons for Contact Form 7 Pro (HustleWP)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-ultra-addons-cf7-pro-152461) — Act soon / Mitigate:** Disable or remove Ultra Addons for Contact Form 7 Pro until an official patch is released, or enforce strict WAF/virtual-patching rules blocking unauthorized file uploads and monitor web roots for unexpected PHP files.
- **[HAProxy (Community Edition, Enterprise, ALOHA, Kubernetes Ingress Controller, Unified Gateway)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-haproxy-dec2026-dos) — Act soon / Update:** Update internet-facing HAProxy instances first to the fixed release for your branch (Community Edition 3.2.29, 3.3.20, 3.4.10, or 3.5.1; Enterprise and ALOHA fixed builds; or latest Kubernetes Ingress Controller/Unified Gateway). If you cannot update immediately, remove h2 from alpn bind lines on exposed frontends (and switch untrusted HTTP/2 backends to HTTP/1.1) and remove quic4@/quic6@ bind lines.
- **[Zimbra Collaboration Suite (ZCS)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-zimbra-rapid7-lpe-50056) — Act soon / Mitigate:** Ensure Zimbra Collaboration Suite is updated to at least 10.1.23 to close the upstream XSS and document-service RCE entry points that can chain into these local escalations, restrict administrative/webmail exposure, audit and monitor root/sudo activity from the zimbra user (including zmmailboxdmgr, Postfix, zmstat-fd, and zmunbound), and watch Zimbra releases for complete patches.
- **[Perfex CRM](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-perfex-crm-132058) — Act soon / Update:** Upgrade Perfex CRM to 3.4.2 or later (fixed in 3.4.1).
- **[Secomea GateManager](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-secomea-gatemanager-dec18) — Act soon / Mitigate:** Check Secomea's GateManager support portal for fixed firmware builds beyond 11.9.626463021;0 and restrict network exposure of GateManager instances in the meantime.
- **[Siemens SICAM FCM Configurator](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-siemens-sicam-fcm-121879) — Act soon / Mitigate:** Isolate workstations and engineering networks running SICAM FCM Configurator from untrusted networks and files, follow Siemens's general security recommendations in SSA-924499, and monitor for a vendor patch.
- **[mcp-atlassian](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-mcp-atlassian-152952) — Act soon / Update:** Upgrade mcp-atlassian to version 0.24.1 or later.
- **[Samba](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-samba) — Act soon / Update:** Upgrade Samba servers and Active Directory Domain Controllers to 4.25.4, 4.24.11, or 4.23.15 (or apply distribution security updates) as soon as possible, prioritizing exposed AD DCs.
- **[Canonical LXD](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-canonical-lxd-dec18) — Act soon / Update:** Upgrade Canonical LXD hosts to 4.0.18, 5.0.14, 5.21.12, or 6.10.4, prioritizing multi-tenant clusters and hosts using the xtables firewall backend.
- **[runc](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-runc-tmpcopyup-dec18) — Act soon / Update:** Upgrade runc to 1.4.5, 1.5.4, or 1.6.1 on hosts running Podman, CRI-O/Kubernetes, or Buildah with runc.
- **[Nextcloud Server](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-nextcloud-server-155682) — Act soon / Update:** Upgrade Nextcloud Server to 33.0.11, 34.0.6, or 35.0.3 as soon as possible, especially on internet-facing instances relying on 2FA.
- **[XWiki Blog Application](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-xwiki-blog-155698) — Act soon / Update:** If the XWiki Blog Application is installed, upgrade it to version 9.15.10 or later.
- **[Red Hat eBPF Manager Operator (bpfman)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-redhat-bpfman-154903) — Act soon / Mitigate:** If you run the Red Hat eBPF Manager Operator (Tech Preview) in multi-tenant OpenShift/Kubernetes clusters, apply the RBAC mitigation in Red Hat Security Bulletin RHSB-2026-022 and KB 7151383 immediately.
- **[IBM WebSphere Application Server](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-ibm-websphere-137661) — Act soon / Update:** Apply the Interim Fix for APAR DT508542 (including its manual instructions) on WebSphere Application Server 8.5 and 9.0, or plan for Fix Pack 8.5.5.32 / 9.0.5.30 when released (targeted 1Q2027).
- **[Myddleware](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-myddleware-129697) — Act soon / Update:** Upgrade Myddleware to version 4.3.1-6 or later as soon as possible, restrict web-interface exposure to trusted networks, and audit user accounts for unauthorized ROLE\_SUPER\_ADMIN entries.
- **[Netis Systems MW5360 Router](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-netis-mw5360-144285) — Act soon / Mitigate:** Disable WAN/internet exposure of the MW5360 web management interface immediately, isolate affected routers behind a trusted firewall or management VLAN, and plan replacement with a supported router if vendor firmware is not provided.
- **[IBM Langflow OSS](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-langflow-oss-dec18) — Act soon / Update:** Back up your database, secret key, and uploaded files, then upgrade Langflow OSS to 1.13.2 (pip install --upgrade 'langflow==1.13.2' or Docker image langflowai/langflow:1.13.2). If automatic login was enabled, migrate the account to password sign-in per IBM's upgrade notes.
- **[Kamailio SIP Server](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-kamailio-lcr-155679) — Act soon / Update:** Upgrade Kamailio to 6.0.9 or 6.1.6 (or apply upstream PR #5076) on deployments using the lcr module.
- **[Starlette (Python ASGI / FastAPI)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-starlette-multipart-155725) — Act soon / Update:** Upgrade the starlette Python package to version 1.11.0 or later in all Starlette and FastAPI deployments that parse multipart form uploads.
- **[QEMU (Xen console &amp; xHCI USB 3 controller)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-qemu-xen-xhci-123071-144984) — Act soon / Update:** Apply upstream QEMU patches (commits de0a9f21 and 1ec51a50) or corresponding Linux distribution QEMU security updates, and avoid attaching unnecessary usb-uas/usb-mtp devices on xHCI controllers.
- **[Amazon Deep Java Library (DJL)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-amazon-djl-155221-155222) — Act soon / Update:** Upgrade ai.djl:api to version 0.37.0 or later, which disables compilation of bundled Java sources by default and restricts remote URL loading.
- **[Apache Pinot](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-apache-pinot-1-6-1-dec2026) — Act soon / Update:** Upgrade Apache Pinot to 1.6.1 immediately. If using ZooKeeper-backed Basic Auth, rotate all default administrator credentials on Controllers, Brokers, and Servers (upgrading alone does not rotate existing passwords), and configure pinot.protobuf.codegen.decoder.allowed.jar.locations on consuming Servers.
- **[Hiyouga LLaMA-Factory](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-llamafactory-pickle-155266) — Act soon / Mitigate:** Load LLaMA-Factory checkpoints only from verified, trusted sources, run training/checkpoint-loading workloads in isolated least-privilege sandboxes, and monitor the upstream repository for a fix.
- **[pretalx](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-pretalx-xss-ghsa-5948-5q78-cvg6) — Act soon / Update:** Upgrade pretalx to version 2026.2.0 or later.
- **[llama.cpp (ggml RPC server)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-llama-cpp-rpc) — Act soon / Mitigate:** Do not expose ggml-rpc-server to untrusted networks; bind it to localhost or an isolated private network, and watch llama.cpp PR #35110 for a patched release.
- **[Agenta](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-agenta-admin-auth-155908) — Act soon / Update:** Upgrade Agenta to version 0.133.2 or later, set a strong unique AGENTA\_AUTH\_KEY, and rotate any credentials or API tokens if /api/admin/ was reachable with the default key.
- **[AWS Lambda Deploy GitHub Action (aws-lambda-deploy)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-aws-lambda-deploy-155687-155688) — Act soon / Update:** Update GitHub Actions workflows using aws-actions/aws-lambda-deploy to v1.2.0 or later, and review previously deployed Lambda packages if untrusted artifacts or broad Lambda read permissions were present.
- **[IBM Netezza Appliance](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-ibm-netezza-128891) — Act soon / Check applicability:** Check IBM Security Bulletin 7301484 and apply the latest fixed IBM Netezza Appliance release for CallHome, NPS, Cyclops, and Platform, and restrict appliance management and CallHome network paths.
- **[XStream](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-xstream-recordconverter-154293) — Act soon / Mitigate:** Check whether Java 14+ applications using XStream deserialize untrusted XML into Java records; avoid allowing untrusted XML into record types or disable RecordConverter until an upstream XStream fix is released.
- **[Hestia Control Panel (HestiaCP)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-hestiacp-proxy-cmdi-154143) — Act soon / Update:** Upgrade HestiaCP to version 1.10.6 or later and restrict control panel access to trusted administrators and IP addresses.
- **[Google ChromeOS / ChromeOS Flex](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-chromeos) — Act soon / Update:** Update ChromeOS and ChromeOS Flex devices on the Stable channel to OS version 16868.42.0 (Browser version 158.0.8127.138) or later via Settings &gt; About ChromeOS &gt; Check for updates, then restart to apply.
- **[Microsoft Edge (Chromium-based)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-microsoft-edge) — Act soon / Update:** Update Microsoft Edge on the Stable channel to 159.0.4402.72 or later (at minimum 159.0.4402.70) via Menu (...) &gt; Help and feedback &gt; About Microsoft Edge, then restart the browser.
- **[Open Policy Agent (OPA)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-open-policy-agent-ghsa-9fg8-2894-vcxm) — Act soon / Update:** Upgrade OPA and Go applications embedding github.com/open-policy-agent/opa to version 1.23.3 or later, and rebuild any optimized policy bundles created with opa build -O 2.
- **[Budibase (@budibase/server)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-budibase-server) — Act soon / Update:** Upgrade Budibase (@budibase/server) to version 4.0.0 or later and review datasource plugins uploaded by builder accounts.
- **[Tapflow (@tapflowio/relay)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-tapflow-relay-155382) — Act soon / Update:** Upgrade @tapflowio/relay, the tapflow CLI, and Docker images to 0.27.0 or later. If the relay was reachable from untrusted networks, rotate the JWT secret, revoke all personal access tokens, and have users reset passwords.
- **[IBM Financial Transaction Manager (FTM)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-ibm-ftm-18088) — Act soon / Update:** Update IBM Financial Transaction Manager (FTM) for Red Hat OpenShift deployments to version 4.0.11.3.
- **[ServiceNow AI Platform](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-servicenow-ai-platform) — Act soon / Update:** For on-premises or self-hosted ServiceNow AI Platform instances, apply Yokohama Patch 13 Hot Fix 5a, Zurich Patch 12/13, Australia Patch 5a–9, or Brazil Patch 2/3 per KB3241765.
- **[InstaWP Connect (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-instawp-connect-152856) — Act soon / Update:** Update the InstaWP Connect WordPress plugin to version 0.1.4.8 or later and audit WordPress administrator accounts for unauthorized additions.
- **[ConnectWise R1Soft Server Backup Manager and Continuity Backup](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-connectwise-r1soft-155756) — Act soon / Update:** Upgrade R1Soft Server Backup Manager to 6.18.8.275 and Continuity Backup Agents to 6.18.8.275 (Linux) or 6.18.8.274 (Windows). Until patched, restrict inbound TCP port 1167 to trusted management networks only.
- **[Kubernetes Cluster API Provider Azure (CAPZ)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-kubernetes-capz-dec2026) — Act soon / Update:** Upgrade Cluster API Provider Azure (CAPZ) on management clusters to version 1.26.3 or 1.27.2 (or later) and audit AzureClusterIdentity resources across namespaces.
- **[Sudo](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-sudo-sssd-155918) — Act soon / Update:** For Linux and Unix servers using SSSD to manage sudo rules, apply your distribution's patched sudo package as soon as released or build from upstream with commit 202323bcec3d0b150a24e0f50873ffc98e55ee74.
- **[WeeChat](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-weechat-relay-86036) — Act soon / Update:** Upgrade WeeChat to version 4.9.4 or later immediately on any host running the WeeChat relay plugin, or disable/firewall the relay port until upgraded.
- **[Kata Containers (Dragonball)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-kata-containers-dragonball-93417) — Act soon / Update:** Upgrade Kata Containers deployments using the Dragonball hypervisor to version 4.0.0 or later.
- **[WPO365 (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-wpo365-login-144039) — Act soon / Update:** Update the WPO365 (wpo365-login) WordPress plugin to version 46.0 or later and review WordPress administrator accounts.
- **[Social Icons Widget &amp; Block by WPZOOM (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-wpzoom-social-icons-150834) — Act soon / Update:** Update the Social Icons Widget &amp; Block by WPZOOM WordPress plugin to version 5.0.6 or later.
- **[RackTables (data center asset management)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-racktables-74910) — Act soon / Update:** Upgrade RackTables immediately to version 0.22.1, restrict network access to the RackTables web interface, and verify secret.php and server logs for unexpected modifications.
- **[LinkPi ENC1 / ENC1v2 / ENC1v3 video encoders](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-linkpi-enc1-155911-155912) — Act soon / Mitigate:** Isolate LinkPi ENC1 web management interfaces on a restricted management VLAN with no internet exposure, disable unnecessary services, rotate configured streaming credentials if previously exposed, and watch LinkPi for a patched firmware build.
- **[Church Admin (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-wordpress-church-admin-150849) — Act soon / Update:** Update the Church Admin WordPress plugin to version 5.1.17 or later.
- **[Woostify Pro (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-wordpress-woostify-pro-152597) — Act soon / Update:** Update the Woostify Pro WordPress plugin to version 1.9.6 or later.
- **[phpxmlrpc](https://jluethe.github.io/patch-these/digests/2026-12-18/#item-phpxmlrpc-155645) — Monitor / Update:** Upgrade phpxmlrpc/phpxmlrpc to 4.11.7 or later, prioritizing applications that use the Wrapper API against untrusted XML-RPC servers.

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
