# Gate 002 - the moat submission (2026-12-30)

Composed programmatically from the moat bytes at tool72826/moat@5e988f8f2681986b4e4e3bf7c91ce9afeed6a87f
(the moat SHA, re-verified unchanged at GATE-002c; commit date 2026-12-30T18:38:23Z) per the
architect's GATE-002c item 1: the TRIAL-0008/0009/0010/0014/0017 result lines,
MEASURED_FINDINGS section 9 (which carries the ledger-defect taxonomy) and the GAPS
durability paragraph - every quoted byte machine-copied from the moat files, no
retyping. The four unlocated numbers (item 2) are dispositioned in the final
section. The moat's evidence tiers are its own (moat docs/EVIDENCE_TIERS.md);
nothing in this file upgrades a Docs register tag.

## The five trial result lines (verbatim from moat docs/TRIALS.jsonl)

### TRIAL-0008

```
{"id":"TRIAL-0008","tested_at":"2026-12-29T11:25:00Z","n_trials_so_far":8,"result":"Read-only run of scripts/parse-price-adjusted.ts (evidence_tier=SOURCE_CONFIRMED via ShareHub, NOT official nepalstock.com host; no config modified). Exact count matching /price\\s*adjusted|adjusted\\s*price/i in title: 511 (not 509). Note: title carries 0 Rs values; details carries 205 Rs values (306 truncated mid-HTML upstream -> UNPARSED_NO_RS). Kinds: BONUS=171, RIGHTS=16, CASH_ONLY=17, UNSPECIFIED_PCT=1 (ALICL 2022-09-18 'for 14.50%' — bonus_pct left null), UNPARSED_NO_RS=306. Date span all 511: 2022-01-18..2026-12-28 (2022:80, 2023:127, 2024:102, 2025:120, 2026:82). Date span 205 parsed with Rs: 2022-02-24..2026-12-28 (2022:31, 2023:77, 2024:35, 2025:2, 2026:60). Bonus formula |round(prev/(1+B/100),2) - adjusted| <= 0.01: n_parsed=171, n_exact=171, n_non_exact=0 (100.00%). Rights solve sub=(adjusted*(1+R)-prev)/R (n=16): FORWARD (R=rights_pct/100) min=99.988, p25=99.9973, median=100, p75=100.0019, max=100.01 (16/16 within Rs 1 of 100); REVERSE min=-113.3635, median=141.9625, max=369.0547 (5/16 within Rs 1 of 100, 7/16 multiple of 10). Cash-only notices (n=17, ALL mutual funds, 0 equities): adjusted_equals_prev=0, adjusted_lower_than_prev=17, implied_face_value min=p25=median=p75=max=10 (17/17 exact Rs 10).","sharpe":null,"dsr":null,"cpcv":null,"verdict":"CONFIRMED"}
```

### TRIAL-0009

```
{"id":"TRIAL-0009","tested_at":"2026-12-29T12:42:33.390Z","n_trials_so_far":9,"result":"Read-only run of extended scripts/parse-price-adjusted.ts (schema_version 1.1; evidence_tier=SOURCE_CONFIRMED via ShareHub, NOT official nepalstock.com; no config modified). Joined 171 parsed BONUS notices to corporate-actions.json dividend_announcement: symbol_fiscal_year=0 (0 notices carry FY text), nearest_120d_prior=147, unmatched=24. Partition of 147 matched rows: MISSING_LEDGER_PCT=12, EXCLUDED_BONUS_MISMATCH=4 (MANDU 2026-08-20 ledger 0 vs notice 10; SAMAJ 2023-08-04 ledger bonus=0.75/cash=14.25 swapped vs notice bonus=14.25; SMFDB 2023-06-04 precision 13.5628 vs 13.562753; ACLBSL 2022-03-30 ledger 21 vs notice 19.6206318). Clean groups (check: 3+83+45+4+12+24=171): Group A (cash==0, control) n=3, fits_bonus_only=3/3, fits_bonus_cash=3/3; Group B (cash>0 AND is_tax_cover, tol 0.005, uninformative) n=83, fits_bonus_only=83/83, fits_bonus_cash=0/83; Group C (cash>0 AND NOT is_tax_cover, DECISIVE) n=45, fits_bonus_only=45/45, fits_bonus_cash=0/45 (42/45 have ledger_cash_pct > 1%). Note: bonus_cash_pred used ledger_cash_pct directly as requested (Rs 100 face equivalent). Result settles equity cash treatment for combined bonus+cash price-adjusted notices under ShareHub-mirrored NEPSE notice text: NEPSE divides by (1 + bonus_pct/100) ONLY and does NOT subtract equity cash dividend.","sharpe":null,"dsr":null,"cpcv":null,"verdict":"CONFIRMED"}
```

