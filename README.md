# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 19 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-19.md) · [Structured data](data/2026-12-19.json)

Coverage: 19 December 2026. Updated: 19 Dec 2026 · 2:28 AM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [GL.iNet Flint 2 (GL-MT6000) Wi-Fi router](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-glinet-flint2-piskuit-bypass):** Do not rely on GL.iNet firmware 4.11.5 alone to secure Flint 2 Wi-Fi networks: isolate wireless clients from sensitive LAN hosts and router administration interfaces, watch for a further GL.iNet/MediaTek driver update, or consider mainline OpenWrt using the open-source mt76 driver if supported by your setup. Source: [Mohammed al-Ramadany: PiSKuit — WPA2/WPA3 Bypasses on GL.iNet's Fixed MediaTek Driver (4.11.5)](https://subjective.work/blog/piskuit/en.html) · [TheCyberSecGuru on X: GL.iNet Flint 2 firmware 4.11.5 PiSKuit bypass](https://x.com/thecybersecguru/status/2134188870527078401).

### For everyone

No items for this audience in this edition.

### For app and server owners

- **[Mogh Tech Komodo Periphery (self-hosted Docker management)](https://jluethe.github.io/patch-these/digests/2026-12-19/#item-komodo-periphery-110631) — Act now / Mitigate:** Immediately verify that Komodo Periphery port 8120 is not exposed to untrusted networks, configure explicit core\_public\_keys or passkeys, upgrade to the latest Komodo release, and inspect managed hosts for unauthorized container or terminal activity.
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
