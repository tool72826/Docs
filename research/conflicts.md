# Conflicts Register — Gate 000

Last updated: 2026-12-03 (verification pass 10:36–10:45 UTC / 16:21–16:30 NPT; rows A38–A57, B24–B32, D01–D13, L01–L34). Each conflict lists the competing evidence (source IDs from source_register.csv), current status, and required resolution path. No conflict may be silently resolved in engine code; unresolved build-critical conflicts stay in the do-not-build list of RESEARCH_LOCK.md.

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
  - **Verification-pass update (2026-12-03):** the gazette *publication event* of the 50% exemption is now corroborated by two independent social/CA posts [B28, B29]; the sequence context is the MoF 21-point action plan of 14 Sep 2026 [B32] followed by the effective date 22 Sep 2026; the **IRD FY 2083/84 rate page for natural persons (dated 22 Shrawan 2083) is located** [B25, PRIMARY_PENDING — PDF viewer, content retrieval queued Gate 002]. Window-3 rates (5%/3.75%) further corroborated [B26, B29, B30]; window-2 rates (10%/7.5%) corroborated at Bill stage [B27]. The exact gazette date (Asoj 5 vs Bhadra 31) remains open pending nepalrajpatra.gov.np retrieval.
- **Status: RESOLVED for modelling (windowed rates), OPEN for primary confirmation (IRD PDF + gazette text).** Build-critical for the tax module → gate 003 condition.

## C-02 Broker commission schedule — **RESOLVED** (0.36/0.33/0.31/0.27/0.24 effective Jestha 1, 2081)
- **Resolution (2026-12-03 verification pass):** the current schedule since **Jestha 1, 2081 (14 May 2024)** is the result of a **10% SEBON reduction**: **0.36% ≤ Rs 50,000; 0.33% Rs 50,000–500,000; 0.31% Rs 500,000–2M; 0.27% Rs 2M–10M; 0.24% > Rs 10M; min Rs 10** [B24 investopaper full table; A45 Nabil broker rate card; B31 nepsense; B04 ICE calculator (checked 2026-08-19); A46 Crystal Securities; A47/A48 dated ShareSansar news of the SEBON board decision].
- The earlier schedule was **0.40/0.37/0.34/0.30/0.27** (five tiers) [B24 "Earlier Broker Commission Rate" table] — the 0.40/0.37/0.34 figures that B09/B10/B11 attributed to "Jestha 2081" were in fact the **pre-2081** schedule (three-tier truncation of the five-tier table). ICE (B04) was correct all along; no post-2081 reduction remained unexplained.
- Residual (Gate 002): the SEBON commission directive text itself (primary) + a second broker rate card to confirm tier boundaries verbatim.
- **AS-0001 is factually superseded** — the confirmed current schedule is ~10% *lower* than the assumed 0.40/0.37/0.34 ceiling; costs config carries both dated schedules. ADR-0007/AS-0001 status decision belongs to the Architect (ADR-0008 #3).
- **Impact on cost model:** see cost_tax_model.md §1.1 (both dated schedules now modelled); worked example recomputed.

## C-03 Pre-Apr-2026 index circuit-breaker regimes — **RESOLVED** (time-tiered 4%/5%/6% regime confirmed)
- New regime (since 20 Apr 2026) is consistent across sources: ±5% within first 2 hours → 15-minute halt; ±8% any time → close for day [A02, A07, A08, A09; re-corroborated A42, A43, A44].
- **Resolution (2026-12-03 verification pass):** the pre-2026-04-20 regime was **time-tiered**: **4% either way during 11:00–12:00 → 20-minute halt; 5% during 12:00–13:00 → 40-minute halt; 6% after 13:00 → trading stopped for the day** [A38 nepsense; A39 myrepublica; A40 firdieye 2020 table; A41 dated ShareSansar event report 2025-09-18 confirming the 4%-first-hour 20-minute rule still active]. A10's "5% within first hour" was the outlier reading (likely a mis-dated account of the 12:00–13:00 tier or of the 2020 transition).
- Residual (Gate 002): the exact start date of the 4%/5%/6% regime (2020 or earlier — A40 dated 2020-05) is not pinned; only needed if backtests extend that far back. NEPSE circulars/notices by date to be catalogued at Gate 002. Forward simulation uses the new regime only.

## C-04 Trading hours April 2026: "9:00–17:00" vs 11:00–15:00 — RESOLVED
- "9 am–5 pm" reports are government office hours under the new Cabinet schedule; trading remains 11:00–15:00 (pre-open 10:30–11:00) [A01, A02]. No action needed.

## C-05 CGT "earlier rates" reporting inversion — RESOLVED (as reporting error)
- Rising Nepal's 30 May 2026 article states the pre-Bill rates as 5% (within 365 days) / 7.5% (more than 365 days) [B12], which contradicts the corroborated FY2082/83 regime (5% long / 7.5% short) [B04, B17, B20]. kharchapatra explicitly warns "some news write-ups have printed the new rates swapped" [B01]. Treated as an inverted-reading reporting error; the corroborated multi-source regime stands.

## C-06 IPO opening range basis — RESOLVED (Feb 2026 change; primary notice pending)
- Pre-Feb-2026: net-worth-per-share to 3× NW [A03]. From Feb 2026: face value to 3× face (Rs 100–300) for positive-NW issuers; NW to 3× NW for below-face issuers [A03]. Single detailed source; NEPSE primary notice to be fetched at Gate 002.

## C-07 Close-out penalty magnitude — **RESOLVED** (20% of trade value; multi-source corroborated)
- **Resolution (2026-12-03 verification pass):** the close-out penalty is **20% of the total trade value**, now corroborated by five independent sources [A24 original; A50 risepaisa CDSC guide ("CDSC imposes a severe mandatory statutory penalty of 20% of the total trade value (known as the Close-Out penalty), debited directly from your bank balance"); A51 onlinekhabar; A52 myrepublica ("sellers are required to pay 20 percent of the transaction amount as compensation to the buyer"); A53 nepalrate]. EDIS deadline corroborated as **T+1** (by ~10:00 AM / early afternoon T+1 per brokers) [A50, A53, A24, A26].
- Five-year realized close-out total Rs 486.3M with FY-wise breakdown (2077/78: 153.5M; 2078/79: 97.8M; 2079/80: 41.7M; 2080/81: 66.5M; 2081/82: 126.8M) [A25]; **Auto-EDIS feasibility study submitted by CDSC to SEBON (Nov 2026)** — initially for secondary-market purchases only, pending power-of- attorney/consent questions [A25].
- Residual (Gate 002): CDSC bylaw text (primary) for the 20% figure and the 25% split detail truncated in A52; AS-0003's scenario-only treatment unchanged until primary confirmation.
