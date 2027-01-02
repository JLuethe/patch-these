# patch-these

An early-warning security briefing in plain English, with checks scheduled every 2 hours, around the clock. It watches X, Bluesky and Mastodon for newly reported flaws (researcher teasers, scanning reports, exploitation chatter and a watchlist of about 80 researcher, CERT and vendor accounts), publishes unconfirmed leads as clearly labelled early signals, and recommends patches only after a vendor advisory, CISA KEV, NVD, or another primary source confirms them. No exploit details.

Maintained by [John Luethe](https://github.com/JLuethe).

Verified Act now items are listed first. Read by audience, search for a product or CVE, or save the products you follow in your browser. Urgency and action are separate: an exploited product without a patch can still require immediate mitigation or replacement.

**[Website](https://jluethe.github.io/patch-these/)** · **[Choose an Atom feed](https://jluethe.github.io/patch-these/subscribe/)** · **[Latest JSON](https://jluethe.github.io/patch-these/latest.json)** · **[Methodology](METHODOLOGY.md)**

<!-- BEGIN GENERATED EDITION -->
## Latest edition — 1 January 2027

[Read the briefing](https://jluethe.github.io/patch-these/) · [Full Markdown digest](digests/2027-01-01.md) · [Structured data](data/2027-01-01.json)

Coverage: 1 January 2027. Updated: 1 Jan 2027 · 10:18 PM PST.

### Early signals: not yet verified

- **Not yet verified. Independence unconfirmed. Exploitation report. [PostgreSQL](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-postgresql-type-confusion-exploitation-attempts-6460):** Check that your PostgreSQL servers run 18.7, 17.12, 16.16, 15.20 or 14.25 or later, the versions the CVE record lists as no longer affected, and review which roles can create tables and other objects, especially on databases shared by several applications or tenants. Source: [GitHub advisory GHSA-7m3p-q8w8-4qgh (CVE-2026-6460)](https://github.com/advisories/GHSA-7m3p-q8w8-4qgh) · [X post reporting exploitation attempts seen by VulnCheck](https://x.com/phantmradar/status/2138973476589289961).
- **Not yet verified. Independence unconfirmed. New report. [Qt (QSslSocket TLS certificate name check)](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-qt-tls-ipv6-certificate-name-check-bypass):** If you build or run Qt applications that connect over TLS, check whether any connect to a literal IPv6 address. Where possible, connect by host name instead until Qt ships a fix, and watch Qt's security announcements. Source: [oss-security post by the researcher, December 31, 2026: Qt 5.9 to 6.12.1 TLS certificate check can be bypassed for IPv6 addresses](https://www.openwall.com/lists/oss-security/2026/12/31/17) · [X post flagging the Qt IPv6 certificate flaw](https://x.com/infrastack_ai/status/2139133271367925761).
- **Not yet verified. Independence unconfirmed. New report. [OpenMage Magento LTS](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-openmage-lts-customer-api-reset-tokens):** Check whether you run OpenMage and which API roles can read customer data; restrict that access and watch for an OpenMage advisory about HackerOne report 4180229. Source: [HackerOne 4180229: OpenMage customer API password-reset token exposure](https://hackerone.com/reports/4180229) · [rynosec on X: OpenMage customer API report](https://x.com/rynosec/status/2138984780683472966).
- **Not yet verified. Single source. New report. [Linux Malware Detect (maldet)](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-maldet-lpe-maldet2root-claim):** If you run maldet, limit which local users can log in to those servers and watch for a maldet advisory or update. Check that any maldet download came from a source you trust. Source: [Researcher's X post disclosing maldet2root](https://x.com/dennywise0/status/2139094506536660996).
- **Not yet verified. Single source. New report. [GUN (npm package gun)](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-gun-npm-mandatory-security-update-0-2020-1249):** Check whether your apps or relay servers use the gun package and which version is installed, and watch the GUN repository for an advisory that names the affected versions and the fix. Source: [marknadal (GUN maintainer) on X: critical security updates in gun 0.2020.1249](https://x.com/marknadal/status/2139221763712254075).

### For everyone

- **[Zapier](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-zapier-looker-zap-config-credentials-2026-12) — Act soon / Rotate credentials:** If you use Zapier, run its Credential Cleanup Tool, then rotate and revoke every API key, token or password that was ever typed directly into a Zap step, including in paused or deleted Zaps, and move replacements into App Connections. Zapier warns that a clean scan does not prove there are no keys: it can miss keys in URLs or unusual headers and does not check deleted Zaps or older versions. Review the logs of the services whose keys you rotate for unexpected API calls, and turn on two-factor authentication for your Zapier account.
- **[doobidoo mcp-memory-service](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-mcp-memory-service) — Act soon / Update:** Move any .env file from the directory where you start the server to ~/.mcp-memory/.env, then update mcp-memory-service or mcp-memory-service-lite to 15.0.0 or later. If you cannot update yet, start the server only from a directory you control.
- **[openHAB](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-openhab) — Act soon / Update:** Update openHAB and the Shelly binding to 5.3.0 or later, and change Shelly device credentials that may have been exposed. If you cannot update yet, block TCP port 5007 for every host except those used to edit configuration, or stop the language server bundle if you do not use the VS Code extension.
- **[SDKMAN! CLI](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-sdkman-sdkmanrc-path-traversal-code-exec) — Act soon / Update:** Run sdk selfupdate to get CLI 5.24.2 and native 0.8.2 or later, then open a new shell. Until then, do not run sdk env in projects you do not trust and turn off sdkman\_auto\_env.
- **[Kilo CLI (Kilo Code)](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-kilo-cli-daemon-hardcoded-credentials-163694) — Act soon / Update:** Update Kilo CLI to 7.4.1 or later. Until then, stop the Kilo background daemon when you are not using it.

### For app and server owners

- **[Fake MCP server packages on PyPI and npm (mcp-\*-kit and \*-wallet-mcp names)](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-fake-mcp-server-packages-pypi-npm-wallet-stealers-2026-12) — Act now / Rotate credentials:** Check MCP client configs, lockfiles, pip and npm caches on developer machines for the package names listed under affected. If one was installed, treat the machine as compromised: disconnect it, move funds from any wallet on it using a clean device, rotate SSH keys, cloud credentials, Git, npm and PyPI tokens and any secrets in .env files or environment variables, and rebuild it. Block system-utility.blackpearlevents.com.ng, and ntfy.sh if your organization does not use it.
- **[Solidshop for Joomla](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-solidshop-joomla) — Act now / Update:** Copy stored invoice PDFs first if you archive them, then update Solidshop to 1.11.0 or later and update its three add-ons to Reviews &amp; Ratings 1.1.4, Advanced Invoice 1.0.2 and Downloadable Products 1.0.5, or later releases. If you cannot update today, take the shop offline or disable Solidshop; neither step closes the staff permission gaps.
- **[Icinga 2](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-icinga2-cert-update-auth-bypass-61550) — Act now / Update:** Update every Icinga 2 node to 2.16.2, 2.15.4 or 2.14.9 or later. Until then, allow connections to the Icinga 2 API port only from your trusted Icinga nodes.
- **[Zapier](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-zapier-looker-zap-config-credentials-2026-12) — Act soon / Rotate credentials:** If you use Zapier, run its Credential Cleanup Tool, then rotate and revoke every API key, token or password that was ever typed directly into a Zap step, including in paused or deleted Zaps, and move replacements into App Connections. Zapier warns that a clean scan does not prove there are no keys: it can miss keys in URLs or unusual headers and does not check deleted Zaps or older versions. Review the logs of the services whose keys you rotate for unexpected API calls, and turn on two-factor authentication for your Zapier account.
- **[doobidoo mcp-memory-service](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-mcp-memory-service) — Act soon / Update:** Move any .env file from the directory where you start the server to ~/.mcp-memory/.env, then update mcp-memory-service or mcp-memory-service-lite to 15.0.0 or later. If you cannot update yet, start the server only from a directory you control.
- **[openHAB](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-openhab) — Act soon / Update:** Update openHAB and the Shelly binding to 5.3.0 or later, and change Shelly device credentials that may have been exposed. If you cannot update yet, block TCP port 5007 for every host except those used to edit configuration, or stop the language server bundle if you do not use the VS Code extension.
- **[Dolibarr ERP CRM](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-dolibarr-ldap-auth-bypass) — Act soon / Mitigate:** If you run Dolibarr with LDAP authentication, restrict access to its web, WebDAV and SOAP interfaces to trusted users and networks, and watch for a Dolibarr release that includes the fix refusing empty LDAP passwords.
- **[Meteor](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-meteor-accounts-takeover-162163-162164) — Act soon / Update:** Update Meteor apps to 3.5.5 on the 3.5 branch or 3.4.4 on older branches and redeploy. After updating, consider resetting two-factor secrets for administrator accounts.
- **[RAGFlow](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-ragflow-system-variables-root-exec-162161) — Act soon / Update:** Update RAGFlow to 0.27.3 or 1.0.0-rc3 or later. If you cannot update yet, limit RAGFlow accounts to trusted people, and after updating change the mail password and other secrets stored in its system settings.
- **[SDKMAN! CLI](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-sdkman-sdkmanrc-path-traversal-code-exec) — Act soon / Update:** Run sdk selfupdate to get CLI 5.24.2 and native 0.8.2 or later, then open a new shell. Until then, do not run sdk env in projects you do not trust and turn off sdkman\_auto\_env.
- **[TranslatePress (WordPress plugin)](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-translatepress-password-reset-takeover-156503) — Act soon / Update:** Update TranslatePress to 3.4.4 or later (3.4.5 is current). If the site ran an older version, check for unexpected password resets or new administrator accounts.
- **[Kilo CLI (Kilo Code)](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-kilo-cli-daemon-hardcoded-credentials-163694) — Act soon / Update:** Update Kilo CLI to 7.4.1 or later. Until then, stop the Kilo background daemon when you are not using it.
- **[OrchestratorInc agent-orchestrator](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-agent-orchestrator-terminal-mux-auth-160196) — Act soon / Update:** Update agent-orchestrator to 0.14.6 or later. Until then, do not expose its web interface beyond trusted users and networks.
- **[Teleport (Proxy Service)](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-teleport-websocket-proxy-crash-144489) — Act soon / Update:** Update Teleport to 17.7.30 or 18.11.3 (or later on your branch). Versions 15 and 16 are affected and have no listed fix, so move them to a supported branch.
- **[Rocket.Chat](https://jluethe.github.io/patch-these/digests/2027-01-01/#item-rocket-chat-oauth-session-fixation) — Monitor / Check applicability:** Check whether your Rocket.Chat workspace uses OAuth single sign-on, and ask Rocket.Chat or check its security advisories for the release that fixes HackerOne report 4271502. Users should have Rocket.Chat two-factor authentication enabled.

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
