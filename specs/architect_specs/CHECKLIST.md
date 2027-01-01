# R3 live checklist — tick states only; spec text, architect blocks and history: see GATE-000-R3.md. All ticks are edited in this file only (R3.5-STRUCT item 1).

[x] R3.1 ShareHub. Append rows D14+ to source_register_part2.csv (REPO ROOT,
not research/) AND add a ShareHub section to research/data_source_inventory.md.
Bases: https://live.nepsesharehub.com/v1 (alias
https://sharehubnepal.com/live/api/v1);
https://sharehubnepal.com/live/api/v2;
https://sharehubnepal.com/data/api/v1;
https://sharehubnepal.com/account/api/v1
Endpoints: /daily-graph/candle-chart/history;
/price-history/graph/candle/{symbol}?time=1W|1M|3M|6M|1Y|5Y|ALL;
/floorsheet/bulk-transactions; /dividend; /security/mini-screener;
/fundamental/values/{symbol}; /nepselive/market-status;
/nepselive/home-page-data; /announcement; /khula-manch/post;
/sector/instruments; /candle-chart/list
auth: none. source_type=user_provided_inventory (USER endpoint file 2026-06-30).
status LOCATED; audit PENDING Gate 002. ROLE: primary daily SPINE.
MANDATORY CAVEATS in both files: isAdjust NON-FUNCTIONAL -> prices UNADJUSTED;
time=ALL returns MONTHLY bars (stocks to 2012, index to 1997), time=5Y is max
DAILY (~1156 bars); stock intraday time = unix MILLISECONDS, index ticks = unix
SECONDS; mini-screener = 918 securities incl. promoter -> snapshot daily as
point-in-time, never overwrite.

[x] R3.2 viking303. Append rows D15+ (next free IDs) to source_register_part2.csv
AND add to research/data_source_inventory.md.
Kaggle https://www.kaggle.com/datasets/viking303/nepse-historical-floorsheet :
2014-05-05..2026-04-21, 5.74 GB, 2678 daily CSVs by year,
YYYY_MM_DD_floorsheet.csv, LICENSE CC0, source merolagani.com. Columns: #,
Transact. No., Symbol, Buyer, Seller, Quantity, Rate, Amount, Page, Date.
Broker numbers 1-101. ROLE: historical floorsheet BACKFILL.
GitHub https://github.com/viking303/nepse-data :
daily_price_data/data_YYYY-MM-DD_todays_price.csv +
nepse_daily_floorsheet/floorsheet_YYYY-MM-DD.csv; weekdays ~15:15 NPT via
Actions; source merolagani. ROLE: ongoing DAILY floorsheet + prices.
MANDATORY CAVEATS: price schema CHANGED 2026-07-23 (A <=2026-07-22: Date,#,
Symbol,LTP,%Change,High,Low,Open,Qty,Turnover; B >=2026-07-23 adds Conf,Close,
VWAP,Prev Close,Trans,Diff,Range,120/180-day MA,52wk H/L) - handle both;
Kaggle floorsheet has NO time-of-day (daily grain only) - intraday timing from
ShareHub/NEPSE only; VERIFY whether "Transact. No." == NEPSE "contractId" for
cross-source dedup, else define a composite key; merolagani provenance ->
completeness audit vs official at Gate 002.

[x] R3.3 Tag audit. PRIMARY_CONFIRMED = official NEPSE/SEBON/IRD/MoF/NRB/CDSC
text ACTUALLY FETCHED and quoted. Add SOURCE_CONFIRMED = repo/platform/paper
page directly read, first-party for its OWN content only. Re-tag affected rows
(D01,D03,D07,D08,L04-L29 and any similar). Republish counts in
research/verified_facts.md and PROJECT_STATE.md. State plainly: ZERO
build-critical regulatory facts are PRIMARY_CONFIRMED (week/band/CB/CGT/
commission/close-out all remain SECONDARY_VERIFIED).

