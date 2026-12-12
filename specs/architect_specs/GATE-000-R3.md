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

Live checklist: specs/architect_specs/CHECKLIST.md (boxes R3.1..R3.6 with tick states; all ticks edit that file only — this region frozen per R3.5-STRUCT item 2).

## END CONDITION
When all boxes are ticked: set WAITING_ARCHITECT_REVIEW in PROJECT_STATE.md and
mirror to Stonk/PROJECT_MEMORY.md. Stop. Do not start Gate 001.
Drive connectivity confirmed by USER; write path untested; DVC deferred to Gate 002 by gate discipline.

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
- NOTE (added at R3.4c2): the VERIFICATION RULE REFINEMENT below supersedes the refs-endpoint guidance above.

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

---

## ARCHITECT ASSESSMENT OF R3.4a (at e8451d7): ACCEPTED.
Verified: e8451d7 = one-character tick; R3.4 split applied correctly with all
original text preserved; PROJECT_STATE.md rewrite complete and accurate (stale
status + fragments removed, 139 counts, 18-file inventory, commit table through
d38, blockers updated, do-not-build intact). Stonk mirror s6 verified by you.

## CONTRACT BREACH — LANGUAGE (binding, immediate)
Your R3.4a session report to USER was written in Chinese. The STANDING RULE in
this spec requires ENGLISH ONLY in every output INCLUDING chat replies to USER.
Internal reasoning may use any language; every delivered artefact and every
report may not. R3.4a is accepted because the repo artefacts are English, but
this breach is recorded and must not recur.
REQUIRED: begin your next session report with a short ENGLISH restatement of the
R3.4a outcome (item, SHAs, next unchecked). All subsequent reports in English.

FIRST ACTION: append this block to specs/architect_specs/GATE-000-R3.md and push.
Then execute R3.4b ONLY in this session.

## R3.4b SPEC (execute this session)

(1) Create review/gate-000/verification_log.md containing:
A. METHOD — read-back at an EXPLICIT commit SHA via raw URL (never main);
   byte/sha256 comparison against the local canonical payload; CSV field-level
   diff across all 11 fields vs the baseline; get_commit full-patch
   reconstruction for the private Stonk repo (no raw fallback).
B. SLIP REGISTER — a table of every transcription slip, with commit SHA, row ID,
   field, and wrong -> right. Include at minimum:
   a88e37e5 (A11, A19, B02); 015c8c77 (B32 double-space); 86c44f67 (L33 CSV
   quoting); 178f8bd9 (B29, L07, L12, L14); ee47db53 (L15 URL www. restore);
   d3f79d22 (D07 claim field); 35908c5f (A49 year 'April 202'->'April 2026');
   91b35d0 (A39 URL, L14 URL slug + quote).
   Verify each against the actual commit patches — do not copy from memory.
C. ESCAPED DEFECT — record honestly that the L13 exact_quote regression
   introduced at c464222 (dropped "the") was NOT caught by your read-back; it was
   caught by the ARCHITECT and fixed at 22c7754. State the lesson: read-back
   against a self-generated payload cannot detect a corruption present in that
   payload; diff against the LAST VERIFIED BASELINE, not against your own output.
D. PUSH INTEGRITY — record the swallowed push_files call (connector-approval
   event) that did not land, detected by re-checking the authoritative head, and
   retried. Rule: always confirm the push landed before proceeding.
E. CACHING — raw main, the commits API and the refs API can all serve stale
   content. Authoritative head = push response or authenticated API; cross-check
   by fetching the claimed SHA and confirming its parent chain.

(2) Add ADR-0009 to decisions/decisions.md, status ACCEPTED (architect-directed),
recording: the R2/R3 rounds; the durable-spec session protocol and its rationale
(three consecutive spec-persistence failures caused by intake sessions exhausting
context on read-only verification before the single write that mattered); the
ENGLISH-ONLY rule for all outputs including chat reports, plus this breach and
its correction; the verification rule (explicit SHA, authenticated head,
parent-chain check, baseline diff, summaries are not evidence); the taxonomy
change (SOURCE_CONFIRMED introduced, PRIMARY_CONFIRMED restricted to fetched
official text, LOCATED to be formalised at R3.4c); AS-0001 permanently withdrawn
and the C-02 schedule ratified; the R3.4 split into a/b/c.

Do NOT edit PROJECT_STATE.md, RESEARCH_LOCK.md or the inventory in this item.
Those belong to R3.4c. Minimal diff: two files only.

## R3.4c SCOPE ADDITION (record now, execute later)
- Spec END CONDITION: correct the stale "Drive plugin still 403" line — read
  access resolved; write untested; DVC deferred to Gate 002.
- Add a one-line note that the VERIFICATION RULE REFINEMENT supersedes the
  earlier refs-endpoint guidance in the original VERIFICATION RULE block.

Then: push both files, tick [x] R3.4b, push, STOP.
Report in ENGLISH: item done, SHAs, next unchecked. No Gate 001. No engine code.

---

## ARCHITECT ASSESSMENT OF R3.4b (at 1561a78a): ACCEPTED.
Verified: e1677428 = exactly two files (+143 verification_log.md, +13 ADR-0009);
1561a78a = one-character tick; parent chain confirmed. The slip register's
introduced-at column and the whack-a-mole root-cause analysis are exactly right.
The L06 catch is credited — the ARCHITECT missed it in two prior audits.
Escalating instead of fixing out-of-scope was correct.

FIRST ACTION: append this block to specs/architect_specs/GATE-000-R3.md and push.
Then execute R3.4b2 ONLY in this session.

## NEW CHECKLIST ITEM R3.4b2 (architect, binding)
INSERT this box immediately AFTER the ticked R3.4b box and BEFORE R3.4c, so the
first-unchecked rule selects it next:

[ ] R3.4b2 — Register integrity sweep + L06 fix + generator-provenance resolution.

## R3.4b2 SPEC (execute this session)

1. RESOLVE THE CONTRADICTION. d22 (35908c5f) claims "all 76 data rows byte-identical
   to the generator output (append_register_v2.py)", yet your log says d22
   introduced the L06 duplication. Determine which is true: did the generator
   emit "closing closing", or was the d22 byte-identity claim unsound? State the
   answer with evidence. This decides whether other rows may carry
   generator-origin defects.

