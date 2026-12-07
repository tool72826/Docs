# Verified Facts — Gate 000 Research Pass

Last updated: 2026-12-07 (R3.4c2 register-citation + last-updated refresh; R3.4c1 LOCATED formalised as the 9th taxonomy status; prior passes: R3.3 tag audit 2026-12-04; research session 2026-12-03 03:46–05:10 UTC; verification pass 10:36–10:45 UTC / 16:21–16:30 NPT — rows A38–A57, B24–B32, D01–D13, L01–L34)
Tags (R3.3 taxonomy — exactly ONE status per row): `PRIMARY_CONFIRMED` (official NEPSE/SEBON/IRD/MoF/NRB/CDSC text, actually fetched and quoted verbatim; regulatory authority only) | `SOURCE_CONFIRMED` (first-party page — code repo, commercial platform, academic paper, broker rate card — directly read and quoted; authoritative ONLY for its own content, never for a regulatory fact) | `SECONDARY_VERIFIED` (claim corroborated by 2+ independent non-authority sources) | `SECONDARY` (single credible non-authority source) | `PRIMARY_PENDING` (official source located, content not yet retrieved) | `CONFLICTED` (sources disagree — see conflicts.md) | `UNKNOWN` (not established) | `LOCATED` (source registered (URL or user-provided inventory known), content NOT yet fetched or audited by GLM; the non-authority counterpart to PRIMARY_PENDING) | `ASSUMPTION` (proposed, awaiting Architect approval)
Every fact cites source IDs from [source_register.csv](../source_register.csv) and [source_register_part2.csv](../source_register_part2.csv). Quotes in the register are verbatim from the cited pages as accessed on the access date.

Register status counts (R3.3 tag audit, 2026-12-04 — computed by parsing [source_register.csv](../source_register.csv) and [source_register_part2.csv](../source_register_part2.csv) at this update):

| Status | Part 1 | Part 2 | Total |
| --- | --- | --- | --- |
| PRIMARY_CONFIRMED | 0 | 2 | 2 |
| SOURCE_CONFIRMED | 0 | 25 | 25 |
| SECONDARY_VERIFIED | 28 | 6 | 34 |
| SECONDARY | 21 | 44 | 65 |
| PRIMARY_PENDING | 3 | 1 | 4 |
| CONFLICTED | 5 | 0 | 5 |
| UNKNOWN | 3 | 0 | 3 |
| LOCATED | 0 | 1 | 1 |
| **Total data rows** | **60** | **79** | **139** |

`ASSUMPTION`: 0 rows in both parts (tag defined in the taxonomy, not yet used).

R3.3 re-tags (23 rows, all in part 2): D01, D03, D07, D08, L04, L05, L06, L09, L13, L16, L17, L18, L19, L21, L22, L23, L24, L25, L26, L27, L28, L29, L31 — `PRIMARY_CONFIRMED` -> `SOURCE_CONFIRMED` (directly-read first-party repo / platform / paper pages, authoritative for their own content only). D05, D06 remain `PRIMARY_CONFIRMED` (official NRB pages actually fetched and quoted; data-source facts, not regulatory facts). Part 1 contains no `PRIMARY_CONFIRMED` rows.

ZERO build-critical regulatory facts are PRIMARY_CONFIRMED: trading week, price band, circuit breakers, CGT, commission and close-out penalty all remain SECONDARY_VERIFIED pending official texts.

## A. NEPSE trading rules

### A.1 Trading week and hours — `SECONDARY_VERIFIED`
- Effective 6 April 2026 (Cabinet decision 5 April 2026): trading week is **Monday–Friday**; Saturday and Sunday are non-trading days. Prior regime: Sunday–Thursday 11:00–15:00. [A01, A02]
- Sessions (since April 2026): **pre-open 10:30–11:00** (order entry/change 10:30–10:45; pre-open price band ±5%; opening price set by matching) and **continuous trading 11:00–15:00** (price-time priority). [A02, A03]
- The "9:00–17:00" figures seen in some April 2026 coverage are **government office hours, not trading hours**. [A02]
- Corroborated by a broker-portal notice archive: "NEPSE to opens Monday-Friday as per New Government Timing" (posted 2026-04-07). [A49]
- **Engine implication:** the calendar module needs a regime switch at 2026-04-06 (week definition), with public-holiday calendar from NEPSE notices. Pre-Apr-2026 historical backtests must use the Sunday–Thursday week.
- **Condition:** primary NEPSE notice not yet fetched (web tool budget); required before Gate 001 sign-off of the calendar module.