[x] R3.4a — PROJECT_STATE.md rewrite + Stonk mirror. (a) Correct row/tag counts
everywhere after R3.3.
[x] R3.4b — review/gate-000/verification_log.md + ADR-0009.
(b) Create review/gate-000/verification_log.md: read-back method, slips found
and fixed across d13-d22, raw-URL verification procedure.
(c) Add ADR-0009 to decisions/decisions.md recording R2/R3, this durable-spec
session protocol, and the ENGLISH-ONLY rule.
[x] R3.4b2 — Register integrity sweep + L06 fix + generator-provenance resolution.
[x] R3.4b3 — NPT timezone repair (76 generator-origin rows, part 2 only).
[x] R3.4c1 — Hygiene + taxonomy + log corrections (4 files):
    1. research/data_source_inventory.md: intro must cite BOTH source_register.csv
       and source_register_part2.csv; "Last updated" line must reflect the latest
       completed item; refresh the stale "Known data risks (updated 2026-12-03)"
       header.
    2. source_register.csv: correct the stale part-1 preamble ("136 rows" wording)
       to the true 60 part-1 / 79 part-2 / 139 total. DATA ROWS UNTOUCHED —
       preamble comment lines only, baseline-derived.
    3. research/verified_facts.md: formalise LOCATED as the 9th status — "source
       registered (URL or user-provided inventory known), content NOT yet fetched or
       audited by GLM; the non-authority counterpart to PRIMARY_PENDING." D14
       stays LOCATED. Do not re-tag any row. Do not change the counts.
    4. review/gate-000/verification_log.md: corrections (a) and (b) above.

[x] R3.4c2 — RESEARCH_LOCK.md + spec corrections (2 files):
    1. RESEARCH_LOCK.md: update to the current verdict and outstanding items
       (R3.1-R3.4c1 done; R3.5a/b/c and R3.6 outstanding; zero build-critical
       regulatory facts PRIMARY_CONFIRMED; do-not-build list intact).
    2. specs/architect_specs/GATE-000-R3.md: correct the stale END CONDITION line
       "Drive plugin still 403" -> Drive connectivity confirmed by USER; write
       path untested; DVC deferred to Gate 002 by gate discipline. Add a one-line
       note that the VERIFICATION RULE REFINEMENT supersedes the earlier
       refs-endpoint guidance.

[x] R3.5a1 — NEPSE April-2026 trading-regulation notice (week / ±15% band /
    5%-8% circuit breakers). Source: the A56 notice endpoint
    (nepalstock.com/api/nots/application/fetchFiles?encryptedId=...). Notices are
    SCANNED PDFs — OCR required. Register a new row with the verbatim extracted
    text. If the notice cannot be retrieved or OCR'd, mark PRIMARY_PENDING /
    UNKNOWN with the attempt evidence (URLs tried, HTTP status, failure mode).
[x] R3.5a2 — SEBON August-2026 directive suspending AI-based order entry.
    Official sebon.gov.np text. Same evidence rules.
[x] R3.5-STRUCT — Emission-surface reduction (kills the drift classes at source).
[x] R3.5a3 — SEBON broker-commission directive (C-02 primary text), confirming
    0.36/0.33/0.31/0.27/0.24 effective 2024-05-14 and the pre-2081 schedule.
[x] R3.5a4 — CDSC close-out bylaw (C-07 primary text), confirming the 20%
    penalty and the EDIS deadline.

[x] R3.5b CGT primary. Retrieve IRD FY2083/84 PDF (B25) + Nepal Gazette text.
Settle Asoj 5 vs Bhadra 31, 2083 AND the 2026-09-22 source showing 10%/7.5% on
the same date window 3 claims 5%/3.75%. Update research/conflicts.md C-01.

[x] R3.5c Corporate-action adjustment formula + ex-date rule (A.10/A31 UNKNOWN).
Retrieve NEPSE's official methodology. State the formula explicitly or mark
UNKNOWN with a concrete fetch plan. NO implementation.

[x] R3.6 RECORD ONLY, do not resolve: universe-size discrepancy 362 (NepView
D09) vs 918 (ShareHub mini-screener) vs ~272 listed equities -> Gate 002 audit
item. L02 Nepal provenance was inferred, not confirmed -> verify or downgrade.

# R4 checklist - added at the R4 FIRST ACTION (registration round; registration only,
# no new web research except the two named R4.1 fetches; one push per ORDER item; Gate
# 000 stays OPEN until the architect reviews after R4; GATE-000-R3.md frozen).

[x] R4 FIRST ACTION - assessments/R4.md (architect block verbatim) + ONE
    ASSESSMENT_INDEX.md line + this R4 section.
[x] R4.1a (ORDER 1) - fetch the SEBON concept paper (advance share-sale
    disclosure, Ashwin 7 2083), quote programmatically (A59 method), register
    PRIMARY_CONFIRMED into part 5.