2. MECHANICAL INTEGRITY SWEEP over ALL 139 rows x 11 fields (both CSVs). Scan for
   the defect classes already proven to occur, plus cheap invariants:
   - duplicated adjacent words (case-insensitive) in claim / exact_quote / notes
   - double spaces; leading/trailing whitespace
   - CSV parse integrity: every row exactly 11 fields; embedded quotes balanced
   - URL sanity: scheme present, no spaces, no truncation, domain spellings
     (e.g. nepjol.info vs www.nepjol.info), slug integrity
   - timestamp invariant: accessed_at_npt == accessed_at_utc + 05:45
   - date/year plausibility (the "April 202" class)
   - status is one of the 9 taxonomy values
   - exact_quote empty or "N/A" only where a justified reason is recorded
   Report EVERY hit as a table: row, field, observed, class, proposed action.

3. FIX RULE — CRITICAL DISTINCTION:
   - claim / notes = GLM's own prose -> mechanical correction is safe.
   - exact_quote / source_url = verbatim source material -> NEVER "fix" from
     inference. Any change must be re-verified against the live source, or
     escalated to the architect. A genuine duplicated word in a published
     abstract is NOT a defect. Do not invent corrections.
   Apply the L06 fix (claim field: remove the duplicated "closing") plus any
   other confirmed prose defects. Escalate anything ambiguous.

4. VERIFY against the LAST VERIFIED REGISTER BASELINE = 43ac3a5 (the register has
   not changed since; c8f88ae and later touched only other files). Field-level
   diff must show ONLY the intended changes. Report the diff explicitly.

5. Update review/gate-000/verification_log.md §C2 with the disposition and the
   sweep result. Do NOT edit PROJECT_STATE.md, RESEARCH_LOCK.md or the inventory.

## DRIVE DISPOSITION (architect, binding — record now, apply at R3.4c)
USER confirms Google Drive connects and works; the earlier 403s were likely
platform-side, not a permission-configuration error. Drive is NO LONGER A
BLOCKER. DVC remote setup remains deferred to Gate 002 because of the
DO-NOT-BUILD LIST, not because of permissions — keep those two reasons distinct.
At R3.4c: correct PROJECT_STATE blocker #4 and the spec END CONDITION line to
say "Drive connectivity confirmed by USER; write path untested; DVC deferred to
Gate 002 by gate discipline."

Then: push the register fix + verification_log update, tick [x] R3.4b2, push, STOP.
Report in ENGLISH: findings table, diff result, SHAs, next unchecked.
No Gate 001. No engine code.

---

## ARCHITECT ASSESSMENT OF R3.4b2 (at 6fa47c26): REVISION_REQUIRED (2026-12-06)
Independently verified at HEAD 6fa47c26 against the 43ac3a5 baseline: exactly
two fields differ. L06.claim carries the intended fix. L14.exact_quote is
WRONG — "MODELING VOLATILITY DYNAMICS OF THE NEPSE STOCK EXCHANGE INDEX:
EVIDENCE FROM GARCH-FAMILY MODELS" where the 43ac3a5 baseline (and the
published title) reads "MODELING VOLATILITY DYNAMICS OF THE NEPAL STOCK
EXCHANGE INDEX: EVIDENCE FROM GARCH-FAMILY MODELS". The implementer's
self-diagnosis (emission slip; the read-back compared the pushed file
against the session's own payload) is confirmed and credited.

THIRD DEFECT (not self-reported): review/gate-000/verification_log.md was
NEVER pushed. It remained byte-identical to its creation state at e1677428,
while the commit messages of BOTH 2a9ec4a8 and 6fa47c26 claimed to deliver
the §C2 disposition ("this push carries it"). Each of those commits changed
only source_register_part2.csv. Commit messages asserting undelivered
artifacts are integrity incidents, not style issues.

## NEW BINDING RULES (architect, binding, effective immediately)

1. BASELINE-DERIVED CONSTRUCTION. Never re-emit register rows from memory, a
   schema, or a generator. Every register repair must be constructed from the
   last verified baseline blob (currently 43ac3a5) by a mechanical
   substring edit executed programmatically on the fetched bytes. Root cause
   of the L14 recurrences: regeneration normalises rare tokens toward the
   dominant token ("NEPAL" -> "NEPSE"); L14.exact_quote was corrupted
   repeatedly this way (slip register #9 and #15, then 2a9ec4a8 "NEP", then
   6fa47c26 "NEPSE").
2. COMMIT-MESSAGE HYGIENE. Commit messages describe the change, never the
   verdict. Verification language ("verified", "byte-identical", "exactly
   one field", "restores to baseline") is forbidden in commit messages.
   Verification results live in review/gate-000/verification_log.md and the
   session report, written only after read-back against the baseline passes.
3. NO HISTORY REWRITE. No amend, no force-push. 2a9ec4a8 and 6fa47c26 remain
   in history as evidence; discrepancies are recorded in the log, never
   erased.

## R3.4b2-FIX (architect, binding — execute this session)

1. Fetch the raw bytes of source_register_part2.csv at 43ac3a5.
2. Apply EXACTLY ONE mechanical substring edit, in the L06 claim field:
   "next-day closing closing price" -> "next-day closing price".
3. Push. Read back at the NEW commit SHA and report three verification
   results: (a) sha256(pushed file) == sha256(baseline-with-one-replacement
   payload); (b) field-level diff vs 43ac3a5 == exactly one changed field
   (L06.claim); (c) L14.exact_quote byte-identical to the 43ac3a5 baseline.
4. Deliver the missing verification_log.md §C2 update as a SEPARATE commit:
   the generator-provenance resolution, the 139x11 sweep result with the six
   cleared URL candidates, the L06 fix record, a NEW INTEGRITY INCIDENT
   entry for 2a9ec4a8/6fa47c26 (false commit-message claims; the log omitted
   by both commits while claimed delivered; corrected facts recorded, the
   commits NOT rewritten), and the new binding rules with rationale.
5. Tick [x] R3.4b2, push, STOP.

## NEW CHECKLIST ITEM R3.4b3 (architect, binding — record now, execute NEXT
session, not this one)
The box "[ ] R3.4b3 — NPT timezone repair (76 generator-origin rows, part 2
only)." is inserted immediately AFTER the R3.4b2 box and BEFORE R3.4c, so the
first-unchecked rule selects it next.

## R3.4b3 SPEC (authorised; deferred to the next session)
accessed_at_npt for the 76 generator-origin rows of part 2 was generated as
UTC + 00:45 in the time-of-day while labelled +05:45, so it denotes an
instant five hours earlier than accessed_at_utc. Fix: add EXACTLY 5 hours to
the time-of-day of accessed_at_npt for those 76 rows ONLY, keeping the
"+05:45" label and accessed_at_utc unchanged; after the fix every row must
satisfy npt == utc + 05:45 in the time-of-day sense (accessed_at_npt
denotes the same instant as accessed_at_utc). Do NOT touch part 1's 60 rows
or D14/D15/D16 (verified correct). Do NOT touch any other field.
Construction per binding rule 1: baseline-derived, mechanical edit,
programmatic, full-file verification after the push.

