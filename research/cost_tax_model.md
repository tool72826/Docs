# NEPSE Cost & Tax Model — Gate 000

Last updated: 2026-12-03. All rates are effective-dated; the engine MUST load these from `configs/costs.yaml` (effective-dated), never hard-code. Statuses reference source_register.csv.

## 1. Per-transaction fee stack (secondary market, ordinary equity trades)

### 1.1 Both sides (buy and sell)

**Broker commission** (ceiling schedule set by SEBON; brokers may charge less):
- Applied to the **whole turnover at the rate of the slab the total falls into** (not marginal) [B04].
- **CONFLICTED (C-02) — two candidate schedules:**
  - Schedule A (Jestha 2081, effective 2024-05-14; multi-source) [B09, B10, B11]:
    | Turnover (Rs) | Rate |
    | --- | --- |
    | ≤ 2,500 | flat Rs 10 |
    | 2,500 – 50,000 | 0.40% |
    | 50,000 – 500,000 | 0.37% |
    | > 500,000 | 0.34% |
  - Schedule B (per ICE, checked 2026-08-19) [B04]: 0.36% at Rs 50,000; 0.33% at Rs 50,001+ (slab boundaries per Schedule A, each 0.03–0.04 pp lower; top slab unverified).
- Internal split of the paid commission (informational; no extra investor cost): **79.4% broker / 20% NEPSE exchange fee / 0.6% SEBON** [B05, B06].
- Interim default: **AS-0001 — model Schedule A (higher) until C-02 is resolved.**

**SEBON transaction fee:** **0.015% of transaction amount, on every buy AND sell** [B04, B05, B07, B08]. `SECONDARY_VERIFIED`

### 1.2 Sell side only

**DP transaction charge:** **Rs 25 per scrip per transfer day** (collected by the depository participant) [B04, B05, B07]. `SECONDARY_VERIFIED`

**Capital gains tax (resident individuals, SEBON-listed securities):** final tax on the **gain** (sale proceeds − WACC cost basis), withheld at settlement by the broker/NEPSE pipeline [B02, B04, B16]. Rates by effective window (C-01 RESOLVED, primary confirmation pending):

| Effective window | Held ≤ 365 days | Held > 365 days |
| --- | --- | --- |
| ≤ 2026-07-16 (FY 2082/83) | 7.5% | 5% |
| 2026-07-17 – 2026-09-21 | 10% | 7.5% |
| **≥ 2026-09-22 (current)** | **5%** | **3.75%** |

- Resident entities: 10%; others/non-residents: 25% [B01].
- Holding period counted **in days from buy settlement; exactly 365 days = short (higher) rate** [B04].
- Cost basis: **WACC** recorded in MeroShare (includes buy-side charges); oldest lots sold first [B02, B04]; bonus/right shares lower WACC and raise later gain [B01].
- CGT mechanics marked `SECONDARY_VERIFIED`; IRD confirmation is a Gate 002/003 condition.

### 1.3 Settlement failure (risk modelling, not baseline cost)
- Missed EDIS → Short Delivery → close-out penalty **reported as 20% of trade value** (single source; AS-0003 pending approval) [A24]; five-year realized close-out total Rs 486.3M across the market [A25]. Excluded from baseline costs; scenario-only.

## 2. Account-level (annual/one-off) — context for strategy sizing, not per-trade costs
- Demat opening: Rs 50–150 one-time; demat maintenance: Rs 100/yr; MeroShare: Rs 50/yr; pledge (rokka): Rs 50/company; max 2 demat accounts per citizen [A24]. `SECONDARY` (single detailed source)

## 3. Dividend tax
- Dividends from resident companies: final withholding **5%** [B18]. `SECONDARY` — confirm against Finance Act 2083 schedule; mutual-fund rates unverified.

## 4. Worked example (round trip, resident individual, post-2026-09-22 rates)

Buy 100 units at Rs 500 (turnover Rs 50,000); sell at Rs 600 (Rs 60,000) within 365 days.

Schedule A (default assumption):
- Buy: commission 0.40% × 50,000 = Rs 200; SEBON fee 0.015% = Rs 7.50 → all-in buy cost **Rs 50,207.50** (WACC basis per MeroShare [B04])
- Sell: commission 0.37% × 60,000 = Rs 222; SEBON fee = Rs 9; DP = Rs 25
- CGT: gain = 60,000 − 50,207.50 = Rs 9,792.50 → 5% (short) = **Rs 489.63**
- Net proceeds: 60,000 − 222 − 9 − 25 − 489.63 = **Rs 59,254.37**; round-trip PnL **+Rs 9,046.87** (≈ 18.0% on all-in cost; ≈ Rs 953.13 total friction ≈ 1.6% of sale value)

Schedule B (if C-02 resolves that way): buy commission Rs 180; sell commission Rs 198; CGT gain 60,000 − 50,187.50 = 9,812.50 → Rs 490.63; friction ≈ Rs 902.63. Differences are small but systematic — resolve before Gate 003 sign-off.

## 5. Open items (Gate 002/003 conditions)
1. Primary confirmation of CGT windows (Finance Act 2083, Nepal Gazette Asoj 5 vs Bhadra 31 discrepancy, IRD schedule) — C-01.
2. Commission schedule resolution (C-02) via SEBON directive + current broker rate cards.
3. Close-out penalty 20% via CDSC bylaws — C-07 / AS-0003.
4. Dividend tax FY 2083/84 schedule + mutual-fund dividend rate.
5. WACC mechanics for bonus/right shares (cost attribution of bonus units) from IRD/MeroShare documentation.
6. Reconcile model against a real contract note [B23].