[x] R4.1b (ORDER 2) - re-read A76 rule 12 for the daily-band anchor
    (opening-session price vs previous close); record the finding as a part-5 row
    (CONFLICTED with both readings if ambiguous, flagged the top Gate 002 item).
[x] ORDER 3 - source_register_part5.csv COMPLETE (R4.1a/1b + R4.2 + R4.3 + R4.4
    rows), ONE push from a programmatically built payload, published ONCE.
[x] ORDER 4 - source_register_part6.csv COMPLETE (R4.5 + R4.6 rows), ONE push.
[x] ORDER 5 - R4.7 corrections to existing rows, minimal diff, baseline-derived
    (row 12/A03 IPO basis 3x book not 3x face; A28 annotation with the scope
    narrowing + the two directive dates; any margin-not-live row -> LIVE
    2026-02-13; any lilami-prints framing -> off-exchange).
[x] ORDER 6 - count-sync pass (verified_facts, data_source_inventory,
    RESEARCH_LOCK, PROJECT_STATE, primary_extracts preamble, ALL register
    preambles) + register_manifest.md regeneration + primary_extracts sections
    for any PRIMARY_CONFIRMED row added (A77).
[x] ORDER 7 - verified_facts / conflicts / cost_tax_model / RESEARCH_LOCK /
    regulatory_timeline content updates for the new facts.
[x] ORDER 8 - PROJECT_STATE.md + Stonk mirror + ledger refresh + vlog entry #21.
# AUDIT-CI checklist - added at the AUDIT-CI FIRST ACTION (the audit-tooling CI round;
# tests over Docs CSV/markdown are AUDIT TOOLING - no Stonk src/ code, no market logic, no data
# pipeline, no network ingestion; do-not-build items 1/4/7/8 untouched; toolchain Python 3.11 +
# pytest; one push per item, the workflow push LAST and ISOLATED; Gate 000 stays OPEN until the
# architect reviews after this round; GATE-000-R3.md frozen).

[x] AUDIT-CI FIRST ACTION - assessments/AUDIT-CI.md (architect block verbatim) + ONE
    ASSESSMENT_INDEX.md line + this AUDIT-CI section.
[x] Item 1 (ORDER 1) - review/gate-000/artefact_lock.json: path -> sha256 for the 6
    register CSVs, both commit_ledger parts, register_manifest.md,
    primary_extracts.md, CHECKLIST.md, ASSESSMENT_INDEX.md, RESEARCH_LOCK.md,
    PROJECT_STATE.md - generated mechanically from the landed bytes at the current head.
[x] Item 2 (ORDER 2) - tests/test_artefacts.py: pytest, stdlib + pytest only, no
    network; per-register strict parse + preamble counts/series + required fields +
    the 9-value taxonomy + the NPT instant invariant + PRIMARY_CONFIRMED official* +
    non-N/A quote; cross-file unique IDs + counts == manifest; cross-surface counts
    (verified_facts / RESEARCH_LOCK / PROJECT_STATE / data_source_inventory / all
    preambles) + primary_extracts set + byte-identical quotes + CHECKLIST vs
    PROJECT_STATE; ledger 5 fields + unique labels + 12-hex SHAs; artefact_lock
    entries == recomputed sha256; derive, never hardcode 198 or 18; the tautology
    caveat in the docstring; split at the ~52KB cap.
[x] Item 3 (ORDER 3) - tests/README.md: how to run (pytest -q), what each invariant
    protects, the incident class it came from.
[x] Item 4 (ORDER 4, LAST, ISOLATED) - .github/workflows/audit.yml: on push +
    pull_request, ubuntu-latest, checkout, setup-python 3.11, pip install pytest,
    pytest -q; REPORT-ONLY non-blocking; no network in the test run; if 403/404 =
    the token's workflow scope - stop and report.
[x] Close - vlog #23 (this round + the stale-main incident + the tautology caveat) +
    the ledger refresh per the snapshot convention + PROJECT_STATE + the Stonk
    mirror + the RESEARCH_LOCK session-scoped surface sync (RULING 21 durable rule)
    + these CHECKLIST ticks. Gate 000 NOT ticked closed.