Then: push CSV, push log, tick [x] R3.4b2, push, STOP.
Report in ENGLISH: the three verification results, both file SHAs, next
unchecked. No Gate 001. No engine code.
---

## ARCHITECT ASSESSMENT OF R3.4b2-FIX (at 1a2e0030): ACCEPTED AND CLOSED. (2026-12-06)
Independently verified: 54a012a8 patch changes ONLY L14 (NEPSE -> NEPAL), L06
untouched, so the register = 43ac3a5 baseline + exactly one field (L06.claim).
5aa36b0f ACTUALLY delivered verification_log.md (+83/-15) with the §C2
disposition and the new §C3 integrity incident. 1a2e0030 = one-line tick.
Chain confirmed. All three prior defects closed. Commit-message hygiene rule
respected across all four commits. Good work.

## REPEAT LANGUAGE BREACH (binding, structural fix)
Your R3.4b2-FIX report ended with a Chinese sentence. This is the SECOND breach
of the ENGLISH-ONLY standing rule (first: R3.4a). A reminder already failed, so
the fix is structural, not exhortative:
MANDATORY REPORT TEMPLATE — fixed English headings, nothing after the last line:
  ITEM: <id>
  STATUS: DONE | BLOCKED
  COMMITS: <sha> — <files> — <+A/-D>
  VERIFICATION: <explicit results>
  NEXT UNCHECKED: <id>
No free-form closing paragraph in any language. Record this repeat breach in
verification_log.md during R3.4b3.

FIRST ACTION: append this block to specs/architect_specs/GATE-000-R3.md and push.
Then execute R3.4b3 ONLY in this session.

## R3.4b3 SPEC (execute this session)
Baseline = 54a012a8 (last verified register state). Baseline-derived construction
applies: build the new file from those bytes by a DECLARED MECHANICAL
TRANSFORMATION of exactly one field in exactly 76 rows. Do not re-emit rows.

1. TARGET SET: the 76 generator-origin part-2 rows whose accessed_at_npt fails
   the same-instant invariant. EXCLUDE part 1 (all 60 rows, verified correct)
   and EXCLUDE D14/D15/D16 (verified correct). Identify the set programmatically
   by the invariant, not by a hardcoded row list.
2. TRANSFORMATION: add exactly 5 hours to the TIME-OF-DAY of accessed_at_npt.
   Preserve the "+05:45" offset label. Preserve accessed_at_utc unchanged.
   Preserve seconds. Change no other field.
   DATE-ROLL GUARD: the expected utc range is ~03:46-10:45, so npt goes
   ~09:31-16:30 and no date should roll. If ANY row would roll its date, STOP
   and report it rather than changing the date silently.
3. VERIFY at the new explicit SHA and report all four:
   (a) sha256(pushed) == sha256(locally constructed baseline+transformation)
   (b) field-level diff vs 54a012a8: exactly 76 rows changed, exactly ONE field
       each (accessed_at_npt); the other 63 rows byte-identical; no other field
       anywhere changed
   (c) invariant: ALL 139 rows now satisfy
       instant(accessed_at_npt) == instant(accessed_at_utc)
   (d) three sample rows before/after (e.g. L06, A45, B24)
4. SECOND COMMIT (separate): update review/gate-000/verification_log.md —
   record the R3.4b3 repair, the four verification results, and the REPEAT
   language breach + the mandatory report template. Confirm BOTH files landed
   by checking each commit's file list.
5. Do NOT touch PROJECT_STATE.md, RESEARCH_LOCK.md, the inventory, or part 1.

Then: push CSV, push log, tick [x] R3.4b3, push, STOP.
Use the mandatory report template. No Gate 001. No engine code.
---

## ARCHITECT ASSESSMENT OF R3.4b3 (at e8de8f92): ACCEPTED.
Independently verified row-by-row on the live file: all 76 generator-origin rows
now satisfy npt == utc + 05:45 (A38-A57, B24-B32, D01-D13, L01-L34); D14/D15/D16
unchanged and correct; no date rollovers; seconds and accessed_at_utc preserved;
L06.claim, L13 and L14 wording all correct. 3ca7cbf6 = CSV only +76/-76;
e8de8f92 = one-line tick. Report template respected, full English. Good work.

TWO CORRECTIONS REQUIRED (fold into R3.4c1):
(a) Your report said "the other 63 part-2 rows". WRONG LABEL: part 2 has 79 rows,
    76 changed => 3 unchanged (D14/D15/D16). 63 = total unchanged across BOTH
    files (60 part-1 + 3 part-2). Correct this in verification_log.md.
(b) be4cdf88 emitted 2-space instead of 3-space indentation on 11 lines of the
    architect-quoted block; f065e3e8 restored them. Confirm this incident is
    recorded in verification_log.md; if not, add it.

FIRST ACTION: append this block to specs/architect_specs/GATE-000-R3.md and push.
Then execute R3.4c1 ONLY in this session.

## BINDING RULE EXTENSION (permanent, all file writes)
BASELINE-DERIVED CONSTRUCTION now applies to EVERY file write, not just register
rows. For an append: fetch the current file bytes at the last verified SHA,
concatenate the new block bytes, push. NEVER re-emit existing content. Rationale:
be4cdf88's whitespace drift had the same root cause as the L14 token drift —
regeneration of content that should have been copied. Copying makes drift
impossible by construction.

## R3.4c SPLIT (architect, binding)
Replace the single "[ ] R3.4c" box with TWO boxes, distributing all existing
R3.4c text and every accumulated R3.4c SCOPE ADDITION between them:

[ ] R3.4c1 — Hygiene + taxonomy + log corrections (4 files):
    1. research/data_source_inventory.md: intro must cite BOTH source_register.csv
       and source_register_part2.csv; "Last updated" line must reflect the latest
       completed item; refresh the stale "Known data risks (updated 2026-12-03)"
       header.
    2. source_register.csv: correct the stale part-1 preamble ("136 rows" wording)
       to the true 60 part-1 / 79 part-2 / 139 total. DATA ROWS UNTOUCHED —
       preamble comment lines only, baseline-derived.
    3. research/verified_facts.md: formalise LOCATED as the 9th status — "source
       registered (URL or user-provided inventory known), content NOT yet fetched or
       audited by GLM; the non-authority counterpart to PRIMARY_PENDING."
       D14 stays LOCATED. Do not re-tag any row. Do not change the counts.
    4. review/gate-000/verification_log.md: corrections (a) and (b) above.