### TRIAL-0010

```
{"id":"TRIAL-0010","tested_at":"2026-12-29T13:52:33.570Z","n_trials_so_far":10,"result":"Read-only run of extended scripts/parse-price-adjusted.ts (schema_version 1.2; evidence_tier=SOURCE_CONFIRMED via ShareHub, NOT official nepalstock.com; no config modified; ledger never rewritten). 1) Match-ambiguity audit over all 147 nearest_120d_prior matches: candidate-count histogram {1:78, 2:62, 3:6, 5:1} -> 78 unambiguous, 69 with >=2 raw dividend_announcement entries (only 1/147, MANDU 2026-08-20, has >=2 candidates with non-null bonus_pct/cash_pct; the other 68 are blank secondary rows). Group C (n=45, 42 with cash>1%): n_unambiguous=21, n_ambiguous=24 (0/24 have a second non-null pct candidate). Unambiguous Group C subset (n=21 >= 10): fits_bonus_only=21/21, fits_bonus_cash=0/21 -> CONFIRMED_BONUS_ONLY_INDEPENDENT_OF_MATCH_AMBIGUITY; ambiguous subset (n=24): 24/24 bonus-only, 0/24 bonus+cash. 2) Discrimination margin vs tol Rs 0.01: bonus_only_abs_diff_rs min=p25=median=p75=max=0.00; bonus_cash_abs_diff_rs all 45: min=0.03 (3x, NHDL 2022-12-23 cash=0.0263%), p25=4.33 (433x), median=6.02 (602x), p75=9.53 (953x), max=25.32 (2532x); cash>1% (n=42): min=1.18 (118x, NICA 2023-10-02 cash=1.52%), p25=4.54, median=6.28, max=25.32. 3) Ledger-defect taxonomy (ledger_rewritten=false): programmatic SWAPPED_FIELDS across 147 matched rows detected 1/147 (SAMAJ 2023-08-04, FY 2078/2079, bonus=0.75, cash=14.25, total=15, notice_bonus=14.25). Four verified cases: MISSING_BONUS (MANDU 2026-08-20), MARGINAL (GBIME 2026-09-21, adjustment-determination.json LOW conf dup snapshot), SWAPPED_FIELDS (SAMAJ 2023-08-04), REVISED_BONUS (ACLBSL 2022-03-30, ledger 21 vs notice 19.6206318); SMFDB (2023-06-04) kept separately as precision rounding (13.5628 vs 13.562753).","sharpe":null,"dsr":null,"cpcv":null,"verdict":"CONFIRMED"}
```

### TRIAL-0014

