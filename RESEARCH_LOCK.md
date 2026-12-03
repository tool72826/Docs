# RESEARCH_LOCK — Gate 000

- Generated: 2026-12-03 (research session 03:46–05:10 UTC / 09:31–10:55 NPT); published to github.com/tool72826/Docs at 2026-12-03T04:59:00Z / 10:44:00 NPT
- Author: GLM (implementer, GitHub `tool72826`)
- Status: **PASS_WITH_CONDITIONS** — published; **WAITING_ARCHITECT_REVIEW**. No self-approval: Gate 000 closes only with ARCHITECT verdict.

## Verdict

**PASS_WITH_CONDITIONS** for the Gate 000 research pass. The Gate cannot be closed yet because (a) it is now **WAITING_ARCHITECT_REVIEW** — the bundle is published at github.com/tool72826/Docs and awaits the Architect's verdict — and (b) the conditions below must be resolved or approved. (The publish step was briefly blocked: the connected GitHub token lacked repository-creation scope (403); the user created both repos manually on 2026-12-03 — evidence in [PROJECT_STATE.md](PROJECT_STATE.md).) Full evidence: [source_register.csv](source_register.csv) (60 sources, verbatim quotes), [research/verified_facts.md](research/verified_facts.md), [research/conflicts.md](research/conflicts.md).

## Build-critical facts (with tags and conditions)

| # | Fact | Value | Tag | Condition |
| --- | --- | --- | --- | --- |
| 1 | Trading week/sessions | Mon–Fri from 2026-04-06 (was Sun–Thu); pre-open 10:30–11:00 (±5% band), continuous 11:00–15:00; closed Sat/Sun/holidays | SECONDARY_VERIFIED | Fetch NEPSE primary notice at Gate 002 |
| 2 | Daily price band | ±10% → **±15%** on 2026-04-20 | SECONDARY_VERIFIED | Primary notice |
| 3 | Index circuit breakers (new) | ±5% in first 2h → 15-min halt; ±8% any time → day close (since 2026-04-20) | SECONDARY_VERIFIED | Primary notice; pre-2026 regimes CONFLICTED (C-03) — needed for historical backtests |
| 4 | Settlement | T+2 (T+1 is pipeline-only, no date) | SECONDARY_VERIFIED | — |
| 5 | SEBON fee / DP charge | 0.015% both sides / Rs 25 per scrip per transfer day | SECONDARY_VERIFIED | — |
| 6 | Broker commission schedule | 0.40/0.37/0.34 (Jestha 2081) vs 0.36/0.33 (checked 2026-08-19) | **CONFLICTED** (C-02) | Resolve via SEBON directive + broker rate cards before Gate 003; interim AS-0001 = higher schedule |
| 7 | CGT (resident individuals, listed) | Windows: 5/7.5 (≤2026-07-16) → 7.5/10 (2026-07-17–09-21) → **3.75/5 (≥2026-09-22)**; final tax, withheld at settlement; WACC basis; 365-day boundary from buy settlement; oldest lots first | SECONDARY_VERIFIED (resolved conflict) | Primary confirmation (Finance Act 2083, Gazette, IRD); gazette-date discrepancy Asoj 5 vs Bhadra 31 (C-01) |
| 8 | Dividend tax | 5% final WHT (resident companies) | SECONDARY | Confirm FY 2083/84 schedule |
| 9 | EDIS window / close-out | EDIS by ~10:00 T+1/T+2 morning; missed → Short Delivery + close-out (20% of trade value, single source) | SECONDARY_VERIFIED / UNKNOWN (penalty) | CDSC bylaw text (C-07, AS-0003) |
| 10 | AI/algo orders | Suspended by SEBON directive Aug 2026; no official TMS API | SECONDARY_VERIFIED | Directive text; hard compliance constraint already adopted |
| 11 | Intraday/short/SLB/margin | Not live; draft Intraday Regulations 2083 (2026-11-05, comments to 2026-11-20) | SECONDARY_VERIFIED | Scope stays long-only + cash |
| 12 | IPO listing-day opening range | Face value to 3× face (Rs 100–300) from Feb 2026 (positive-NW issuers) | SECONDARY_VERIFIED (single detailed source) | NEPSE primary notice |
| 13 | Corporate-action adjustment formula & ex-date rule | — | **UNKNOWN** | Gate 002 blocker for reference layer |
| 14 | Lock-in durations by category | — | **UNKNOWN** | Gate 002 (SEBON directives) |
| 15 | Broker commission split | 79.4% broker / 20% NEPSE / 0.6% SEBON of paid commission | SECONDARY_VERIFIED | — |

## Conflicts
- **C-01 CGT (5/3.75 vs 7.5/5 vs 10/7.5): RESOLVED** as effective-date windows (all three regimes real; current = 5%/3.75%). Residual: primary text + gazette-date discrepancy. [conflicts.md]
- **C-02 commission schedule: OPEN** (0.40/0.37/0.34 vs 0.36/0.33). Interim AS-0001.
- **C-03 pre-Apr-2026 circuit breakers: OPEN** (historical periods only).
- **C-07 close-out penalty magnitude: OPEN** (single source).

## Assumptions requiring Architect approval (ADR-0007)
- AS-0001 commission = Jestha-2081 schedule (higher) until C-02 resolves.
- AS-0002 CGT windows per B.1 for backtests crossing regime boundaries.
- AS-0003 close-out 20% scenario-only, never baseline cost.
- AS-0004 engine scope = long-only, cash, T+2 (per ADR-0002).
- AS-0005 calendar/costs/bands as effective-dated configs (ADR-0004).

## Data feasibility
Feasible but unproven: official sources (nepalstock.com, sebon.gov.np, cdsc.com.np, nrb.org.np) located but not fetched this session (web budget); unofficial API libraries (NepseUnofficialApi, NepseAPI-Unofficial), NepseAlpha adjusted exports, floorsheet depth, survivorship/delisting datasets: **PENDING Gate 002 audit**. No data source is approved for engine use yet. [data_source_inventory.md]

## Cost/tax model
Documented and effective-dated in [research/cost_tax_model.md]; open items = C-01 primary confirmation, C-02, C-07, dividend schedule, bonus/right WACC mechanics, contract-note reconciliation.

## Compliance
No AI/automated order placement (Aug 2026 SEBON directive; no official API). Human tickets only. No secrets/personal data/bulk raw data in Docs. [safety/compliance.md]

## RL summary
Contract sequencing: contextual bandit → offline constrained RL on the audited backtester. Literature verification NOT performed this session (web budget); candidate bibliography published as UNVERIFIED with queued queries; "RL-on-NEPSE paper exists?" remains UNKNOWN. No RL work before Gate 006. [research/literature/]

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