# GREEN-SUITE checklist - added at the GREEN-SUITE FIRST ACTION (the audit-tooling CI green round; the two
# disclosed CI findings resolved at their roots, the lock coverage extended to the five research surfaces, the
# suite target 50/50 PASS; one push per ORDER item; the USER's audit.yml boundary respected - never pushed by GLM;
# Gate 000 stays OPEN until the architect reviews after this round; GATE-000-R3.md frozen).
[x] GREEN-SUITE FIRST ACTION - assessments/GREEN-SUITE.md (architect block verbatim) + ONE
ASSESSMENT_INDEX.md line + this GREEN-SUITE section + the same-commit artefact_lock.json
regeneration (the 9b73bd5 partial push completed: its message claimed four payloads, the tree
shows two landed - the CHECKLIST section and the lock regen were missing; disclosed in vlog #24).
[x] ORDER 1 - research/data_source_inventory.md: the R3.5e four-file split (160 = 60+29+20+51,
'part 1 of 4') corrected to the measured six-file 198 = 60+29+51+20+12+26; baseline-derived,
minimal diff, data sections untouched.
[x] ORDER 2 - review/gate-000/primary_extracts.md REGENERATED programmatically from the register
per the R3.5b sync rule (all 15 sections machine copies; the A67 notes strict-prefix gap closed,
no hand-splice of the R3.5d deep-pass addendum).
[x] ORDER 3 - review/gate-000/artefact_lock.json coverage EXTENDED to verified_facts.md,
conflicts.md, cost_tax_model.md, data_source_inventory.md, regulatory_timeline.md (19 entries),
regenerated mechanically from landed bytes; tests/test_artefacts.py covered-set and
tests/README.md synced in the same commit (a strengthening extension; no invariant weakened).
[x] ORDER 4 - the suite re-run: 50/50 PASS, zero failures; no test weakened to make it green.
[x] Close - vlog #24 (the clobber incident + the no-sentinel rule + the coverage extension + the
stale-NEXT-UNCHECKED correction + the partial-push disclosure) + the ledger refresh per the
snapshot convention + PROJECT_STATE + the Stonk mirror + the RESEARCH_LOCK session-scoped
surface sync (RULING 21 durable rule) + these CHECKLIST ticks. Gate 000 NOT ticked closed.

# GATE-001 checklist - added at the GATE-001 FIRST ACTION (Gate 000 APPROVED by the architect at 8e738c8b
# and CLOSED on that verdict; the round = the RIDER + the first action + the skeleton + CI on the Stonk branch
# gate/001-skeleton + the Docs audit.yml blocking flip; one push per item; the branch is NOT merged - the
# architect approves the merge; GATE-000-R3.md frozen AND lock-guarded).

[x] GATE-001 FIRST ACTION - assessments/GATE-001.md (architect block verbatim) + ONE
    ASSESSMENT_INDEX.md line + this GATE-001 section + the APPROVED verdict recorded in
    RESEARCH_LOCK + PROJECT_STATE + the Stonk mirror + the same-commit artefact_lock
    regeneration (20 entries).
[x] RIDER - GATE-000-R3.md added to artefact_lock.json (19 -> 20 entries) - the freeze
    mechanically enforced, not just declared; the covered set + the tests README synced in
    the same commit (the disclosed 2a83f485 -> 3862d197 -> 245e2242 emission chain; the
    line-419 assert-message residual deviation disclosed under the cap-2 stop).
[x] Item 1 - Python 3.11+ skeleton on the Stonk branch gate/001-skeleton: src/stonk/
    {common,calendar,data,reference,costs,backtest,research,risk,execution,rl}/__init__.py
    - EMPTY modules or interfaces only; no market logic, no band maths, no adjustment
    logic, no fills, no costs maths.
[x] Item 2 - configs/{market_rules,costs,sources}.yaml - effective-dated rows transcribed
    from RESEARCH_LOCK; the binding duals carried explicitly (commission RULING 2 both
    decimal forms; CGT RULING 5 both boundaries; cash_dividend_treatment RULING 10 both
    forms; bands RULING 17 dated per-session layers with the row-20 composition residual
    flagged UNRESOLVED); every value carrying its source row ID and tag.
[x] Item 3 - tests/ - reachability + config-loading only: imports resolve, YAML parses,
    effective-dated rows well-formed and dated, no network; NO market assertions.
[x] Item 4 - pinned deps (requirements.txt) + the GitHub Actions CI on Stonk.
[x] Item 5 - the Docs audit.yml flipped to BLOCKING (continue-on-error removed) -
    the suite green, so red = a real regression.