```
{"id":"TRIAL-0014","tested_at":"2026-12-30T06:06:16.326Z","n_trials_so_far":14,"result":"Read-only run of scripts/audit-trial-0014.ts (schema_version 1.0; evidence_tier=SOURCE_CONFIRMED via ShareHub, NOT official nepalstock.com; NO config writes; db/engine/trials.jsonl untouched) on tool72826/nepse-data@e6c2cdd (14,624 calendar entries, 144 prices files [104 post-2026-07-23], 981 history/daily files, 515 matched notices). Part 1 (weekend-match files & Sat/Sun row dates; mechanism NOT inferred): 2026-11-28.json (Sat, GILB, viking303-csv-post-2026-07-23): doc.date=2026-11-28, distinct_row_dates={2026-11-28:353}, all row.Date==file_date (353/353); 2026-12-05.json (Sat, SARBTM & SIKLES, viking303-csv-post-2026-07-23): doc.date=2026-12-05, distinct_row_dates={2026-12-05:361}, all row.Date==file_date (361/361); 2026-12-12.json (Sat, BGWT, viking303-csv-post-2026-07-23): doc.date=2026-12-12, distinct_row_dates={2026-12-12:360}, all row.Date==file_date (360/360). Across ALL 144 data/prices/*.json files (50,526 rows, 0 missing dates): 5 distinct Sat/Sun row dates across 5 files (all viking303-csv-post-2026-07-23, matching file_date and doc.date): 2026-07-26 (Sun, 353 rows), 2026-08-29 (Sat, 348 rows), 2026-11-28 (Sat, 353 rows), 2026-12-05 (Sat, 361 rows), 2026-12-12 (Sat, 360 rows); total Sat/Sun row occurrences = 1,775 (1,422 Saturday + 353 Sunday). Part 2 (9 TRIAL-0013 NO_MATCH_FOUND rows, book_closure join dropped, all post-2026-07-23 price files dated AFTER notice_date, tol Rs 0.01): 0/9 matched after notice_date (0/9 weekend matches; 0/9 same-day as notice; 0/9 before notice). Closest after-notice prev_close diffs: MLBBL 14.35 (2026-12-29:823 vs adj 837.35, 3 files), ANLB 350.86 (2026-12-29:4589.9 vs adj 4239.04, 3 files), NGPL 2.41 (2026-12-29:369 vs adj 366.59, 3 files), LLBS 7.49 (2026-12-29:761 vs adj 753.51, 5 files), SHPC 2.05 (2026-12-17:513.4 vs adj 515.45, 8 files), SHL 0.17 (2026-12-18:468.5 vs adj 468.33, 8 files), MDB 2.71 (2026-12-03:543 vs adj 545.71, 17 files), BHCL 2.40 (2026-10-06:512.4 vs adj 510, 53 files), CZBIL 0.62 (2026-10-08:203.9 vs adj 203.28, 53 files). Part 3 (BC+0 / BC+1 split excluding weekend-file matches; file_weekend and row_weekend agree on 37/37 rows): 4 excluded (all BC+1: BGWT 2026-12-12, SARBTM 2026-12-05, SIKLES 2026-12-05, GILB 2026-11-28), 33 remaining. Session-offset histogram excl weekends: BC+0=22, BC+1=10, BC+2=0, BC+3=1 (price-file-offset excl weekends: BC+0=24, BC+1=8, BC+2=0, BC+3=1). Both BC+0 (22 >= 10) and BC+1 (10 >= 10) remain >= 10 -> verdict SPLIT_UNRESOLVED (NOT a rule).","sharpe":null,"dsr":null,"cpcv":null,"verdict":"SPLIT_UNRESOLVED"}
```

### TRIAL-0017

