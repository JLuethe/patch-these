# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 8 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-08.md) · [Structured data](data/2026-12-08.json)

Coverage: 7–8 December 2026. Updated: 8 Dec 2026 · 10:26 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [Windows http.sys (IIS)](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-iis2bleed-http-sys-145705):** If you run IIS with HTTP/2, check Microsoft's advisory for CVE-2026-145705, install the December cumulative update after confirming it applies, and ask whether machineKeys on exposed servers should be rotated. Source: [@andr4uz on X: iis2bleed](https://x.com/andr4uz/status/2130417492715864404) · [@iCleanAI on X: iis2bleed and NemesIIS](https://x.com/iCleanAI/status/2130413620475609185).
- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [Kubernetes (kube-apiserver)](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-kubernetes-apiserver-124275):** If you run Kubernetes or OpenShift, check the Kubernetes security announcement for CVE-2026-124275 and CVE-2026-126533, and your distribution's advisory, to see if your version is affected. Managed-service customers should check their provider's notice. Source: [OpenShift Kubernetes PR: Sync upstream CVEs CVE-2026-124275 and CVE-2026-126533](https://github.com/openshift/kubernetes/pull/2913) · [Bluesky post relaying the two Kubernetes CVEs](https://bsky.app/profile/yonle.waltuh.cyou.ap.brid.gy/post/3n46ypypqvy42).
- **Not yet verified. Independence unconfirmed. Published CVE, not yet checked. [Microsoft SharePoint Server Subscription Edition](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-sharepoint-se-130196-136562):** If you run SharePoint Server Subscription Edition, check Microsoft's advisories for CVE-2026-130196 and CVE-2026-136562 and see whether your farm has the December 8, 2026 update (KB5002953, build 16.0.20326.20440). Prioritize internet-facing farms for review. Source: [Microsoft Support: KB5002953 security update for SharePoint Server Subscription Edition, December 8, 2026](https://support.microsoft.com/en-us/servicing/office/hotfix/sharepoint/5002953) · [Stefan Gossner: December 2026 CU for SharePoint Server Subscription Edition](https://blog.stefan-gossner.com/2026/12/08/december-2026-cu-for-sharepoint-server-subscription-edition-is-available-for-download/).

### For everyone

- **[Google Chrome (desktop)](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-chrome-159-273-fixes) — Act soon / Update:** Open Chrome's menu, go to Help &gt; About Google Chrome, let it update to 159.0.8154.58 or later, and click Relaunch. Managed fleets should push the new build, and Chromium-based browsers should be updated when their vendors ship the matching fix.

### For app and server owners

- **[Microsoft Azure API Management](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-azure-apim-139934) — Act now / Rotate credentials:** If you run an API Management Classic instance, read the Azure Service Health notice MZK9-GH0 to see whether it was exposed, then rotate the credentials and secrets stored in API Management and any Azure Key Vault secrets it references. Review activity on the systems those secrets grant access to.
- **[MISP (threat intelligence sharing platform)](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-misp-2-5-54-security) — Act soon / Update:** Update MISP to 2.5.54, or pull the updated misp-docker images. Read the release's upgrade notes first: several actions now require POST and some API calls behave differently, so scripts that call MISP may need changes.
- **[Red Hat OpenShift Container Platform 4 and 5 (Operator Lifecycle Manager, OLMv0)](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-openshift-olm-133354) — Act soon / Mitigate:** If you run OpenShift with more than one team or tenant, open Red Hat's CVE-2026-133354 page, find the OLMConfig remediation guidance and the release that carries the new default, and apply it. Until then, review who holds namespace-scoped edit or admin on clusters that have operators installed, and limit that access where you can.
- **[Sylius PayPal Plugin (PayPal Commerce Platform for Sylius)](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-sylius-paypal-97388) — Act soon / Update:** If your Sylius shop uses the PayPal plugin, update it to 1.7.9 (1.7 branch) or 2.0.11 (2.0 branch). Check your PayPal account activity and refund history for refunds or API calls you did not expect, and consider rotating the PayPal credentials the plugin uses.
- **[Ivanti IT Service Management (cloud and on-premises)](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-ivanti-itsm-126124) — Act soon / Update:** If you run Ivanti ITSM, check your version against the CVE record and Ivanti's ITSM advisory (linked from the record). Install 2026.3.1.3, or the November 2026 Security Patch if you are on-premises, and limit who can reach the ITSM web interface from the internet until you have.
- **[Quiz And Survey Master (WordPress plugin, quiz-master-next)](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-quiz-survey-master-141056) — Act soon / Update:** If any of your WordPress sites use Quiz And Survey Master, update it to 11.3.3 or later now, and check the site for unexpected admin users or files. If you cannot update, deactivate the plugin.
- **[Ivanti Virtual Traffic Manager](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-ivanti-vtm-141275) — Act soon / Update:** If you run Ivanti Virtual Traffic Manager, check your version and upgrade to 22.9R7 or later using Ivanti's advisory linked from the CVE record. Until then, make sure the administration interface is not reachable from untrusted networks.
- **[WatchGuard System Manager](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-watchguard-wsm-142511) — Act soon / Update:** If you run WatchGuard System Manager, upgrade to 2026.5 or later, and make sure the Management Server is not reachable from untrusted networks.
- **[Microsoft .NET Framework (ASP.NET applications, including those on IIS)](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-nemesiis-iis-dotnet-142748) — Act soon / Update:** Install today's .NET Framework security update for your Windows version (see fixes: KB numbers and fixed builds), then restart. Do internet-facing IIS and ASP.NET servers first. Check the .NET Framework file version on each server against the fixed build for its release. Servers running .NET 5+ or .NET Core are not affected. If you cannot patch right away, restrict access to affected web applications.
- **[Microsoft Entra Connect Sync](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-entra-connect-syncjacking-20961) — Act soon / Mitigate:** Install Microsoft's December 2026 security update for Entra Connect, then watch Entra Connect or Cloud Sync for InvalidHardMatch synchronization errors and fix the account mappings they flag. Limit who can write to synced on-premises accounts.
- **[Cisco products that include nginx (Catalyst Center, ISE 3.5, Nexus standalone NX-OS and others)](https://jluethe.github.io/patch-these/digests/2026-12-08/#item-cisco-nginx-nov-2026-products) — Act soon / Check applicability:** If you run any Cisco product in the advisory's table, open the advisory, find your product and release, and subscribe to its updates. Install the fixed release once Cisco publishes it. Until then, limit network access to the product's management and web interfaces to trusted networks. Keep checking the advisory, since Cisco says it will add affected products and dates as its investigation continues. Standalone nginx servers are covered by the November 26 item.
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
