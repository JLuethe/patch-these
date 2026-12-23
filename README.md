# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 23 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-23.md) · [Structured data](data/2026-12-23.json)

Coverage: 23 December 2026. Updated: 23 Dec 2026 · 10:31 AM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. Exploitation report. [STARFACE PBX](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-starface-pbx-zero-day-attacks-dec2026):** Immediately disconnect the STARFACE web interface from the public internet. Deploy Fluxpunkt Shield (free 21-day license for STARFACE &gt;= 10) to block exploitation and clean known malicious modules/backdoors, inspect the module list, call logs (unusual 0800 calls since Dec 20), and Asterisk configs ('sf-cp-' SIP peers or '-pre-clip' backups), and rotate all credentials on any compromised appliance. Source: [Fluxpunkt incident response advisory on STARFACE PBX attack wave (Dec 2026)](https://www.fluxpunkt.de/blog/fluxpunkt-blog-1/angriffswelle-auf-starface-anlagen-29) · [heise Security report on active STARFACE PBX attacks and vendor patch timeline](https://www.heise.de/news/Jetzt-handeln-Angriffe-auf-Starface-Telefonanlagen-11570389.html).
- **Not yet verified. Independence unconfirmed. Exploitation report. [Evernode Sashimono](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-evernode-sashimono-cmdi-exploit-dec2026):** Immediately suspend lease acceptance or take Evernode Sashimono hosts offline until Evernode publishes a patched release. Assume hot-wallet keys stored on exposed hosts are compromised: rotate all host wallet keys, transfer any remaining funds to fresh wallets, and audit host systems for unauthorized access. Source: [XRPL.to forensic analysis: Evernode Host Exploit (Two Waves, 2,066 Hosts Drained)](https://xrpl.to/insights/evernode-host-exploit-two-waves) · [X post flagging Evernode Sashimono command-injection exploitation](https://x.com/pnmcnabb/status/2135709501613338635).
- **Not yet verified. Single source. New report. [OrchardCore](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-orchardcore-tus-path-traversal-dec2026):** On Windows-hosted OrchardCore deployments, restrict ManageMedia permissions to strictly trusted administrators, enforce least-privilege filesystem ACLs on application and tenant directories, and monitor OrchardCore security advisories for an official patch. Source: [Researcher disclosure on X: OrchardCore TUS upload-ID path traversal (Windows arbitrary file deletion)](https://x.com/ParsaMahmoudiI/status/2135704783281651867).
- **Not yet verified. Independence unconfirmed. New report. [YOOtheme Pro (WordPress and Joomla)](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-yootheme-pro-unauth-rce-154967):** Update YOOtheme Pro on WordPress and Joomla sites immediately to 4.5.37, 5.0.60, or 5.1.0 Beta 4, and review web server logs for suspicious unauthenticated requests. Source: [YOOtheme official Bluesky announcement of critical update (CVE-2026-154967)](https://bsky.app/profile/yootheme.bsky.social/post/3n5dnf6kqgk2t) · [mySites.guru lab report on CVE-2026-154967 unauthenticated PHP execution in YOOtheme Pro 5.0.59](https://bsky.app/profile/mysites.guru/post/3n5dphslvnn2v).
- **Not yet verified. Single source. New report. [Joplin Desktop &amp; CLI](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-joplin-jex-master-key-overwrite-pr17432):** Avoid importing untrusted JEX or RAW archives in Joplin Desktop or CLI until a release containing PR #17432 is available, then update promptly. Source: [Joplin PR #17432: Do not import master keys or revisions from JEX/RAW archives](https://github.com/laurent22/joplin/pull/17432).
- **Not yet verified. Single source. New report. [Joplin Desktop &amp; CLI](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-joplin-enex-objid-traversal-pr17430):** Avoid importing untrusted ENEX files in Joplin Desktop or CLI until a release containing PR #17430 is published, then update. Source: [Joplin PR #17430: Validate recognition objID when importing ENEX files](https://github.com/laurent22/joplin/pull/17430).

### For everyone

- **[TeamViewer Clients for Linux](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-teamviewer-linux-lpe-154959) — Act soon / Update:** Update TeamViewer Full Client and Host on Linux machines to version 15.85.6 or later.
- **[Linux kernel (TUN and TAP networking drivers)](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-linux-kernel-tun-tap-uaf-146388-146391) — Act soon / Update:** Apply your Linux distribution's latest kernel security updates containing the December 2026 TUN/TAP stable fixes and reboot affected hosts.
- **[OpenClaw](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-openclaw-gmail-setup-rce-100570) — Act soon / Update:** Update OpenClaw installations to 2026.8.1 or later and avoid running untrusted workspaces before patching.
- **[D-Link DIR-819 router](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-dlink-dir-819-cmdi-158716) — Act soon / Mitigate:** Replace end-of-life D-Link DIR-819 routers with a currently supported model; if immediate replacement is impossible, disable WAN management and isolate the management interface.
- **[TOTOLINK N350RT router](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-totolink-n350rt-overflow-158533) — Act soon / Mitigate:** Disable remote/WAN web administration on TOTOLINK N350RT routers, restrict LAN management access, and replace the device if no patched firmware is released.
- **[Smart Gateways Smart Meter Gateway](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-smart-gateways-default-creds-158779) — Act soon / Mitigate:** Change default administrative credentials immediately if supported, keep Smart Meter Gateway devices off the public internet on an isolated IoT VLAN, and check Smart Gateways for updated firmware.
- **[TOTOLINK N350RT](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-totolink-n350rt-auth-oob-158534-158535) — Act soon / Mitigate:** Disable WAN/remote management on TOTOLINK N350RT routers immediately, isolate the management interface to trusted LAN hosts, and check TOTOLINK for firmware updates or plan replacement.
- **[D-Link DIR-823X](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-dlink-dir-823x-auth-bypass-158539) — Act soon / Mitigate:** Disable WAN/remote management immediately, restrict the router admin interface to trusted local networks, and monitor D-Link for firmware updates or replace unsupported hardware.
- **[Tenda FH1201](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-tenda-fh1201-auth-bypass-158537) — Act soon / Mitigate:** Disable remote/WAN administration on Tenda FH1201 routers, isolate management access to trusted LAN hosts, and plan replacement if the device is end-of-life.
- **[TOTOLINK N300RT](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-totolink-n300rt-cmdi-158536) — Act soon / Mitigate:** Disable WAN management on TOTOLINK N300RT routers, restrict admin access to trusted LAN clients, and replace unsupported hardware.

### For app and server owners

- **[Ubuntu Linux kernel (Azure FIPS)](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-ubuntu-linux-azure-fips) — Act now / Update:** Update Ubuntu 20.04 LTS Azure FIPS hosts via Ubuntu Pro FIPS Updates to linux-image-5.4.0-1176-azure-fips 5.4.0-1176.182+fips1 (metapackages linux-image-azure-fips / linux-image-azure-fips-5.4 5.4.0.1176.111) or later, reboot, and recompile third-party kernel modules.
- **[Barn2 WooCommerce Multiple Email Recipients](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-barn2-woocommerce-multiple-email-144413) — Act soon / Mitigate:** Temporarily disable or restrict the Barn2 WooCommerce Multiple Email Recipients plugin until Barn2 releases a patched version above 1.2.16, and audit WordPress administrator accounts and password-reset logs.
- **[Essential Addons for Elementor](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-essential-addons-elementor-sqli-151988) — Act soon / Update:** Update Essential Addons for Elementor to version 6.8.13 or later immediately.
- **[Linux kernel](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-linux-kernel-smbdirect-uaf-146269) — Act soon / Update:** Apply the Linux kernel stable update containing commit 715fc832e42553716b16b8564f9128cf50a797cf or 34e616231b295ba71371d4dfcf47f677639e7597 on hosts using SMB Direct (RDMA) mounts.
- **[Linux kernel](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-linux-kernel-mptcp-dos-146285) — Act soon / Update:** Update Linux kernels running MPTCP to a stable release containing commit f66e0822dbf347ae5801cbc01b73200230ce97cf or a3d758b6791d1cb4d955fb7ac814860831d42b30.
- **[EC-CUBE](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-ec-cube-3-auth-bypass-154041) — Act soon / Update:** Apply the vendor security guidance from EC-CUBE and JVN03446866 or migrate off the legacy EC-CUBE 3 series to a supported release.
- **[Thinking Software Technology EFence](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-efence-unauth-sqli-157121-157122) — Act soon / Mitigate:** Contact Thinking Software Technology for an updated EFence build and restrict network access to EFence management interfaces until patched.
- **[xerial snappy-java](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-snappy-java-bitshuffle-oob-158501) — Act soon / Update:** Upgrade xerial snappy-java dependencies to version 1.1.10.13 or later.
- **[TeamViewer Clients for Linux](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-teamviewer-linux-lpe-154959) — Act soon / Update:** Update TeamViewer Full Client and Host on Linux machines to version 15.85.6 or later.
- **[mcp-memory-service](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-mcp-memory-service-xss-157280) — Act soon / Update:** Upgrade mcp-memory-service to version 12.1.0 or later.
- **[mcp-shell-server](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-mcp-shell-server-git-rce-85735) — Act soon / Update:** Upgrade mcp-shell-server to version 1.1.2 or later.
- **[OpenIdentityPlatform OpenAM](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-openam-preauth-ssrf-63485) — Act soon / Update:** Upgrade OpenIdentityPlatform OpenAM to version 16.1.2 or later.
- **[Dell iDRAC Service Module (iSM)](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-dell-idrac-ism-overflow-138756) — Act soon / Update:** Update Dell iDRAC Service Module (iSM) on Windows, Linux, and ESXi hosts to version 6.2.0.0 or later per DSA-2026-535.
- **[MStore API](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-mstore-api-wp-booking-order-97217-97221) — Act soon / Update:** Update the MStore API WordPress plugin to version 4.22.1 or later.
- **[Yordam Media Archive Management Automation](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-yordam-media-archive-rce-133008) — Act soon / Update:** Upgrade Yordam Media Archive Management Automation to V.2.1.3 or later, and restrict internet exposure of the web application if immediate patching is not possible.
- **[OpenVoiceOS ovos-tts-plugin-cotovia](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-ovos-tts-plugin-cotovia-cmdi-158298) — Act soon / Update:** Upgrade ovos-tts-plugin-cotovia to version 0.5.1a1 or later, and ensure ovos-tts-server endpoints are not exposed to untrusted networks.
- **[GiveWP WordPress Plugin](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-givewp-admin-takeover-147763) — Act soon / Mitigate:** Update GiveWP as soon as a version above 4.21.1 is released; until then, restrict custom non-admin roles with GiveWP email preview access and monitor WordPress administrator accounts.
- **[WP EasyCart WordPress Plugin](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-wp-easycart-privesc-109451) — Act soon / Mitigate:** Update WP EasyCart once a release above 6.0.9 is available; until then, limit accounts granted the wpec\_users capability and audit WordPress user role changes.
- **[Tablesome Table WordPress Plugin](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-tablesome-unauth-privesc-126718) — Act soon / Mitigate:** Disable WP\_User\_Creation workflows in Tablesome Table or deactivate the plugin until a patched version above 1.3.0 is released, and audit recently created WordPress administrator accounts.
- **[Shortlinks by Pretty Links WordPress Plugin](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-pretty-links-csrf-150158) — Act soon / Update:** Upgrade Shortlinks by Pretty Links to version 4.0.19 or later.
- **[Modula Image Gallery WordPress Plugin](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-modula-image-gallery-file-delete-147727) — Act soon / Mitigate:** Update Modula Image Gallery once a release above 3.0.22 is available; until then, restrict untrusted Author accounts and maintain regular media backups.
- **[Post to Google My Business WordPress Plugin](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-post-to-google-my-business-authz-147759) — Act soon / Mitigate:** Update Post to Google My Business once a release above 3.6.4 is available; until then, limit Contributor+ account creation and audit content deletions.
- **[AWS HealthOmics MCP Server](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-aws-healthomics-mcp-rce-142134) — Act soon / Update:** Upgrade awslabs.aws-healthomics-mcp-server to version 0.1.10 or later; if unable to upgrade immediately, set PYTHONSAFEPATH=1 on Python 3.11+ and restrict linting to trusted workflow bundles.
- **[Logux Server (@logux/server)](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-logux-server-auth-impersonation-ghsa-cv63) — Act soon / Update:** Upgrade @logux/server to version 0.17.3 or later immediately and restart running Logux Server instances.
- **[DRIMO CMS](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-drimo-cms-backdoor-sqli-123821-123822) — Act soon / Mitigate:** Take any internet-exposed DRIMO CMS 2.0 installation offline immediately or migrate to a supported CMS, as the product is end-of-life and will not receive security patches.
- **[AcyMailing (Joomla &amp; WordPress)](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-acymailing-xss-subscriber-takeover-148758) — Act soon / Update:** Update all AcyMailing installations on Joomla and WordPress to version 11.3.0 or later, including sites that recently updated to 11.2.0.
- **[Quentn WP WordPress Plugin](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-quentn-wp-unauth-privesc-126719) — Act soon / Mitigate:** Deactivate and remove the Quentn WP plugin from WordPress sites immediately, audit WordPress administrator accounts and recent login logs for unauthorized access, and rotate administrator credentials.
- **[vm2 (Node.js sandbox)](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-vm2-sandbox-escape-rce-93603-93606) — Act soon / Update:** Upgrade vm2 to 3.12.1 immediately in any Node.js service that executes untrusted JavaScript, or isolate untrusted execution in an OS/container boundary.
- **[OpenIdentityPlatform OpenAM](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-openam-rce-62261-63468) — Act soon / Update:** Upgrade OpenAM deployments to 16.1.2 and restrict administrative scripting, XACML import, and Liberty ID-FF endpoints.
- **[Keras (keras-team/keras)](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-keras-deserialization-rce-14284) — Act soon / Update:** Upgrade Keras to 3.12.3 or 3.15.0 (or later) and avoid loading untrusted model archives or configuration files.
- **[Apache APISIX Ingress Controller](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-apache-apisix-ingress-156462-156463) — Act soon / Update:** Upgrade Apache APISIX Ingress Controller to 2.2.0 and enforce Kubernetes NetworkPolicies restricting access to the admission webhook.
- **[Linux kernel (TUN and TAP networking drivers)](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-linux-kernel-tun-tap-uaf-146388-146391) — Act soon / Update:** Apply your Linux distribution's latest kernel security updates containing the December 2026 TUN/TAP stable fixes and reboot affected hosts.
- **[suricata-update](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-suricata-update-path-traversal-63347) — Act soon / Update:** Upgrade suricata-update to 1.3.8 or later on all Suricata IDS/IPS sensors.
- **[OpenClaw](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-openclaw-gmail-setup-rce-100570) — Act soon / Update:** Update OpenClaw installations to 2026.8.1 or later and avoid running untrusted workspaces before patching.
- **[Hugging Face Transformers](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-huggingface-transformers-path-traversal-12498) — Act soon / Update:** Upgrade huggingface/transformers to 5.10.1 or later.
- **[NLTK (Natural Language Toolkit)](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-nltk-maltparser-rce-12641) — Act soon / Mitigate:** Avoid running NLTK MaltParser in untrusted or shared working directories, restrict untrusted corpus/downloader inputs, and watch upstream NLTK for patched releases.
- **[Thinking Software Technology EFence](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-efence-mdm-missing-auth-157120) — Act soon / Mitigate:** Restrict network access to EFence management interfaces to trusted internal networks and contact Thinking Software Technology for patched builds above 1.2.66 DB 55.
- **[IBM Verify Identity Access / IBM Security Verify Access](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-ibm-verify-identity-access-17205) — Act soon / Update:** Upgrade IBM Verify Identity Access appliances and containers to v11.0.4 and IBM Security Verify Access to v10.0.9.5 promptly.
- **[Mitel MiCollab / MiVoice Business SVI](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-mitel-micollab-cmdi-158923) — Act soon / Update:** Upgrade MiCollab to 9.8 SP3 FP2 (9.8.3.203) or 10.2 SP1 FP2 (10.2.1.205) or newer (and see MISA-2026-0006 for the separate 10.3/AWV update) and MiVB SVI to 2.1.0.9-4 or newer.
- **[Incus](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-incus-7-8-security-release) — Act soon / Update:** Upgrade Incus hosts and clusters to version 7.8 as soon as possible, especially multi-tenant or restricted-project deployments.
- **[Milvus](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-milvus-alter-config-unauth-158813) — Act soon / Update:** Upgrade Milvus to 2.6.25 or 3.0.3 and ensure management ports are not exposed to untrusted networks.
- **[Komodo](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-komodo-auth-bypass-158827) — Act soon / Update:** Upgrade Komodo to v2.4.0 and audit API keys and user passwords if the instance was reachable from untrusted networks.
- **[Plesk for Linux](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-plesk-linux-db-pass-152743) — Act soon / Update:** Update affected Plesk for Linux servers to 18.0.83.3 or 18.0.82.9 via SSH or the Plesk updater.
- **[Mysoft Kargo CRM](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-kargo-crm-sqli-19235) — Act soon / Update:** Upgrade Kargo CRM to version 04.0268 or newer and restrict network access to the application where possible.
- **[Magic (Hyperlambda)](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-magic-scheduler-sandbox-158714) — Act soon / Update:** Upgrade Magic deployments to v24.5.15 or later.
- **[valkey-search](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-valkey-search-recursion-dos-158720) — Act soon / Update:** Apply the upstream fix from valkey-io/valkey-search PR #1833 (or upgrade to a patched release) and restrict untrusted client access to Valkey instances.
- **[runc](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-runc-tmpcopyup-symlink-151720) — Act soon / Update:** Update runc to v1.5.4 (or your distribution's patched package) on hosts running Podman, CRI-O, or Buildah.
- **[Mitel MiCollab (AWV)](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-mitel-micollab-awv-cmdi-158924) — Act soon / Update:** Upgrade Mitel MiCollab to version 10.3 (10.3.0.18) or later, or apply Mitel's MISA-2026-0006 patches for 10.2 SP1 FP2 / 9.8 SP3 FP2 per KB000128275.
- **[Xona SRA Manager (CSG)](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-xona-sra-manager-19180) — Act soon / Update:** Upgrade Manager-connected Xona SRA Manager deployments to v5.7.0 promptly (ensure at least v5.5.4 is in place immediately if upgrading to v5.7.0 requires scheduling).
- **[InsForge](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-insforge-oauth-ato-158879) — Act soon / Mitigate:** Disable Discord and GitHub OAuth sign-in or enforce provider email\_verified checks in auth.service.ts until an official patched InsForge release ships.
- **[D-Link DIR-823X](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-dlink-dir-823x-auth-bypass-158539) — Act soon / Mitigate:** Disable WAN/remote management immediately, restrict the router admin interface to trusted local networks, and monitor D-Link for firmware updates or replace unsupported hardware.
- **[Tenda FH1201](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-tenda-fh1201-auth-bypass-158537) — Act soon / Mitigate:** Disable remote/WAN administration on Tenda FH1201 routers, isolate management access to trusted LAN hosts, and plan replacement if the device is end-of-life.
- **[TOTOLINK N300RT](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-totolink-n300rt-cmdi-158536) — Act soon / Mitigate:** Disable WAN management on TOTOLINK N300RT routers, restrict admin access to trusted LAN clients, and replace unsupported hardware.
- **[TanStack devtools-vite](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-tanstack-devtools-vite-csrf-158825) — Act soon / Mitigate:** Update @tanstack/devtools-vite past 0.8.8 once a release with Origin/Host checks is available, avoid running devtools-vite while browsing untrusted websites, and keep the dev server bound strictly to localhost.
- **[Gitolite](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-gitolite-deny-bypass-158803) — Act soon / Update:** Upgrade Gitolite servers to v3.6.16 (or apply commit ee4590cb88939b80e5da90f8a7bda1f1cbe4cf73) promptly.
- **[CocoIndex](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-cocoindex-sqli-158947) — Act soon / Update:** Upgrade cocoindex to version 1.0.4 or later.
- **[GNU C Library (glibc)](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-glibc-cp1255-overflow-146838) — Monitor / Update:** Apply your Linux distribution's glibc security update for CVE-2026-146838 during scheduled maintenance and restart affected services.
- **[OpenSSL](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-openssl-ipaddrblocks-dos-120664) — Monitor / Mitigate:** Ensure production TLS applications do not configure X.509 verify callbacks to ignore verification errors, and plan to upgrade when OpenSSL 4.1.2, 4.0.5, and 3.5.11 ship on January 26, 2027.
- **[curl / libcurl (Windows Schannel builds)](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-libcurl-schannel-uaf-124335) — Monitor / Update:** Upgrade Windows applications linking Schannel-backed libcurl (especially multi-threaded apps sharing TLS session caches) to curl 8.24.0 or the patched maintenance releases (8.20.3, 8.16.3, or 8.14.4) during normal maintenance.
- **[Keras](https://jluethe.github.io/patch-these/digests/2026-12-23/#item-keras-extract-symlink-13123) — Monitor / Update:** Update Keras to a release including commit 9867df45 (PR #23015) and avoid extracting untrusted TAR archives with keras.utils.get\_file(extract=True).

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