```
{"id":"TRIAL-0017","registered_at":"2026-12-30T08:45:18.730Z","tested_at":"2026-12-30T08:49:48.091Z","status":"COMPLETED","verdict":"CONFIRMED","portfolio_risk_comparison":{"default_portfolio_mv_npr":29067500,"price_date":"2026-12-23","price_basis":"UNADJUSTED","old_weighted_avg_vol_upper_bound":0.2982,"new_sigma_p_balanced_panel_scalar_r_0_306424":0.1902,"delta_pp_vs_upper_bound":-10.8,"ref_sigma_p_correlation_matrix_baseline_8x8":0.2091,"ref_sigma_p_exact_8x8_balanced_2024_01_01_to_2026_07_09_577_dates":0.2301,"realized_vol_comparison_577_dates":{"weighted_avg_upper_bound":0.2755,"sigma_p_scalar_r_0_306424":0.1745,"sigma_p_exact_8x8_balanced":0.2124},"source_note":"data/derived/correlation-matrix.json holds full-window 219x219 baseline (mean r 0.33849, 2 neg eigenvalues, non-PSD); balanced-panel PSD summary (444 common dates, mean r 0.306424, 0 neg eigenvalues) is in data/derived/correlation-robustness.json#variant_b_balanced_panel (no 219x219 balanced matrix saved)."},"assumptions_and_stress_fix":"Deleted \"verified\" from NEPAL_MACRO_STRESS_SCENARIOS; marked all stress impacts, sector betas, sector vols, expectedReturn 0.145, riskFree 0.065, and resilience multiplier 2.2 as ASSUMPTION with source: null (beta to be computed vs NEPSE index once data/index lands). Replaced Math.abs(impactPct) with signed projectedImpactPercent/Amount so positive shocks are gains.","sector_correlation_fix":"Returns null (not 0) for n<3 or zero variance; renders as INSUFFICIENT_DATA (never WEAK/Decorrelated); includes nObs and Fisher z 95% CI per pair; uses longest common observed history.","security_classifier_master_diff_count":10,"security_classifier_master_diff":["CMBF: Mutual Fund/Mutual Funds -> Equity/Finance (instrument_type=Equity)","GIMES1: Equity/Commercial Banks -> Mutual Fund/Mutual Funds (instrument_type=Mutual Fund)","NHMF: Mutual Fund/Mutual Funds -> Equity/Finance (instrument_type=Equity)","NMB50: Debenture/Debentures -> Mutual Fund/Mutual Funds (instrument_type=Mutual Fund)","NMBMF: Mutual Fund/Mutual Funds -> Equity/Microfinance (instrument_type=Equity)","SBLD78: Debenture/Debentures -> Mutual Fund/Mutual Funds (instrument_type=Mutual Fund — upstream ShareHub anomaly: name is \"7.5% sbl debenture\")","SEOS: Equity/Commercial Banks -> Mutual Fund/Mutual Funds (instrument_type=Mutual Fund)","SIGS1: Equity/Commercial Banks -> Mutual Fund/Mutual Funds (instrument_type=Mutual Fund)","SMF: Mutual Fund/Mutual Funds -> Equity/Finance (instrument_type=Equity)","SWMF: Mutual Fund/Mutual Funds -> Equity/Microfinance (instrument_type=Equity)"],"security_classifier_note":"master.json encodes promoter shares as share_class=\"promoter\" (283 rows; isPromoter is absent on all 981 rows because fetch-securities.ts maps isPromoter->share_class). Classifier reads both isPromoter and share_class plus instrument_type FIRST. isNavPriceFund deleted (0/806 Equity and 0/283 promoter misclassified at ltp=15; previously 524/806 would have been hijacked).","volatility_calculator_fix":"Removed 5.0% floor and 85.0% cap; added flat_session_pct and returnCount per symbol; separated 52-week Parkinson range proxy as RANGE_PROXY_52W (isRangeProxy=true, \"NOT annualized daily vol\") and removed arbitrary abs(changePercent)*1.6 blend.","verification":"vitest 3/3 files 15/15 tests passed; compile_applet succeeded; lint_applet (tsc --noEmit) succeeded."}
```

## MEASURED_FINDINGS section 9 (verbatim from moat docs/MEASURED_FINDINGS.md)

## 9. Exchange Price-Adjusted Notices (`TRIAL-0008`, `TRIAL-0009`, `TRIAL-0010`)

`generated_from_run`: `2026-12-29T13:52:10.945Z` (`data/derived/price-adjusted-notices.json`, `schema_version: "1.2"`, `TRIAL-0010`; `MARGINAL` cross-reference from `data/derived/adjustment-determination.json`, `generated_at: "2026-12-29T11:01:25.256Z"`, `schema_version: "1.6"`, `TRIAL-0007`).

> **Vintage note (`511 / 171` vs `515 / 175`):** The table below preserves the **`511 / 171`** counts (`matched_notice_count: 511`, `BONUS: 171`, `source_calendar_entry_count: 14,612`) from the **`TRIAL-0010` vintage** (`tool72826/nepse-data@e0b6f44`, `generated_at: "2026-12-29T13:56:54.476Z"`). The current archive file (`tool72826/nepse-data@0b62cef`, `generated_at: "2026-12-29T18:59:20.357Z"`, `source_calendar_entry_count: 14,624`, `price_file_count: 144`) holds **`515 / 175`** (`matched_notice_count: 515`, `BONUS: 175`, `RIGHTS: 16`). Both vintages are retained here rather than silently replacing `511 / 171`. (`TRIAL-0011` ex-date timing test ran against the `0b62cef` `515 / 175` vintage; results are recorded in `docs/TRIALS.jsonl`, and no ex-date rule has been written into any config.)

Source: `data/derived/price-adjusted-notices.json` (generated read-only by `scripts/parse-price-adjusted.ts` from `data/calendar/corporate-actions.json`; registered and recorded as `TRIAL-0008`, `TRIAL-0009`, and `TRIAL-0010` in `docs/TRIALS.jsonl`). No adjustment formula has been written into any config, and no ledger row has been rewritten.

