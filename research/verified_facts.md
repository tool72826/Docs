# Verified Facts — Gate 000 Research Pass

Last updated: 2026-12-03 (research session 03:46–05:10 UTC / 09:31–10:55 NPT)
Tags: `PRIMARY_CONFIRMED` (official source, fetched) | `SECONDARY_VERIFIED` (2+ independent sources) | `SECONDARY` (single credible source) | `CONFLICTED` (sources disagree — see conflicts.md) | `UNKNOWN` (not established) | `ASSUMPTION` (proposed, awaiting Architect approval)
Every fact cites source IDs from [source_register.csv](../source_register.csv). Quotes in the register are verbatim from the cited pages as accessed on the access date.

## A. NEPSE trading rules

### A.1 Trading week and hours — `SECONDARY_VERIFIED`
- Effective 6 April 2026 (Cabinet decision 5 April 2026): trading week is **Monday–Friday**; Saturday and Sunday are non-trading days. Prior regime: Sunday–Thursday 11:00–15:00. [A01, A02]
- Sessions (since April 2026): **pre-open 10:30–11:00** (order entry/change 10:30–10:45; pre-open price band ±5%; opening price set by matching) and **continuous trading 11:00–15:00** (price-time priority). [A02, A03]
- The "9:00–17:00" figures seen in some April 2026 coverage are **government office hours, not trading hours**. [A02]
- **Engine implication:** the calendar module needs a regime switch at 2026-04-06 (week definition), with public-holiday calendar from NEPSE notices. Pre-Apr-2026 historical backtests must use the Sunday–Thursday week.
- **Condition:** primary NEPSE notice not yet fetched (web tool budget); required before Gate 001 sign-off of the calendar module.

### A.2 Daily price band — `SECONDARY_VERIFIED`
- Since **20 April 2026**: per-stock daily price band is **±15% of previous close** (upper/lower circuit). Before that date: **±10%**. Orders outside the band are not accepted. [A02, A04, A05, A06, A08]
- Pre-open session band for IPO/newly listed instruments: ±5% around the opening-price determination [A02].
- **Engine implication:** band regime switch at 2026-04-20; backtester must apply dated bands (10% before, 15% after) and reject modelled fills outside the band.

### A.3 Index circuit breakers — `SECONDARY_VERIFIED` (new regime), `CONFLICTED` (old regimes)
- Since **20 April 2026**: (1) NEPSE index ±5% **within the first two hours** of trading → **15-minute market-wide halt**; (2) index ±8% **at any time** → **market closed for the rest of the day**. [A02, A07, A08, A09]
- The new two-tier system **replaced the older 4%/5%/6% system** on 20 April 2026 [A02]. The exact dated sequence of pre-2026 circuit-breaker regimes is `CONFLICTED` (4%/5%/6% with 20/40-minute halts [A12]; 4% first-hour 20-minute halt [A11]; 5% first-hour halt [A10]) — see conflict C-03. Only the post-2026-04-20 regime is build-critical for forward simulation; historical halts need resolution before Gate 003.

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

### A.8 EDIS / delivery / close-out — `SECONDARY_VERIFIED` (deadline), `UNKNOWN` (penalty magnitude)
- Sellers must authorize **EDIS** (electronic delivery instruction) within the settlement window — described as **by 10:00 AM on T+1 or T+2 morning** under CDSC bylaws; brokers generally advise completing by T+1. [A24, A26]
- Failure → "Short Delivery" and a **close-out penalty reported as 20% of total trade value** (single source, A24; see AS-0003) — `UNKNOWN` until CDSC bylaw text is primary-confirmed.
- Close-out penalties paid by investors over the last five fiscal years total **Rs 486.3M** (2077/78: 153.5M; 2078/79: 97.8M; 2079/80: 41.7M; 2080/81: 66.5M; 2081/82: 126.8M). [A25]
- CDSC has submitted an **Auto-EDIS** feasibility study to SEBON (Auto EDIS integrated into broker TMS). [A25]
- CDSC operates a settlement guarantee fund and close-out step. [A32]

### A.9 Lock-in periods — `UNKNOWN` (durations not established)
- Promoter-share lock-in is computed **from the date of allotment following the IPO** (Regulation 38), with hydropower exceptions; CDSC runs a flagging mechanism for restricted holdings. [A27]
- SEBON updated its promoter-sale directive: advance notice required when selling **15%+ of holdings** post-lock-in (previously 5%), notice period cut **15 days → 5 trading days**, disclosure valid 3 months. [A28] (social snippet; needs directive confirmation)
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

### B.2 Broker commission — `CONFLICTED` (see C-02)
- The commission slab (a **ceiling** set by SEBON) applies to the **whole turnover at the rate of the slab the total falls into** (not marginal bands); below Rs 2,500 a flat **Rs 10** applies; minimum commission Rs 10. [B04, B09]
- Jestha 2081 schedule (effective 14 May 2024): **0.40% ≤ Rs 50k; 0.37% Rs 50k–500k; 0.34% > Rs 500k** (min Rs 10) per multiple sources [B09, B10, B11].
- ICE calculator (rates checked 2026-08-19 against broker rate cards) uses **0.36% at Rs 50,000 and 0.33% at Rs 50,001+**, implying a later reduction — `CONFLICTED` with the above. [B04]
- Historical trajectory: commissions were 0.4–0.6% before the SEBON reduction to the 0.3–0.4% range [B21].
- **Resolution required at Gate 002** (SEBON commission directive / current broker rate cards). Conservative default assumption AS-0001: model the **higher** 0.40/0.37/0.34 schedule until resolved.

### B.3 Exchange/regulator/DP fees — `SECONDARY_VERIFIED`
- The investor-paid commission is split **79.4% broker / 20% NEPSE / 0.6% SEBON** (informational split of the same commission). [B05, B06]
- **SEBON transaction fee: 0.015% of transaction amount, on both buy and sell.** [B04, B05, B07, B08]
- **DP transaction charge: Rs 25 per scrip per transfer day** (sell side; collected by the depository participant). [B04, B05, B07]
- Annual/one-off: demat opening NPR 50–150; demat maintenance NPR 100/yr; MeroShare NPR 50/yr; pledge NPR 50/company; CDSC transfer fee NPR 25/company. [A24]

### B.4 Dividend tax — `SECONDARY`
- Dividends from a resident company bear **final withholding tax of 5%** (resident and non-resident recipients). [B18]
- **Condition:** confirm the FY 2083/84 schedule from Finance Act 2083 / IRD (the Ecovis guide's fiscal year is unstated); mutual-fund dividend rate not verified.

## C. Data sources — see data_source_inventory.md
- Official primary sources exist and are locatable (sebon.gov.np handbook and IPO application lists [A33, A34]) but were not fetched this session (web tool budget). Unofficial API libraries (NepseUnofficialApi, NepseAPI-Unofficial), NepseAlpha adjusted exports, floorsheet depth, NRB macro feeds: **PENDING AUDIT at Gate 002** (verification queries already prepared).

## D. Literature — see literature/
- No academic citations were verified this session (web tool budget exhausted); the candidate bibliography is listed with `UNVERIFIED` tags and queued verification queries. No claim of RL-on-NEPSE research existing is made either way yet.

## E. Architecture inputs — documented in architecture/architecture_constraints.md and decisions/decisions.md (derived from contract + findings above; no external facts required).