[x] Close - vlog #25 + the ledger refresh per the snapshot convention + PROJECT_STATE +
    the Stonk mirror + the RESEARCH_LOCK session-scoped surface sync (RULING 21 durable
    rule) + these CHECKLIST ticks. The merge of gate/001-skeleton awaits the architect.

# RULING-23 checklist - added at the RULING-23 FIRST ACTION (the Gate 002 composition round: the RULING 19
# TMS observation PERFORMED BY THE USER (the block's own words: PRIMARY EMPIRICAL EVIDENCE), the continuous-band
# composition resolved TRAILING, the config + DIRECTION test, the bonus facts, the record; one push per ORDER
# item; GATE-000-R3.md frozen; the round BUILT in the prior session under the LOCAL-CHAIN FORM (the GitHub push
# channel down that session - the plugin disconnected, no push credentials; the verbatim block + the full
# builder set persisted in the sandbox), the channel RESTORED this session - the FIRST ACTION landed green in
# three pushes; ORDER 1 TRANSPORT-BLOCKED at the register-sync group (the same-commit group ~375KB vs the
# ~52,123 B single-call emission cap - primary_extracts over the cap even alone; the arithmetic + the candidate
# remedies in the round report; every structural transport remedy in this project's history is the ARCHITECT's
# to rule - the RULING 13/16/22 class); the boxes below stay UNTICKED until each item actually lands - a tick
# on unlanded work is the GATE-001-audit lesson).

[x] RULING-23 FIRST ACTION - assessments/RULING-23.md (architect block verbatim) + ONE
    ASSESSMENT_INDEX.md line + this RULING-23 section + the same-commit artefact_lock
    regeneration.
[x] ORDER 1 - the register row: A115 (source_type tms_live_observation; the verbatim
    TMS error strings as exact_quote; the three LTP/range pairs, the timestamps, the
    invariant fields; the tag reasoning disclosed; the three bonus facts) appended to
    source_register_part6.csv + ALL six register preambles count-synced (198 -> 199,
    part 6: 26 -> 27) + register_manifest.md regenerated + the count surfaces synced
    (verified_facts incl. the status table, RESEARCH_LOCK register line, PROJECT_STATE
    register section, data_source_inventory, the primary_extracts preamble note) + the
    same-commit lock regen.
[x] ORDER 2 - RESEARCH_LOCK row 20: composition RESOLVED (trailing), citing A115;
    row 2: the continuous layer's anchor corrected; the day-cap layer UNCHANGED; the
    Updated line -> the RULING-23 round + the same-commit lock regen.
[x] ORDER 3 (Stonk) - configs/market_rules.yaml continuous layer: anchor ->
    last_traded_price, anchor_mode -> trailing_per_trade, band_edge_tick_rounding ->
    inward (low ceil, high floor) sourced to A115; composition_residual -> RESOLVED;
    the day-cap layer UNTOUCHED; the stale UNRESOLVED test assertion updated in the
    SAME commit (the green-intermediate-head rule).
[x] ORDER 4 (Stonk) - the DIRECTION/ANCHOR test asserting the continuous anchor is
    LTP-trailing (the invariant that was wrong) added, proven RED on the pre-fix
    config first, GREEN after.
[x] ORDER 5 - the three bonus facts recorded: inward tick rounding (the config +
    the A115 row); five session tabs incl AFTER MARKET (the A115 row, extending the
    A99 four-tab list); MKT exists alongside LMT (the A115 row, corroborating A99).
[ ] ORDER 6 - vlog #33 + the ledger refresh per the snapshot convention +
    PROJECT_STATE + the Stonk mirror + the RESEARCH_LOCK session-scoped surface sync
    + the RESEARCH_LOCK_HISTORY round record. These boxes stay UNTICKED this
    session: ORDER 1 transport-blocked (the register-sync group over the emission
    cap); ORDERS 2-6 deferred to the architect's transport ruling.
# CLOSE-2027-01-01: the RULING-23 FIRST ACTION + ORDERS 1-5 ticked - each verifiably landed (the landed commits are listed in the CLOSE-2027-01-01 round report); ORDER 6 stays open (vlog #33 not written, the ledger refresh deferred, the RESEARCH_LOCK_HISTORY round record not written). The sentence closing the ORDER 6 box is a dated statement of its own session.
