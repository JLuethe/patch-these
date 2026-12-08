# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 7 December 2026

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2026-12-07.md) · [Structured data](data/2026-12-07.json)

Coverage: 6–7 December 2026. Updated: 7 Dec 2026 · 10:26 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. New report. [Telegram apps (iOS, Android, desktop)](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-telegram-voice-message-rce-2026-12):** Check that Telegram is updated to the newest version from your app store or telegram.org on every phone and computer you use it on, and watch for Telegram's own confirmation of the fix. Until you have updated, don't play voice or audio messages from people you don't know. Source: [Kirill Firsov on X: Telegram RCE disclosure](https://x.com/k_firsov/status/2129867812432732298) · [Kirill Firsov on X: reported to Telegram, fix shipped](https://x.com/k_firsov/status/2129867818325975220).
- **Not yet verified. Independence unconfirmed. Exploitation report. [HashiCorp release pipeline (Vault, Packer, Consul, Terraform AWS/Google/Azure/HCP providers)](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-hashicorp-ci-credential-theft-2026-12):** Pin HashiCorp tool and Terraform provider versions and turn off automatic upgrades until HashiCorp confirms the credentials are rotated. Check any new release against a second source before installing, and don't copy install commands from developer.hashicorp.com without checking them. Watch HashiCorp's security bulletins. Source: [Aikido Security: Stolen HashiCorp release keys](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk) · [Aikido Security on X](https://x.com/AikidoSecurity/status/2129867471049949671).
- **Not yet verified. Single source. New report. [React (server-side packages)](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-react-server-rce-claim-2026-12):** If you render React on the server, keep React packages on the latest release and watch the React blog and GitHub security advisories for a fix. Source: [Serkan Ozal (IronBee) on X](https://x.com/serkan_ozal/status/2129938042458710279).

### For everyone

- **[TeamViewer clients (Full Client, Host, QuickSupport, Portable, mobile apps)](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-teamviewer-tv-2026-1017) — Act now / Update:** Update every TeamViewer app on your computers, phones and servers now: desktop clients to 15.84.7 (15.64.12 on Windows 7 and 8), and mobile apps through the app store. If you can't update a device right away, stop the TeamViewer app and service on it until you can. Version 13.2 and 14.7 clients need their own fixed builds; see the bulletin.
- **[7-Zip](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-7zip-125742) — Act soon / Update:** Install 7-Zip 26.06 or later from 7-zip.org on every computer that has it; it does not update itself. Apps that bundle 7-Zip code need their own updates.
- **[D-Link DCS-6501LH camera](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-dlink-dcs-6501lh-145890) — Act soon / Mitigate:** If you have a DCS-6501LH, make sure its RTSP and streaming ports are not reachable from the internet (no port forwarding or UPnP), keep it on a separate network if you can, and check D-Link's support page for firmware or end-of-life notices. Consider replacing it if no fix arrives.
- **[D-Link DCS-931L and DCS-932L cameras](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-dlink-dcs-931l-146728) — Act soon / Replace:** If you have a DCS-931L or DCS-932L, plan to replace it. Until then, make sure its web interface is not reachable from the internet (no port forwarding or UPnP), change any default or shared password, and keep it on a separate network if you can.

### For app and server owners

- **[TeamViewer clients (Full Client, Host, QuickSupport, Portable, mobile apps)](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-teamviewer-tv-2026-1017) — Act now / Update:** Update every TeamViewer app on your computers, phones and servers now: desktop clients to 15.84.7 (15.64.12 on Windows 7 and 8), and mobile apps through the app store. If you can't update a device right away, stop the TeamViewer app and service on it until you can. Version 13.2 and 14.7 clients need their own fixed builds; see the bulletin.
- **[ONLYOFFICE Workspace (self-hosted)](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-onlyoffice-workspace-142118-142119) — Act soon / Update:** If you host ONLYOFFICE Workspace, update it to 12.9.0 or later. If you can't update right away, keep the Workspace portal off the public internet.
- **[Tigera Calico, Calico Enterprise and Calico Cloud (Kubernetes networking)](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-calico-flexvol-129109) — Act soon / Update:** Upgrade Calico to 3.32.4 or 3.33.1, Calico Enterprise to 3.22.9 or 3.23.4, or Calico Cloud to 24.1.2. Until then, enforce the Pod Security Standards restricted profile on namespaces where untrusted users can create pods.
- **[Mogh Tech Komodo and Komodo Periphery (self-hosted Docker management)](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-komodo-133538-133539) — Act soon / Update:** If you run Komodo, set your own token signing secret (or leave it empty so Komodo generates a random one) and restart. Move any Periphery v1 agents to v2. Keep Komodo and Periphery ports off the internet.
- **[MySQL Server (Oracle and Ubuntu packages)](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-mysql-oracle-cspu-2026-11) — Act soon / Update:** Update MySQL Server to 8.4.13.1 or 9.7.4.1 or later on those branches, or install your distribution's fixed package (on Ubuntu, apply USN-9532-1). For MySQL 26.10 and MySQL Cluster, follow Oracle's MySQL patch availability document from the advisory. Until patched, keep MySQL ports reachable only from trusted application hosts.
- **[Apereo CAS (single sign-on server)](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-apereo-cas-spel-llm-campaign) — Act soon / Update:** Update Apereo CAS to 7.3.8.3 or later. Limit outbound network access from CAS servers and watch for unexpected processes started by the CAS Java process. If you ran an older version exposed to the internet, check for signs of compromise using CrowdStrike's indicators.
- **[Progress WhatsUp Gold](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-whatsup-gold-124048-124049) — Act soon / Update:** Upgrade WhatsUp Gold to 26.1.0. Until then, make sure the server is not reachable from the internet and limit access to its network services to admin hosts. If your version is out of support, move to a supported release.
- **[Zeek network security monitor](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-zeek-8012-902-uaf) — Act soon / Update:** Upgrade Zeek sensors to 9.0.2 (9.0 branch) or 8.0.12 (8.0 branch). Until then, treat each sensor host as exposed to the traffic it monitors and keep its management access restricted.
- **[Linux kernel (TCP port binding)](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-linux-kernel-tcp-port-hijack) — Act soon / Update:** Install your distribution's kernel update that includes the CVE-2026-143532 fix, then reboot. Do this first on shared, multi-user and container hosts where untrusted code runs next to network services. Until you can reboot, check your distribution's advisory for interim guidance.
- **[MaxKey single sign-on (Dromara)](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-maxkey-96783-96784) — Act soon / Check applicability:** If you run MaxKey, check which version you have. The project released 4.2.0 on October 21, but its advisories don't confirm that 4.2.0 fixes either flaw, so ask the maintainers or watch the advisories before relying on it. Until you've confirmed a fix, keep MaxKey's login endpoints off the internet and review recent administrator logins and changes to apps and users.
- **[SAP Commerce Cloud, SAP HANA, SAP Web Dispatcher and SAP Cloud SDK for JavaScript](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-sap-patchday-2026-12) — Act soon / Update:** If you run SAP Commerce Cloud, SAP HANA or SAP Web Dispatcher, review SAP Security Notes 3847861, 3804938 and 3808549 in the SAP support portal and apply them. For Commerce Cloud, confirm with SAP whether any action is needed on your side. Keep HANA SQL ports off untrusted networks. If you build with the SAP Cloud SDK for JavaScript OpenAPI Generator, update it to 4.9.2 or later and only generate clients from specifications you trust.
- **[Hitachi JP1/IT Desktop Management 2](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-hitachi-jp1-itdm2-2026-1138) — Act soon / Update:** If you run JP1/IT Desktop Management 2 Manager or Operations Director, upgrade to 13-50-07 or 12-60-14. On other release lines, contact Hitachi support for the fixed version. Until then, allow only managed endpoints and admin hosts to reach these servers.
- **[unzipper (npm)](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-unzipper-59972) — Act soon / Update:** Update unzipper to the latest version (0.12.5) in your projects and lockfiles, including where it comes in as a dependency. Until then, extract untrusted ZIP files only into a dedicated folder whose name is not a prefix of other folders.
- **[Netty (Java networking library)](https://jluethe.github.io/patch-these/digests/2026-12-07/#item-netty-2026-12-security) — Act soon / Update:** Upgrade Netty to 4.2.22.Final or 4.1.142.Final in your applications, including where it arrives through frameworks or other dependencies, and rebuild. Netty 4.1 reaches end of life on July 1, 2027, so plan the move to 4.2.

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
