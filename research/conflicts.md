# Conflicts Register — Gate 000

Last updated: 2026-12-03. Each conflict lists the competing evidence (source IDs from source_register.csv), current status, and required resolution path. No conflict may be silently resolved in engine code; unresolved build-critical conflicts stay in the do-not-build list of RESEARCH_LOCK.md.

## C-01 CGT rates on listed shares: "5/3.75 vs 7.5/5 vs 10/7.5" — RESOLVED (effective-date windows); primary confirmation pending
- **Competing claims found in the wild:** (a) 3.75% long / 5% short [B01, B03, B14]; (b) 5% long / 7.5% short [B04, B17, B20]; (c) 7.5% long / 10% short [B01, B02, B12, B13, B16].
- **Resolution:** all three are real regimes under different effective windows:
  1. FY 2082/83 until 16 Jul 2026: 5% (>365d) / 7.5% (≤365d) [B04, B17, B20]
  2. Finance Act 2083, from Shrawan 1, 2083 (17 Jul 2026): 7.5% (>365d) / 10% (≤365d) [B01, B02, B12]
  3. Cabinet cut under s.18(1) Finance Act 2083 gazetted Asoj 5, 2083, effective 22 Sep 2026 (50% exemption): 3.75% (>365d) / 5% (≤365d) [B01, B03, B14]
- **Corroboration:** kharchapatra (fetched, updated 20 Oct 2026) provides the full timeline; sajiloshare (fetched 15 Sep 2026) independently reflects window 2 as then-current; careerkyt reflects window 3 as current; ICE reflects window 1 (its CGT text was not updated for the Finance Act).
- **Residuals (open):**
  - Gazette date discrepancy: Asoj 5, 2083 [B01] vs Bhadra 31, 2083 [B15] — possibly two notices or a reporting error.
  - All evidence secondary. Required: Finance Act 2083 text (MoF/Nepal Gazette), IRD rate schedule, or a CA-firm rate card for FY 2083/84 (PKF FY 2082/83 card found [B19] but not retrieved).
- **Status: RESOLVED for modelling (windowed rates), OPEN for primary confirmation.** Build-critical for the tax module → gate 003 condition.

## C-02 Broker commission schedule: 0.40/0.37/0.34 vs 0.36/0.33/0.30 — OPEN
- Jestha 2081 (effective 14 May 2024) schedule per multiple sources: 0.40% (≤Rs 50,000), 0.37% (Rs 50,000–500,000), 0.34% (>Rs 500,000), min Rs 10 [B09, B10, B11].
- ICE calculator, "rates checked on 2026-08-19 against licensed broker rate cards published under the SEBON schedule of Jestha 2081": 0.36% at Rs 50,000, 0.33% at Rs 50,001+ [B04] — implies a later reduction (possibly 0.36/0.33/0.30) not documented in the other sources.
- ICE's CGT text is demonstrably stale (window 1 rates), so its commission figures may also be stale, OR they may reflect a genuine post-2081 SEBON reduction. Cannot be resolved without the SEBON commission directive or current broker rate cards.
- **Resolution path:** Gate 002 — fetch SEBON commission directive(s) and 2+ current broker rate cards (linch.com.np, crystalsecurities.com, nabilstockdealer.com.np) and effective-date them.
- **Interim default (AS-0001, needs Architect approval):** model the higher 0.40/0.37/0.34 schedule as the ceiling; costs config must be effective-dated so the resolved schedule is a data change.

## C-03 Pre-Apr-2026 index circuit-breaker regimes — OPEN (historical periods only)
- New regime (since 20 Apr 2026) is consistent across sources: ±5% within first 2 hours → 15-minute halt; ±8% any time → close for day [A02, A07, A08, A09].
- Older regimes conflict: 4%/5%/6% with 20-min/40-min halts and same-day close at 6% [A12]; 4% during first hour → 20-minute halt [A11]; 5% within first hour → halt [A10]; undated SEBON revision proposal quoting 15-minute halt at 5% [A09].
- **Resolution path:** Gate 002/003 — NEPSE circulars/notices by date; only needed for historical backtest fidelity (pre-2026-04-20 halts). Forward simulation uses the new regime only.

## C-04 Trading hours April 2026: "9:00–17:00" vs 11:00–15:00 — RESOLVED
- "9 am–5 pm" reports are government office hours under the new Cabinet schedule; trading remains 11:00–15:00 (pre-open 10:30–11:00) [A01, A02]. No action needed.

## C-05 CGT "earlier rates" reporting inversion — RESOLVED (as reporting error)
- Rising Nepal's 30 May 2026 article states the pre-Bill rates as 5% (within 365 days) / 7.5% (more than 365 days) [B12], which contradicts the corroborated FY2082/83 regime (5% long / 7.5% short) [B04, B17, B20]. kharchapatra explicitly warns "some news write-ups have printed the new rates swapped" [B01]. Treated as an inverted-reading reporting error; the corroborated multi-source regime stands.

## C-06 IPO opening range basis — RESOLVED (Feb 2026 change; primary notice pending)
- Pre-Feb-2026: net-worth-per-share to 3× NW [A03]. From Feb 2026: face value to 3× face (Rs 100–300) for positive-NW issuers; NW to 3× NW for below-face issuers [A03]. Single detailed source; NEPSE primary notice to be fetched at Gate 002.

## C-07 Close-out penalty magnitude — OPEN (single source)
- 20% of total trade value on short delivery from missed EDIS [A24], single-source; CDSC bylaw text not retrieved. The Rs 486.3M five-year close-out total [A25] confirms penalties are large and recurring but not the rate. Modelled as AS-0003 (needs approval) and excluded from baseline cost assumptions until confirmed.
