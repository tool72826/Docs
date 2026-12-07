# RESEARCH_LOCK — Gate 000

- Generated: 2026-12-03 (research session 03:46–05:10 UTC / 09:31–10:55 NPT); published to github.com/tool72826/Docs at 2026-12-03T04:59:00Z / 10:44:00 NPT
- Updated: 2026-12-07 (R3.4c2 — refreshed to the true current state: R3 verdict, done/outstanding lists, register counts, Drive disposition; stale conflict/assumption/literature states corrected)
- Author: GLM (implementer, GitHub `tool72826`)
- Status: **REVISION_REQUIRED** — Gate 000 **OPEN**, round R3 in progress (architect verdict relayed 2026-12-04; refreshed to the true current state at R3.4c2, 2026-12-07). No self-approval: Gate 000 closes only with ARCHITECT verdict.

## Verdict

**Gate 000 OPEN — REVISION_REQUIRED — round R3 in progress.** Updated to the true current state 2026-12-07 (R3.4c2); the original 2026-12-03 verdict PASS_WITH_CONDITIONS — published, WAITING_ARCHITECT_REVIEW — is superseded by the Architect's R3 verdict. No self-approval: Gate 000 closes only with the Architect's APPROVED verdict relayed by the USER.

- **Done:** Step 0, R3.1, R3.2, R3.3, R3.4a, R3.4b, R3.4b2, R3.4b3, R3.4c1, R3.4c2.
- **Outstanding:** R3.5a, R3.5b, R3.5c, R3.6 (record only).
- **Register:** 139 data rows = 60 (part 1, [source_register.csv](source_register.csv)) + 79 (part 2, [source_register_part2.csv](source_register_part2.csv)); status counts: PRIMARY_CONFIRMED 2, SOURCE_CONFIRMED 25, SECONDARY_VERIFIED 34, SECONDARY 65, PRIMARY_PENDING 4, CONFLICTED 5, UNKNOWN 3, LOCATED 1, ASSUMPTION 0.
- **Drive:** connectivity confirmed by USER; write path untested; DVC deferred to Gate 002 by gate discipline (not by permissions).
- Full evidence: [research/verified_facts.md](research/verified_facts.md), [research/conflicts.md](research/conflicts.md), [PROJECT_STATE.md](PROJECT_STATE.md) (R3 progress + commit table), [review/gate-000/verification_log.md](review/gate-000/verification_log.md).

## Build-critical facts (with tags and conditions)

| # | Fact | Value | Tag | Condition |
| --- | --- | --- | --- | --- |
| 1 | Trading week/sessions | Mon–Fri from 2026-04-06 (was Sun–Thu); pre-open 10:30–11:00 (±5% band), continuous 11:00–15:00; closed Sat/Sun/holidays | SECONDARY_VERIFIED | Fetch NEPSE primary notice at Gate 002 |
| 2 | Daily price band | ±10% → **±15%** on 2026-04-20 | SECONDARY_VERIFIED | Primary notice |
| 3 | Index circuit breakers (new) | ±5% in first 2h → 15-min halt; ±8% any time → day close (since 2026-04-20) | SECONDARY_VERIFIED | Primary notice (R3.5a); pre-2026 time-tiered regime established at SECONDARY_VERIFIED (C-03 RESOLVED) |
| 4 | Settlement | T+2 (T+1 is pipeline-only, no date) | SECONDARY_VERIFIED | — |
| 5 | SEBON fee / DP charge | 0.015% both sides / Rs 25 per scrip per transfer day | SECONDARY_VERIFIED | — |
| 6 | Broker commission schedule | 0.36/0.33/0.31/0.27/0.24 since 2024-05-14 (pre-2081: 0.40/0.37/0.34/0.30/0.27) | SECONDARY_VERIFIED (C-02 RESOLVED; ratified at R3) | SEBON directive primary text (R3.5a); AS-0001 permanently withdrawn |
| 7 | CGT (resident individuals, listed) | Windows: 5/7.5 (≤2026-07-16) → 7.5/10 (2026-07-17–09-21) → **3.75/5 (≥2026-09-22)**; final tax, withheld at settlement; WACC basis; 365-day boundary from buy settlement; oldest lots first | SECONDARY_VERIFIED (resolved conflict) | Primary confirmation (Finance Act 2083, Gazette, IRD) at R3.5b; gazette-date discrepancy Asoj 5 vs Bhadra 31 + the 2026-09-22 10%/7.5% claims (C-01) |
| 8 | Dividend tax | 5% final WHT (resident companies) | SECONDARY | Confirm FY 2083/84 schedule |
| 9 | EDIS window / close-out | EDIS by ~10:00 T+1/T+2 morning; missed → Short Delivery + close-out (20% of trade value, five sources) | SECONDARY_VERIFIED (C-07 resolved at secondary level) | CDSC bylaw primary text (R3.5a; AS-0003 scenario-only unchanged) |
| 10 | AI/algo orders | Suspended by SEBON directive Aug 2026; no official TMS API | SECONDARY_VERIFIED | Directive text; hard compliance constraint already adopted |
| 11 | Intraday/short/SLB/margin | Not live; draft Intraday Regulations 2083 (2026-11-05, comments to 2026-11-20) | SECONDARY_VERIFIED | Scope stays long-only + cash |
| 12 | IPO listing-day opening range | Face value to 3× face (Rs 100–300) from Feb 2026 (positive-NW issuers) | SECONDARY_VERIFIED (single detailed source) | NEPSE primary notice |
| 13 | Corporate-action adjustment formula & ex-date rule | — | **UNKNOWN** | Gate 002 blocker for reference layer |
| 14 | Lock-in durations by category | — | **UNKNOWN** | Gate 002 (SEBON directives) |
| 15 | Broker commission split | 79.4% broker / 20% NEPSE / 0.6% SEBON of paid commission | SECONDARY_VERIFIED | — |

