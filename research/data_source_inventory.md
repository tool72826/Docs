# Data Source Inventory — Gate 000 (pre-audit)

Last updated: 2026-12-17 (GREEN-SUITE ORDER 1 six-file count sync: the register landed as 198 = 60 + 29 + 51 + 20 + 12 + 26 at R4 (architect RULING 16) — part 5 source_register_part5.csv (A77-A88, 12 rows) and part 6 source_register_part6.csv (A89-A114, 26 rows) each published ONCE COMPLETE; the intro citation updated to the six-part form. The stale four-file-split declaration this line carried (the R4 ORDER 6 count-sync miss the AUDIT-CI suite caught as disclosed finding 1) is corrected here at the root per the architect's GREEN-SUITE ORDER 1; the R3.5e narrative is preserved below as history. Prior: 2026-12-12 R3.5e four-file-split count sync: the register landed as 160 = 60 + 29 + 20 + 51 per architect RULING 13 (the Blocker #7 remedy) — part 4 source_register_part4.csv (NEW: A67-A76 + B24-B33, incl. the A76 fourth-amendment news-CDN-mirror row, SOURCE_CONFIRMED) published COMPLETE FIRST, part 2 trimmed to A38-A66 SECOND; the intro citation updated to the four-part form. The R3.5d count sync (register 159 -> 160 after the A76 insertion) was held by the Blocker #7 transport failure and lands here. Prior: R3.5c-tail2 recovery count sync: register 155 -> 159 = 60 + 48 + 51 after the A72-A75 RULING 9 insertions. R3.5c-tail: register citation updated to the three-file split — part 1 source_register.csv 60 rows, part 2 source_register_part2.csv 48 rows, NEW part 3 source_register_part3.csv 51 rows, total 159 = 60 + 48 + 51; known-data-risk #3 reworded per architect RULING 8. Prior: R3.4c1 2026-12-06 intro citation; R3.2 viking303 D15/D16 sections and R3.1 ShareHub [D14] section, both 2026-12-04; verification pass 2026-12-03 10:36–10:45 UTC). Status legend: `LOCATED` (URL found, content not yet audited), `VERIFIED` (page/repo directly read this pass — content claims confirmed), `PENDING` (fetch/audit queued — Gate 002), `UNKNOWN`. Full source evidence in the six-part register: source_register.csv (part 1 of 6: A01-A37 + B01-B23, 60 rows), source_register_part2.csv (part 2 of 6: A38-A66, 29 rows), source_register_part3.csv (part 3 of 6: D01-D17 + L01-L34, 51 rows), source_register_part4.csv (part 4 of 6: A67-A76 + B24-B33, 20 rows), source_register_part5.csv (part 5 of 6: A77-A88, 12 rows) and source_register_part6.csv (part 6 of 6: A89-A114, 26 rows); 198 data rows = 60 + 29 + 51 + 20 + 12 + 26. The audit itself (universe/survivorship, price integrity, corporate actions, floorsheet, costs) is **Gate 002** scope; this file only inventories candidates and feasibility signals.)

## Official (primary) sources

| Source | URL | Coverage | Status | Notes |
| --- | --- | --- | --- | --- |
| NEPSE official site | https://www.nepalstock.com | Notices, listed companies, market data, floorsheet, trading calendar | `VERIFIED` (endpoints) | Notice-file endpoints directly addressable: `nepalstock.com/api/nots/application/fetchFiles?encryptedId=...` (3 scanned notices surfaced: 2026-07-12, 2026-09-13, 2026-11-27) [A56]. Notice content is scanned (OCR needed). JSON endpoint mapping at Gate 002. **NEPSE also operates an official paid, application-based DATA API** (30-day application windows reported) [D11] — separate from the (non-existent) trading API. |
| SEBON official site | https://www.sebon.gov.np | Directives, regulations, IPO application lists, white paper, hosted research | `VERIFIED` (files) | Investor-handbook PDF reachable; group-classification content surfaced (Group 'G' = listed <2 years) [A55, A33]; **Securities Listing and Trading Rules PDF located** (listing-suspension conditions) [A57]; a weak-form-efficiency study is hosted on sebon.gov.np [L09]. |
| CDSC (CDS & Clearing) | https://www.cdsc.com.np | Bylaws (close-out, EDIS), settlement, demat | `LOCATED` | Close-out 20% penalty now multi-source corroborated [A24, A50, A51, A52, A53; C-07 RESOLVED at secondary level]; CDSC bylaw primary text still queued for Gate 002. 2026 legal analysis of lock-in/flagging mechanics [A54]. |
| Nepal Rastra Bank (NRB) | https://www.nrb.org.np | Macro: rates, liquidity, remittance, CPI, forex | `VERIFIED` (endpoints) | **Official FOREX API v1: base `https://www.nrb.org.np/api/forex/v1/`, GET /rates** [D05]. Monthly statistics archive (current: 2083-06 / Mid Oct 2026, pdf 3.83 MB + xlsx) [D06]. NRB Research Dept hosts NEPSE ARIMA/GARCH study [L16] and calendar-anomaly study [L17]. |
| IRD / MoF / Nepal Gazette | https://ird.gov.np, https://mof.gov.np, https://nepalrajpatra.gov.np | Finance Act 2083 text, CGT schedule, gazette notices | `LOCATED` | **IRD FY 2083/84 rate page for natural persons located** (dated 22 Shrawan 2083; PDF viewer — content retrieval queued) [B25]. Gazette publication of the 50% CGT exemption corroborated [B28, B29]; exact gazette date (Asoj 5 vs Bhadra 31) open. |

## Market data platforms (secondary)

| Source | URL | Coverage | Status | Notes |
| --- | --- | --- | --- | --- |
| NepseAlpha | https://nepsealpha.com | Market data, posts, adjusted-price export (claimed) | `LOCATED` | Post 8340 reachable via search [A20]; direct fetch failed this session. Adjusted-price export + rate limits to be audited Gate 002. |
| ShareSansar | https://www.sharesansar.com | News, listing reports, corporate actions, IPO | `LOCATED` | Used as evidence source multiple times [A03, A14, B21]; data endpoints not yet audited. |
| MeroLagani | https://www.merolagani.com | News, corporate actions, market data | `LOCATED` | Not yet accessed this session; audit queued. |
| nepsedata.com | https://nepsedata.com | Market data/education | `LOCATED` | [A06]. Audit queued. |
| NepseIQ | https://nepseiq.com | Market data/education | `LOCATED` | [A05]. Audit queued. |
| Practitioner guides | stockyatra.com, nepsense.com, risepaisa.com, stockeducation.nepsetrading.com, calenote.app, icenepal.com | Rules/costs explainers | `LOCATED` | Heavily used this pass (see register); not bulk-data sources. |

## Unofficial APIs / libraries — verified this pass (previously PENDING)

- **NepseAPI-Unofficial** (github.com/surajrimal07/NepseAPI-Unofficial) — `VERIFIED` [D01]: REST + WebSocket + a Model Context Protocol (MCP) server with 20+ tools; MIT license; 67★ / 32 forks / 302 commits; automated stock-map update as recently as 2026-11-25 (actively maintained); site nepseapi.surajrimal.dev; no API key. **ToS note: "Strictly for educational and non-commercial use"** — Gate 002 must clear licensing before any engine dependency; MCP server is relevant to the LLM-features layer (no auto-trading).
- **NEPSE-API** (github.com/DiwasKhatri07/NEPSE-API-) — `LOCATED` [D02]: comprehensive unofficial Python API.
- **api-nepse** (PyPI) — `LOCATED` [D04]: unofficial NEPSE API package.
- **meroalpha** (github.com/wheregmis/meroalpha) — `LOCATED` [D13]: open-source NEPSE app; data-provenance discussion in issue #8.
- **zeutonx/NEPSE-Data** (github.com/zeutonx/NEPSE-Data + Kaggle `zeuton/nepse-stock-market-data`) — `VERIFIED` [D03]: daily data — **price history for 655 companies, indices since 1997, NRB forex, dividends and corporate actions; scraped from ShareSansar, updated daily.** Key survivorship-audit artifact: 655 historical companies vs **≈362 currently listed symbols** [D09] → ~290 delisted/merged names — the central Gate 002 survivorship question.
- All are candidates for the reference/data layer only; must be audited for provenance, ToS, floorsheet depth, corporate-action adjustment method and survivorship handling before any engine dependency (Gate 002).

## Floorsheet sources — verified this pass
- **NepseAlpha floorsheet-history** (nepsealpha.com/floorsheet-history) — `VERIFIED` [D07]: historical floorsheet by **stock + broker combination**.
- **MeroLagani brokerwise floorsheet** (services.merolagani.com/BrokerFloorsheet.aspx?code=) — `VERIFIED` [D08].
- **NepView** (nepview.com/floorsheet) — `LOCATED` [D09]: aggregator; session 2026-12-02 = 42,086 trades / 362 symbols / 1.25M shares — universe-size datapoint.
- **NepseUncle** (nepseuncle.com) — `LOCATED` [D10]: floorsheet price history with broker numbers.
- NEPSE official floorsheet: depth/retention still `PENDING` (Gate 002).

## Licensed commercial providers — located
- **Source Code** (sourcecode.com.np) — `LOCATED` [D12]: "officially licensed NEPSE Live Data Provider" (real-time market data, company financials, corporate actions APIs) — a licensing-compliant alternative to unofficial APIs; pricing/ToS audit at Gate 002.

## ShareHub (D14) — unauthenticated API suite; role: primary daily SPINE

- **Status:** `LOCATED` — audit `PENDING` Gate 002. Registered 2026-12-04 from the USER endpoint inventory file dated 2026-06-30 (source_type: `user_provided_inventory`); the API itself has not been fetched by GLM yet.
- **Auth:** none.
- **Role (architect-assigned):** primary daily price SPINE.
- **Bases:** `https://live.nepsesharehub.com/v1` (alias `https://sharehubnepal.com/live/api/v1`); `https://sharehubnepal.com/live/api/v2`; `https://sharehubnepal.com/data/api/v1`; `https://sharehubnepal.com/account/api/v1`.
- **Endpoints:** `/daily-graph/candle-chart/history`; `/price-history/graph/candle/{symbol}?time=1W|1M|3M|6M|1Y|5Y|ALL`; `/floorsheet/bulk-transactions`; `/dividend`; `/security/mini-screener`; `/fundamental/values/{symbol}`; `/nepselive/market-status`; `/nepselive/home-page-data`; `/announcement`; `/khula-manch/post`; `/sector/instruments`; `/candle-chart/list`.
- **MANDATORY CAVEATS (bind the Gate 002 audit and any future pipeline):**
  1. `isAdjust` NON-FUNCTIONAL -> prices UNADJUSTED.
  2. `time=ALL` returns MONTHLY bars (stocks to 2012, index to 1997); `time=5Y` is max DAILY (~1156 bars).
  3. Stock intraday time = unix MILLISECONDS; index ticks = unix SECONDS.
  4. Mini-screener = 918 securities incl. promoter -> snapshot daily as point-in-time, never overwrite.

## viking303 (D15, D16) — floorsheet BACKFILL + ongoing DAILY scrape

- **Status:** `SOURCE_CONFIRMED` — both pages directly read 2026-12-04 (Kaggle dataset page; GitHub repo page + README). The `SOURCE_CONFIRMED` tag is formally defined in R3.3; applied here by architect instruction to avoid rework.
- **D15 — Kaggle `viking303/nepse-historical-floorsheet`** (https://www.kaggle.com/datasets/viking303/nepse-historical-floorsheet): title "NEPSE Historical Floorsheet", subtitle "Complete historical data 2014/05/05-2026", 5.74 GB, 2678 files, LICENSE CC0, updated 7 months before 2026-12-04 (Prasanna Guragain). **Role (architect-assigned): historical floorsheet BACKFILL** — "This dataset contains the complete historical floorsheet data of the Nepal Stock Exchange (NEPSE) from 2014/05/05 to 2026/04/21." Layout per R3.2 checklist (verify at Gate 002): daily CSVs by year `YYYY_MM_DD_floorsheet.csv`; columns `#, Transact. No., Symbol, Buyer, Seller, Quantity, Rate, Amount, Page, Date`; broker numbers 1-101.
- **D16 — GitHub `viking303/nepse-data`** (https://github.com/viking303/nepse-data): README — "Automated daily scrape of Nepal Stock Exchange (NEPSE) data from merolagani.com. Updated every weekday at 3:15 PM NPT via GitHub Actions." 175 commits; no About description/topics; **no license shown on the repo page** (unlike D15's CC0) — license audit at Gate 002. **Role (architect-assigned): ongoing DAILY floorsheet + prices.** Layout per R3.2 checklist (verify at Gate 002): `daily_price_data/data_YYYY-MM-DD_todays_price.csv`, `nepse_daily_floorsheet/floorsheet_YYYY-MM-DD.csv`, `last_updated.txt`. D16 continues where D15 ends (2026-04-21) — seam/overlap check at Gate 002.
- **MANDATORY CAVEATS (bind the Gate 002 audit and any future pipeline):**
  1. Price schema CHANGED 2026-07-23 — D16 README documents it verbatim: "The source site changed its table layout partway through, so the column set differs by date range" — "Schema A — up to 2026-07-22" (`Date,#,Symbol,LTP,%Change,High,Low,Open,Qty,Turnover`) vs "Schema B — from 2026-07-23 onward" (adds `Conf,Close,VWAP,Prev Close,Trans,Diff,Range,120/180-day MA,52wk H/L`). Loaders must handle BOTH; D15 floorsheet ends 2026-04-21 (pre-switch).
  2. Kaggle floorsheet has NO time-of-day (daily grain only) — intraday timing is available from ShareHub (D14) / NEPSE official only.
  3. Dedup key OPEN (Gate 002 verification item, unresolved by architect order): VERIFY whether Kaggle floorsheet `Transact. No.` == NEPSE/ShareHub `contractId` — do NOT assume equality; else define a composite key.
  4. merolagani.com provenance for BOTH D15 and D16 — single-upstream concentration; floorsheet completeness audit vs official NEPSE floorsheet at Gate 002.

## Known data risks (updated 2026-12-11)
1. **Floorsheet depth:** NEPSE's official floorsheet depth/retention unverified, but broker-number granularity is confirmed available across four independent sources (NepseAlpha, MeroLagani, NepView, NepseUncle) [D07–D10]. Audit at Gate 002.
2. **Survivorship — now quantified as an audit target:** zeutonx/NEPSE-Data covers 655 historical companies [D03] vs ≈362 currently listed [D09] → ~290 delisted/merged names; no official delisting dataset confirmed yet; ShareSansar/MeroLagani news + NEPSE notices are candidate sources. **The Kaggle dataset's universe list vs the current listed list is the Gate 002 survivorship audit's first artifact.**
3. **Corporate actions:** bonus/right/dividend data exist in the zeutonx dataset [D03] and adjustment calculators are in wide use [A31], but the **canonical adjustment formula and ex-date rule remain `UNKNOWN` (A.10)** — per architect RULING 8 (R3.5c-tail, 2026-12-11) Gate 002 resolves this EMPIRICAL DETERMINATION FIRST: from unadjusted prices (D14) plus the bonus/rights/cash ledger vs reference-price behaviour on ex-dates (cash-only NO-adjustment vs the theoretical -cash form = the BUILD-CRITICAL first-class question; bonus-only ~1+B; rights-only incl. sub = Rs 100; combined divisor; ex-date timing), with the operational circular as corroboration only — a scheduled testable item, not an indefinite blocker (adjustment authority PRIMARY_CONFIRMED at A67 bylaw rule 12(6); issuer record-date duties at A68).
4. **No official trading API** [A16] — refined: an official **paid DATA API exists** [D11] with application windows; all unofficial data comes from web endpoints/scrapers — legality/ToS review (incl. NepseAPI-Unofficial's educational-use clause [D01]) is a Gate 002 item.
5. **Regulatory churn:** Apr 2026 week/band/CB changes + 2024/2026 tax/commission changes mean any historical dataset must carry regime metadata (see regulatory_timeline.md; commission regime switch at 2024-05-14 now included).
6. **IPO calendars:** SEBON application lists [A34] + news (ShareSansar) are candidate primary/split sources; lock-in framework corroborated [A27, A28, A54] but durations by category still `UNKNOWN` (A.9).

## Feasibility verdict (pre-audit)
Enough official + secondary sources are locatable to make the Gate 002 data audit feasible, but **no data pipeline may be built** until the audit (survivorship, adjustment method, floorsheet depth, ToS) passes. No data source is approved for engine use at this time.