### A.2 Daily price band — `SECONDARY_VERIFIED`
- Since **20 April 2026**: per-stock daily price band is **±15% of previous close** (upper/lower circuit). Before that date: **±10%**. Orders outside the band are not accepted. [A02, A04, A05, A06, A08]
- Pre-open session band for IPO/newly listed instruments: ±5% around the opening-price determination [A02].
- **Engine implication:** band regime switch at 2026-04-20; backtester must apply dated bands (10% before, 15% after) and reject modelled fills outside the band.

### A.3 Index circuit breakers — `SECONDARY_VERIFIED` (both regimes; C-03 RESOLVED)
- Since **20 April 2026**: (1) NEPSE index ±5% **within the first two hours** of trading → **15-minute market-wide halt**; (2) index ±8% **at any time** → **market closed for the rest of the day**. [A02, A07, A08, A09; re-corroborated A42 dated 2026-04-20, A43, A44]
- **Pre-2026-04-20 regime (C-03 RESOLVED 2026-12-03): time-tiered** — 4% either way during 11:00–12:00 → 20-minute halt; 5% during 12:00–13:00 → 40-minute halt; 6% after 13:00 → trading stopped for the day. [A38, A39, A40 (2020-05 table), A41 (dated event: halt triggered 2025-09-18)] The regime was active at least through 2025-09-18; its exact start date (2020 or earlier) is unpinned — catalogued for Gate 002 only if backtests reach that far back.

### A.4 IPO listing-day opening range — `SECONDARY_VERIFIED` (single detailed source + corroborating listing reports)
- From **February 2026**, NEPSE sets the listing-day opening price range from **face value**: **Rs 100 to Rs 300** (face to 3× face) for companies with **positive** net worth per share; companies below face value get **net-worth to 3× net-worth**. [A03]
- Before Feb 2026: range was **net-worth-per-share to 3× net-worth** (e.g., Rs 142.81–428.43 in Nov 2025). [A03]
- After the first trade, the ordinary daily price limit applies. [A03]
- **Condition:** NEPSE primary notice needed (Gate 002).

### A.5 Order routing / algo / AI-based orders — `SECONDARY_VERIFIED` (compliance-critical)
- **August 2026:** SEBON directed NEPSE to **suspend AI-based order entry** and to identify/prevent orders placed using AI-based technologies, until a framework exists; SEBON also directed NEPSE to study enabling AI-based trading under international practices. [A13, A14, A15, A17]
- **Nepal has no framework for retail algo trading and no official TMS trading API.** [A16]
- **Engine implication (hard constraint):** STONK must be decision-support only. No automated or AI-placed orders. Human-approved tickets, manual execution. This is already the contract's E-policy; the Aug 2026 directive makes it a regulatory requirement, not a preference.

### A.6 Settlement cycle — `SECONDARY_VERIFIED`
- NEPSE secondary-market trades settle **T+2** (national cycle operated by CDSC). T+1/T+0 are **not** offered today. [A22, A24]
- **T+1 is a pipeline item**, placed in SEBON's "Foundation Building" phase covering 2026–2027; **no start date**. [A20, A21, A23]
- **Engine implication:** backtester models T+2 with unsettled-cash constraints; a config-driven settlement-cycle parameter (with effective dates) so a future T+1 switch is a data change, not a code change.

### A.7 Intraday trading / short selling / SLB / margin — `SECONDARY_VERIFIED` (status: not live)
- **Intraday trading is not yet available.** SEBON released the draft **Securities Intraday Trading Regulations, 2083** on **5 November 2026**, public comments until **20 November 2026**; the draft proposes eligible investors, margin requirements, broker approvals for same-day buy/sell of selected scrips. [A18, A19]
- Short selling and other reforms are planned alongside; no live date. [A20, A21, A23]
- **Engine implication:** scope remains **long-only + cash**; short/intraday/margin paths are out of scope until regulations are in force and re-audited.

