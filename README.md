# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 24 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-24.md) · [Structured data](data/2026-12-24.json)

Coverage: 24 December 2026. Updated: 24 Dec 2026 · 8:27 PM PST.

### Early signals: not yet verified

- **Not yet verified. Single source. New report. [Dell PowerProtect Data Manager (PPDM)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-dell-ppdm-20-4-0-0-151372):** Check your Dell Support portal for DSA-2026-545 and upgrade PowerProtect Data Manager servers, backup agents, and vProxy appliances to 20.4.0.0; restrict network access to backup servers and agents to trusted admin hosts in the meantime. Source: [All About Security on Mastodon: Dell PPDM 20.4.0.0 closes 60 vulnerabilities (citing DSA-2026-545, Dec 24, 2026)](https://mastodon.social/@allaboutsecurity/117840179775783760).
- **Not yet verified. Independence unconfirmed. New report. [Veeam Backup &amp; Replication](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-veeam-backup-replication-alleged-rce-dec2026):** Verify that Veeam Backup &amp; Replication servers are not exposed to untrusted networks, restrict management ports and Active Directory access to dedicated backup administrators, ensure immutable backups are in place, and monitor Veeam security advisories for any official confirmation. Source: [DarkWebInformer on X: alleged Veeam Backup &amp; Replication 12.x/13.x RCE exploit offered for sale (Dec 24, 2026)](https://x.com/DarkWebInformer/status/2136181321223356505) · [Undercode News on Bluesky: alleged Veeam Backup &amp; Replication RCE exploit listing (Dec 24, 2026)](https://bsky.app/profile/undercodenews.bsky.social/post/3n5gqvgzpkl2e).

### For everyone

- **[D-Link DAP-1160L](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-dlink-dap1160l-cmdi-52356) — Act now / Replace:** Replace or decommission affected D-Link DAP-1160L devices; if immediate replacement is not possible, isolate the management interface from untrusted networks and restrict access to trusted administrators.
- **[dsh-plugin-realtime-agent (npm)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-dsh-plugin-realtime-agent-malware-ghsa-6cvj) — Act now / Rotate credentials:** Check lockfiles, global npm caches, and developer workstations for dsh-plugin-realtime-agent@0.0.3; immediately rotate all secrets and keys stored on affected machines from a separate clean computer, remove the package, and rebuild or thoroughly audit affected hosts.
- **[Debian anacron](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-debian-anacron-backdoor-2026-12) — Act now / Update:** Check your installed anacron package version (dpkg -l anacron). If you run versions 2.3-46 through 2.3-53 on Debian testing/unstable, Kali, or Ubuntu development systems, upgrade immediately to 2.3-53.1 (or remove/disable anacron until your distribution ships the reverted package) and audit affected hosts for unauthorized activity.
- **[Vivotek IP Cameras](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-vivotek-ip-cameras-cmdi-22755) — Act now / Replace:** Check Vivotek support for current firmware updates for your model; if running end-of-life legacy firmware without a fix, isolate the cameras from the internet and untrusted networks on a segmented VLAN or replace the devices.
- **[VMware Workstation, Fusion, and Remote Console](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-vmware-workstation-fusion-vmrc-149568) — Act soon / Update:** Update VMware Workstation and VMware Fusion to 26H2 and VMware Remote Console to 13.1.2.
- **[Adobe Photoshop Desktop](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-adobe-photoshop-apsb26-200-140227-140228) — Act soon / Update:** Update Adobe Photoshop via the Creative Cloud desktop app (or Admin Console) to version 28.1 (Photoshop 2027) or 27.11.2 (Photoshop 2026).
- **[FUJIFILM Business Innovation Korea Simple Scanner Utility](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-fujifilm-simple-scanner-utility-154842) — Act soon / Update:** Update Simple Scanner Utility to v1.0.3.2 per the FUJIFILM Business Innovation Korea support notice.
- **[Tenda AC8](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-tenda-ac8-setwizard-bof-158540) — Act soon / Mitigate:** Disable WAN/remote management immediately, restrict router administration to trusted local networks, and plan replacement if Tenda does not issue patched firmware.
- **[BlueZ](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-bluez-encode-pdu-heap-overflow-159594) — Act soon / Mitigate:** Disable Bluetooth on Linux servers and endpoints where it is not required, and track your Linux distribution's BlueZ security errata for CVE-2026-159594.
- **[MongoDB for VS Code](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-mongodb-vscode-command-link-rce-155000) — Act soon / Update:** Update the MongoDB for VS Code extension to version 1.18.4 or later via the VS Code Extensions marketplace.

### For app and server owners

- **[D-Link DAP-1160L](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-dlink-dap1160l-cmdi-52356) — Act now / Replace:** Replace or decommission affected D-Link DAP-1160L devices; if immediate replacement is not possible, isolate the management interface from untrusted networks and restrict access to trusted administrators.
- **[PaperCut NG and PaperCut MF](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-papercut-ng-mf-zero-day-2026-12) — Act now / Mitigate:** Immediately take internet-facing PaperCut NG/MF servers off the internet by blocking all inbound internet access at your firewall or reverse proxy, inspect servers for signs of compromise using PaperCut's IoC list (such as rogue admin accounts or unexpected configuration changes), and reserve a maintenance window to upgrade to 26.0.8 or 25.0.15 as soon as released on December 28 at 23:00 UTC (3:00 PM PST).
- **[Eclipse Adoptium (Temurin CI)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-adoptium-temurin-ci-compromise-dec2026) — Act now / Check applicability:** Audit any Eclipse Temurin JDK downloads or automated CI pulls performed on December 24, 2026 (especially around 15:26 UTC), verify JDK binary checksums and GPG signatures independently of marketplace-data metadata, and follow adoptium/infrastructure#4634 for official key-rotation guidance.
- **[dsh-plugin-realtime-agent (npm)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-dsh-plugin-realtime-agent-malware-ghsa-6cvj) — Act now / Rotate credentials:** Check lockfiles, global npm caches, and developer workstations for dsh-plugin-realtime-agent@0.0.3; immediately rotate all secrets and keys stored on affected machines from a separate clean computer, remove the package, and rebuild or thoroughly audit affected hosts.
- **[Debian anacron](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-debian-anacron-backdoor-2026-12) — Act now / Update:** Check your installed anacron package version (dpkg -l anacron). If you run versions 2.3-46 through 2.3-53 on Debian testing/unstable, Kali, or Ubuntu development systems, upgrade immediately to 2.3-53.1 (or remove/disable anacron until your distribution ships the reverted package) and audit affected hosts for unauthorized activity.
- **[VMware vCenter](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-vmware-vcenter-syslog-rce-59310) — Act now / Update:** Patch VMware vCenter immediately to 9.1.0.0300, 9.0.2.0100, or 8.0 U3k (or later), restrict network access to the vCenter Syslog and management interfaces, and inspect vCenter hosts for signs of compromise.
- **[Vivotek IP Cameras](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-vivotek-ip-cameras-cmdi-22755) — Act now / Replace:** Check Vivotek support for current firmware updates for your model; if running end-of-life legacy firmware without a fix, isolate the cameras from the internet and untrusted networks on a segmented VLAN or replace the devices.
- **[Osmocom libosmo-sigtran](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-osmocom-libosmo-sigtran-159231) — Act soon / Update:** Upgrade Osmocom libosmo-sigtran to version 2.3.0 or later and restart dependent SS7/SIGTRAN services.
- **[Ninja Forms (WordPress Plugin)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-wordpress-ninja-forms-154833-154834) — Act soon / Update:** Update the Ninja Forms WordPress plugin to version 3.15.7 or later.
- **[Lookyloo PlaywrightCapture](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-lookyloo-playwrightcapture-lfi-159278) — Act soon / Update:** Upgrade PlaywrightCapture to 1.43.12 or later in all Lookyloo deployments; disable anonymous or untrusted page captures until updated.
- **[LacusCore and Lookyloo (lookyloo-models)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-lacuscore-lookyloo-ssrf-159263-159262) — Act soon / Update:** Upgrade LacusCore to 1.28.10, lookyloo-models to 0.5.6, and update Lacus and Lookyloo to include the corresponding fixes; audit capture logs for requests to internal or metadata IPs.
- **[LemonLDAP::NG::Portal](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-lemonldap-ng-portal-password-change-156972) — Act soon / Update:** Upgrade LemonLDAP::NG to 2.24.0, 2.21.7, or 2.16.11, and ensure portalRequireOldPassword is enabled if you cannot patch immediately.
- **[rsyslog](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-rsyslog-five-ghsas-8-2612-23) — Act soon / Update:** Update rsyslog to 8.2612.23 or apply your Linux distribution's backported security packages, especially on centralized log collectors accepting remote TCP/TLS syslog traffic.
- **[Tenda AC8](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-tenda-ac8-setwizard-bof-158540) — Act soon / Mitigate:** Disable WAN/remote management immediately, restrict router administration to trusted local networks, and plan replacement if Tenda does not issue patched firmware.
- **[Foxit Admin Console](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-foxit-admin-console-phee-149298) — Act soon / Check applicability:** Audit Foxit Admin Console logs, recent notifications, and client upgrade events prior to 2026-12-24 for unauthorized activity, and review Foxit's security bulletin for any customer-side follow-up.
- **[Axigen Mail Server](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-axigen-mail-server-webadmin-xss-157299) — Act soon / Update:** Update Axigen Mail Server to 10.6.43 or later on the 10.6 branch, or 10.7.6 or later on the 10.7 branch.
- **[NVIDIA Dynamo (NIXL)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-nvidia-nixl-dynamo-dos-67468) — Act soon / Update:** Update NVIDIA Dynamo for Linux to 1.6.0 or later from the ai-dynamo/dynamo repository.
- **[Uptime Kuma](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-uptime-kuma-rss-cache-poisoning-158808) — Act soon / Update:** Update Uptime Kuma to 2.5.9 or later.
- **[U-Boot](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-u-boot-btrfs-subvolume-bof-158994) — Act soon / Update:** Apply upstream U-Boot commit 26a0364619c09f984c602caac627c3511c731b46 or update to a U-Boot release containing it.
- **[Dell System Update (DSU)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-dell-system-update-dsa-2026-553) — Act soon / Update:** Update Dell System Update to version 2.3.0.2 or later on all servers and systems where DSU is installed; until updated, restrict network access to systems running DSU to trusted administrative networks.
- **[n8n](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-n8n-langchain-nodes-header-leak-159204) — Act soon / Update:** Upgrade n8n to 2.50.19, 3.7.5, or 3.8.1 and rotate any API keys or secrets configured in the host OPENAI\_CUSTOM\_HEADERS environment variable.
- **[facileManager](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-facilemanager-sql-injection-159443) — Act soon / Update:** Upgrade facileManager to 6.0.11 (v6.0.11-complete) or later, rotate any stored SSH keys and admin passwords if the server was exposed to untrusted networks, and restrict access to the management console.
- **[JoomCCK (Joomla extension)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-joomcck-joomla-file-field-rce-155576) — Act soon / Update:** Update JoomCCK to version 6.4.9 or later on all Joomla sites using the extension.
- **[Certimate](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-certimate-tls-ssh-mitm-159425-159426) — Act soon / Update:** Upgrade Certimate to at least 0.4.41 to fix CVE-2026-159425, watch for the next release after v0.4.42 (or build from commit bf28c44f) for CVE-2026-159426, and restrict Certimate's outbound SSH deployments to trusted private networks or VPNs in the meantime.
- **[phpRedisAdmin](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-phpredisadmin-export-cmdi-159430) — Act soon / Mitigate:** Avoid replaying phpRedisAdmin Redis-format exports from untrusted databases, apply upstream commit 2945cc0ffe800569b39e2616f879a3e97393802e (PR #239) or upgrade once a release after v1.29.0 ships, and keep phpRedisAdmin restricted to trusted admin networks.
- **[Tianji](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-tianji-monitor-ssrf-159418) — Act soon / Update:** Upgrade Tianji to version 2.1.1 or later (current release 2.2.7).
- **[Netskope Private Access (NPA)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-netskope-private-access-bola-155451) — Act soon / Update:** Ensure your Netskope Private Access deployment is upgraded to R143 or later and audit recent NPA enrollment logs and issued user certificates for unauthorized tunnel enrollments.
- **[Dell Unisphere for PowerMax](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-dell-unisphere-powermax-sqli-143923) — Act soon / Update:** Upgrade Dell Unisphere for PowerMax to version 10.3.0.9 or later and restrict access to the management REST API to trusted administrative networks.
- **[PostgreSQL psqlODBC](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-postgresql-psqlodbc-cursor-memory-159039) — Act soon / Update:** Upgrade psqlODBC to version 18.00.0010 or later on all hosts connecting to PostgreSQL over ODBC, and enforce sslmode=verify-full for PostgreSQL connections.
- **[Quarkus MCP Server HTTP](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-quarkus-mcp-server-hijack-157950) — Act soon / Mitigate:** Check Red Hat advisory tracking for CVE-2026-157950 and apply the patched quarkus-mcp-server-http / Apicurio Registry 3 update as soon as it is published; in the interim, restrict access to MCP HTTP endpoints to trusted principals.
- **[treg (tools-registry)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-treg-tools-registry-arg-injection-159510) — Act soon / Update:** Upgrade tools-registry (treg) to version 0.28.0 or later and review registered tool configurations for unauthorized entries.
- **[RuView wifi-densepose-sensing-server](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-ruview-sensing-server-missing-auth-159508) — Act soon / Update:** Upgrade RuView wifi-densepose-sensing-server to release v2010 (incorporating PR #1397) and restrict network exposure of /ws/sensing endpoints.
- **[Argo CD](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-argocd-helm-chart-home-xss-159537) — Act soon / Update:** Upgrade Argo CD to 3.4.15, 3.5.9, or 3.6.3 (or newer) and restrict allowed Helm chart repositories to trusted sources.
- **[Red Hat OpenShift PTP Operator](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-openshift-ptp-operator-privesc-159548) — Act soon / Mitigate:** Follow Red Hat bulletin RHSB-2026-022 and KB 7151225: review namespace edit/admin grants on OpenShift 4.12–4.15 clusters running the PTP Operator, disable OLMv0 role aggregation where supported after checking dependent permissions, and apply Red Hat errata once published.
- **[MongoDB Ops Manager](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-mongodb-ops-manager-ssti-dos-159599) — Act soon / Update:** Upgrade MongoDB Ops Manager to 7.0.23 or 8.0.25 (or newer).
- **[BlueZ](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-bluez-encode-pdu-heap-overflow-159594) — Act soon / Mitigate:** Disable Bluetooth on Linux servers and endpoints where it is not required, and track your Linux distribution's BlueZ security errata for CVE-2026-159594.
- **[Elastic Kibana (Agent Builder)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-elastic-kibana-agent-builder-156665) — Act soon / Update:** Upgrade self-managed Elastic Kibana deployments to version 9.5.9 and audit recent Agent Builder activity if an AI connector or Alert analysis workflow was enabled.
- **[Argo CD](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-argocd-core-rce-xss-dec2026) — Act soon / Update:** Upgrade Argo CD to 3.4.19, 3.5.13, or 3.6.7 (or later) promptly, and review tracked repositories and Application permissions for unexpected changes.
- **[Convex Auth (convex-auth)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-convex-auth-account-takeover-159417-159420-159421) — Act soon / Update:** Upgrade convex-auth to version 0.0.100 or later and review authentication logs for anomalous phone sign-ins or repeated verification-code attempts.
- **[Open WebUI](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-open-webui-terminal-preview-xss-154786-154691) — Act soon / Update:** Upgrade Open WebUI to version 0.13.5 or later (or at least 0.12.4 if still on the 0.12.x line) and rotate terminal server credentials if untrusted pages were previewed.
- **[IBM ContextForge MCP Gateway](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-ibm-contextforge-mcp-gateway-133123-130564) — Act soon / Update:** Upgrade IBM ContextForge MCP Gateway to v1.1.3 (which resolves both flaws) and verify SSO\_ALLOW\_PROVIDER\_LINKING remains disabled unless explicitly required.
- **[one-mcp](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-one-mcp-credential-disclosure-159135) — Act soon / Update:** Rebuild and deploy one-mcp from upstream commit 905de3f8 or later (or block non-admin access to /api/mcp\_market/installed and disable self-registration until updated), then rotate any stored MCP service credentials.
- **[Directus](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-directus-convertwildcards-dos-159169) — Act soon / Update:** Upgrade Directus to version 12.8.0 or later.
- **[MongoDB Ops Manager](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-mongodb-ops-manager-backup-creds-159612) — Act soon / Update:** Upgrade MongoDB Ops Manager to 7.0.23 or 8.0.25 (or newer such as 8.0.27 / 9.0.0) and rotate any backup backing-store credentials that may have been exposed.
- **[Pods – Custom Content Types and Fields (WordPress Plugin)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-wordpress-pods-unauth-sqli-115511) — Act soon / Update:** Update the Pods WordPress plugin to version 3.3.9.3 or later (3.3.9.5 is current).
- **[PublishPress Activity Logs / Logtivity (WordPress Plugin)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-wordpress-logtivity-php-object-injection-149718-149806) — Act soon / Update:** Update the PublishPress Activity Logs (logtivity) WordPress plugin to version 3.3.16 or later.
- **[Newsletters (WordPress Plugin)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-wordpress-newsletters-unauth-sqli-136940) — Act soon / Update:** Update the Newsletters (newsletters-lite) WordPress plugin to version 4.18.4 or later.
- **[rConfig Core &amp; Pro](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-rconfig-auth-bypass-lpe-159435-159436) — Act soon / Update:** Upgrade rConfig Core to 8.3.11 or later and rConfig Pro to 8.5.1 or later, and audit recently created SSO accounts and Apache site configuration permissions on native installs.
- **[Schema &amp; Structured Data for WP &amp; AMP (WordPress Plugin)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-wordpress-schema-structured-data-xss-118069) — Act soon / Update:** Update the Schema &amp; Structured Data for WP &amp; AMP WordPress plugin to version 1.72 or later (1.73 is current).
- **[ProfilePress (WordPress Plugin)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-wordpress-profilepress-xss-141541) — Act soon / Update:** Update the ProfilePress WordPress plugin to version 4.18.3 or later.
- **[Dokploy](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-dokploy-patch-cmdi-159640) — Act soon / Update:** Upgrade Dokploy to version 0.31.0 or later and review recent patch records and deployments if untrusted or low-privilege users had service-create permissions.
- **[IceWarp Server](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-icewarp-preauth-rce-chain-dec2026) — Act soon / Update:** Upgrade self-hosted IceWarp servers to at least 14.3.0.16 (EPOS Update 3), 14.2.0.17 (EPOS Update 2), or 14.1.0.23 (earlier branches). If you cannot upgrade immediately, restrict public access to /teamchatapi/, review historical access logs, rotate potentially exposed credentials, and invalidate existing authentication tokens.
- **[Google MCP Toolbox for Databases](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-google-mcp-toolbox-jwt-issuer-158188) — Act soon / Update:** Upgrade googleapis/mcp-toolbox to version 1.15.0 or later, which enforces JWT issuer (iss) validation across the generic auth path.
- **[dariol83 ccsds (CFDP module)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-dariol83-ccsds-cfdp-traversal-159629) — Act soon / Update:** Apply upstream fix commit e88167191707724b2a59c9fdf41d12734d2a1324 (or upgrade to the next release containing it) and restrict network access to CFDP endpoints.
- **[HarnessRouter](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-harnessrouter-console-default-creds-159334) — Act soon / Update:** Upgrade HarnessRouter to version 0.44.5 or later, rotate any default or weak Console credentials, and restrict exposure of the self-hosted Console.
- **[Quarkus MCP Server (quarkus-mcp-server-core)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-quarkus-mcp-server-response-forgery-157949) — Monitor / Mitigate:** Monitor Red Hat and Quarkus MCP Server releases for a patch to CVE-2026-157949, and restrict MCP server access to trusted clients.
- **[BusyBox (wget)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-busybox-wget-redirect-creds-157325) — Monitor / Mitigate:** Avoid passing credentials inside URLs to BusyBox wget when fetching untrusted or redirectable endpoints, and monitor upstream BusyBox for a fix.
- **[GDPR extension for Joomla (storejextensions.org)](https://jluethe.github.io/patch-these/digests/2026-12-24/#item-joomla-gdpr-extension-session-id-154966) — Monitor / Update:** Update the storejextensions.org GDPR extension for Joomla to 2.31.5, even if you previously installed 2.31.2, and purge page caches.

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
