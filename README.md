# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 28 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-28.md) · [Structured data](data/2026-12-28.json)

Coverage: 28 December 2026. Updated: 28 Dec 2026 · 10:22 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. New report. [Linux KVM (kernel hypervisor)](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-kvm-guest-host-escape-vn-lazyming-dec2026):** If you run KVM hosts with untrusted guests (VPS, cloud, shared CI), watch for a Linux stable kernel release or distribution advisory that names this fix and plan to install it and reboot hosts promptly when it lands. Nothing to install yet. Source: [@vn\_lazyming on X: new KVM guest-to-host escape (Dec 27, 2026)](https://x.com/vn_lazyming/status/2137192981505655096) · [X post by @ridvanyagli](https://x.com/ridvanyagli/status/2137491475004858809).

### For everyone

No items for this audience in this edition.

### For app and server owners

- **[Citrix Endpoint Management (CEM cloud service) and XenMobile Server](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-citrix-endpoint-management) — Act now / Rotate credentials:** If you use the CEM cloud service, follow Citrix's customer steps now, even if Citrix has not contacted you. If you run XenMobile Server yourself, install 10.15 Rolling Patch 15 Hotfix or 10.16 Rolling Patch 10 Hotfix, or a later release on the same branch.
- **[Systancia CyberElements Gate (formerly IPdiva) and CyberElements Cleanroom](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-systancia-cyberelements-rce-145722) — Act now / Update:** If you run CyberElements Gate or CyberElements Cleanroom, install the patches from your Systancia customer portal now; Gate 8.9.1 and Cleanroom 4.6.1 or earlier are affected. Because exploitation is reported, also check the servers for signs of compromise and rotate credentials that pass through them.
- **[SonicWall SMA 1000 Series](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-sonicwall-sma1000-kev-152654) — Act now / Update:** Update SMA 1000 12.4.x appliances to 12.4.3-04052 or later now, block internet access to the management interface (TCP 8443) and SSH (TCP 22), and check the appliance for signs of compromise as CISA's forensic triage guidance requires.
- **[Six Apart Movable Type](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-movable-type-kev-139968) — Act now / Update:** Upgrade Movable Type to 9.3.3, 9.0.13 or 8.8.9 (or the matching Advanced/Premium release) now, and check internet-facing instances for signs of compromise.
- **[Rocket Software Rocket TE Web (RTE Web) and Web Deployment Manager](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-rocket-rte-web-kev-155261) — Act now / Update:** Upgrade RTE Web and WDM to 10.3.1.5 now. Whether or not you have upgraded, change any mainframe credentials stored in RTE Web or WDM sessions and review access and network logs, as Rocket advises.
- **[HaloPSA (Halo core application)](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-halopsa-halo2shell-api-tickets) — Act now / Update:** If you run HaloPSA yourself, take it offline if it is unpatched, preserve logs and a database backup, then update to 2.250.115 (stable) or 2.264.9 (beta) or later. Then run Halo's compromise checks even if you already patched, and make sure Halo's SQL Server account lacks sysadmin and xp\_cmdshell is disabled. If you find signs of compromise, isolate the server and contact Halo Support.
- **[PaperCut NG and PaperCut MF](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-papercut-ng-mf-zero-day-2026-12) — Act now / Update:** Update PaperCut NG/MF to 26.0.8, or 25.0.15 if you stay on 25.x, now, even if you applied the December 10 update; 24.x and earlier must move to 26.0.8. Read PaperCut's upgrade checklist first, keep internet access blocked until you have updated, and check for the indicators of compromise in the bulletin, such as administrator or user accounts you don't recognize.
- **[Pexip Infinity](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-pexip-infinity-rce-138599) — Act soon / Update:** Upgrade Pexip Infinity to 42.2 (or 41.3 on the 41 branch), which fixes all three flaws. If you cannot upgrade right away, contact Pexip support about mitigation options and limit who can reach your Conferencing Nodes.
- **[Linux kernel (netfilter IPv6 conntrack reassembly)](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-linux-netfilter-bunkerbuster-157642) — Act soon / Update:** Update Linux kernels to 6.6.166 or later on 6.6, 6.12.123 or later on 6.12, 6.18.69 or later on 6.18, 7.3.10 or later on 7.3, or 7.4 or later — or install your distribution's patched kernel package — and reboot, starting with internet-facing hosts and firewalls that filter IPv6. If you do not use IPv6, disabling it is a stopgap until a patched kernel is installed.
- **[GROWI](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-growi-invited-activation-158844) — Act soon / Update:** Update GROWI to 8.0.12 or later (JVN-related posts note a separate December 23 fix that needs 8.0.13, so take the latest release). If you cannot update, block access to the invitation activation API. Updating does not undo changes already made: review user accounts for unexpected reactivations or changed restrictions.
- **[rsyslog](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-rsyslog-omusrmsg-lpe-151656) — Act soon / Update:** Install your distribution's rsyslog update (upstream fix: 8.2612.16) and restart rsyslog, starting with multi-user servers and hosts that allow SSH logins. Until then, consider removing or commenting out omusrmsg rules (such as \*.emerg :omusrmsg:\*) if you do not need terminal broadcasts.
- **[Papercut SMTP (ChangemakerStudios)](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-papercut-smtp-rules-api-rce-160657) — Act soon / Update:** Update Papercut SMTP to 8.1.1 or later. Make sure its web and SMTP ports are not reachable from untrusted networks (bind to 127.0.0.1 or put it behind a firewall or authenticating proxy), and check stored rules for unexpected Invoke Process entries.
- **[Wing FTP Server](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-wing-ftp-lua-session-lpe-149663) — Act soon / Update:** Update Wing FTP Server to 8.2.7 or later, especially on hosts where other users or services have local accounts.
- **[XWiki Platform (Extension Repository Server)](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-xwiki-extension-repo-ssrf-xxe-160766) — Act soon / Update:** If you run XWiki Platform with the Extension Repository Server installed, update to 16.10.18 or later on the 16.10 branch (newest: 16.10.21), 17.10.8 or later on the 17.10 branch (newest: 17.10.16), or 18.3.0 or later on the 18.x branch (newest: 18.10.2).
- **[Hestia Control Panel (HestiaCP)](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-hestiacp-ftp-path-cmdi-160185) — Act soon / Update:** Update HestiaCP to 1.10.6 or later (newest release is 1.10.11) to patch the command injection in v-change-web-domain-ftp-path.
- **[LeedRSS Leed](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-leedrss-leed-installplugin-rce-160697) — Act soon / Update:** Update LeedRSS Leed to 1.16.1 or later (newest release is 1.16.2) to close the unauthenticated plugin-install remote code execution flaw.
- **[XWiki Platform](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-xwiki-createwiki-rce-160819) — Act soon / Update:** Update XWiki to 16.10.18, 17.10.9 or 18.4.0-rc-1, or a later release on the same branch. If you cannot update yet and do not need to create wikis, delete the WikiManager.CreateWiki page as XWiki's workaround.
- **[Ansible Galaxy (galaxy.ansible.com community registry)](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-ansible-galaxy-incident-dec2026) — Act soon / Check applicability:** Find the Ansible Galaxy collections and roles your teams and pipelines downloaded since December 7, 2026, and check them against checksums or signatures you saved before then, not a fresh download. If something differs and you cannot explain it, treat the systems where it ran as possibly compromised and rotate the credentials your automation can reach.
- **[XWiki OpenID Connect Authenticator extension](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-xwiki-oidc-auth-bypass-160938) — Act soon / Update:** If your XWiki uses the OpenID Connect Authenticator, update the oidc extension to 2.26.0 or later through the Extension Manager. Sites that do not use OpenID Connect login are not affected.
- **[SOGo groupware (Alinto)](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-sogo-session-cookie-sqli-160954) — Act soon / Update:** Update SOGo to 5.12.13 or later. That includes SOGo bundled in mail suites such as mailcow, so check your suite's SOGo version.
- **[OpenSSH](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-openssh-10-7-security-fixes) — Act soon / Update:** Update OpenSSH clients and servers to 10.7, or to your distribution's patched package when it ships. Until then, don't use ssh multiplexing in "-O proxy" mode with servers you don't control, and review sshd Kerberos settings on servers that use them. Read the release notes first: 10.7 also changes ControlPath token handling and tightens several defaults.
- **[Rapid7 Velociraptor (DFIR server)](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-velociraptor-debug-log-xss) — Act soon / Update:** Update Velociraptor servers to 0.77.6 or later. Until then, don't open the debug server's logs profile in the browser; download the everything.zip profile bundle and view it offline instead.
- **[Hitachi Content Platform (HCP)](https://jluethe.github.io/patch-these/digests/2026-12-28/#item-hitachi-content-platform-mqe-rce) — Monitor / Check applicability:** Check whether you run HCP 9.7.x through 10.1.1.14, and keep its metadata query interface off the internet. Read Hitachi Vantara's knowledge-base article for the CVE (it requires a login) for fixes and mitigations.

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
