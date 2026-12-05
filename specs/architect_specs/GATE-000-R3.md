# GATE-000-R3 — ARCHITECT SPEC (verbatim; supersedes all chat fragments)
VERDICT: REVISION_REQUIRED. Gate 000 OPEN. No Gate 001. No engine code.

## STANDING RULES
- ENGLISH ONLY in every output: repo files, code, comments, commit messages,
  reports, and chat replies to USER. Internal reasoning may use any language.
- No fabrication. No self-approval. No scope invention. Execute THIS FILE only.
- RATIFIED: C-02 commission 0.36/0.33/0.31/0.27/0.24 eff 2024-05-14 (pre-2081
  0.40/0.37/0.34/0.30/0.27); AS-0001 WITHDRAWN; C-03/C-07 SECONDARY_VERIFIED;
  R1.6 literature SATISFIED; RL-on-NEPSE L01 accepted.

## SESSION PROTOCOL (mandatory — fixes 3x spec-persistence failure)
1. FIRST TOOL CALL OF THE SESSION = push this file to
   specs/architect_specs/GATE-000-R3.md. NO reads, NO fetches, NO searches,
   NO Drive/Gmail probes, NO PROJECT_STATE read before that push.
2. If the file already exists: read it, do ONLY the first unchecked item.
3. ONE item per session. Push the deliverable, then tick the box, push, STOP.
4. Report in English: item done, commit SHA, next unchecked item.
5. Never batch items. Never run verification sweeps before step 1.

## CHECKLIST

[x] R3.1 ShareHub. Append rows D14+ to source_register_part2.csv (REPO ROOT,
not research/) AND add a ShareHub section to research/data_source_inventory.md.
Bases: https://live.nepsesharehub.com/v1 (alias
https://sharehubnepal.com/live/api/v1); https://sharehubnepal.com/live/api/v2;
https://sharehubnepal.com/data/api/v1; https://sharehubnepal.com/account/api/v1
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
[ ] R3.4b — review/gate-000/verification_log.md + ADR-0009.
(b) Create review/gate-000/verification_log.md: read-back method, slips found
and fixed across d13-d22, raw-URL verification procedure.
(c) Add ADR-0009 to decisions/decisions.md recording R2/R3, this durable-spec
session protocol, and the ENGLISH-ONLY rule.
[ ] R3.4c — RESEARCH_LOCK.md update + inventory hygiene + LOCATED taxonomy.
(d) Update RESEARCH_LOCK.md to the current verdict and outstanding items.
Binding: the existing R3.4 SCOPE ADDITION blocks above (both-CSV intro citation;
"Known data risks" date header refresh; inventory "Last updated" line) belong
to R3.4c.

[ ] R3.5a Official texts. Fetch and quote: NEPSE Apr-2026 week/band/CB notice
(scanned PDFs via the A56 endpoint - OCR if needed); SEBON Aug-2026 AI-order
directive; SEBON commission directive; CDSC close-out bylaw. Register new rows.
If genuinely inaccessible: mark UNKNOWN with attempt evidence and propose a
config-driven assumption FOR ARCHITECT APPROVAL. Never self-approve.

[ ] R3.5b CGT primary. Retrieve IRD FY2083/84 PDF (B25) + Nepal Gazette text.
Settle Asoj 5 vs Bhadra 31, 2083 AND the 2026-09-22 source showing 10%/7.5% on
the same date window 3 claims 5%/3.75%. Update research/conflicts.md C-01.

[ ] R3.5c Corporate-action adjustment formula + ex-date rule (A.10/A31 UNKNOWN).
Retrieve NEPSE's official methodology. State the formula explicitly or mark
UNKNOWN with a concrete fetch plan. NO implementation.

[ ] R3.6 RECORD ONLY, do not resolve: universe-size discrepancy 362 (NepView
D09) vs 918 (ShareHub mini-screener) vs ~272 listed equities -> Gate 002 audit
item. L02 Nepal provenance was inferred, not confirmed -> verify or downgrade.