ZERO build-critical regulatory facts are PRIMARY_CONFIRMED: trading week, price band, circuit breakers, CGT, commission and close-out penalty all remain SECONDARY_VERIFIED pending R3.5a/R3.5b official texts.

## Conflicts
- **C-01 CGT (5/3.75 vs 7.5/5 vs 10/7.5): RESOLVED** as effective-date windows (all three regimes real; current = 5%/3.75%). Residual: primary text + gazette-date discrepancy Asoj 5 vs Bhadra 31 + the 2026-09-22 10%/7.5% claims (R3.5b). [conflicts.md]
- **C-02 commission schedule: RESOLVED** (ratified at R3: 0.36/0.33/0.31/0.27/0.24 since 2024-05-14; pre-2081 0.40/0.37/0.34/0.30/0.27); SEBON directive primary text pending R3.5a.
- **C-03 pre-Apr-2026 circuit breakers: RESOLVED** (time-tiered 4%/5%/6% regime; accepted SECONDARY_VERIFIED at R3).
- **C-07 close-out penalty: RESOLVED at secondary level** (20% of trade value, five sources; accepted at R3); CDSC bylaw primary text pending R3.5a.

## Assumptions requiring Architect approval (ADR-0007)
- AS-0001 commission schedule: PERMANENTLY WITHDRAWN at R3 (C-02 resolved; ratified 0.36/0.33/0.31/0.27/0.24 since 2024-05-14). AS-0002..AS-0005 still await Architect approval.
- AS-0002 CGT windows per B.1 for backtests crossing regime boundaries.
- AS-0003 close-out 20% scenario-only, never baseline cost.
- AS-0004 engine scope = long-only, cash, T+2 (per ADR-0002).
- AS-0005 calendar/costs/bands as effective-dated configs (ADR-0004).

## Data feasibility
Feasible but unproven: official sources (nepalstock.com, sebon.gov.np, cdsc.com.np, nrb.org.np) located but not fetched this session (web budget); unofficial API libraries (NepseUnofficialApi, NepseAPI-Unofficial), NepseAlpha adjusted exports, floorsheet depth, survivorship/delisting datasets: **PENDING Gate 002 audit**. No data source is approved for engine use yet. Registered candidates since (register part 2): ShareHub D14 (LOCATED; candidate daily price spine; isAdjust non-functional → unadjusted prices), viking303 D15 (Kaggle floorsheet backfill, CC0) + D16 (GitHub daily floorsheet + prices; license not cleared) — same merolagani upstream, NOT independent corroboration of each other. [data_source_inventory.md]

## Cost/tax model
Documented and effective-dated in [research/cost_tax_model.md]; open items = C-01 primary confirmation (R3.5b), C-02 and C-07 primary directive/bylaw texts (R3.5a), dividend schedule, bonus/right WACC mechanics, contract-note reconciliation.

## Compliance
No AI/automated order placement (Aug 2026 SEBON directive; no official API). Human tickets only. No secrets/personal data/bulk raw data in Docs. [safety/compliance.md]

## RL summary
Contract sequencing: contextual bandit → offline constrained RL on the audited backtester. Literature verified at the 2026-12-03 verification pass (R1.6 SATISFIED); RL-on-NEPSE EXISTS: L01 (TUCL 2022 Double-DQN thesis) + L02 (RG BFI RL paper; Nepal provenance inferred, not confirmed — R3.6 record-only). No RL work before Gate 006. [research/literature/]

## Do-not-build list (until conditions cleared / Architect approval)
1. Any code in STONK `src/` (Gate 001 needs this lock APPROVED first).
2. Any order-execution integration (TMS/MeroShare automation) — permanent.
3. Any AI/automated order placement — permanent.
4. Any data pipeline/ingestion beyond read-only public endpoints before the Gate 002 audit (incl. floorsheet scraping, unofficial-API dependencies).
5. Cost/tax calculators hard-coding a single commission schedule or CGT window (must be effective-dated configs; C-02 unresolved).
6. Backtest fills violating dated bands/halts (e.g., 15% band applied pre-2026-04-20) or using T+1/intraday/short/margin mechanics.
7. Any RL module (Gate 006, after audited backtester).
8. Corporate-action adjustment logic (blocker: formula UNKNOWN).

## Next gate (001) scope — skeleton + CI, reachability tests only
- Python 3.11+ skeleton: `src/stonk/{common,calendar,data,reference,costs,backtest,research,risk,execution,rl}` (empty modules or interfaces only), `scripts/`, `tests/`, `configs/{market_rules,costs,sources}.yaml` (effective-dated rows from this lock), pinned deps, GitHub Actions CI.
- Tests limited to reachability/config-loading (no market logic; no external network dependence in CI).
- CI green + evidence to Docs; branch `gate/001-*`; merge only after ARCHITECT approval.

## Publishing (resolved 2026-12-03T04:47–04:59Z / 10:32–10:44 NPT)
- The 403 repo-creation blocker was resolved by the USER creating both repos manually under `tool72826`: `Stonk` (private; GitHub displays the contract name STONK as "Stonk") and `Docs` (public). The Gate 000 bundle was pushed as the repos' initial content on 2026-12-03 (04:54–04:59Z UTC); the commit log is in [PROJECT_STATE.md](PROJECT_STATE.md) §Commits and [review/gate-000/review_pack.md](review/gate-000/review_pack.md) §10, with the SHA-256 delivery manifest at [review/gate-000/MANIFEST.md](review/gate-000/MANIFEST.md).
