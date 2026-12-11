# RESEARCH_LOCK — Gate 000

- Generated: 2026-12-03 (research session 03:46–05:10 UTC / 09:31–10:55 NPT); published to github.com/tool72826/Docs at 2026-12-03T04:59:00Z / 10:44:00 NPT
- Updated: 2026-12-11 (R3.5c-tail session — the architect's R3.5c assessment recorded: research ACCEPTED, item PARTIAL; this lock corrected per the architect's lock-state CORRECTION (R3.5c had been listed as done with only R3.6 outstanding while the checklist was unticked and the register carried 7 known deviations — until the tail lands and the register is clean, R3.5c is PARTIAL; the lock never runs ahead of the checklist); architect RULING 8 recorded (A.10 is EMPIRICALLY DETERMINABLE — the Gate 002 plan becomes EMPIRICAL DETERMINATION FIRST, the operational circular corroboration only, the cash-only divergence the BUILD-CRITICAL first-class question); register citations updated to the three-file split (155 = 60 + 44 + 51) with the 7 deviation fixes (B30, L12, L25-L29) and the A31 re-tag landed and byte-verified. Prior: R3.5c session 2026-12-11 (A.10 primary pass, RULINGS 5-7 landed); R3.4c2 2026-12-07)
- Prior updates: 2026-12-07 (R3.4c2 — refreshed to the then-true state)
- Author: GLM (implementer, GitHub `tool72826`)
- Status: **REVISION_REQUIRED** — Gate 000 **OPEN**, round R3 in progress (architect verdict relayed 2026-12-04). No self-approval: Gate 000 closes only with ARCHITECT verdict.

## Verdict

**Gate 000 OPEN — REVISION_REQUIRED — round R3 in progress.** The original 2026-12-03 verdict PASS_WITH_CONDITIONS is superseded by the Architect's R3 verdict; the R3 checklist executes one item per session with full autonomous commit authority (AUTHORITY AMENDMENT v2.2). After R3.6: set WAITING_ARCHITECT_REVIEW, mirror to Stonk/PROJECT_MEMORY.md, STOP.

- **Done:** Step 0, R3.1, R3.2, R3.3, R3.4a, R3.4b, R3.4b2, R3.4b3, R3.4c1, R3.4c2, R3.5-STRUCT, R3.5a1, R3.5a2, R3.5a3, R3.5a4, R3.5b.
- **This session (R3.5c → architect assessment 2026-12-11: research ACCEPTED, item PARTIAL; R3.5c-tail session):** the A.10 primary pass — NEPSE's price-adjustment AUTHORITY now PRIMARY_CONFIRMED at the bylaw level (A67 rule 12(6) of the Securities Trading Operation Bylaw 2075, third-amendment consolidated text, SEBON-hosted; identical passage in the second-amendment standalone) + the issuer record-date disclosure duties PRIMARY_CONFIRMED (A68 Listing Bylaw 2075 rule 7 + listing-agreement clause 5) + SEBON handbook context (A69) + practitioner formula corroboration (A70/A71, SECONDARY_VERIFIED; A31 re-tagged SOURCE_CONFIRMED). The adjustment FORMULA and the EX-DATE RULE remain UNKNOWN — no official text states them; attempt evidence + the RULING 8 empirical-determination plan are recorded in A67's notes and verified_facts.md A.10. The architect assessed R3.5c: RESEARCH_LOCK verified in full and now a sound document; halting the diverging register chain confirmed correct; item PARTIAL — the checklist was unticked and the register carried 7 known deviations at assessment. The R3.5c-tail session executes the architect's six-step TAIL ORDER: (1) the three-file register split (60 + 44 + 51 = 155) with the 7 deviation fixes (B30 punctuation, L12, L25-L29) and the A31 re-tag — landed and byte-verified; (2) the primary_extracts sync (A67-A69 added, ten regulatory rows); (3) this lock correction + RULING 8; (4) the sanitised ledger regeneration; (5) the checklist tick [x] R3.5c — the completion act (the lock never runs ahead of the checklist); (6) PROJECT_STATE + the Stonk mirror.
- **Outstanding:** the remaining tail steps of this session (the sanitised ledger regeneration; the CHECKLIST tick [x] R3.5c; PROJECT_STATE + the Stonk mirror), then R3.6 (record only), then WAITING_ARCHITECT_REVIEW.
- **Register:** 155 data rows across the three-file split (R3.5c-tail, 2026-12-11): 60 (part 1, [source_register.csv](source_register.csv), A01-A37 + B01-B23) + 44 (part 2, [source_register_part2.csv](source_register_part2.csv), A38-A71 + B24-B33) + 51 (part 3, [source_register_part3.csv](source_register_part3.csv), D01-D17 + L01-L34); status counts: PRIMARY_CONFIRMED 13, SOURCE_CONFIRMED 27, SECONDARY_VERIFIED 36, SECONDARY 66, PRIMARY_PENDING 5, CONFLICTED 5, UNKNOWN 2, LOCATED 1, ASSUMPTION 0.
- **Drive:** connectivity confirmed by USER; write path untested; DVC deferred to Gate 002 by gate discipline (not by permissions).
- Full evidence: [research/verified_facts.md](research/verified_facts.md), [research/conflicts.md](research/conflicts.md), [PROJECT_STATE.md](PROJECT_STATE.md), [review/gate-000/verification_log.md](review/gate-000/verification_log.md), [review/gate-000/primary_extracts.md](review/gate-000/primary_extracts.md).

