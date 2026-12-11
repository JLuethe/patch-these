# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 10 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-10.md) · [Structured data](data/2026-12-10.json)

Coverage: 9–10 December 2026. Updated: 10 Dec 2026 · 10:18 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [Fortinet FortiWeb](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-fortiweb-142383-public-exploit-claim):** Check whether you run FortiWeb and whether its management interface is reachable from the internet; restrict it to trusted networks now and review Fortinet's advisory FG-IR-26-280 for the fixed release. Source: [PedroGabaldon on X: exploit for FortiWeb auth bypass CVE-2026-142383](https://x.com/PedroGabaldon/status/2131143565157728491) · [Fortinet PSIRT FG-IR-26-280: Path confusion vulnerability in GUI](https://fortiguard.fortinet.com/psirt/FG-IR-26-280).
- **Not yet verified. Independence unconfirmed. Exploitation report. [ExtendThemes WordPress plugins (Kubio, Colibri, Mesmerize Companion and others)](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-extendthemes-kubio-notification-feed-compromise):** If you run Kubio, Colibri, Mesmerize Companion or another ExtendThemes plugin, check your WordPress users for administrator accounts you did not create and for unknown plugins or must-use plugins, especially if an admin opened wp-admin between December 5 and 7. Follow Wordfence's cleanup guidance. Source: [Wordfence: Supply chain compromise in ExtendThemes ecosystem via poisoned notification feeds](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/) · [Posted on X (summary of the Wordfence report)](https://x.com/Sujeet/status/2131196509295386903).
- **Not yet verified. Independence unconfirmed. New report. [Microsoft Power BI Report Server](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-power-bi-report-server-zero-day-cairn):** Check whether you run Power BI Report Server and whether it is reachable from the internet; restrict access to trusted networks and watch for a Microsoft advisory. Review Zscaler's report for indicators. Source: [Zscaler ThreatLabz: China-nexus actor weaponizes Cairn in large-scale AI-assisted attack](https://www.zscaler.com/blogs/security-research/china-nexus-threat-actor-weaponizes-cairn-large-scale-ai-assisted-attack) · [Posted on X (summary of the Zscaler report)](https://x.com/mgreen27/status/2131192710061023387).
- **Not yet verified. Independence unconfirmed. New report. [Hikvision HikCentral Professional](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-hikcentral-professional-hsrc-202612-01):** If you run HikCentral Professional, check your version. Anything up to V3.1.1 is in range. Get the fixed build from Hikvision's download portal or regional support, and keep the management interface off the internet until it is updated. Source: [Cybersecurity News: Hikvision discloses four HikCentral flaws (advisory HSRC-202612-01)](https://cybersecuritynews.com/hikvision-hikcentral-vulnerabilities/) · [Mastodon posts on the advisory (December 11)](https://infosec.exchange/@DailyCyberSecurity/117765322915283538).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [D-Link DIR-868L router (end of life)](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-dlink-dir-868l):** Check whether any DIR-868L routers are in use at your sites or home, make sure their web administration is not reachable from the internet, and plan to replace them with a supported router. Source: [CVE.org record CVE-2026-149307 (VulDB CNA)](https://www.cve.org/CVERecord?id=CVE-2026-149307) · [CVE.org record CVE-2026-149308 (VulDB CNA)](https://www.cve.org/CVERecord?id=CVE-2026-149308).
- **Not yet verified. Independence unconfirmed. New exploit or fix bypass. [Microsoft Windows (Audio Service)](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-windows-audio-service-eop-97799-poc):** Check that your Windows machines have the latest Microsoft security updates, and prioritize shared or multi-user systems and servers where untrusted users can log in. Read Microsoft's entry for CVE-2026-97799. Source: [Fortra Core Security: Windows Audio Service EoP exploit (CVE-2026-97799)](https://www.coresecurity.com/core-labs/exploits/microsoft-windows-audio-service-elevation-privilege-vulnerability-exploit-cve) · [Posted on X (Japanese)](https://x.com/yousukezan/status/2131207559042535455).
- **Not yet verified. Independence unconfirmed. New report. [Runpod (GPU cloud pods)](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-runpod-cross-tenant-escape-lava):** If you keep models or data on Runpod network volumes, read Lava's write-up and Runpod's statement, keep sensitive data encrypted at rest, and ask Runpod whether your volumes were on the affected provider. Source: [Lava Security: Cross-tenant escape in Runpod (December 10)](https://lava.security/blog/runpod-security-vulnerability) · [Mastodon post relaying the research](https://infosec.exchange/@edwardk/117765581518909886).

### For everyone

No items for this audience in this edition.

### For app and server owners

- **[Microsoft SharePoint Server (CVE-2026-56164) and Citrix NetScaler appliances: PLUME CASTLE intrusions](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-sharepoint-plume-castle-netscaler) — Act now / Update:** Confirm every on-premises SharePoint farm node is on the fixed build for CVE-2026-56164 or a later release, and check any NetScaler appliance you run for the tampering GTIG lists, because patching alone will not remove the bootkit.
- **[Microsoft Internet Information Services (IIS) on Windows and Windows Server](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-microsoft-iis) — Act now / Update:** Install the December 10 out-of-band update for your Windows or Windows Server version and restart, starting with internet-facing IIS servers; you are not protected until the restart finishes.
- **[orjson (Python JSON library)](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-orjson) — Act soon / Mitigate:** If you use orjson, find where it serializes data from untrusted sources and plan to move to the Python standard library json module or pydantic\_core, as Trail of Bits advises. Until then, limit nesting depth (CERT/CC suggests under 200 levels) and validate NumPy array input before serialization; do not downgrade.
- **[N-able N-central (self-hosted)](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-n-able-n-central-legacy-api) — Act soon / Update:** If you run self-hosted N-central, upgrade the server to 2026.4.1.40 (HF4) or a later release and upgrade all Agents and Probes to the same version. Check whether the Legacy API was ever enabled and use N-able's published guidance to look for signs of compromise.
- **[Citrix NetScaler ADC, NetScaler Gateway and NetScaler SVM](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-citrix-netscaler-adc-gateway-svm) — Act soon / Update:** If you run customer-managed NetScaler ADC, Gateway or SVM, upgrade to the fixed build for your branch (14.1-73.64, 13.1-64.43, or the FIPS and NDcPP builds) or a later release on the same branch, and upgrade any NetScaler instances used by Secure Private Access Hybrid.
- **[Citrix NetScaler Console (and Console Agent)](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-citrix-netscaler-console) — Act soon / Update:** If you run NetScaler Console, upgrade to 14.1-74.36 or a later release on the same branch.
- **[Microsoft Exchange Server Subscription Edition](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-microsoft-exchange-server) — Act soon / Update:** Install the December 2026 Exchange security update (KB5133455 on SE RTM or KB5133456 on SE CU1) or a later release on every Exchange SE server, then confirm the build.
- **[Braintrust Python SDK (braintrust, LiteLLM instrumentation)](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-braintrust-litellm-credential-exposure) — Act soon / Update:** Upgrade braintrust to 0.28.0 or later, then rotate any provider credentials that were passed directly to instrumented LiteLLM calls while an affected version was in use.
- **[Kubeflow Model Registry (github.com/kubeflow/hub)](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-kubeflow-model-registry-istio-cross-tenant) — Act soon / Update:** Update Kubeflow Model Registry to 0.3.11 or later and confirm the Istio authorization policy in your deployment matches the fixed release.
- **[.NET and ASP.NET Core 10.0 / 11.0 (runtime and NuGet packages)](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-dotnet-10-0-16-december-2026) — Act soon / Update:** Update the .NET runtime or the referenced packages to 10.0.16 (or 11.0.1 on 11.0), restart applications, and rebuild and redeploy self-contained applications, which carry their own runtime.
- **[Microsoft Teams SDK (@microsoft/teams, microsoft-teams-apps, Microsoft.Teams.Apps)](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-microsoft-teams-sdk-139933) — Act soon / Update:** Update the Teams SDK packages your bots and apps use to 2.2.2 or later and redeploy them.
- **[GNU C Library (glibc) on Linux](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-glibc-output-charset-136270) — Act soon / Update:** Apply your distribution's glibc/libc6 update (Debian 12/13 and Ubuntu 22.04/24.04 fixes are out) and restart services that should pick up the new library. Prioritize shared and multi-user hosts. Debian testing (forky) and older Ubuntu releases were still listed as pending when we checked.
- **[Aerospike Database Server](https://jluethe.github.io/patch-these/digests/2026-12-10/#item-aerospike-lua-udf-sandbox-escape-55756) — Act soon / Update:** Upgrade to a patched release for your line (5.7.0.32, 7.1.0.25, 7.2.0.19, 8.0.0.17 or 8.1.2.2). Until then, make sure port 3000 is reachable only from trusted application hosts, and do not run the server as root in containers.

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