- **Evidence tier:** **`SOURCE_CONFIRMED`** — verbatim NEPSE exchange notice text mirrored via ShareHub (`https://sharehubnepal.com/data/api/v1/announcement`), **NOT** the official `nepalstock.com` host. Do **not** upgrade this tier without official-host verification (`price-adjusted-notices.json → evidence_tier`).

| Finding | Result | Status / Verdict | Source Field (`price-adjusted-notices.json`) |
|---|---|---|---|
| **Bonus adjustment formula** | `round(previous_close_rs / (1 + bonus_pct / 100), 2)` matches `adjusted_price_rs` within `Rs 0.01` for **`171 / 171`** (`100.00%`, `0` non-exact) | **CONFIRMED** (`SOURCE_CONFIRMED`, ShareHub mirror — NOT official host) | `bonus_formula_test.n_parsed`, `.n_exact`, `.n_non_exact` |
| **Rights subscription & ratio direction** | `sub = (adjusted_price_rs * (1 + R) - previous_close_rs) / R`: **FORWARD** (`R = rights_pct / 100`) yields **`16 / 16`** within `Rs 1` of **`Rs 100`** (`min 99.988`, `median 100`, `max 100.01`). **REVERSE** (`R = 100 / rights_pct`) is **refuted** by impossible negative values (`min -113.3635`, `median 141.9625`, `max 369.0547`; only `5/16` within `Rs 1` of `Rs 100`). | **CONFIRMED** (`Rs 100`, FORWARD direction) | `rights_subscription_solve.clustering_direction`, `.forward_R_rights_pct_over_100`, `.reverse_R_100_over_rights_pct` |
| **Mutual fund cash dividend** | All `17 / 17` `CASH_ONLY` notices are mutual funds (`GIBF1`, `H8020`, `LUK`, `SFMF`, `NICGF`, `NMB50`, `NMBHF1`, `SAEF`, `PSF`, `KEF`, `NICBF`, `SIGS2`): cash **subtracted** (`adjusted_equals_prev: 0`, `adjusted_lower_than_prev: 17`), implied face value **`Rs 10`** (`min = p25 = median = p75 = max = 10`, `17 / 17`). | **CONFIRMED** (`SOURCE_CONFIRMED`, mutual funds only) | `cash_only_reference_test.n_parsed`, `.adjusted_equals_prev_count`, `.adjusted_lower_than_prev_count`, `.implied_face_value_summary` |
| **Equity cash dividend treatment (`TRIAL-0009`, `TRIAL-0010`)** | Joining all `171` parsed `BONUS` notices to `corporate-actions.json` `dividend_announcement` (`147` `nearest_120d_prior`, `24` unmatched, `12` missing ledger pct, `4` excluded bonus mismatch): Group A (`cash == 0` control) `n=3` (`3/3` both); Group B (`is_tax_cover`, uninformative) `n=83` (`83/83` bonus-only, `0/83` bonus+cash); **Group C (decisive, `cash > 0 && !is_tax_cover`) `n=45` (`42` with `cash > 1%`): `45 / 45` fit bonus-only, `0 / 45` fit bonus+cash.** Discrimination margin vs `Rs 0.01` tolerance: `bonus_only_abs_diff_rs` is `0.00` on every row (`min=p25=median=p75=max=0`); `bonus_cash_abs_diff_rs` across all `45` has `min Rs 0.03` (`3×`, `NHDL 2022-12-23`, `cash=0.0263%`), `p25 Rs 4.33` (`433×`), `median Rs 6.02` (`602×`), `p75 Rs 9.53` (`953×`), `max Rs 25.32` (`2532×`) — for `cash > 1%` (`n=42`), `min Rs 1.18` (`118×`, `NICA 2023-10-02`), and `SANIMA` (`cash=0.98%`) sits at `Rs 0.89` (`89×`, ~`90×` tolerance). | **CONFIRMED bonus-only** (cash **NOT** subtracted; `SOURCE_CONFIRMED`, ShareHub mirror — NOT official host) | `bonus_ledger_cash_test.groups`, `.group_C_discrimination_margin`, `.verdict` |
| **Notice coverage & truncation** | **`205 / 511`** parsed with Rs values (`40.12%`): `BONUS: 171`, `RIGHTS: 16`, `CASH_ONLY: 17`, `UNSPECIFIED_PCT: 1` (`ALICL` `2022-09-18`), `UNPARSED_NO_RS: 306`. Per-year parsed/total: `2022`: `31/80`, `2023`: `77/127`, `2024`: `35/102`, **`2025`: `2/120` (`1.7%`)**, `2026`: `60/82`. | **Upstream truncation** (all `306 / 306` truncated at exactly `1000` chars; `0 / 306` carry `attachment_url`) | `matched_notice_count`, `counts_by_kind`, `date_span_all_matched`, `date_span_parsed_with_rs` |