## Build-critical facts (with tags and conditions)

| # | Fact | Value | Tag | Condition |
| --- | --- | --- | --- | --- |
| 1 | Trading week/sessions | Mon–Fri from 2026-04-06 (was Sun–Thu); pre-open 10:30–11:00 (±5% band), continuous 11:00–15:00; closed Sat/Sun/holidays | SECONDARY_VERIFIED | Fetch NEPSE primary notice at Gate 002 (A58 PRIMARY_PENDING) |
| 2 | Daily price band | ±10% → **±15%** on 2026-04-20 | SECONDARY_VERIFIED | Primary notice (A58) |
| 3 | Index circuit breakers (new) | ±5% in first 2h → 15-min halt; ±8% any time → day close (since 2026-04-20) | SECONDARY_VERIFIED | Primary notice (A58); pre-2026 time-tiered regime SECONDARY_VERIFIED (C-03 RESOLVED) |
| 4 | Settlement | T+2 (T+1 is pipeline-only, no date) | **PRIMARY_CONFIRMED** [A62 rule 19(1); A63 rule 5(क)] | — |
| 5 | SEBON fee / DP charge | 0.015% both sides (transaction form) / Rs 25 per scrip per transfer day | SECONDARY_VERIFIED | Earlier FORM 0.6% of the annual total service fee primary-anchored [A61 Sch. 14 item 5]; both forms modelled, transition date Gate 002 (RULING 7a) |
| 6 | Broker commission schedule | 0.36/0.33/0.31/0.27/0.24 since 2024-05-14 (pre-2081: 0.40/0.37/0.34/0.30/0.27) | **PRIMARY_CONFIRMED** [A60 SEBON AR §4.1.3; A61 Regulation 2064 Sch. 14] | RULING 1 decision-vs-effective date residual; RULING 2 both decimal representations build-critical; gazette amendment Gate 002 |
| 7 | CGT (resident individuals, listed) | Windows: 5/7.5 (≤2026-07-16) → 7.5/10 (2026-07-17–09-15) → **3.75/5 (≥2026-09-16 default per RULING 5, both boundaries carried)**; final tax, withheld at settlement; WACC basis; 365-day boundary from buy settlement; oldest lots first | window-2 **PRIMARY_CONFIRMED** (B25/A64); window-3 **NOT primary-anchored** (RULING 6: A65 SOURCE_CONFIRMED + secondary; A66 PRIMARY_PENDING) | A66 gazette text + effective-boundary confirmation at Gate 002; backtests crossing Sep 2026 run BOTH boundaries + report the 4-trading-day sensitivity |
| 8 | Dividend tax | 5% final WHT (resident companies) | SECONDARY | Confirm FY 2083/84 schedule |
| 9 | EDIS window / close-out | EDIS within the T+2 window; DP entry by 11:00 AM of the designated clearing date (OCR-read hour, flagged); missed → Short Delivery + close-out 20% of the closed-out transaction value | close-out **PRIMARY_CONFIRMED** [A62 rule 21(2)]; EDIS actor/stage distinction per RULING 4 (DP-entry vs client-authorisation deadlines), pending confirmation | EDIS hour confirmation + the 25% windfall-gain detail — Gate 002 |
| 10 | AI/algo orders | Suspended by SEBON directive Aug 2026; no official TMS API | **PRIMARY_CONFIRMED** [A59 — 19-point directive, point 4] | Hard compliance constraint adopted (decision-support only) |
| 11 | Intraday/short/SLB/margin | Not live; draft Intraday Regulations 2083 (2026-11-05, comments to 2026-11-20) | SECONDARY_VERIFIED | Scope stays long-only + cash |
| 12 | IPO listing-day opening range | Face value to 3× face (Rs 100–300) from Feb 2026 (positive-NW issuers) | SECONDARY_VERIFIED (single detailed source) | NEPSE primary notice (Gate 002) |
| 13 | Corporate-action adjustment formula & ex-date rule | NEPSE's adjustment AUTHORITY on bonus/rights/cash-dividend/corporate events **PRIMARY_CONFIRMED** [A67 bylaw rule 12(6)]; issuer record-date duties [A68]; the FORMULA and EX-DATE RULE remain **UNKNOWN** — practitioner corroboration only (bonus: close÷(1+B); rights: (close+sub×R)÷(1+R), sub normally Rs 100; combined: (close+sub×R)÷(1+B+R); cash-only: no adjustment per A70, diverging from the theoretical -cash form) | authority **PRIMARY_CONFIRMED**; formula/ex-date **UNKNOWN** | Per architect RULING 8 (2026-12-11): Gate 002 resolves this EMPIRICAL DETERMINATION FIRST — unadjusted prices (D14) + the bonus/rights/cash ledger vs reference-price behaviour on ex-dates (cash-only NO-adjustment vs the theoretical -cash form = the BUILD-CRITICAL first-class question; bonus-only ~1+B; rights-only incl. sub = Rs 100; combined divisor; ex-date timing); the NEPSE operational circular (SPA-token barrier), Market-Operations circular, broker-TMS docs and the A58 4th-amendment consolidated bylaw are CORROBORATION if obtainable; a scheduled testable item, not an indefinite blocker |
| 14 | Lock-in durations by category | — | **UNKNOWN** | Gate 002 (SEBON directives) |
| 15 | Broker commission split | 79.4% broker / 20% NEPSE / 0.6% SEBON of paid commission (the earlier fee FORM; superseded by the transaction-based 0.015% SEBON fee) | SECONDARY_VERIFIED | Both SEBON-fee forms modelled; transition date Gate 002 (RULING 7a) |

