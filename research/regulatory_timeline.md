# Nepal Capital Market Regulatory Timeline — Gate 000 Research Pass

Last updated: 2026-12-03 (verification pass 10:36–10:45 UTC). Dates are AD with Bikram Sambat (BS) where the source gives it. Items marked (P) still need primary-source confirmation (notice/gazette text); everything else is SECONDARY_VERIFIED (2+ independent sources) or SECONDARY (single source) per source_register.csv.

## Historical context
- 2010-12-22: CDS and Clearing Ltd. (CDSC) established as the central depository [A33] (P — official SEBON handbook PDF, not yet fetched).
- 2020-05 (or earlier) – 2026-04-19: pre-Apr-2026 index circuit breakers — **time-tiered 4%/5%/6%** (4% during 11:00–12:00 → 20-min halt; 5% during 12:00–13:00 → 40-min halt; 6% after 13:00 → day stop) [A38, A39, A40 (2020-05 table), A41 (dated event 2025-09-18)] (P — exact regime start date unpinned; catalogued at Gate 002 only if backtests reach that far).
- 2024-05-07: SEBON board decision announced — **10% reduction in stockbroker commission rates** [A47].
- 2024-05-14 (Jestha 01, 2081): reduced commission schedule effective — **0.36/0.33/0.31/0.27/0.24** (min Rs 10), replacing 0.40/0.37/0.34/0.30/0.27 [B24, A45, A48, B31; C-02 RESOLVED] (P — SEBON directive text).
- FY 2082/83 (≈2025-07-17 to 2026-07-16): listed-share CGT for resident individuals 5% (>365d) / 7.5% (≤365d) [B04, B17, B20].

## 2026 sequence (the year that rebuilt the market's operating rules)
- **2026-02 (Magh/Falgun 2082):** NEPSE begins setting IPO listing-day opening ranges from **face value** (Rs 100–300 for positive-NW issuers) instead of net-worth-per-share basis [A03]. (P pending)
- **2026-04-05:** Cabinet decision — government offices move to Sat+Sun weekend, 9:00–17:00 [A01].
- **2026-04-06:** NEPSE board (meeting 5 April) aligns the exchange: trading week becomes **Monday–Friday** (from Sunday–Thursday 11:00–15:00; sessions remain pre-open 10:30–11:00, continuous 11:00–15:00) [A01, A02, A03].
- **2026-04-20:** (a) daily per-stock price band widened **±10% → ±15%** [A02, A04, A05, A06]; (b) new index circuit breakers: **±5% within first 2 hours → 15-min halt; ±8% any time → market closes for the day** (replacing the 4%/5%/6% system) [A02, A07, A08]. (P pending)
- **2026-05-28/30:** Finance Bill 2083 presented with the FY 2083/84 budget: listed-share CGT raised and made **final** — 7.5% (>1yr) / 10% (≤1yr) [B12, B13, B16, B22].
- **2026-07-17 (Shrawan 1, 2083):** Finance Act 2083 rates in force: 7.5% (>365d) / 10% (≤365d) [B01, B02].
- **2026-08-26:** SEBON issues broad directives incl. **suspension of AI-based order entry** in TMS until a framework exists, plus a directive to study enabling AI-based trading [A13, A14, A15, A17]. (P pending — directive text)
- **2026-09-14:** MoF publishes a **21-point capital-market action plan** (incl. the proposal to cut the CGT on shares in half) [B32] (P pending).
- **2026-09-21/22 (Asoj 5/6, 2083):** Nepal Gazette publishes the Cabinet cut under s.18(1) Finance Act 2083 — **50% CGT exemption** on listed-share gains for resident individuals → effective rates **3.75% (>365d) / 5% (≤365d)** [B01, B03, B14; gazette *publication event* corroborated B28, B29]. Gazette-date discrepancy (Asoj 5 vs Bhadra 31, 2083) flagged in C-01. (P pending — gazette text)
- **2026-11-05:** SEBON publishes draft **Securities Intraday Trading Regulations, 2083**; comments until **2026-11-20** [A18, A19]. Not in force.
- **2026-11-25:** Auto-EDIS feasibility study by CDSC submitted to SEBON (would remove the manual EDIS step that drives close-out penalties; Rs 486.3M paid over five years) [A25].

## Pipeline (announced/drafted, no start dates — do not model)
- **T+1 settlement** — SEBON "Foundation Building" phase covering 2026–2027 [A20, A21, A23].
- **Intraday trading** — draft regs 2083 out for comment [A18, A19].
- **Short selling / margin / SLB** — referenced as planned reforms; no live framework [A20, A21].
- **Primary market reform** — book building with 50-kitta minimum [A36]; draft Rs-100 net-worth IPO threshold [A35]; SEBON primary-market white paper [A37].
- **Auto-EDIS** — CDSC feasibility to SEBON [A25].
- **Promoter-sale disclosure** — threshold raised to 15% of holdings, notice 5 trading days, validity 3 months [A28] (P pending; social snippet only).

## Engine implications
1. **Calendar regime switch:** 2026-04-06 (week Sun–Thu → Mon–Fri). Holiday calendars per NEPSE notices.
2. **Band regime switch:** 2026-04-20 (±10% → ±15%); circuit-breaker regime switch same date.
3. **Tax regime switches:** 2026-07-17 and 2026-09-22 (CGT windows) — backtests crossing these dates must switch rates per trade date; CGT is per-lot from buy settlement date.
4. **Settlement stays T+2**; do not model T+1/intraday/short/margin until in force (re-audit when enacted).
5. **No AI/automated orders** (Aug 2026 directive) — decision-support + human tickets only.