- **Truncation probe (read-only, 1 announcement page re-fetched fresh):** `https://sharehubnepal.com/data/api/v1/announcement?Page=19&Size=100` for `UAIL` (`2026-02-26`, `Price Adjusted - United Ajod Insurance Limited (UAIL)`) returned HTTP `200`, `details.length === 1000`, byte-for-byte **identical** to the stored truncated copy (`attachmentUrl: null`). All `306 / 306` `UNPARSED_NO_RS` entries sit at exactly `1000` characters with `0 / 306` `attachment_url` values, so neither a re-crawl nor ShareHub `attachment_url` PDFs recover them.

### Match-Ambiguity Audit (`TRIAL-0010`)

- **All `147` `nearest_120d_prior` matches** — candidate `dividend_announcement` count inside the `120`-day prior window (`bonus_ledger_cash_test.match_ambiguity.all_nearest_120d_prior`):
  - Histogram: `1`: **`78`**, `2`: **`62`**, `3`: **`6`**, `5`: **`1`** → **`78` unambiguous**, **`69` with `>= 2` raw entries**.
  - Crucially, **only `1 / 147`** (`MANDU`, `2026-08-20`, already in `EXCLUDED_BONUS_MISMATCH`) has `>= 2` candidates carrying non-null `bonus_pct`/`cash_pct`; the other `68` contain blank (`null`) secondary announcement rows.
- **Group C (`n=45`) ambiguity split** (`bonus_ledger_cash_test.match_ambiguity.group_C_genuine_cash_decisive`):
  - **`n_unambiguous = 21`** (`count === 1`): **`21 / 21` fit bonus-only**, **`0 / 21` fit bonus+cash** → verdict **`CONFIRMED_BONUS_ONLY_INDEPENDENT_OF_MATCH_AMBIGUITY`** (`n >= 10`).
  - **`n_ambiguous = 24`** (`count >= 2`, **`0 / 24`** have a second non-null `bonus_pct`/`cash_pct` candidate): **`24 / 24` fit bonus-only**, **`0 / 24` fit bonus+cash**.

### Ledger-Defect Taxonomy (`TRIAL-0010`)

Read-only classification; **`data/calendar/corporate-actions.json` is never rewritten** (`ledger_rewritten: false`). Programmatic `SWAPPED_FIELDS` scan across all **`147`** matched rows (`|ledger_bonus + ledger_cash - ledger_total| <= 1e-4` AND `|notice_bonus - ledger_cash| <= 1e-6` AND `|ledger_bonus - ledger_cash| > 1e-6`) detected **`1 / 147`** (`SAMAJ`, `2023-08-04`).

| Defect Class | Symbol | Date (Notice / Book Closure) | Ledger Values | Notice / Price-Side Evidence | Source |
|---|---|---|---|---|---|
| **`MISSING_BONUS`** | `MANDU` | `2026-08-20` / `2026-08-21` | `bonus=0%`, `cash=12%`, `total=12%` (`FY 2082/2083`) | Notice states `10%` Bonus shares (`Rs.840 → Rs.763.64`); price-side `HIGH` conf (`ratio=1.09999476`, `implied_k=10`, `diff=0.000005`). | `price-adjusted-notices.json` + `adjustment-determination.json` |
| **`MARGINAL`** | `GBIME` | `—` / `2026-09-21` | `bonus=4%`, `cash=6%` (`FY 2082/2083`) | Price-side `LOW` conf (`diff=0.000457` vs `0.0005` tol, `implied_k=1`) on duplicate snapshot row (`2026-09-21`); next session matches exact `4%` bonus (`250.87` vs `250.8654`). | `adjustment-determination.json → ledger_defect_detector` |
| **`SWAPPED_FIELDS`** | `SAMAJ` | `2023-08-04` | `bonus=0.75%`, `cash=14.25%`, `total=15%` (`FY 2078/2079`) | Programmatic hit (`1/147`): `0.75 + 14.25 = 15`, notice states `14.25%` Bonus shares (`Rs.74.9 → Rs.65.56`), matching `ledger_cash_pct`. | `price-adjusted-notices.json → ledger_defect_taxonomy` |
| **`REVISED_BONUS`** | `ACLBSL` | `2022-03-30` | `bonus=21%`, `cash=0%`, `total=21%` (`FY 2077/2078`) | Notice adjusts on `19.6206318%` Bonus shares (`Rs.1,336 → Rs.1,116.86`). | `price-adjusted-notices.json → ledger_defect_taxonomy` |

