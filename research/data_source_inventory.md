# Data Source Inventory — Gate 000 (pre-audit)

Last updated: 2026-12-03. Status legend: `LOCATED` (URL found, content not yet audited), `PENDING` (search/audit queued — web tool budget exhausted this session), `UNKNOWN`. Full source evidence in source_register.csv. The audit itself (universe/survivorship, price integrity, corporate actions, floorsheet, costs) is **Gate 002** scope; this file only inventories candidates and feasibility signals.

## Official (primary) sources

| Source | URL | Coverage | Status | Notes |
| --- | --- | --- | --- | --- |
| NEPSE official site | https://www.nepalstock.com | Notices, listed companies, market data, floorsheet, trading calendar | `PENDING` | Fetch attempted this session, blocked by web-tool budget. Must map JSON endpoints (market status, floorsheet, OHLC, notices) at Gate 002. |
| SEBON official site | https://www.sebon.gov.np | Directives, regulations, IPO application lists, white paper | `LOCATED` | IPO application list FY 2083/84 PDF found [A34]; investor handbook PDF found [A33]; PDF contents not yet retrieved (Gate 002). |
| CDSC (CDS & Clearing) | https://www.cdsc.com.np | Bylaws (close-out, EDIS), settlement, demat | `PENDING` | Needed for: close-out penalty % (C-07), EDIS deadline confirmation, corporate-action record dates. |
| Nepal Rastra Bank (NRB) | https://www.nrb.org.np | Macro: rates, liquidity, remittance, CPI | `PENDING` | Required for macro regime features (Gate 004). Endpoint/rate-limit mapping queued. |
| IRD / MoF / Nepal Gazette | https://ird.gov.np, https://mof.gov.np, https://nepalrajpatra.gov.np | Finance Act 2083 text, CGT schedule, gazette notices | `PENDING` | Required to primary-confirm C-01 (CGT windows) and the 22 Sep 2026 gazette. |

## Market data platforms (secondary)

| Source | URL | Coverage | Status | Notes |
| --- | --- | --- | --- | --- |
| NepseAlpha | https://nepsealpha.com | Market data, posts, adjusted-price export (claimed) | `LOCATED` | Post 8340 reachable via search [A20]; direct fetch failed this session. Adjusted-price export + rate limits to be audited Gate 002. |
| ShareSansar | https://www.sharesansar.com | News, listing reports, corporate actions, IPO | `LOCATED` | Used as evidence source multiple times [A03, A14, B21]; data endpoints not yet audited. |
| MeroLagani | https://www.merolagani.com | News, corporate actions, market data | `LOCATED` | Not yet accessed this session; audit queued. |
| nepsedata.com | https://nepsedata.com | Market data/education | `LOCATED` | [A06]. Audit queued. |
| NepseIQ | https://nepseiq.com | Market data/education | `LOCATED` | [A05]. Audit queued. |
| Practitioner guides | stockyatra.com, nepsense.com, risepaisa.com, stockeducation.nepsetrading.com, calenote.app, icenepal.com | Rules/costs explainers | `LOCATED` | Heavily used this pass (see register); not bulk-data sources. |

## Unofficial APIs / libraries — `PENDING` (verification queries prepared)

- **NepseUnofficialApi** (GitHub) — queued search: repo, owner, maintenance status, endpoints, disclaimers, rate limits, terms.
- **NepseAPI-Unofficial** (GitHub) — same.
- Both are candidates for the reference/data layer only; must be audited for: data provenance (are they scraping nepalstock.com?), terms-of-use, floorsheet depth, corporate-action adjustment method, survivorship handling, before any engine dependency (Gate 002).

## Known data risks (from this pass)
1. **Floorsheet depth:** NEPSE's official floorsheet is published but historical depth/retention is unverified. Broker-number granularity (needed for flow analysis) exists in floorsheet records [A25/A06 context] — audit at Gate 002.
2. **Survivorship:** delisted/merged companies (e.g., past mergers of finance companies) — no official delisting dataset confirmed yet; ShareSansar/MeroLagani news + NEPSE notices are candidate sources. Audit at Gate 002. Mergers/delistings are active in this market [search pass surfaced merger coverage].
3. **Corporate actions:** bonus/right/dividend adjustments exist (calculators in wide use [A31]) but the canonical adjustment formula and ex-date rule are `UNKNOWN` (A.10) — Gate 002 blocker for the reference layer.
4. **No official trading API** [A16]: TMS has no public API; all data comes from web endpoints/scrapers — legality/ToS review is a Gate 002 item (safety/compliance).
5. **Regulatory churn:** Apr 2026 week/band/CB changes + 2026 tax changes mean any historical dataset must carry regime metadata (see regulatory_timeline.md).
6. **IPO calendars:** SEBON application lists [A34] + news (ShareSansar) are candidate primary/split sources; lock-in calendar data `UNKNOWN` (A.9).

## Feasibility verdict (pre-audit)
Enough official + secondary sources are locatable to make the Gate 002 data audit feasible, but **no data pipeline may be built** until the audit (survivorship, adjustment method, floorsheet depth, ToS) passes. No data source is approved for engine use at this time.
