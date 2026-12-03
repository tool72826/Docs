# Architecture Constraints (Pass E) — Gate 000

Derived from the STONK contract plus facts established in this research pass (see research/verified_facts.md). These constrain all later gates; changes require an Architect decision.

## 1. Position/venue scope
- **Long-only + cash** until intraday/short/SLB/margin trading is in force AND re-audited (currently draft-only: Intraday Trading Regulations 2083 released 2026-11-05 for comment [A18, A19]).
- **Human tickets only**: no automated order placement, ever. There is no official TMS API [A16] and SEBON's Aug 2026 directive suspends AI-based order entry [A13, A14]. LLM = features, never the trader. This is a regulatory constraint, not a preference.

## 2. Backtester = single source of truth
All research, signal evaluation and (later) RL training must run through ONE audited backtester that owns:
- Costs (effective-dated commission schedules [C-02], SEBON 0.015%, DP Rs 25, CGT windows [B.1])
- Settlement (T+2 unsettled cash; no T+1/intraday until in force [A.22, A.24])
- Bands and halts (±10% → ±15% on 2026-04-20; CB 5%/8% same date; dated regimes) — band-lock fills only, no fills outside the band
- Corporate-action adjustment (critical; formula still UNKNOWN — Gate 002 blocker)
- Calendar (Sun–Thu → Mon–Fri on 2026-04-06; Asia/Kathmandu; holiday notices; halt logging)
- Liquidity caps from floorsheet data (post-Gate 002)
- Walk-forward evaluation; no lookahead (tests required by contract)

## 3. Data layer
- Raw data immutable; no silent imputation; corporate actions reconciled to ex-price.
- No engine dependency on any unofficial API before the Gate 002 data audit (survivorship, adjustment method, floorsheet depth, ToS).
- Regime metadata (band/CB/tax/week changes) must travel with all price history.

## 4. Risk & execution
- Dashboard + tickets + human approval + journal + kill switch (Gate 005) precede any live decision support.
- Settlement-failure risk (EDIS/close-out, A.8) is a modelled risk, not an ignored one.

## 5. Known structural risks
- Regulatory churn (2026: week, band, CB, IPO-range, tax×2, AI-order directive all changed in 12 months) → all market rules must live in effective-dated configs (`configs/market_rules.yaml`, `costs.yaml`, `sources.yaml`), never in code.
- Floorsheet data availability depth and ToS risk for scraped sources.
- Small-liquidity small caps + band-locked fills → execution realism dominates strategy quality.

## 6. STONK module layout (from contract; for Gate 001)
`src/stonk/{common, calendar, data, reference, costs, backtest, research, risk, execution, rl}` + `scripts/` + `tests/` + `configs/` + `data/` (gitignored). Python 3.11+, pinned deps, determinism + provenance. **No engine code before Gate 000 lock approval — this file is documentation only.**
