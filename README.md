# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 27 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-27.md) · [Structured data](data/2026-12-27.json)

Coverage: 27 December 2026. Updated: 27 Dec 2026 · 10:18 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. New report. [HaloPSA (Halo core application)](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-halopsa-halo2shell-api-tickets):** If you run HaloPSA on your own servers, keep it offline or behind Halo's two firewall rules (block POST requests to /api/tickets and /api/kbarticle/vote) until Halo publicly releases the fixed version, then install it. Afterwards, review administrator accounts and API keys. Hosted customers should follow Halo's status page. Source: [Sean Bales on X: Halo2Shell, unauthenticated RCE in HaloPSA 2.250.112 (Dec 27, 2026)](https://x.com/seankbales/status/2137287156288967116) · [Halo status page: Zero day vulnerability found in the /api/tickets endpoint (incident opened Dec 27, 2026 21:39 UTC)](https://status.haloservicesolutions.com/).
- **Not yet verified. Independence unconfirmed. Exploitation report. [W3 Total Cache (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-w3-total-cache-file-write-exploitation-18051):** Check every WordPress site you run for W3 Total Cache and make sure it is on the current release; look in the site's main folder for \_index.html, \_index\_ssl.html or \_index\_slash\_ssl.html files and an altered .htaccess, and look for admin accounts or plugins you don't recognize. Source: [MaxIntel investigation: Hackers hid pages on more than 2,400 WordPress sites (updated Dec 24, 2026)](https://maxintel.org/w3-total-cache-homepage-defacements-2026.html) · [CVE-2026-18051 record (WPScan CNA)](https://www.cve.org/CVERecord?id=CVE-2026-18051).
- **Not yet verified. Independence unconfirmed. New report. [Open Mercato (open-source CRM/ERP framework)](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-open-mercato-ci-secrets):** If you maintain or deploy Open Mercato packages, check whether the project has said the exposed npm, signing and infrastructure credentials were rotated, and watch for unexpected package or release changes. Source: [SafeDep: Open Mercato CI attack exposes 29 secrets (Dec 26, 2026)](https://safedep.io/blog/open-mercato-ci-secrets) · [X post by @infrastack\_ai](https://x.com/infrastack_ai/status/2137217776196726821).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [Linux kernel on old or end-of-life distributions](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-linux-tcp-rce-old-kernels):** Find any internet-facing Linux servers, appliances or routers on end-of-life distributions or very old kernels, and upgrade them to a supported release with current kernel updates, or take them off the network. Source: [Hyunwoo Kim: THE TCP RCE, the remote write missing from the patch notes (Dec 24, 2026)](https://v4bel.github.io/linux/2026/12/24/the-tcp-rce.html) · [X post by @superdoccimo](https://x.com/superdoccimo/status/2137273775565516901).
- **Not yet verified. Independence unconfirmed. New report. [Acronis Cyber Backup SCS (web console)](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-acronis-cyber-backup-scs-ssrf-ntlm):** If you run Acronis Cyber Backup SCS, limit access to its web console to trusted administrators, block outbound SMB (TCP 445) from the backup server to untrusted networks, use a strong, unique password for the Acronis Agent service account, and watch for an Acronis advisory. Source: [Researcher report: SSRF via UNC path in Acronis Cyber Backup SCS (Dec 27, 2026)](https://code610.blogspot.com/2026/12/ssrf-via-unc-path-leads-to-net-ntlmv2.html) · [X post by @CodySixteen](https://x.com/CodySixteen/status/2137273200174133339).

### For everyone

- **[Vim](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-vim-modeline-keycodes-160591) — Act soon / Update:** Update Vim to 9.2.1611 or later (or your distribution's package once it carries these fixes). Until then, be careful opening files from untrusted repositories, archives or downloads in terminal Vim, and consider turning modelines off with 'set nomodeline' in your vimrc.
- **[MediaTek Wi-Fi access point drivers (routers and access points)](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-mediatek-wifi-frag8-79062) — Act soon / Update:** Check your router's or access point's maker for a firmware update that addresses CVE-2026-79062 and install it. If none is available, turn off WPS (CERT/CC says this removes one delivery route but does not fix the flaw), and plan to replace end-of-life devices that will not be updated.

### For app and server owners

- **[Cacti](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-cacti-nginx-auth-bypass-ghsa-qpc4) — Act now / Mitigate:** If you run Cacti behind nginx, add a check to every PHP location so nginx returns 404 when the requested PHP file does not exist (or set cgi.fix\_pathinfo=0), remove any packaged default nginx server on the same web root, then look for administrator accounts you did not create. Watch Cacti for a fixed release.
- **[FastAPI-boilerplate (benavlabs)](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-fastapi-boilerplate-hardcoded-secret-160150) — Act soon / Mitigate:** Check whether any of your apps was built from FastAPI-boilerplate and still uses the default SECRET\_KEY; set a long random secret through the environment and invalidate existing tokens.
- **[WebTerminal (jimmy201602, Python/Django)](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-webterminal-hardcoded-jwt-key-160151) — Act soon / Mitigate:** Check whether you run the Python/Django WebTerminal 0.9.6.1 or earlier; it will not be fixed, so take it off the network or move to a maintained replacement, and change the signing key if it must stay up.
- **[Crush (Charmbracelet AI coding agent)](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-charmbracelet-crush-git-grep-arg-injection-160396) — Act soon / Update:** Update Crush to 1.2.0 or later before using it on repositories you don't control.
- **[Alerta](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-alerta-authz-bypass-156577) — Act soon / Update:** Update Alerta to 9.3.1 or later, and review user accounts and tenant membership created through sign-up.
- **[Selkies (browser remote desktop)](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-selkies) — Act soon / Update:** Update Selkies servers, pixelflux and the Selkies container image to 2.3.2 or later, especially servers that anyone besides you can reach.
- **[S3Proxy](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-s3proxy) — Act soon / Update:** Update S3Proxy to 4.4.0 or later.
- **[Jupyter MCP Server (Python package)](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-jupyter-mcp-server-137189) — Act soon / Update:** Update jupyter-mcp-server to 2.2.9 or later (the newest release), and do not rely on the loopback check when the server sits behind a local proxy or tunnel.
- **[OpenCOOP opencode-plugin](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-opencoop-opencode-plugin) — Act soon / Update:** Update @opencoop/opencode-plugin to 1.15.0 or later (1.16.0 is the newest release), and do not expose host mode or its public tunnel to untrusted networks.
- **[MinIO AIStor](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-minio-aistor) — Act soon / Update:** Update MinIO AIStor to RELEASE.2026-05-28T20-50-32Z or later; if you run the archived open-source MinIO server, remove unnecessary s3:PutObjectFanOut grants, including broad wildcards, or plan a move to a supported server.
- **[Windows Kerberos (domain controllers)](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-windows-kerberos-kdc) — Act soon / Update:** Install the December 2026 cumulative update on domain controllers and restart them.
- **[Oxygen Builder (WordPress)](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-oxygen-builder-dynamic-data) — Act soon / Update:** Update Oxygen 6 to 6.2.6 or later from Dashboard, Updates in WordPress. Do not install 6.2.6 on Oxygen Classic.
- **[Vim](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-vim-modeline-keycodes-160591) — Act soon / Update:** Update Vim to 9.2.1611 or later (or your distribution's package once it carries these fixes). Until then, be careful opening files from untrusted repositories, archives or downloads in terminal Vim, and consider turning modelines off with 'set nomodeline' in your vimrc.
- **[MediaTek Wi-Fi access point drivers (routers and access points)](https://jluethe.github.io/patch-these/digests/2026-12-27/#item-mediatek-wifi-frag8-79062) — Act soon / Update:** Check your router's or access point's maker for a firmware update that addresses CVE-2026-79062 and install it. If none is available, turn off WPS (CERT/CC says this removes one delivery route but does not fix the flaw), and plan to replace end-of-life devices that will not be updated.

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
