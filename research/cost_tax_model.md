# NEPSE Cost & Tax Model — Gate 000

Last updated: 2026-12-12 (R3.5e session: the RULING 10 record (§5 open item 14, build-critical) and the A76 session-band Gate 002 residual note land via the four-file-split remedy (architect RULING 13, the Blocker #7 remedy; register 160 = 60 + 29 + 20 + 51) — the R3.5d payloads were held by the transport failure and land here. Prior: R3.5d session: architect RULING 10 — cash-dividend adjustment CARRY BOTH forms (§5 open item 14, build-critical); the R3.5d deep pass recorded the fourth-amendment session-band structure at A76 (SOURCE_CONFIRMED, OCR-flagged, Gate 002 residual). Prior: R3.5c-tail2 — architect RULING 9 — four BUILD-CRITICAL facts promoted to §5 open items 10-13 (the rule-12(4) no-trade resumption band exemption, the rule-12(5) listing-day price limit, the rule-13(1) minimum tick Rs 0.10, the rights sub = Rs 100 anchor); registered at A72-A75. Prior: R3.5c session — architect RULING 5 effective-boundary default = publication 2026-09-16 (both boundaries carried, 4-trading-day sensitivity); architect RULING 7 — two cost components promoted to open items 8/9). All rates are effective-dated; the engine MUST load these from `configs/costs.yaml` (effective-dated), never hard-code. Statuses reference source_register.csv.

## 1. Per-transaction fee stack (secondary market, ordinary equity trades)

### 1.1 Both sides (buy and sell)

**Broker commission** (ceiling schedule set by SEBON; brokers may charge less) — `SECONDARY_VERIFIED`, **C-02 RESOLVED (2026-12-03)**:
- Applied to the **whole turnover at the rate of the slab the total falls into** (not marginal); minimum commission **Rs 10**. [B04, B09, B24]
- **Schedule C-2081 (current; effective Jestha 1, 2081 = 2024-05-14, via SEBON's 10% reduction; board decision announced 2024-05-07)** [B24, A45, B31, B04, A46, A47, A48]:
  | Turnover (Rs) | Rate |
  | --- | --- |
  | ≤ 50,000 (flat Rs 10 below ~Rs 2,500 turnover) | 0.36% |
  | 50,000 – 500,000 | 0.33% |
  | 500,000 – 2,000,000 | 0.31% |
  | 2,000,000 – 10,000,000 | 0.27% |
  | > 10,000,000 | 0.24% |
- **Schedule PRE-2081 (before 2024-05-14)** [B24 "Earlier Broker Commission Rate"]: 0.40% / 0.37% / 0.34% / 0.30% / 0.27% on the same five boundaries. (The 0.40/0.37/0.34 figures B09/B10/B11 attributed to "Jestha 2081" were this pre-2081 schedule — see conflicts.md C-02.)
- Internal split of the paid commission (informational; no extra investor cost): **79.4% broker / 20% NEPSE exchange fee / 0.6% SEBON** [B05, B06, A46].
- **AS-0001 is factually superseded** (the assumed higher schedule overestimated costs ~10%); costs config carries both dated schedules; final ADR-0007/AS-0001 status is the Architect's call (ADR-0008 #3). Residual (Gate 002): SEBON commission directive text (primary).
- **Non-equity schedules (context; current broker card)** [A45]: government/corporate bonds 0.10% (≤ Rs 500k, min Rs 10) / 0.05% (500k–5M) / 0.02% (> 5M); mutual funds 0.15% / 0.12% / 0.10%; SEBON transaction fee 0.015% equity, 0.010% corporate debentures & MF, 0.005% other securities.

**SEBON transaction fee:** **0.015% of transaction amount, on every buy AND sell** [B04, B05, B07, B08]. `SECONDARY_VERIFIED` The earlier FORM of this fee was 0.6% of the ANNUAL total service fee [A61 Schedule 14 item 5, PRIMARY_CONFIRMED] — a change of FORM, not rate; both forms are carried in the cost config, transition date = Gate 002 (architect RULING 7(a); see §5 item 8).

### 1.2 Sell side only

**DP transaction charge:** **Rs 25 per scrip per transfer day** (collected by the depository participant) [B04, B05, B07]. `SECONDARY_VERIFIED`

**Capital gains tax (resident individuals, SEBON-listed securities):** final tax on the **gain** (sale proceeds − WACC cost basis), withheld at settlement by the broker/NEPSE pipeline [B02, B04, B16]. Rates by effective window (C-01 RESOLVED, primary confirmation pending):

| Effective window | Held ≤ 365 days | Held > 365 days |
| --- | --- | --- |
| ≤ 2026-07-16 (FY 2082/83) | 7.5% | 5% |
| 2026-07-17 – 2026-09-15 | 10% | 7.5% |
| **≥ 2026-09-16 (current; default boundary per architect RULING 5 — alternative 2026-09-22 carried)** | **5%** | **3.75%** |

- Resident entities: 10%; others/non-residents: 25% [B01].
- Holding period counted **in days from buy settlement; exactly 365 days = short (higher) rate** [B04].
- Cost basis: **WACC** recorded in MeroShare (includes buy-side charges); oldest lots sold first [B02, B04]; bonus/right shares lower WACC and raise later gain [B01].
- CGT mechanics: the window-2 statutory rates + the advance-collection and FINAL-tax treatment are now official-text-anchored [B25, A64 — PRIMARY_CONFIRMED, OCR-flagged per the evidence rule]; the window-3 rates are anchored by the s.18(1) gazette-notice reproduction [A65, SOURCE_CONFIRMED] + the SECONDARY_VERIFIED rows [B01, B03, B14, B26, B29, B30]; WACC cost basis and the exactly-365-days boundary remain SECONDARY_VERIFIED [B02, B04, B16]. Effective boundary (architect RULING 5, 2026-12-11 — binding): the DEFAULT is the PUBLICATION date Bhadra 31, 2083 = **2026-09-16** (the notice carries no explicit effective-date line; Finance Act 2083 s.18(1) notices take effect on publication; the secondary-consensus 2026-09-22 is REPORTING LAG — the OPPOSITE direction from the commission decision-vs-effective case, C-02). BOTH boundaries are carried in the effective-dated config (the default is provisional); every backtest crossing Sep 2026 runs both and reports the 4-trading-day (2026-09-16..22) sensitivity. Do not adopt Sep 22 because more sources repeat it. Confirmation: the official gazette text (A66, Gate 002). [conflicts.md C-01]

### 1.3 Settlement failure (risk modelling, not baseline cost)
- Missed EDIS → Short Delivery → close-out penalty **20% of the closed-out transaction value** — `PRIMARY_CONFIRMED` [A62 clearing/settlement bylaw 2069 rule 21(2)] + the five SECONDARY_VERIFIED rows [A24, A50, A51, A52, A53]. EDIS deadlines (architect RULING 4, 2026-12-10 — ACTOR/STAGE DISTINCTION, pending confirmation): the client issues the EDIS within the T+2 window [A63 rule 5(क)] (brokers advise acting by T+1 as safety advice — A53; the secondary ~10:00 AM / early-afternoon figure is the CLIENT authorisation deadline — A24/A50/A53/A26), and the DP completes entry by 11:00 AM of the designated clearing date [A63 rule 7(ग) — OCR-read hour, flagged, not build-critical until independently confirmed]. AS-0003's scenario-only treatment retained; status decision open to the Architect with the 20% primary-anchored. Five-year realized close-out total Rs 486.3M with FY-wise breakdown [A25]; Auto-EDIS feasibility study with SEBON (Nov 2026, initially secondary-market purchases only) [A25].

## 2. Account-level (annual/one-off) — context for strategy sizing, not per-trade costs
- Demat (BO) account: opening **Rs 50** one-time; annual maintenance **Rs 100**; MeroShare online access **Rs 50/yr**; pledge (rokka) **Rs 50/company**; account freeze Rs 25; on-market transfer Rs 25/BO/stock/settlement ID; max 2 demat accounts per citizen. [A24, A45] `SECONDARY_VERIFIED` (broker rate card + guide)

## 3. Dividend tax
- Dividends from resident companies: final withholding **5%** [B18]. `SECONDARY` — confirm against Finance Act 2083 schedule; mutual-fund rates unverified.

## 4. Worked example (round trip, resident individual, post-2026-09-22 rates, current commission schedule)

Buy 100 units at Rs 500 (turnover Rs 50,000); sell at Rs 600 (Rs 60,000) within 365 days. Commission per the resolved Schedule C-2081 [B24, A45]:
- Buy: commission 0.36% × 50,000 = **Rs 180**; SEBON fee 0.015% = Rs 7.50 → all-in buy cost **Rs 50,187.50** (WACC basis per MeroShare [B04])
- Sell: commission 0.33% × 60,000 = **Rs 198**; SEBON fee = Rs 9; DP = Rs 25
- CGT: gain = 60,000 − 50,187.50 = Rs 9,812.50 → 5% (short) = **Rs 490.63** (exactly 490.625)
- Net proceeds: 60,000 − 198 − 9 − 25 − 490.63 = **Rs 59,277.37**; round-trip PnL **+Rs 9,089.87** (≈ 18.11% on all-in cost; total friction Rs 910.13 ≈ 1.52% of sale value)
- (Pre-2081 schedule, for reference: buy commission Rs 200, sell Rs 222 — friction ≈ Rs 953; AS-0001's conservative ceiling was ~4.7% higher friction.)

## 5. Open items (Gate 002/003 conditions; updated 2026-12-11)
1. ~~Commission schedule resolution (C-02)~~ **RESOLVED** — residual: SEBON commission directive text (primary) + second broker rate card verbatim.
2. ~~Primary confirmation of CGT windows~~ **PARTIALLY RESOLVED (R3.5b)**: window-2 rates + the final-tax treatment now PRIMARY_CONFIRMED [B25 IRD schedule; A64 IRD Finance Act 2083 booklet]; the exemption instrument anchored by the A65 reproduction (masthead Bhadra 31, 2083; 3.75%/5%; s.18(1) Finance Act 2083) with the official gazette text still pending [A66] — residuals: the official gazette text (A66); the EFFECTIVE BOUNDARY now DEFAULTS to publication 2026-09-16 (architect RULING 5, 2026-12-11, provisional) with BOTH boundaries carried and every backtest crossing Sep 2026 reporting the 4-trading-day sensitivity — C-01.
3. ~~Close-out penalty 20% (C-07)~~ **RESOLVED at primary level** [A62 rule 21(2)] — residuals: the 25% windfall-gain detail [A52]; the EDIS deadline-hour confirmation (architect RULING 4 actor/stage distinction — DP entry 11:00 vs client authorisation ~10:00), Gate 002.
4. Dividend tax FY 2083/84 schedule + mutual-fund dividend rate.
5. WACC mechanics for bonus/right shares (cost attribution of bonus units) from IRD/MeroShare documentation.
6. Reconcile model against a real contract note [B23].
7. **Commission decimals dual representation (architect RULING 2, 2026-12-09 — binding for Gates 002/003):** a literal 10% cut on the pre-2081 schedule yields exactly 0.36/0.333/0.306/0.27/0.243; the published 0.36/0.33/0.31/0.27/0.24 is the 2-decimal rounding (Rs 40 per trade difference at Rs 1,000,000 turnover on the 0.306/0.31 tier). The effective-dated cost config must carry BOTH representations, labelled exact-derived and published-rounded; every backtest runs BOTH with sensitivity until the contract-note reconciliation [B23] decides which is charged — never silently pick one. [conflicts.md C-02]
8. **SEBON regulation fee — two forms, both build-critical (architect RULING 7(a), 2026-12-11):** the earlier FORM is primary-anchored at [A61 Schedule 14 (rule 32(1)) item 5] — SEBON regulation fee = **0.6% of the ANNUAL total service fee** (the SEBON component inside the commission; the 79.4/20/0.6 internal split [B05, B06]); the current FORM is the transaction-based **0.015% of transaction amount** [B04, B05, B07, B08]. A change of FORM, not rate. The effective-dated cost config must model BOTH forms; the transition date between them is a Gate 002 item.
9. **CDSC commission 0.0175% — CANDIDATE MISSING COST (architect RULING 7(b), 2026-12-11):** [A62 rule 11(2), PRIMARY_CONFIRMED] sets a CDSC commission of **0.0175% of the trade amount** (organized-institution shares; 50% of the broker transaction fee for other securities). OPEN: whether this sits INSIDE the NEPSE 20% component of the commission or is ADDITIVE, and whether it reaches the client. Until resolved it is a CANDIDATE MISSING COST in the per-transaction stack, not a confirmed cost — Gate 002 item; resolve at the contract-note reconciliation [B23].
10. **No-trade resumption band exemption (architect RULING 9, 2026-12-11 — BUILD-CRITICAL, Gate 003 backtester condition):** after 15 CONSECUTIVE no-trade days NEPSE may open (exempt) the price-change limit for the first trade [A72, PRIMARY_CONFIRMED — Securities Trading Operation Bylaw 2075 rule 12(4)]. The fill logic must handle this band-exemption case: a backtester that hard-caps every fill at the ordinary band (±15% since 2026-04-20; dated bands apply) WRONGLY REJECTS real resumption fills. The dated-bands config carries the exemption as an explicit case; never silently apply the ordinary cap.
11. **First-trade-after-listing price limit (architect RULING 9 — BUILD-CRITICAL, Gate 003 backtester condition):** NEPSE itself specifies the price limit for the first trade after listing, from time to time [A73, PRIMARY_CONFIRMED — bylaw rule 12(5)]; the IPO first-day band is NOT the ordinary ±15% — ties to the Rs 100-300 listing-day opening range (RESEARCH_LOCK build-critical row 12, still SECONDARY_VERIFIED; the NEPSE primary notice Gate 002). Backtests covering listing-day trading must model the NEPSE-set limit, not the ordinary band.
12. **Minimum tick Rs 0.10 (architect RULING 9 — BUILD-CRITICAL, execution constraint):** every order must be entered at Rs 0.10 or a price divisible by Rs 0.10 [A74, PRIMARY_CONFIRMED — bylaw rule 13(1)]. Every simulated limit price — and any optimizer/RL output — must sit on the Rs 0.10 tick grid; the fill layer rejects or snaps prices that violate it, and cost computations must use tick-grid prices.
13. **Rights subscription price sub = Rs 100 anchor (architect RULING 9):** right shares are issued at a fixed price, normally Rs 100 [A75, PRIMARY_CONFIRMED — the SEBON investors' handbook passage already registered at A69; machine-copied]. Official anchor for the sub = Rs 100 parameter of the rights adjustment formula ((close + sub × R) ÷ (1 + R)); the FORMULA itself still has NO official anchor (see item 5's bonus/rights WACC mechanics; per architect RULING 8 the Gate 002 determination is EMPIRICAL DETERMINATION FIRST — the parameter is anchored, the formula is not).
14. **Cash-dividend adjustment — carry BOTH forms (architect RULING 10, 2026-12-12 — BUILD-CRITICAL):** A70 (merodafa) states cash-dividend-only announcements get NO price adjustment; the architect's candidate ex-price form subtracts cash_dividend in the numerator. This is the SAME CLASS as RULING 2 (commission decimals): two plausible readings, build-critical, not resolvable from current evidence (the bylaw rule 12(6) lists नगद लाभांश as a trigger, so NEPSE has the authority either way; the R3.5d deep pass confirmed the formula is in NO retrievable official text). BINDING: the corporate-action adjuster must carry BOTH forms with explicit labels (cash_dividend_treatment: 'none' | 'subtract'), and every backtest crossing a cash-dividend ex-date runs BOTH and reports the sensitivity — never silently resolve to one form. Resolution: the Gate 002 EMPIRICAL DETERMINATION FIRST plan (architect RULING 8) — the cash-only test class (does the reference price stay unchanged on a cash-dividend-only ex-date?) decides which form NEPSE actually applies.