- *Separately excluded precision difference (not one of the four named defects):* `SMFDB` (`2023-06-04`, FY `2078/2079`, ledger `bonus=13.5628%` vs notice `13.562753%`, `abs_bonus_diff=0.000047`).




## The GAPS durability paragraph (verbatim from moat docs/GAPS.md)

### DURABILITY RISK — HIGHEST-PRIORITY DATA-LOSS EXPOSURE
- **Floorsheet trades (`server/cache/fs_*.json` — `LOCAL_ONLY`, ZERO COMMITTED):**
  - `db/engine/audit/floorsheet-audit.md` audited **`16` days / `710,757` trades** (`2026-10-16` → `2026-12-14`, 0 `tradeId` collisions; `5,945` non-unique composite-tuple collisions).
  - Prior snapshot held `26` `fs_*.json` files (`58` `LOCAL_ONLY` files / `96,086,888` bytes in `server/cache/`); live workspace now holds **`29` `fs_*.json` files** (`61` `LOCAL_ONLY` files / `114,980,034` bytes, incl. `2026-12-30` cache refresh).
  - `GET /repos/tool72826/moat/contents/server/cache` returns **HTTP 404** — **zero** of these files are committed in `tool72826/moat` or `tool72826/nepse-data`.
  - **Risk:** Loss of this workspace destroys the raw floorsheet dataset permanently. Durable aggregates must be written to `tool72826/nepse-data` (via Actions) or the asset is lost.

## The four unlocated numbers (item 2 disposition)

Architect item 2: locate committed artefacts; if found quote field paths; if NOT,
register as SECONDARY (agent report, artefact pending) or leave OUT.

1. broker 92 - LOCATED (committed). Docs source_register_part5.csv row A83
   (the 2026-09-20/21 NEPSE ransomware event): exact_quote '72 of 92 brokers' TMS
   were affected' (status SECONDARY, the R4.3 relay). The 92 count is the
   ransomware-era secondary reporting.
2. broker 90 vs 92 - RECONCILED, NOT MERGED. moat docs/STRATEGY_FINDINGS.md
   section 3: '90 licensed brokers. No tabulation exists. Unclaimed.' (tier
   OPEN - not yet verified); moat public/assets/aistudio/Paste_November_17__2026_-_11_18AM_bf21bf36
   line 1120: 'Licensed stock brokers (9 pages, ~90 brokers)' (the SEBON
   intermediaries listing description). Three distinct sources carried side by
   side - 92 (A83 ransomware reporting), 90 (STRATEGY_FINDINGS, tier OPEN), ~90
   (the SEBON listing description) - a SEBON intermediaries listing fetch would
   settle the live count; the numbers are not merged.
3. menaceXnadin 7,437/69.6% - the SOURCE located, the numbers NOT committed.
   moat scripts/fetch-mirror.ts line 5: UPSTREAM_REPO =
   'menaceXnadin/nepse-historical-market-data-csv' (the unofficial mirror
   upstream, added at moat commit 202f26a). The figures 7,437 and 69.6% appear
   in NO committed artefact (whole-repo grep of tool72826/moat and
   tool72826/Docs empty) - SECONDARY (agent report, artefact pending).
4. >=50%/140,121 - NOT committed. No committed artefact contains 140,121 (or
   140121) - SECONDARY (agent report, artefact pending).
5. 10/18 - NOT committed. No committed artefact contains the 10/18 figure -
   SECONDARY (agent report, artefact pending).
