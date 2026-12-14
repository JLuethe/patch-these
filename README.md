# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 13 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-13.md) · [Structured data](data/2026-12-13.json)

Coverage: 12–13 December 2026. Updated: 13 Dec 2026 · 10:23 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. Exploitation report. [Ivanti IT Service Management (ITSM), including on-premises](https://jluethe.github.io/patch-these/digests/2026-12-13/#item-ivanti-itsm-126124):** If you run Ivanti ITSM on premises, confirm from Ivanti's advisory that the December and September security updates are installed, and review ITSM servers for unexpected command-shell activity, unusual outbound connections and deserialization errors in the application logs. Treat this as a lead until Ivanti or CISA confirms which flaw is being attacked. Source: [Previdian: Ivanti ITSM Exploitation Attempts: CVE-2026-126124 (December 9, 2026)](https://blog.previdian.com/ivanti-itsm-exploitation-attempts/) · [BleepingComputer: Ivanti warns of max-severity ITSM remote code execution flaw](https://www.bleepingcomputer.com/news/security/ivanti-warns-of-max-severity-itsm-remote-code-execution-flaw/).
- **Not yet verified. Independence unconfirmed. New report. [GitHub repositories and developer machines using Claude Code, Gemini CLI, Cursor or VS Code ("AI Hulud" Shai-Hulud variant)](https://jluethe.github.io/patch-these/digests/2026-12-13/#item-ai-hulud-agent-config-worm):** If you own GitHub repositories or tokens that may have been exposed, look in them for agent configuration files and setup scripts you did not add (Claude, Gemini and Cursor settings, a .github setup script, unfamiliar workflows or Actions), and do not open unreviewed repositories with an AI agent. If you find any, treat the machine and its tokens as compromised and replace GitHub tokens and other credentials from a clean device. Treat this as a lead until GitHub or another party confirms it. Source: [AIR Research Lab: AI Hulud, a live campaign targeting AI agents (December 10, 2026)](https://www.air.security/blog-posts/ai-hulud) · [Mastodon post sharing the AIR report](https://mastodon.social/@campuscodi/117780951850083953).
- **Not yet verified. Single source. New report. [123 Cloud Drive (123云盘) Windows client](https://jluethe.github.io/patch-these/digests/2026-12-13/#item-cloud123-windows-3-3-3-poisoned):** If you use 123 Cloud Drive on Windows, check which client version you have, update to the newest build, run a full antivirus scan, and change browser-saved passwords and API keys from a clean device if 3.3.3 was installed. Treat this as a lead until the company or a security firm confirms it. Source: [X post warning about the 123 Cloud Drive 3.3.3 client](https://x.com/AI7Sir/status/2132290753686851877).
- **Not yet verified. Independence unconfirmed. New report. [FusionPBX (open-source PBX management)](https://jluethe.github.io/patch-these/digests/2026-12-13/#item-fusionpbx-hangup-rx-151154):** If you run FusionPBX, check whether you have an inbound fax destination, watch the FusionPBX project for a release that includes the fix, and consider limiting who can reach the PBX's SIP and fax ports until you have updated. Source: [VulnCheck advisory: FusionPBX through 5.6.5 OS command injection via caller ID name (December 14, 2026)](https://www.vulncheck.com/advisories/fusionpbx-through-5.6.5-os-command-injection-via-caller-id-name-in-hangup-rx-lua) · [CISA Known Exploited Vulnerabilities catalog (checked for CVE-2026-151154)](https://www.cisa.gov/known-exploited-vulnerabilities-catalog).
- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [D-Link E15 mesh extender (firmware 1.20)](https://jluethe.github.io/patch-these/digests/2026-12-13/#item-dlink-e15-150724):** If you use a D-Link E15, keep its web interface off the internet and away from untrusted devices on your network, and watch D-Link's support page for a firmware update. Treat this as a lead until D-Link confirms. Source: [VulDB entry for CVE-2026-150724](https://vuldb.com/vuln/457076) · [X post on the D-Link E15 flaw](https://x.com/EmunaEliran/status/2132146606870790176).
- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [WAVLINK WL-WN570HA1-B and WL-WN570HA2 (firmware M\_V260622)](https://jluethe.github.io/patch-these/digests/2026-12-13/#item-wavlink-wn570-150421):** If you use one of these WAVLINK extenders, keep its web interface off the internet and away from untrusted devices, and watch WAVLINK's support page for a firmware update. Treat this as a lead until WAVLINK confirms. Source: [VulDB entry for CVE-2026-150421](https://vuldb.com/vuln/456697) · [NVD record for CVE-2026-150421](https://nvd.nist.gov/vuln/detail/CVE-2026-150421).

### For everyone

- **[Home Assistant (with Music Assistant and ESPHome)](https://jluethe.github.io/patch-these/digests/2026-12-13/#item-home-assistant-remote-access-cutoff) — Act soon / Update:** Update Home Assistant to 2026.12.2 or later, and update Music Assistant and ESPHome if you run them. If remote access is already off, Nabu Casa's account page can re-enable it temporarily so you can update remotely.
- **[D-Link DIR-820L and DIR-820LW routers (end-of-life)](https://jluethe.github.io/patch-these/digests/2026-12-13/#item-dlink-dir820l-151066-151073) — Act soon / Replace:** If you still use a DIR-820L or DIR-820LW, replace it with a supported router. Until then, turn off remote (WAN) administration, keep the router's web interface reachable only from trusted devices, and do not expose it to the internet.

### For app and server owners

- **[Letta (AI agent platform)](https://jluethe.github.io/patch-these/digests/2026-12-13/#item-letta-default-postgres-150649) — Act soon / Mitigate:** If you self-host Letta from its compose file, do not expose port 5432: bind it to localhost or a private network, change the database password, and rotate any secrets stored in Letta. Check for a newer release than 0.16.8.
- **[MapServer (open-source web mapping server)](https://jluethe.github.io/patch-these/digests/2026-12-13/#item-mapserver-8-6-7-sqli) — Act soon / Update:** Upgrade internet-facing MapServer to 8.6.7 (7.6 and 8.0 to 8.4 no longer receive security fixes, so move those to 8.6.7 too). Until then, block or restrict access to WFS, WMS and OGC API endpoints that use MSSQL, OGR, Oracle Spatial or PostGIS layers, and use a least-privilege database account for them.
- **[LocateAndFilter (WordPress plugin, versions up to 1.7.1)](https://jluethe.github.io/patch-these/digests/2026-12-13/#item-locateandfilter-wp-116625) — Act soon / Mitigate:** If any WordPress site you run uses LocateAndFilter, deactivate and delete the plugin now, since no fixed version exists. Check the site for unexpected PHP files and new admin users, and rotate the site's database and admin credentials if you find any.
- **[D-Link DIR-820L and DIR-820LW routers (end-of-life)](https://jluethe.github.io/patch-these/digests/2026-12-13/#item-dlink-dir820l-151066-151073) — Act soon / Replace:** If you still use a DIR-820L or DIR-820LW, replace it with a supported router. Until then, turn off remote (WAN) administration, keep the router's web interface reachable only from trusted devices, and do not expose it to the internet.
- **[Dropbear SSH (server and client), including builds bundled in routers and embedded devices](https://jluethe.github.io/patch-these/digests/2026-12-13/#item-dropbear-ecdsa-timing-146431) — Act soon / Update:** If you run Dropbear, or devices that embed it, update to 2026.95 or the vendor's build that includes the fix, then replace ECDSA host and user keys that were exposed to untrusted networks. If your Dropbear uses a system libtomcrypt, update that library too.
- **[zotero-mcp-server (PyPI package, container images and MCP Registry entry)](https://jluethe.github.io/patch-these/digests/2026-12-13/#item-zotero-mcp-server-0-18-1-compromise) — Act soon / Mitigate:** If you installed or ran 0.18.1, or built or pulled the affected container images, look for the files the maintainer lists and, if any are present, treat the machine as compromised and change credentials from a clean device. Either way, uninstall zotero-mcp-server and use 0.18.0.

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