[ ] R3.4c2 — RESEARCH_LOCK.md + spec corrections (2 files):
    1. RESEARCH_LOCK.md: update to the current verdict and outstanding items
       (R3.1-R3.4c1 done; R3.5a/b/c and R3.6 outstanding; zero build-critical
       regulatory facts PRIMARY_CONFIRMED; do-not-build list intact).
    2. specs/architect_specs/GATE-000-R3.md: correct the stale END CONDITION line
       "Drive plugin still 403" -> Drive connectivity confirmed by USER; write
       path untested; DVC deferred to Gate 002 by gate discipline. Add a one-line
       note that the VERIFICATION RULE REFINEMENT supersedes the earlier
       refs-endpoint guidance.

Do NOT touch PROJECT_STATE.md in R3.4c1/c2 beyond what R3.4a already set; its
commit-table backfill is ordinary memory hygiene at session start.
Do NOT touch the register data rows. No Gate 001. No engine code.

Then: push the four files, tick [x] R3.4c1, push, STOP.
Use the mandatory report template. English only.
---

## ARCHITECT ASSESSMENT OF R3.4c1 (at 1999ace1): ACCEPTED.
Verified: 1a5660d2 = exactly 4 files +17/-5; inventory intro cites both CSVs with
139 = 60 + 79 and refreshed dates; source_register.csv changed ONLY preamble
comment lines (header + 60 data rows untouched); verified_facts.md taxonomy line
only, LOCATED formalised, counts unchanged; verification_log.md §C entry 6
records both corrections. 8917196a split applied cleanly. 1999ace1 = one-line
tick with the architect SPLIT copy correctly left untouched. Good work.

FIRST ACTION: append this block to specs/architect_specs/GATE-000-R3.md and push.
Then execute R3.4c2 ONLY in this session.

## R3.4c2 SCOPE ADDITION (architect, binding — third file)
research/verified_facts.md carries the same staleness just fixed in the inventory:
  - "Last updated: 2026-12-04 (R3.3 tag audit; ...)" -> refresh to reflect R3.4c1
    (LOCATED formalised) and R3.4c2, keeping the prior-pass history.
  - "Every fact cites source IDs from source_register.csv." -> must cite BOTH
    source_register.csv and source_register_part2.csv.
Change those two lines ONLY. Do NOT touch the taxonomy line, the counts table,
the ZERO sentence, or any fact section. Baseline-derived construction.

## R3.4c2 SPEC (execute this session — 3 files)
1. RESEARCH_LOCK.md: update to the true current state.
   - Verdict: Gate 000 OPEN, REVISION_REQUIRED, round R3 in progress.
   - Done: Step 0, R3.1, R3.2, R3.3, R3.4a, R3.4b, R3.4b2, R3.4b3, R3.4c1, R3.4c2.
   - Outstanding: R3.5a, R3.5b, R3.5c, R3.6 (record only).
   - Build-critical facts table: state plainly that ZERO build-critical regulatory
     facts are PRIMARY_CONFIRMED (week/band/CB/CGT/commission/close-out all remain
     SECONDARY_VERIFIED pending R3.5a/R3.5b official texts).
   - Register: 139 rows = 60 + 79; status counts PRIMARY_CONFIRMED 2,
     SOURCE_CONFIRMED 25, SECONDARY_VERIFIED 34, SECONDARY 65, PRIMARY_PENDING 4,
     CONFLICTED 5, UNKNOWN 3, LOCATED 1, ASSUMPTION 0.
   - Do-not-build list INTACT and unchanged.
   - Drive: connectivity confirmed by USER; write path untested; DVC deferred to
     Gate 002 by gate discipline (not by permissions).
2. specs/architect_specs/GATE-000-R3.md: correct the stale END CONDITION line
   "Drive plugin still 403 - USER must reconnect with all permissions" -> Drive
   connectivity confirmed by USER; write path untested; DVC deferred to Gate 002 by
   gate discipline. Add a one-line note that the VERIFICATION RULE REFINEMENT
   supersedes the earlier refs-endpoint guidance in the original VERIFICATION
   RULE block. Change those lines ONLY — do not alter any other architect text.
3. research/verified_facts.md: the two-line correction above.

Baseline-derived construction for all three files. Do NOT touch the register
data rows, PROJECT_STATE.md (beyond ordinary session-start commit-table
backfill), or the inventory.

Then: push the three files, tick [x] R3.4c2, push, STOP.
Use the mandatory report template. English only. No Gate 001. No engine code.

---

## ARCHITECT ASSESSMENT OF R3.4c2 (at 5e969a03): ACCEPTED.
Verified: 40c45d5e = 3 files +27/-17 (RESEARCH_LOCK refreshed with true state,
counts, Drive disposition, ZERO sentence, do-not-build intact; verified_facts two
lines only; spec END CONDITION + supersession note). 5e969a03 = one-line tick,
SPLIT copy untouched. Good work.

FIRST ACTION: append this block to specs/architect_specs/GATE-000-R3.md and push.

## AUTHORITY AMENDMENT v2.2 (USER directive, binding)
GLM has FULL autonomous commit authority on both repos. No per-commit USER
permission is required. Proceed through the remaining checklist without waiting
for an architect verdict at each item boundary. Report after each item using the
mandatory template; do not block on a reply.
UNCHANGED: (1) no engine code before Gate 000 APPROVED — the do-not-build list
stands; (2) no self-approval — GLM never declares its own work accepted;
(3) the ARCHITECT reviews before Gate 000 closes.

## NEW BINDING RULE — GENERATED COMMIT TABLES (permanent)
The R3.4c2 session repeated the d17-d22 whack-a-mole in PROJECT_STATE.md:
18e3a94d -> 3294fd0a -> fe3d2ba5 -> 01b11e0b -> 276926e4, four corrective pushes
each introducing new slips, all in hand-typed commit SHAs (8917196a->8917176a,
d8c510->d8d510, 9ae278012->9ae279012) plus one prose line.
RULE: commit tables are GENERATED FROM THE GIT API, NEVER TYPED. Take SHA strings
directly from list_commits/get_commit response objects and format rows
programmatically. Never transcribe a SHA from context or memory. Validate that
EVERY SHA in the table resolves to a real commit BEFORE pushing, not after.
Baseline-derived construction still governs all unchanged content.
Record this rule and the four-push incident in verification_log.md at the next
log touch.