## END CONDITION
When all boxes are ticked: set WAITING_ARCHITECT_REVIEW in PROJECT_STATE.md and
mirror to Stonk/PROJECT_MEMORY.md. Stop. Do not start Gate 001.
Drive plugin still 403 - USER must reconnect with all permissions. No Drive ops.

---

## R3.2 CLARIFICATION (architect, binding)
- TWO separate rows: D15 = Kaggle viking303/nepse-historical-floorsheet
  (LICENSE CC0; ROLE historical floorsheet BACKFILL).
  D16 = GitHub viking303/nepse-data (ROLE ongoing DAILY floorsheet + prices).
- Both pages are public and reachable: FETCH them and use a real verbatim
  exact_quote. If a fetch fails, exact_quote = "N/A (fetch failed: <reason>)"
  and status LOCATED. Never invent a quote.
- Use status SOURCE_CONFIRMED for directly-read repo/platform pages. This tag
  is formally defined in R3.3; applying it now avoids rework. R3.3 will apply
  it retroactively to the older rows.
- Do NOT resolve "Transact. No." == "contractId" now. Record it as an OPEN
  Gate 002 verification item in the row notes and the inventory section.
- Inventory: add one section "## viking303 (D15, D16)" covering both roles and
  ALL mandatory caveats from the R3.2 checklist entry (schema A/B switch
  2026-07-23; no time-of-day in Kaggle; dedup key open; merolagani provenance).

## R3.4 SCOPE ADDITION (record now, execute at R3.4)
- Inventory intro must cite BOTH source_register.csv and source_register_part2.csv.
- Refresh the stale "Known data risks (updated 2026-12-03)" date header.

---

## ARCHITECT ASSESSMENT OF R3.2 (at c464222): ACCEPTED IN SUBSTANCE (2026-12-04)
- D15/D16 rows and the inventory viking303 section are correct and complete.
  Do NOT redo them. Step 0 is already done — the spec file exists; read it.
- FIRST ACTION: append this block to specs/architect_specs/GATE-000-R3.md and
  push. Then execute R3.2-FIX.

## R3.2-FIX (architect, binding) — one blocking regression
c464222 silently corrupted row L13's exact_quote by dropping the word "the":
  baseline (81a577a): "...illuminating the dynamic market ..."
  current  (c464222): "...illuminating dynamic market ..."
1. Restore L13 exact_quote to the 81a577a baseline wording EXACTLY. Change
   nothing else in that row.
2. Read back source_register_part2.csv at the NEW commit SHA and diff EVERY row
   against the 81a577a baseline. The ONLY permitted differences are the D15 and
   D16 insertions and this L13 restoration. Report the diff result explicitly.
3. Then tick [x] R3.2 in the spec file, push, STOP. Report SHA + next unchecked.

## RATIFIED NEW FINDINGS (already recorded — carry to Gate 002)
- D16 GitHub repo shows NO license (vs D15 CC0): licensing must be cleared
  before any engine dependency. Good catch.
- D15 ends 2026-04-21; D16 daily continues -> seam/overlap/gap check at Gate 002.
- D15 and D16 share ONE upstream (merolagani): they are NOT independent
  corroboration of each other. Completeness audit vs official NEPSE required.

## R3.4 SCOPE ADDITION (record now, execute at R3.4)
- Inventory "Last updated" line must reflect the latest completed item (it
  still says R3.1 only).

## VERIFICATION RULE (binding, all future items)
- raw.githubusercontent.com/.../main/... can serve STALE content. ALWAYS verify
  at an explicit commit SHA.
- The commits API can also be stale. Authoritative head =
  GET /repos/tool72826/Docs/git/refs/heads/main
- For any register-touching item, read the ACTUAL CSV rows at that SHA.
  Summaries in verified_facts.md are NOT evidence.

English only. One item per session. No Gate 001. No engine code.

---