### A.8 EDIS / delivery / close-out — `SECONDARY_VERIFIED` (C-07 RESOLVED: 20% penalty, T+1 EDIS deadline)
- Sellers must authorize **EDIS** (electronic delivery instruction) with **WACC declared in MeroShare** within the settlement window — **by ~10:00 AM on T+1** (guides describe "10:00 AM on T+1 or T+2 morning"; brokers advise completing by T+1). [A24, A26, A50, A53]
- Failure → "Short Delivery" and a **close-out penalty of 20% of total trade value** (mandatory statutory penalty debited from the seller's bank account; described as compensation to the buyer). `SECONDARY_VERIFIED` across five sources [A24, A50, A51, A52, A53]. CDSC bylaw text (primary) still queued for Gate 002 — AS-0003's scenario-only treatment unchanged.
- Close-out penalties paid by investors over the last five fiscal years total **Rs 486.3M** (2077/78: 153.5M; 2078/79: 97.8M; 2079/80: 41.7M; 2080/81: 66.5M; 2081/82: 126.8M). [A25]
- CDSC has submitted an **Auto-EDIS** feasibility study to SEBON (Nov 2026; integrated into broker TMS; initially secondary-market purchases only; power-of-attorney/consent questions open; corporate-action shares still need manual WACC declaration). [A25]
- CDSC operates a settlement guarantee fund and close-out step. [A32]

### A.9 Lock-in periods — `SECONDARY` (framework established; durations still open)
- Promoter-share lock-in is computed **from the date of allotment following the IPO** (Regulation 38), with hydropower exceptions; CDSC runs a flagging mechanism for restricted holdings. [A27]
- SEBON updated its promoter-sale directive: advance notice required when selling **15%+ of holdings** post-lock-in (previously 5%), notice period cut **15 days → 5 trading days**, disclosure valid 3 months. [A28] (social snippet; needs directive confirmation)
- 2026 legal analysis corroborates the framework: statutory lock-in covers promoters, employees and project-affected locals; CDSC flags restricted holdings; expiry dates must be tracked for SEBON compliance. [A54]
- **Lock-in durations by shareholder category are NOT established** — required at Gate 002 from SEBON directives/CDSC bylaws before any IPO-calendar or float modelling.

### A.10 Book closure / ex-entitlement mechanics — `SECONDARY` (partial)
- Book closure fixes the shareholder record for dividends/bonus/rights/AGM; shares must be held before the book-closure date to qualify (buy at least 1 day before). [A29, A30]
- NEPSE applies a **price adjustment after bonus/right issues** (adjustment calculators in common use), but the **exact adjustment formula and ex-date timing are NOT verified** (A31) — required before Gate 002/003 corporate-action work. Marked `UNKNOWN` pending NEPSE notice/adjustment circular.

### A.11 SEBON primary-market reform context — `SECONDARY`
- 2026 white paper on the primary market (price discovery, QIBs, digitalization) [A37]; draft rule barring IPOs with net worth per share below Rs 100 [A35]; move toward book building with 50-kitta minimum applications [A36]. Affects IPO pipeline modelling at Gate 004, not build-critical now.

## B. Costs and tax (see cost_tax_model.md for the full model)

### B.1 CGT on listed shares — `SECONDARY_VERIFIED` (resolved timeline; primary confirmation pending)
Resident individuals, SEBON-listed securities, tax on the **gain** (not sale value), **final tax**, withheld at settlement:

| Window | Held ≤ 365 days | Held > 365 days | Basis |
| --- | --- | --- | --- |
| FY 2082/83 (to 16 Jul 2026) | 7.5% | 5% | [B04, B17, B20, B01] |
| 17 Jul 2026 – 21 Sep 2026 (Finance Act 2083, from Shrawan 1, 2083) | 10% | 7.5% | [B01, B02, B12, B13, B16] |
| From 22 Sep 2026 (Cabinet cut under s.18(1) Finance Act 2083, gazetted Asoj 5, 2083 — 50% exemption) | **5%** | **3.75%** | [B01, B03, B14] |

- Resident entities: 10%; others (in practice non-residents): 25%. [B01]
- Holding period is counted **in days from the settlement of the buy**; **exactly 365 days is still the short (higher) rate**. [B04]
- Cost basis is the **WACC** shown in MeroShare (includes buy-side charges); **oldest lots are treated as sold first** for mixed holding periods. [B02, B04]
- Bonus/right shares enter the cost basis via WACC (they lower the average and raise the later taxable gain) — exact mechanics need IRD confirmation. [B01]
- **This resolves the 5/3.75 vs 7.5/5 vs 10/7.5 conflict: all three are real regimes under different effective windows.** Residuals: (a) gazette date discrepancy Asoj 5 vs Bhadra 31, 2083 [B01 vs B15]; (b) all evidence is secondary — Finance Act 2083 text, Nepal Gazette and IRD confirmation required before Gate 003 (cost/tax module sign-off).

### B.2 Broker commission — `SECONDARY_VERIFIED` (C-02 RESOLVED 2026-12-03)
- The commission slab (a **ceiling** set by SEBON) applies to the **whole turnover at the rate of the slab the total falls into** (not marginal); minimum commission **Rs 10**. [B04, B09, B24]
- **Current schedule (effective Jestha 1, 2081 = 14 May 2024, via SEBON's 10% reduction):** **0.36% ≤ Rs 50k; 0.33% Rs 50k–500k; 0.31% Rs 500k–2M; 0.27% Rs 2M–10M; 0.24% > Rs 10M** (min Rs 10) [B24 investopaper; A45 Nabil broker rate card; B31 nepsense; B04 ICE (checked 2026-08-19); A46 Crystal; A47/A48 dated ShareSansar reports of the SEBON board decision].
- **Pre-2081 schedule (before 14 May 2024):** 0.40 / 0.37 / 0.34 / 0.30 / 0.27 (same five tier boundaries) [B24]. The 0.40/0.37/0.34 "Jestha-2081" attribution in B09/B10/B11 described the pre-2081 schedule (three-tier truncation) — see conflicts.md C-02.
- Residual (Gate 002): SEBON commission directive text (primary). AS-0001 (higher-schedule interim) is factually superseded — the confirmed schedule is ~10% lower; costs config is effective-dated so this is a data change.

### B.3 Exchange/regulator/DP fees — `SECONDARY_VERIFIED`
- The investor-paid commission is split **79.4% broker / 20% NEPSE / 0.6% SEBON** (informational split of the same commission). [B05, B06]
- **SEBON transaction fee: 0.015% of transaction amount, on both buy and sell.** [B04, B05, B07, B08]
- **DP transaction charge: Rs 25 per scrip per transfer day** (sell side; collected by the depository participant). [B04, B05, B07]
- Annual/one-off: demat opening NPR 50–150; demat maintenance NPR 100/yr; MeroShare NPR 50/yr; pledge NPR 50/company; CDSC transfer fee NPR 25/company. [A24]

### B.4 Dividend tax — `SECONDARY`
- Dividends from a resident company bear **final withholding tax of 5%** (resident and non-resident recipients). [B18]
- **Condition:** confirm the FY 2083/84 schedule from Finance Act 2083 / IRD (the Ecovis guide's fiscal year is unstated); mutual-fund dividend rate not verified.

## C. Data sources — see data_source_inventory.md (verification pass 2026-12-03)
- Official primary sources verified/located this pass: **NRB forex API v1** (base `https://www.nrb.org.np/api/forex/v1/`, GET /rates) [D05, PRIMARY_CONFIRMED]; **NRB monthly statistics** (2083-06, pdf/xlsx) [D06]; **IRD FY 2083/84 rate page** located (PDF pending) [B25]; SEBON listing-rules PDF [A57] and NEPSE official notice endpoints [A56].
- Unofficial APIs verified: **NepseAPI-Unofficial** (surajrimal07; REST/WS/MCP; MIT; active 2026-11-25; "strictly for educational and non-commercial use") [D01]; NEPSE-API (DiwasKhatri07) [D02]; api-nepse (PyPI) [D04].
- Bulk-data candidates verified: **zeutonx/NEPSE-Data** (655 companies, indices since 1997, dividends, corporate actions, ShareSansar-scraped, daily, Kaggle mirror) [D03] — key survivorship audit target (≈362 currently listed per D09). NepseAlpha floorsheet-history (stock+broker granularity) [D07]; MeroLagani brokerwise floorsheet [D08].
- **NEPSE operates an official (paid, application-based) DATA API** [D11] and at least one officially licensed data provider exists (Source Code) [D12] — refines A16 (which correctly states no official *trading* API exists).
- Full audit (survivorship, price integrity, ToS, floorsheet depth, adjustment method) remains **Gate 002** scope; no data source is approved for engine use yet.

## D. Literature — see literature/ (verification pass 2026-12-03: all queued queries executed)
- **All offline-RL/safe-RL/RL-trading method citations VERIFIED** (L18–L29: BCQ ICML 2019 arXiv:1812.02900; CQL NeurIPS 2020 arXiv:2006.04779; IQL ICLR 2022; Decision Transformer NeurIPS 2021 arXiv:2106.01345; d3rlpy arXiv:2111.03788; FinRL arXiv:2011.09607 + 2111.09395; Qlib arXiv:2009.11189; Garcia & Fernández JMLR 2015; Alshiekh shielding AAAI 2018 arXiv:1708.08611; C51 ICML 2017 arXiv:1707.06887; IQN ICML 2018 arXiv:1806.06923; Nevmyvaka ICML 2006; Kolm & Ritter JFDS 2019).
- **RL-on-NEPSE: EXISTS.** TUCL 2022 thesis applying Double DQN to four NEPSE-listed commercial banks [L01]; ResearchGate deep-RL trading paper on Nepali BFIs [L02] (provenance to confirm). The earlier "no paper found in this pass" note is superseded.
- NEPSE market-studies literature now verified: weak-form **inefficiency** (multiple: L09 SEBON-hosted, L10, L11, L08), ML forecasting (L03–L07 incl. Malla 2026 XGBoost walk-forward arXiv:2601.08896 and Pokhrel 2022 cited-by-65), herding (L12, L13 SAGE 2025), GARCH volatility (L14–L16 incl. NRB-hosted), calendar anomalies (L17 Joshi 2005, NRB-hosted), China retail/price-limit analogs (L32–L34).

## E. Architecture inputs — documented in architecture/architecture_constraints.md and decisions/decisions.md (derived from contract + findings above; no external facts required).