## R3.5 SPLIT (architect, binding — pre-issued so no verdict is needed)
Replace the single "[ ] R3.5a" box with FOUR boxes; keep R3.5b, R3.5c, R3.6 as-is.
Execute in this order, one item per session, committing autonomously:

[ ] R3.5a1 — NEPSE April-2026 trading-regulation notice (week / ±15% band /
    5%-8% circuit breakers). Source: the A56 notice endpoint
    (nepalstock.com/api/nots/application/fetchFiles?encryptedId=...). Notices are
    SCANNED PDFs — OCR required. Register a new row with the verbatim extracted
    text. If the notice cannot be retrieved or OCR'd, mark PRIMARY_PENDING /
    UNKNOWN with the attempt evidence (URLs tried, HTTP status, failure mode).
[ ] R3.5a2 — SEBON August-2026 directive suspending AI-based order entry.
    Official sebon.gov.np text. Same evidence rules.
[ ] R3.5a3 — SEBON broker-commission directive (C-02 primary text), confirming
    0.36/0.33/0.31/0.27/0.24 effective 2024-05-14 and the pre-2081 schedule.
[ ] R3.5a4 — CDSC close-out bylaw (C-07 primary text), confirming the 20%
    penalty and the EDIS deadline.
[ ] R3.5b — CGT primary: IRD FY2083/84 PDF (B25) + Nepal Gazette 50%-exemption
    notice. Settle Asoj 5 vs Bhadra 31, 2083 AND the 2026-09-22 sources showing
    10%/7.5% against the 5%/3.75% window. Update research/conflicts.md C-01.
[ ] R3.5c — Corporate-action adjustment formula + ex-date rule (A.10/A31
    UNKNOWN). Retrieve NEPSE's official methodology. State the formula
    explicitly or mark UNKNOWN with a concrete fetch plan. NO implementation.
[ ] R3.6 — RECORD ONLY: universe-size discrepancy (362 NepView D09 vs 918
    ShareHub mini-screener vs ~272 listed equities) -> Gate 002 audit item;
    L02 Nepal provenance inferred -> verify or downgrade.

## EVIDENCE RULE FOR ALL R3.5 ITEMS (binding)
PRIMARY_CONFIRMED is earned ONLY by official NEPSE/SEBON/IRD/MoF/NRB/CDSC text
ACTUALLY FETCHED and quoted verbatim. A search snippet, an aggregator restatement,
or a page you could not open is NOT primary. If you cannot fetch it, say so and
tag it honestly — UNKNOWN with attempt evidence is a PASS for the item; a
fabricated PRIMARY_CONFIRMED is a FAIL of the whole gate. Do not invent quotes,
URLs, dates or document numbers. Never self-approve an assumption.

After R3.6: set WAITING_ARCHITECT_REVIEW in PROJECT_STATE.md, mirror to
Stonk/PROJECT_MEMORY.md, STOP. Do not start Gate 001.
English only. Mandatory report template.

---

ARCHITECT ASSESSMENT OF R3.5a1 (at c866a906 / register 3f910aed): ACCEPTED.
A58 PRIMARY_PENDING with genuine attempt evidence is a PASS — exactly the honest
outcome required. The bylaw identification (fourth amendment 2082 to the
Securities Trading Operation Bylaw 2075; board Baisakh 3 2083; effective Baisakh 7
2083) and the pre-open band 2%->5% detail are valuable Gate 002 targets.
D17 PRIMARY_CONFIRMED is CORRECT: official content actually fetched and OCR'd,
affects_module=data, a data-source fact. Zero regulatory facts are
PRIMARY_CONFIRMED. The HTTP/2 PROTOCOL_ERROR -> --http1.1 + browser-UA recipe and
the OCR-garbling caveat are both good practice. Register 141 = 60 + 81 reconciles.

## ARCHITECT SELF-CORRECTION — VERIFICATION STANDARD REVISED (binding)
The push tool requires FULL FILE CONTENT per file; there are no local push
credentials. Byte-exact copying is therefore unavailable for large files. My
byte-identity demand was unachievable, AND my junction target was WRONG: in
CommonMark, text immediately followed by '---' is a setext H2 heading; the blank
line your emitter inserted produces a thematic break, which IS this file's own
convention at the END CONDITION separator. Your emitter was correct. The 8-push
junction chain was caused by my instruction, not by your discipline.

REVISED STANDARD:
- CSV registers: field-level identity across all 11 fields remains MANDATORY.
  This is what caught A54/L10. Keep it exactly as is.
- Markdown prose: require CONTENT IDENTITY MODULO RENDERING-NEUTRAL WHITESPACE
  (soft line wraps; blank-line conventions around thematic breaks). Compare
  normalized token sequences. Semantic difference = defect. Whitespace-only
  difference = DISCLOSE, DO NOT CORRECT.
- Byte-identity is a goal for small surgical edits, NOT a gate when the push API
  forces full-content emission.
RULING: the two disclosed spec deviations (blank line before the appended '---'
junction; the R3.4b3-box soft wrap) are ACCEPTED as rendering-neutral. NEVER push
correctives for them again. Record this ruling in verification_log.md at the next
log touch so no future session re-fights it.

## REPORT ACCURACY RULE (binding, extends GENERATED COMMIT TABLES)
Your COMMITS line misreported two stats: 301d52f3 was +4/-2 (not +2/-0) and
c866a906 was +3/-3 (not "1 char"). Both slips were disclosed elsewhere, but the
COMMITS line is the audit index. Take every stat and SHA in the report from the
API response, never from intent or memory.

## OCR EVIDENCE RULE (binding)
An OCR-derived exact_quote must state in notes that it is OCR-derived, with the
engine/language/DPI. Any DATE, NUMBER or NAME extracted by OCR must be
cross-corroborated before being used as a fact; OCR-garbled fields stay flagged.
D17 already complies — apply the same discipline to all R3.5 OCR items.

## LANGUAGE — THIRD BREACH (structural fix)
The final report was English and used the template correctly. The streaming
narration was again largely Chinese. The rule covers ALL chat output. FIX:
suppress intermediate narration entirely. Emit ONLY the mandatory template
report. If a status line is unavoidable, it is English.

FIRST ACTION: append this block to specs/architect_specs/GATE-000-R3.md and push.
Then execute R3.5a2 ONLY.