**Primary-anchor status statement (architect RULING 6, 2026-12-11 — Gate 000 closure fact):** window-2 CGT (7.5/10) is PRIMARY-anchored via B25/A64; window-3 (5/3.75) is NOT — it is SOURCE_CONFIRMED (the A65 CA-firm reproduction) + secondary agreement, with the official gazette text (A66) PRIMARY_PENDING. Never let 'CGT primary-anchored' be read as covering the current window.

**A.10 empirical-determination ruling (architect RULING 8, 2026-12-11 — Gate 002 plan):** the corporate-action adjustment FORMULA and EX-DATE RULE do NOT require the NEPSE operational circular — they are EMPIRICALLY DETERMINABLE from unadjusted prices (D14) plus the bonus/rights/cash ledger vs reference-price behaviour on ex-dates. Five test classes: cash-only (does the reference stay unchanged? A70 reports NO adjustment vs the theoretical -cash form — the BUILD-CRITICAL first-class divergence); bonus-only (prior_close/reference ~ 1+B confirms divide-by-(1+B)); rights-only (solve the subscription price sub — confirms (close+sub·R)/(1+R), sub normally Rs 100); combined (fit both ratios); ex-date timing (which session's reference moves settles the ex-date rule). This tests what the exchange ACTUALLY does — stronger than a circular stating what it should do — and needs no SPA token. BINDING: the Gate 002 plan is EMPIRICAL DETERMINATION FIRST, the circular as corroboration if obtainable; the UNKNOWN stays, now a scheduled testable item, not an indefinite blocker.

**Regulatory primary anchors now held:** A59 (AI-order directive), A60/A61 (commission schedules), A62 (close-out 20% + T+2), A63 (EDIS), A67 (price-adjustment authority), A68 (listing record-date duties), A69 (SEBON handbook context), B25/A64 (CGT window-2 + final tax). Still missing at primary level: the trading week/band/circuit-breaker notice (A58), the CGT exemption gazette text (A66), the corporate-action adjustment formula + ex-date rule (Gate 002 EMPIRICAL DETERMINATION FIRST per RULING 8), lock-in durations.

## Conflicts
- **C-01 CGT: RESOLVED as date-windowed regimes.** Window-2 rates + final-tax treatment PRIMARY_CONFIRMED (B25/A64); window-3 anchored by the A65 reproduction, official text A66 pending; per RULING 5 the EFFECTIVE BOUNDARY defaults to publication 2026-09-16 (provisional, both boundaries carried, 4-trading-day sensitivity) — Gate 002 condition. [conflicts.md]
- **C-02 commission schedule: RESOLVED and official-text-anchored** (A60/A61); residuals: the gazette amendment, the decision-vs-effective date (RULING 1) and the dual-decimals requirement (RULING 2 — both representations build-critical; every backtest runs both with sensitivity until the contract-note reconciliation). [conflicts.md]
- **C-03 pre-Apr-2026 circuit breakers: RESOLVED** (time-tiered 4%/5%/6%; accepted SECONDARY_VERIFIED).
- **C-07 close-out penalty: PRIMARY_CONFIRMED at A62 rule 21(2)** (20% of the closed-out transaction value); EDIS reclassified per RULING 4 as the actor/stage distinction; residuals: the 25% windfall-gain detail, the EDIS hour — Gate 002. [conflicts.md]

## Assumptions requiring Architect approval (ADR-0007)
- AS-0001 commission schedule: PERMANENTLY WITHDRAWN at R3. AS-0002..AS-0005 still await Architect approval.
- AS-0002 CGT windows per B.1 for backtests crossing regime boundaries (now refined: default boundary 2026-09-16 per RULING 5, both boundaries carried).
- AS-0003 close-out 20% scenario-only, never baseline cost (status decision open to the Architect with the 20% primary-anchored).
- AS-0004 engine scope = long-only, cash, T+2 (per ADR-0002).
- AS-0005 calendar/costs/bands as effective-dated configs (ADR-0004).

## Data feasibility
Feasible but unproven: official sources (nepalstock.com, sebon.gov.np, cdsc.com.np, nrb.org.np) — sebon.gov.np and cdsc.com.np PDFs now repeatedly fetched via curl --http1.1 + browser UA (A59-A62, A67-A69); nepalstock.com listing APIs 401 without the SPA accessToken (D17, re-confirmed at R3.5c with 6 endpoints). Unofficial API libraries (NepseUnofficialApi, NepseAPI-Unofficial), NepseAlpha adjusted exports, floorsheet depth, survivorship/delisting datasets: **PENDING Gate 002 audit**. No data source is approved for engine use yet. Register part 3 now carries: ShareHub D14 (LOCATED; candidate daily price spine; isAdjust non-functional → unadjusted prices), viking303 D15 (Kaggle floorsheet backfill, CC0) + D16 (GitHub daily floorsheet + prices; license not cleared) — same merolagani upstream, NOT independent corroboration of each other. [data_source_inventory.md]

## Cost/tax model
Documented and effective-dated in [research/cost_tax_model.md](research/cost_tax_model.md); open items: C-01 effective-boundary confirmation (RULING 5 default 2026-09-16) + the A66 gazette text, the C-02 gazette amendment + dual-decimals reconciliation (RULING 2), C-07 residuals, the dividend schedule, bonus/right WACC mechanics, the contract-note reconciliation, the SEBON-fee dual form + transition date (RULING 7a), and the CDSC commission 0.0175% candidate-missing-cost determination (RULING 7b).

## Compliance
No AI/automated order placement (Aug 2026 SEBON directive, PRIMARY_CONFIRMED at A59; no official API). Human tickets only. No secrets/personal data/bulk raw data in Docs. [safety/compliance.md]

## RL summary
Contract sequencing: contextual bandit → offline constrained RL on the audited backtester. Literature verified at the 2026-12-03 verification pass (R1.6 SATISFIED); RL-on-NEPSE EXISTS: L01 (TUCL 2022 Double-DQN thesis) + L02 (RG BFI RL paper; Nepal provenance inferred, not confirmed — R3.6 record-only). No RL work before Gate 006. [research/literature/]

## Do-not-build list (until conditions cleared / Architect approval)
1. Any code in STONK `src/` (Gate 001 needs this lock APPROVED first).
2. Any order-execution integration (TMS/MeroShare automation) — permanent.
3. Any AI/automated order placement — permanent.
4. Any data pipeline/ingestion beyond read-only public endpoints before the Gate 002 audit (incl. floorsheet scraping, unofficial-API dependencies).
5. Cost/tax calculators hard-coding a single commission schedule or CGT window (must be effective-dated configs; both decimal representations; both CGT boundaries).
6. Backtest fills violating dated bands/halts (e.g., 15% band applied pre-2026-04-20) or using T+1/intraday/short/margin mechanics.
7. Any RL module (Gate 006, after audited backtester).
8. Corporate-action adjustment logic (blocker: the FORMULA and EX-DATE RULE remain UNKNOWN — the adjustment authority itself is now primary-anchored at A67, but no adjustment code until the Gate 002 determination lands; per architect RULING 8 the determination is EMPIRICAL DETERMINATION FIRST (unadjusted prices + the bonus/rights/cash ledger vs reference-price behaviour on ex-dates), with the operational circular as corroboration — a scheduled testable item, not an indefinite blocker; the candidate ex-price formula is a HYPOTHESIS, not a finding).

## Next gate (001) scope — skeleton + CI, reachability tests only
- Python 3.11+ skeleton: `src/stonk/{common,calendar,data,reference,costs,backtest,research,risk,execution,rl}` (empty modules or interfaces only), `scripts/`, `tests/`, `configs/{market_rules,costs,sources}.yaml` (effective-dated rows from this lock), pinned deps, GitHub Actions CI.
- Tests limited to reachability/config-loading (no market logic; no external network dependence in CI).
- CI green + evidence to Docs; branch `gate/001-*`; merge only after ARCHITECT approval.

## Publishing (resolved 2026-12-03T04:47–04:59Z / 10:32–10:44 NPT)
- The 403 repo-creation blocker was resolved by the USER creating both repos manually under `tool72826`: `Stonk` (private; GitHub displays the contract name STONK as "Stonk") and `Docs` (public). The Gate 000 bundle was pushed as the repos' initial content on 2026-12-03 (04:54–04:59Z UTC); the commit log is in [review/gate-000/commit_ledger.csv](review/gate-000/commit_ledger.csv) and [PROJECT_STATE.md](PROJECT_STATE.md) §Commits, with the SHA-256 delivery manifest at [review/gate-000/MANIFEST.md](review/gate-000/MANIFEST.md).
