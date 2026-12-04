# Operations and early detection review — 3 December 2026

**Baseline:** [`231cbc1`](https://github.com/JLuethe/patch-these/commit/231cbc1c60171dcd455d4ccd20f3501517809787). **Window:** 30 November, 12:00 AM through 3 December, approximately 4:05 PM, America/Los_Angeles. December 3 is a partial day. Edition counts below describe the current records at that baseline, including later corrections and promotions; they are not reconstructions of what readers saw on each original publication date.

The project has already implemented much of the earlier improvement plan. The strongest remaining need is to measure whether collection finds original signals promptly and covers its intended windows. Successful deployment counts alone cannot answer that question.

## What is already working

The [producer instructions](https://github.com/JLuethe/patch-these/blob/231cbc1c60171dcd455d4ccd20f3501517809787/docs/daily-producer.md) specify twelve runs daily, on every even hour Pacific, with full runs at 6 AM and 10 PM. The repo already contains researcher watchlists, gap backfill, an X usage ledger, KEV cross-checking, per-item feeds, and clearly labeled unverified items. These are existing capabilities, not newly proposed changes.

The early East Coast edition is observable in the publication history: the December 2 edition was committed around [2:14 AM PT](https://github.com/JLuethe/patch-these/commit/8104f8dbd504ba2e47b5e85bf6a5d2ba0b298712), and December 3 around [2:12 AM PT](https://github.com/JLuethe/patch-these/commit/e855fd8a4f7f5ba3c4f47f6581bfa436a41cb23d). Those correspond to approximately 5:14 and 5:12 AM Eastern. Earlier collection is already delivering information before the East Coast workday. These observations do not guarantee an exact future publication time.

## Execution results and the confirmed failure

[GitHub Actions history](https://github.com/JLuethe/patch-these/actions) contains 93 runs in the review window:

| Pacific date | Successful Pages runs | Successful Discovery runs | Failed link checks |
| --- | ---: | ---: | ---: |
| November 30 | 5 | 17 | 1 |
| December 1 | 9 | 15 | 0 |
| December 2 | 19 | 11 | 0 |
| December 3, through the cutoff | 10 | 6 | 0 |
| **Total** | **43** | **49** | **1** |

Of the 49 Discovery runs, 44 used `workflow_dispatch`; only five were GitHub `schedule` events. Code changes, corrections, and feed wakes create additional Pages runs, while quiet editorial scans create none. Consequently, these numbers cannot establish a scheduled editorial success rate or validate the earlier “18 of 20” figure.

The latest [Pages job](https://github.com/JLuethe/patch-these/actions/runs/47233121883) succeeded. The latest [Discovery job](https://github.com/JLuethe/patch-these/actions/runs/47232108432), around 3:58 PM PT on December 3, logged 12 successful sources, no failures, no stale sources, 107 window items, and five wake rows. Its webhook returned HTTP 200. That confirms webhook acceptance; downstream completion needs a separate acknowledgment.

The [November 30, 11:28 PM PT link-check failure](https://github.com/JLuethe/patch-these/actions/runs/46598668236) was a workflow dependency error. Importing the shared package required `jsonschema`, but the workflow never installed `requirements.txt`. The job raised `ModuleNotFoundError` before checking links or writing its report. It did not demonstrate that any source URL was broken.

## Feed freshness is weaker than the intended cadence

The baseline [README](https://github.com/JLuethe/patch-these/blob/231cbc1c60171dcd455d4ccd20f3501517809787/README.md) describes an official-feed refresh about every 30 minutes. Observed intervals between Discovery job starts were substantially longer:

- Median interval: **96.2 minutes**.
- **31 of 48 intervals exceeded one hour**.
- Longest interval: **10 hours, 17 minutes**, from November 30 at 9:55 PM to December 1 at 8:12 AM PT.
- Four-hour gaps remained after the December 2 changes, including December 3 at 1:58–5:58 AM and 7:58–11:59 AM PT.

Eight historical pairs were dispatched within ten seconds of each other. The December 2 backup-trigger locking changes address duplicate dispatches, but reliable timing still needs attention. The feed cache's 24-hour stale threshold is too permissive for assessing a service intended to refresh twice an hour. Display intended cadence and actual freshness separately, and distinguish a delayed scheduler from a failing source endpoint.

## The November 30 backlog was recovered

Do not publish the same backlog again. [Commit `ac4e412`](https://github.com/JLuethe/patch-these/commit/ac4e412fea7f39b3631e1f070e0ccdf43ed25af0), December 2 at 12:50 AM PT, recovered isomorphic-git and nine held leads: Xen Orchestra Appliance, Tinyauth, mysql2, GLPI, Jupyter MCP Server, Arduino-ESP32, Breeze, Samba LDAP, and BitBox02. Nine of the ten were verified at recovery; Samba remained an early signal. The dated correction explicitly records the earlier failed pushes and subsequent rechecking.

The same commit added the Java SE/OpenJDK correction about Cisco products bundling affected Java to the November 25 edition. The recovery is documented in the [November 30 data](https://github.com/JLuethe/patch-these/blob/231cbc1c60171dcd455d4ccd20f3501517809787/data/2026-11-30.json) and [November 25 data](https://github.com/JLuethe/patch-these/blob/231cbc1c60171dcd455d4ccd20f3501517809787/data/2026-11-25.json).

## “Unverified” and “early” need separate measurements

The four [edition records](https://github.com/JLuethe/patch-these/tree/231cbc1c60171dcd455d4ccd20f3501517809787/data) contain:

| Edition | Total items | Verified | Unverified early signals | Early signals without a CVE |
| --- | ---: | ---: | ---: | ---: |
| November 30 | 46 | 16 | 30 | 2 |
| December 1 | 35 | 8 | 27 | 3 |
| December 2 | 45 | 15 | 30 | 4 |
| December 3 | 13 | 7 | 6 | 2 |
| **Total** | **139** | **46** | **93** | **11** |

**82 of the 93 unverified items already name a CVE.** That does not make them unhelpful: new exploitation or a patch bypass can matter long after CVE assignment. It does mean the label currently describes verification status, not demonstrated advance warning.

Capture original-post time, collector first-seen time, patch-these publication time, and primary-advisory publication time when known. Also record what is new: the flaw, exploitation, exploitability, or simply coverage of an existing advisory. Measure collection delay and publication delay separately. Claim a lead over official confirmation only when the timestamps substantiate it.

Source independence needs the same care. December 2's ARTEX item cites apparent cross-posts by `michabbb` on X and Bluesky. November 30's CodeSys item cites `offseq` on Mastodon and Bluesky. December 3's Apache Knox item cites two X posts from `vulnipulse`. Multiple URLs, platforms, quotes, and reposts can repeat one underlying claim. Treat them as independent confirmation only after checking their origin and evidence. Preserve a route for a credible single researcher to publish an unconfirmed lead; independence is a confidence measure, not a requirement that would suppress the earliest reports.

## Homepage descriptions, analytics, and operational visibility

The public homepage was accessible and already included the `patch-these.goatcounter.com/count` integration. Script presence does not establish ownership of that analytics account or demonstrate that its dashboard receives events. Account access and actual visitor counts remain unverified in this review.

The repository's About description still calls the service “Daily” and emphasizes “what to patch.” A clearer proposed description is:

> Early security signals from X, Bluesky and Mastodon, with plain-English updates throughout the day. Unconfirmed leads are labeled; remediation is checked against primary sources.

Operational social reports live in the external producer's state directory, outside this checkout. Actual X spending, query failures, incomplete windows, and no-change scan outcomes could not be verified from GitHub publication history. Export a sanitized run summary with last successful collection per platform, unresolved gaps, quota usage, and achieved feed freshness. Record quiet runs as well as publishing runs.

## Remediation in the accompanying change

The link-check workflow now installs runtime dependencies before execution. The accompanying `scripts/x_budget.py` adds atomic reservations before X calls, with a shared filesystem lock, durable writes, UTC rollover, and monotonic provider reconciliation. With the current configuration, scans stop at 740 charged calls and lookups/wakes at 800. Missing or corrupt state cannot authorize calls; initialize a missing ledger from the provider's remaining counter. Its concurrency and cap tests pass. These safeguards depend on the producer using the reservation step and a shared, persistent state directory; deployment alone cannot prove that external process has adopted them.

The collection changes preserve incomplete search windows, resumable offsets and native cursors, including watchlists. Old gaps remain visible rather than expiring silently. A first failed request retains its original starting window. Mastodon relevance search uses documented `after:` and `before:` bounds; timeline polling uses actual server IDs and retains late federated arrivals even when their source publication dates are older. Bluesky author feeds continue through short pages when a cursor exists, while stalled time-based search pages are explicitly incomplete. Full collected text and distinct source/observation timestamps are retained. The first Mastodon poll after upgrading establishes a native baseline; a deep initial history can remain incomplete and require continued backfill. These are coverage improvements for the queried endpoints, not a claim to collect the whole federation or every search-index result.

The new `lead_signals.py discover` command gives concrete security reports without a CVE a separate durable review queue. Pending and deferred leads survive replacement of the collector's candidate file. Explicit bots and reposts are excluded. Known original URLs can group repeated posts; repetition alone does not raise priority. A missing CVE identifier is not proof of a previously unknown vulnerability. Editorial review remains necessary before publication.

The homepage retains verified Act now items first and now shows original social discovery links prominently on unverified cards. Multiple links receive the conservative label “Independence unconfirmed.” The description separates scheduled checks from actual publication, and the early-signals explanation separates verification from discovery lead time. Edition search now identifies its scope and points readers to history; urgent-summary links clear filters that would hide their destinations.

The new `/feeds/early-signals.xml` offers an unverified-leads subscription. The all-item Atom and JSON feeds retain one current entry per stable finding, with the original feed identity preserved through later editions and promotion. Recorded correction times determine ordering; an unrelated item's correction or a source check-time-only change does not turn an unchanged finding into a new alert. A lead disappears from the unverified-only feed after verification, so readers who need subsequent confirmation should use the all-item feed.

## Finding original signals earlier

The existing watchlist already contains 39 X, 22 Bluesky and 23 Mastodon accounts. Expanding it indiscriminately would add work without establishing better discovery. Prioritize the following improvements by their effect on time to a useful original report:

| Improvement | Why it helps | Status |
| --- | --- | --- |
| Durable no-CVE queue | Researcher disclosures do not need a formal identifier to enter review; unresolved leads survive the next scan. | Implemented in this change. |
| Preserve every incomplete window | More pages are useful only when skipped portions remain recoverable and visible. | Implemented, within provider-visible results and bounded run budgets. |
| Follow the original researcher's thread | Author replies often contain affected versions, vendor responses, corrections or withdrawals. Keep reply filtering on broad noisy searches, but use targeted lookups for shortlisted leads. | Producer instructions reserve a small lookup allowance; not an always-on thread tracker. |
| Temporary product-and-flaw searches | For 24–72 hours, follow a specific product, suspected flaw, original author and source URL. Stop or narrow the query when resolved. | Recommended next addition. |
| Classify what is new | Distinguish a new flaw from new exploitation, a patch bypass, a new exploitability claim, or rediscovery of an existing advisory. | Recommended structured editorial fields. |
| Track underlying sources | Count original evidence, not the number of accounts or platforms repeating it. Explicit cross-links are stronger identity evidence than similar handles. | Conservative public labels and explicit-URL grouping added; full source-origin mapping remains future work. |
| Stream selected Bluesky authors | Avoid waiting for search indexing by consuming selected researchers' post events and passing them into the same queue. | Recommended pilot using Jetstream, requiring a persistent worker and cursor. |

Native [X recent search](https://docs.x.com/x-api/posts/search-recent-posts) supports up to 100 results per request. The current integration's 25-result page size and 1,000-read allowance belong to that provider, not the general X API. A direct integration therefore needs a separate cost and access assessment. [X's pagination guidance](https://docs.x.com/x-api/posts/search/integrate/paginate) also makes clear that a short or empty page can still have a continuation token. Increasing page size cannot compensate for an ignored continuation token.

[Mastodon search](https://docs.joinmastodon.org/user/network/) is bounded by the queried server's visibility and indexing. Broader federation coverage should come from a deliberate set of researcher accounts and relevant servers, with source and ingestion times retained, rather than treating one server's search as global. [Bluesky Jetstream](https://bsky.network/docs/jetstream/) provides a live JSON event stream with collection/account filtering. Pilot selected researcher DIDs first; an always-on worker and durable replay position are separate infrastructure work, not something a static GitHub Pages deployment supplies.

## Publication and audience measurements

Keep the website as the reviewable source of truth. Publish a credible unconfirmed lead with an explicit label and a link to its original source, then update the same finding when evidence changes. Per-item feeds are better suited to frequent updates than repeatedly sending the entire edition. Daily editions remain useful for people who want a morning briefing. Do not automatically post every noisy match to social accounts; first measure which leads become useful findings.

The 2 AM Pacific check already supports a roughly 5 AM Eastern first edition. Under an ideal two-hour schedule and uniformly timed arrivals, average waiting time until the next poll is about one hour; collection and editorial work add to that. Earlier morning delivery and reliable overnight coverage are separate benefits. Measure actual start/completion/publication times rather than promising a fixed delivery minute.

GoatCounter is already embedded. Its [privacy documentation](https://www.goatcounter.com/help/privacy) supports describing it as cookie-free analytics, not as processing no personal data whatsoever. Review unique visits, page views, referrers, popular editions and returning audience trends in the account dashboard. Use tagged sharing URLs to compare publication channels; add explicit feed-subscription or source-link click events only if that question matters. Feed-reader consumption is a separate measurement problem and cannot be inferred from homepage visits. Actual dashboard counts and account access were not verified here.

For the next seven days, record these separately from traffic:

- Per platform: last completed scan, failed queries, incomplete windows, oldest gap age and actual X calls.
- Per query or watchlist group: original leads reviewed, actionable leads and repetitive reports, not just posts returned.
- Per finding: original-post time, first observation, first site publication, confirmation time and the primary advisory's time when known.
- Per lead: pending, deferred, verified, dismissed or withdrawn, with a review note.
- Per feed wake: dispatch accepted, producer started, producer completed and publication outcome, including no-change outcomes.

A future hourly experiment could alternate a full scan capped at 55 calls with a focused watchlist pass capped at five: **12 × 55 + 12 × 5 = 720 calls daily**, before exceptional lookups. That is a proposal, not a deployed schedule. First establish reliable run telemetry, then judge the experiment by useful original discoveries and detection delay rather than post volume.