## ARCHITECT ASSESSMENT OF R3.2 CLOSURE (at 9ad82d6): CLOSED AND ACCEPTED (2026-12-04)
R3.2 CLOSED AND ACCEPTED. Verified at 9ad82d6: R3.1 [x], R3.2 [x], R3.3-R3.6 [ ].
22c7754 changed exactly one line (L13 restored). 9ad82d6 changed exactly one line
(R3.2 tick). Register = 60 + 79 = 139 rows. Good work.

FIRST ACTION: append this block to specs/architect_specs/GATE-000-R3.md and push.
Then execute R3.3 in the same session.

## R3.3 CLARIFICATION (architect, binding)

TAXONOMY — exactly ONE status per row:
- PRIMARY_CONFIRMED = official NEPSE / SEBON / IRD / MoF / NRB / CDSC text,
  ACTUALLY FETCHED and quoted verbatim. Regulatory authority only.
- SOURCE_CONFIRMED = a first-party page (code repo, commercial platform, academic
  paper, broker rate card) DIRECTLY READ and quoted. Authoritative ONLY for its
  own content — NEVER for a regulatory fact.
- SECONDARY_VERIFIED = claim corroborated by 2+ independent non-authority sources.
- SECONDARY = single credible non-authority source.
- PRIMARY_PENDING = official source located, content NOT yet retrieved.
- CONFLICTED / UNKNOWN / ASSUMPTION unchanged.

SCOPE — MINIMAL DIFF. Re-tag ONLY rows currently MISUSING PRIMARY_CONFIRMED.
Do NOT touch rows correctly tagged SECONDARY, SECONDARY_VERIFIED, PRIMARY_PENDING,
CONFLICTED or UNKNOWN. Do NOT rewrite the whole file.
Expected re-tags — verify each against the actual row, do not assume:
- D01, D03, D07, D08 -> SOURCE_CONFIRMED (repo / commercial platform pages).
- L04, L05, L06, L13, L18, L19, L21, L22, L23, L24, L25, L26, L27, L28, L29, L31
  -> SOURCE_CONFIRMED (paper pages; first-party for their own content only).
- D05, D06 -> KEEP PRIMARY_CONFIRMED only if the official NRB page was actually
  fetched and quoted. These are data-source facts, not regulatory facts.
- L09, L16, L17 -> regulator/central-bank-HOSTED ACADEMIC papers are NOT regulatory
  text. If the page/PDF was directly read -> SOURCE_CONFIRMED. If only a search
  snippet was seen -> SECONDARY, or PRIMARY_PENDING if the PDF is still unfetched.
  Decide per row from the evidence and state which applied.
- D15, D16 already SOURCE_CONFIRMED — leave unchanged.
Record corroboration counts in the notes field; never encode them in the status.

REQUIRED OUTPUTS
1. source_register_part2.csv (and part 1 ONLY if a misused tag exists there):
   the re-tagged rows. Minimal diff.
2. research/verified_facts.md: add the taxonomy definitions above; replace the
   tag-count block with counts COMPUTED BY PARSING THE CSV FILES (not from memory);
   and add this sentence verbatim:
   "ZERO build-critical regulatory facts are PRIMARY_CONFIRMED: trading week, price
   band, circuit breakers, CGT, commission and close-out penalty all remain
   SECONDARY_VERIFIED pending official texts."
3. In your chat report: a per-row change list (row_id: OLD -> NEW), the
   before/after tag-count table, and the parsed total row count.

DO NOT edit PROJECT_STATE.md in this item. Its count corrections and full rewrite
belong to R3.4 (already in scope). Avoid double-editing.

## VERIFICATION RULE REFINEMENT (binding)
git/refs/heads/main can ALSO serve stale content through the fetch layer.
Authoritative head = the push_files response or the AUTHENTICATED API. Cross-check
by fetching the claimed commit SHA directly and confirming its parent chain reaches
the previous known commit. ALWAYS read file content at an explicit SHA, never main.

Then: push deliverables, tick [x] R3.3, push, STOP. English only. No Gate 001.

---