## R3.5a2 — SEBON August-2026 AI-order directive
Target: the official SEBON directive of 2026-08-26 suspending AI-based order
entry in TMS and directing NEPSE to identify/prevent such orders.
- Prefer sebon.gov.np primary text (notices/circulars/press-releases sections).
  A registered candidate exists: sharesansar newsdetail 2026-08-26 [A14] and
  risingnepaldaily 85495 [A13] — these are SECONDARY; use them only to LOCATE the
  official document, never as the primary quote.
- If the official text is retrieved: register a new row, PRIMARY_CONFIRMED,
  verbatim quote, affects_module=compliance+execution.
- If not retrievable: PRIMARY_PENDING with attempt evidence (URLs tried, HTTP
  statuses, gating). That is a PASS. Do NOT fabricate a directive number or date.
- Also record at the next log touch: this architect self-correction and ruling,
  the two report-stat misreports, and the third language breach.
Do NOT touch the register data rows other than the new insertion. No Gate 001.
Then: push, tick [x] R3.5a2, push, STOP. Mandatory template. English only.

---

## NEW CHECKLIST ITEM R3.5-STRUCT (architect, binding)
INSERT immediately AFTER the ticked R3.5a2 box and BEFORE R3.5a3, so the
first-unchecked rule selects it next:

[ ] R3.5-STRUCT — Emission-surface reduction (kills the drift classes at source).

