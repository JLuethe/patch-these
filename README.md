# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 8 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-08.md) · [Structured data](data/2026-12-08.json)

Coverage: 7–8 December 2026. Updated: 8 Dec 2026 · 12:40 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [Microsoft IIS and .NET Framework (ASP.NET apps)](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-nemesiis-iis-dotnet-142748):** Check whether you run internet-facing IIS servers with .NET Framework apps. Look for Microsoft's advisory for CVE-2026-142748 and today's .NET Framework and Windows updates, and plan to apply them quickly once you confirm the fix applies to your systems. Source: [@hash\_kitten on X: NemesIIS disclosure](https://x.com/hash_kitten/status/2130370721524351417) · [GossiTheDog on Mastodon: patch internet-facing IIS](https://cyberplace.social/@GossiTheDog/117752480022771217).

### For everyone

No items for this audience in this edition.

### For app and server owners

- **[MISP (threat intelligence sharing platform)](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-misp-2-5-54-security) — Act soon / Update:** Update MISP to 2.5.54, or pull the updated misp-docker images. Read the release's upgrade notes first: several actions now require POST and some API calls behave differently, so scripts that call MISP may need changes.
- **[Red Hat OpenShift Container Platform 4 and 5 (Operator Lifecycle Manager, OLMv0)](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-openshift-olm-133354) — Act soon / Mitigate:** If you run OpenShift with more than one team or tenant, open Red Hat's CVE-2026-133354 page, find the OLMConfig remediation guidance and the release that carries the new default, and apply it. Until then, review who holds namespace-scoped edit or admin on clusters that have operators installed, and limit that access where you can.
- **[Sylius PayPal Plugin (PayPal Commerce Platform for Sylius)](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-sylius-paypal-97388) — Act soon / Update:** If your Sylius shop uses the PayPal plugin, update it to 1.7.9 (1.7 branch) or 2.0.11 (2.0 branch). Check your PayPal account activity and refund history for refunds or API calls you did not expect, and consider rotating the PayPal credentials the plugin uses.
- **[Ivanti IT Service Management (cloud and on-premises)](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-ivanti-itsm-126124) — Act soon / Update:** If you run Ivanti ITSM, check your version against the CVE record and Ivanti's ITSM advisory (linked from the record). Install 2026.3.1.3, or the November 2026 Security Patch if you are on-premises, and limit who can reach the ITSM web interface from the internet until you have.
- **[Quiz And Survey Master (WordPress plugin, quiz-master-next)](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-quiz-survey-master-141056) — Act soon / Update:** If any of your WordPress sites use Quiz And Survey Master, update it to 11.3.3 or later now, and check the site for unexpected admin users or files. If you cannot update, deactivate the plugin.
- **[Ivanti Virtual Traffic Manager](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-ivanti-vtm-141275) — Act soon / Update:** If you run Ivanti Virtual Traffic Manager, check your version and upgrade to 22.9R7 or later using Ivanti's advisory linked from the CVE record. Until then, make sure the administration interface is not reachable from untrusted networks.
- **[WatchGuard System Manager](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-watchguard-wsm-142511) — Act soon / Update:** If you run WatchGuard System Manager, upgrade to 2026.5 or later, and make sure the Management Server is not reachable from untrusted networks.
- **[Fortinet FortiAnalyzer and FortiManager](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-fortianalyzer-manager-126260) — Monitor / Update:** If you run FortiAnalyzer or FortiManager, check your version against Fortinet's FG-IR-26-274 and upgrade to the fixed release for your branch. Make sure the OFTP port is not reachable from untrusted networks.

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