## ARCHITECT ASSESSMENT OF R3.3 CLOSURE (at c8f88ae): ACCEPTED AND CLOSED (2026-12-05)
R3.3 ACCEPTED AND CLOSED. Verified at c8f88ae: 43ac3a5 = 23 re-tags, status+notes
only, all other fields byte-identical; 8db516e = taxonomy + parsed counts + ZERO
sentence; c8f88ae = one-character tick. Counts reconcile: 60 + 79 = 139.
PRIMARY_CONFIRMED 25->2, SOURCE_CONFIRMED 2->25. Good work.

FIRST ACTION: append this block to specs/architect_specs/GATE-000-R3.md and push.
Then execute R3.4a ONLY in this session.

## R3.4 SPLIT (architect, binding) — R3.4 is too large for one session
Replace the single "[ ] R3.4 Records" checklist entry with THREE entries, keeping
all existing R3.4 text distributed across them, and keep the existing R3.4 SCOPE
ADDITION blocks bound to R3.4c:

[ ] R3.4a — PROJECT_STATE.md rewrite + Stonk mirror.
[ ] R3.4b — review/gate-000/verification_log.md + ADR-0009.
[ ] R3.4c — RESEARCH_LOCK.md update + inventory hygiene + LOCATED taxonomy.

## R3.4a SPEC (execute this session)
Rewrite PROJECT_STATE.md to the true current state, then mirror to
Stonk/PROJECT_MEMORY.md. Required:
1. REMOVE the stale "BLOCKED — WAITING_R3_SPEC" / "spec lost" status and the
   §R3 fragments section (superseded — the spec file is committed and binding).
2. Current gate: GATE 000 OPEN, verdict REVISION_REQUIRED, round R3 in progress.
   Step 0 DONE (669bba4). R3.1 DONE (a5590dc/91b35d0/81a577a).
   R3.2 DONE (c464222 + 22c7754 L13 fix + 9ad82d6 tick).
   R3.3 DONE (6fe475c/43ac3a5/8db516e/c8f88ae). Next: R3.4b.
3. Correct ALL counts: register 139 data rows = 60 (part 1) + 79 (part 2);
   PRIMARY_CONFIRMED 2, SOURCE_CONFIRMED 25, SECONDARY_VERIFIED 34, SECONDARY 65,
   PRIMARY_PENDING 4, CONFLICTED 5, UNKNOWN 3, LOCATED 1, ASSUMPTION 0.
   Recount the repo file inventory (the "16/17 files" figure is stale).
4. Complete the commit table with real SHAs and GitHub timestamps through
   c8f88ae, including b861401, 22c7754, 9ad82d6, 6fe475c, 43ac3a5, 8db516e, c8f88ae.
5. Blockers: #4 Google Drive — RESOLVED FOR READ (DriveAbout.Get and file listing
   succeed; account quota 15 GB, ~238 KB used). Write operations UNTESTED. DVC
   remote configuration remains DEFERRED to Gate 002 per the do-not-build list.
   Mark #3 and #5 (spec loss) RESOLVED by the durable-spec protocol.
6. Keep the do-not-build list intact. No Gate 001. No engine code.
7. Mirror the same state to Stonk/PROJECT_MEMORY.md and verify via get_commit
   full patch (private repo has no raw fallback).

## R3.4c SCOPE (record now, execute later)
- Formalise LOCATED as a 9th status in the verified_facts.md taxonomy: "source
  registered (URL or user-provided inventory known), content NOT yet fetched or
  audited by GLM — the non-authority counterpart to PRIMARY_PENDING." D14 stays
  LOCATED. Do not re-tag it.
- Inventory intro must cite BOTH source_register.csv and source_register_part2.csv.
- Inventory "Last updated" line must reflect the latest completed item.
- Refresh the stale "Known data risks (updated 2026-12-03)" header.

Then: push PROJECT_STATE.md, push the Stonk mirror, tick [x] R3.4a, push, STOP.
Report SHAs + next unchecked. English only. Verify at explicit SHAs, never main.