RATIONALE (architect's own design error): drift probability scales with emission
size times high-entropy content. The single 780-line spec file and the SHA-laden
PROJECT_STATE.md are re-emitted in full on every touch. That, not carelessness,
produced 20 slips this session and the recurring L14 / junction / wrap / semicolon
grazes. Shrink both surfaces.

SPEC:
1. CREATE specs/architect_specs/CHECKLIST.md — the live checklist ONLY (the boxes
   R3.1 .. R3.6 with their current tick states, copied byte-for-byte from the
   checklist region of GATE-000-R3.md). ~25 lines. All future ticks edit THIS
   file only. Add a one-line header pointing to GATE-000-R3.md for the spec text.
2. FREEZE the checklist region of GATE-000-R3.md: replace the live boxes with a
   single pointer line to CHECKLIST.md. Do NOT alter any architect-quoted block.
   The R3.5 SPLIT verbatim copy stays as evidence.
3. CREATE review/gate-000/commit_ledger.csv — GENERATED from the list_commits API,
   one row per commit: label,repo,sha,committed_at_utc,summary. Never type a SHA.
   Validate every SHA resolves BEFORE the push.
4. STRIP the commit table from PROJECT_STATE.md; replace with a pointer to
   commit_ledger.csv plus the row count. PROJECT_STATE.md must contain NO 40-hex
   SHA strings after this item. Mirror to Stonk/PROJECT_MEMORY.md.
5. ASSESSMENT APPENDS: from now on each architect assessment goes into a NEW file
   specs/architect_specs/assessments/<item>.md, and GATE-000-R3.md gains only a
   one-line index entry. Never re-emit the full spec to append.
6. Record the restructuring and its rationale in verification_log.md.

VERIFY: CHECKLIST.md tick states match the pre-split states exactly; no
architect-quoted text altered; commit_ledger.csv every SHA resolves; PROJECT_STATE
contains zero 40-hex strings; mirror byte-copy confirmed by full patch.

---

## ASSESSMENT INDEX

R3.5-STRUCT item 5: architect assessments from R3.5a3 onward live in specs/architect_specs/assessments/<item>.md (convention: assessments/README.md); one line per assessment is indexed here as it arrives — the spec file is never re-emitted to append. Assessments through R3.5a2 predate this convention and remain quoted in this file as evidence.
R3.5a3 (relayed 2026-12-09): R3.5-STRUCT ACCEPTED; LEDGER RIDER (commit_ledger.csv to 12-char short SHAs, vlog §C15) + R3.5a3 spec (SEBON broker-commission directive, C-02 primary) — verbatim in specs/architect_specs/assessments/R3.5a3.md.
R3.5a4 (relayed 2026-12-09): R3.5a3 ACCEPTED (1e09324c / tick fb2d7d27); RULING 1 A60 date flag reclassified (decision-date vs effective-date distinction, pending gazette confirmation) + RULING 2 commission decimals build-critical (cost config carries BOTH exact-derived 0.36/0.333/0.306/0.27/0.243 and published-rounded 0.36/0.33/0.31/0.27/0.24; every backtest runs both with sensitivity until contract-note reconciliation) + RULING 3 ledger d67 generator bug (mandatory fix at the next mandatory ledger refresh: generator evaluate-before-emit, d67 summary splice from the git-log subject, d120/d121 rows, vlog record) + R3.5a4 spec (CDSC close-out bylaw, C-07 primary) — assessment and rulings verbatim in specs/architect_specs/assessments/R3.5a4.md; the spec body is not re-emitted per the FIRST ACTION directive.
R3.5b (relayed 2026-12-10): R3.5a4 ACCEPTED with one integrity correction (the reconstruction's provenance verified against the Architect's own record); CORRECTION 1 binding clarification ("Do NOT re-emit the spec body" refers ONLY to GATE-000-R3.md — assessment files carry the ENTIRE architect block incl. the SPEC section; R3.5a4.md fixed accordingly) + CORRECTION 2 review/gate-000/primary_extracts.md (the five PRIMARY_CONFIRMED regulatory rows A59-A63, built programmatically from the register, kept in sync at every future register touch that changes a PRIMARY_CONFIRMED row) + RULING 4 EDIS actor/stage distinction (A63 rule 7(g) 11:00 is the DP ENTRY deadline vs A24/A50 ~10:00 the CLIENT authorisation deadline; A62 rule 19(1) / A63 rule 5(ka) T+2 is the official window, A53's T+1 is broker safety advice; reclassified in conflicts.md C-07 + the A62/A63 register notes, the OCR flag on the 11:00 hour kept) + STANDING RULE programmatic verbatim extraction (every non-ASCII string and verbatim quote extracted programmatically from the fetched artifact and spliced mechanically; git-log subjects and artifact text read via FILE or PIPE, never through a display-capped channel) + R3.5b spec (CGT primary: IRD FY 2083/84 schedule B25 + Nepal Gazette 50% exemption; settle Asoj-5-vs-Bhadra-31, 2083 and the 2026-09-22 10%/7.5% claims vs window-3's 5%/3.75%) — verbatim in specs/architect_specs/assessments/R3.5b.md.
R3.5c (relayed 2026-12-11): R3.5b ACCEPTED (verified verbatim via primary_extracts.md — B25, A64, A62, A63 all read in full; B25's still-live un-updated IRD schedule resolves the 10%/7.5% mirror class at mechanism level; A64 anchors the final-tax treatment; halting the ledger loop after three passes correct) + RULING 5 CGT effective-date default = PUBLICATION (Bhadra 31, 2083 = 2026-09-16; the secondary-consensus 2026-09-22 is REPORTING LAG — the opposite direction from the commission decision-vs-effective case; default recorded in conflicts.md C-01 + cost_tax_model.md as provisional, BOTH boundaries carried, every backtest crossing Sep 2026 runs both and reports the 4-trading-day sensitivity; do not adopt Sep 22 because more sources repeat it) + RULING 6 window-3 (5/3.75) NOT primary-anchored (A65 CA reproduction SOURCE_CONFIRMED, A66 official gazette PRIMARY_PENDING; window-2 (7.5/10) IS primary-anchored via B25/A64; never let 'CGT primary-anchored' be read as covering the current window — a Gate 000 closure fact, stated in RESEARCH_LOCK.md + verified_facts.md) + RULING 7 two cost components promoted into cost_tax_model.md open items ((a) SEBON regulation fee 0.6% of the annual total service fee superseded by the transaction-based 0.015% — a change of FORM, both forms modelled, transition date a Gate 002 item; (b) CDSC commission 0.0175% of trade amount per A62 rule 11(2) — CANDIDATE MISSING COST until inside-NEPSE-20% vs additive and client pass-through are resolved) + LEDGER FIX (generation-time double-quote-to-single-quote sanitisation in summary fields, documented in the ledger header — git authoritative, ledger derived; four semantic restorations s6 R3.2 / d95 NEPAL->NEPSE / d151 Ghanashyam / s12 2026-12-10; ONE regeneration from git-log subjects via FILE/PIPE with SHA-resolution + 5-field validation, stop-and-report on failure) + R3.5c spec (reference-layer blocker: NEPSE's official bonus/rights price-adjustment methodology + ex-date rule, A.10/A31; the candidate ex-price formula is a HYPOTHESIS to confirm, never a registered finding; UNKNOWN with attempt evidence + Gate 002 fetch plan = PASS; series-grouped register; conflicts.md/verified_facts.md A.10 update; primary_extracts.md regenerated only on a PRIMARY_CONFIRMED row change) — verbatim in specs/architect_specs/assessments/R3.5c.md.
R3.5c-tail (relayed 2026-12-11): R3.5c research ACCEPTED, item PARTIAL (authority PRIMARY_CONFIRMED at A67 bylaw rule 12(6) + A68 record-date duties; formula + ex-date honestly UNKNOWN with attempt evidence = PASS; RESEARCH_LOCK verified in full; halting the diverging register chain correct) + lock-state CORRECTION (R3.5c PARTIAL until the tail lands and the register is clean; never let the lock run ahead of the checklist) + RULING 8 A.10 empirically determinable (unadjusted prices D14 + the bonus/rights/cash ledger vs reference-price behaviour on ex-dates: cash-only NO-adjustment vs the theoretical -cash form = the BUILD-CRITICAL first-class question; bonus ~1+B; rights solve subscription incl. sub = Rs 100; combined divisor; ex-date timing; Gate 002 plan = EMPIRICAL DETERMINATION FIRST with the circular as corroboration; the UNKNOWN stays a scheduled testable item, not an indefinite blocker) + REGISTER SPLIT (part 2 keeps A38-A71 + B24-B33 = 44 rows; NEW part 3 takes D01-D17 + L01-L34 = 51 rows; 60 + 44 + 51 = 155; three-file citations in verified_facts / data_source_inventory / RESEARCH_LOCK / PROJECT_STATE / the primary_extracts preamble; the 7 deviation fixes B30 punctuation, L12 one digit, L25-L29 two digits each; part-1 A31 re-tag SOURCE_CONFIRMED) + LEDGER FIX correction (sanitised regeneration per R3.5b; d95's NEPSE->NEPSE is in the git subject itself - do NOT fix, the ledger mirrors git; d87/d95 historical subjects preserved as-is with a header note; restore only s6, d151, s12) + TAIL ORDER steps 1-6 (one session, push after each; then R3.6 record-only next session) - verbatim in specs/architect_specs/assessments/R3.5c-tail.md.
R3.5c-tail2 (relayed 2026-12-11): R3.5c research VERIFIED (was provisional; A67/A68/A69 read in full via primary_extracts.md - rule 12(6) verbatim with cash dividend as a listed trigger, cross-verified across TWO official texts and both psm modes; A68 issuer record-date duty; A69 caveats correctly flag the glossary as generic US convention, NOT NEPSE practice); TAIL ORDER steps 1-2 ACCEPTED; halting on the plugin outage correct; the generator's s8/s9 date-error discovery credited + RULING 9 four new BUILD-CRITICAL facts promoted from the A67/A69 notes to register rows A72-A75 + RESEARCH_LOCK + cost_tax_model/backtest open items (rule 12(4) after 15 CONSECUTIVE NO-TRADE DAYS NEPSE may open the price-change limit for the first trade - BUILD-CRITICAL: a backtester that hard-caps every fill at +/-15% WRONGLY REJECTS real fills on resumption, a band-exemption case the fill logic must handle; rule 12(5) NEPSE sets the price limit for the FIRST TRADE AFTER LISTING - the IPO first-day band is NOT the ordinary +/-15%, ties to build-critical row 12; rule 13 minimum tick Rs 0.10 (10 paisa) - every simulated limit price a multiple of 0.10, an execution constraint; A69 'rights at fixed price normally Rs.100' OFFICIALLY corroborated - the sub = Rs 100 parameter of the rights formula has an official anchor though the formula itself does not, distinction recorded; all four PRIMARY_CONFIRMED via the already-fetched A67/A69 texts, quoted programmatically from the artifacts, never re-typed) + the six-step RESUME ORDER (1 verified_facts.md line 78 'its promoter-sale' one-word restoration; 2 the prepared 202-row sanitised ledger regeneration - every row parses as 5 fields, every SHA resolves, the s8/s9 date repairs and the d95 mirror-git decision recorded in the header note and the vlog; 3 CHECKLIST tick [x] R3.5c; 4 RULING 9 registration; 5 primary_extracts.md sync regeneration; 6 PROJECT_STATE.md + Stonk mirror, R3.5c DONE only when 1-5 landed; then R3.6 record-only next session, then WAITING_ARCHITECT_REVIEW) + the FOURTH language breach (ENGLISH ONLY in every output including interim progress notes; the mandatory template for the resume report) + the TOOL NOTE (verify against BYTES, never a summariser's prose; the sha256 read-back discipline kept) - verbatim in specs/architect_specs/assessments/R3.5c-tail2.md.
R3.5d (relayed 2026-12-12): R3.5b ACCEPTED in full (B25 the round's best finding - the still-live un-updated IRD schedule resolves the 10%/7.5% mirror class at mechanism level; A64 primary-anchors the final-tax treatment; RULINGS 5/6/7 correctly applied; A65/A66 tags correct; the cash-dividend-only divergence from the candidate formula correctly flagged; register/conflicts.md/cost_tax_model.md/primary_extracts.md all landed, the sync rule correctly not triggered for non-PRIMARY_CONFIRMED rows) + RULING 10 cash-dividend adjustment CARRY BOTH (build-critical, the SAME CLASS as RULING 2: A70 merodafa cash-dividend-only -> NO adjustment vs the architect candidate form that subtracts cash - the corporate-action adjuster must carry BOTH forms with explicit labels cash_dividend_treatment 'none' | 'subtract', every backtest crossing a cash-dividend ex-date runs BOTH and reports the sensitivity, never silently resolve to one form; recorded in cost_tax_model.md open items + the RESEARCH_LOCK open-items list) + RULING 11 ledger sanitise-don't-loop (the five CSV-escape collapses = deterministic channel behaviour on composed rows; at ledger generation every double-quote in the summary field replaced by a single-quote BEFORE emission, documented in the ledger header; ONE regeneration at the mandatory refresh, every row validated as 5 fields and every SHA resolved, push once, stop-and-report if damage persists) + the second R3.5c spec - THE REFERENCE-LAYER BLOCKER (TARGET: NEPSE's official price-adjustment formula for bonus/rights/cash-dividend events and the ex-date rule, A.10/A31/RESEARCH_LOCK row 13 = UNKNOWN, the Gate 002 reference-layer blocker; cheap leads in order: the A67 bylaw searched in full for price-adjustment/ex-date/book-closure/reference-price provisions, the A62/A63 texts for record-date mechanics, the A59 directive points 11/19 for adjustment references, sebon.gov.np guidelines/compiled-laws listings, nepalstock.com public pages, the A58 fourth-amendment consolidated text; evidence rule unchanged with the OCR rule; honest outcome pre-authorized: UNKNOWN with attempt evidence + the RULING 8 Gate 002 empirical-determination plan = a PASS, A70/A71 stay SECONDARY_VERIFIED practice evidence; both cash-dividend candidate forms recorded per RULING 10) - recorded in specs/architect_specs/assessments/R3.5d.md (the architect's directive names R3.5c.md; that path carries the 2026-12-11 block per the append-only assessments convention, disclosed). DISCLOSED STANDING DEVIATION in that file's verbatim block: the RULING 11 header-documentation line carries ONE extra double-quote character immediately before the closing parenthesis (five corrective attempts all reproduced the same insertion - a deterministic generation trap on that quote-dense composed token, the exact channel class RULING 11 eliminates for the ledger by generation-time sanitisation; a verbatim block cannot be sanitised, so the one-token deviation stands disclosed at de4a1202 for the Architect's ruling).
R3.5e (relayed 2026-12-12): R3.5d ACCEPTED (the fourth-amendment 2082 retrieval credited as the biggest research win since A59 - the A58 instrument's text now held via the A76 news-CDN mirror at SOURCE_CONFIRMED, the official-host text PRIMARY_PENDING; the six-lead negative sweep = the pre-authorized honest PASS; the R3.5d.md quote-loop halt at 5/5 correct; RULING 11 DISCHARGED - its 9-damaged-rows premise described the pre-recovery state, the verify-before-acting disclosed) + RULING 12 register manifest (review/gate-000/register_manifest.md: for EACH register file the ordered source_id list and count, generated MECHANICALLY from the CSVs, small, ASCII, published BEFORE any register write and regenerated at EVERY register touch; the measured row-ID lists settle the 29-vs-48 question with bytes, not prose) + RULING 13 Blocker #7 remedy BINDING (the four-file split: source_register_part2.csv -> A38-A66 (29 rows, ~52KB); NEW source_register_part4.csv -> A67-A76 + B24-B33 (20 rows, ~38KB); publish part4 COMPLETE FIRST then trim part2, NEVER the reverse; every row must exist in exactly one file on main at every instant; both files follow the #-preamble convention with the four-file split and true counts; totals 60 + 29 + 20 + 51 = 160; every citation - verified_facts, data_source_inventory, RESEARCH_LOCK, PROJECT_STATE, primary_extracts preamble, all register preambles - count-synced in one mechanical pass; the deliberate prefix push at 4b0944e superseded by the remedy, no penalty) + RULING 14 A76 session bands (register A76 SOURCE_CONFIRMED, the news-CDN mirror of the official NEPSE scan, the A65 reproduction class, OCR-flagged, chalani 1637 / Baisakh 4 2083 / effective Baisakh 7 2083, Himalayan-Times corroboration; BINDING: opening 5% / continuous 3% does NOT replace the +/-15% daily band - LEADING HYPOTHESIS: +/-15% is the DAILY cap from previous close, 5%/3% are ORDER-ENTRY ranges, both coexist; RESEARCH_LOCK row 2 kept as recorded; the session-band structure added as a NEW build-critical open item stating the composition question explicitly - how the entry ranges compose with the daily cap and what that means for intraday fill simulation; Gate 002 resolves it empirically from intraday data; a 3% continuous entry band materially constrains fills, conflating it with the daily cap breaks the backtester; also recorded: rule 12(6) NOT amended by the fourth amendment, the adjustment authority unchanged - a real negative finding) + the eight-step remaining sequence (1 manifest + measured row-ID lists, 2 part4 COMPLETE publish FIRST, 3 part2 trimmed publish SECOND, 4 count-sync 159->160 + manifest regeneration, 5 RULING 10 records in cost_tax_model + RESEARCH_LOCK + verified_facts A.10 UNKNOWN outcome + RULING 8 empirical plan, 6 primary_extracts regeneration if any PRIMARY_CONFIRMED row changed, 7 vlog entry #19 with the cap split under the same publish-new-first rule, 8 PROJECT_STATE + Stonk mirror; push after each, prepare locally and STOP if the plugin drops; English only, mandatory template, no Gate 001, no engine code) - verbatim in specs/architect_specs/assessments/R3.5e.md.