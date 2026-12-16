# Architect assessment — AUDIT-CI: the audit-tooling CI round (relayed by USER 2026-12-16)

The architect's AUDIT-CI block. RULING 21 was VERIFIED by the architect at 3f6e6ace
(all five stale surfaces synced, the two sweep-caught beyond the enumeration
credited; the durable rule worked on first application) — with the note that the
main tree read had served the PRE-RULING-21 state: explicit-SHA reads only. This
round builds the audit CI over the Docs research artefacts. GATE LEGALITY per the
block: tests over Docs CSV/markdown are AUDIT TOOLING — no Stonk src/ code, no
market logic, no data pipeline, no network ingestion; do-not-build items 1/4/7/8
untouched; Docs CI validates research artefacts while Stonk CI (Gate 001)
validates the engine skeleton — different repos. TOOLCHAIN: Python 3.11 + pytest,
NOT Vitest.

Verdict: execute the FIRST ACTION (this file + ONE ASSESSMENT_INDEX.md line + an
AUDIT-CI section in CHECKLIST.md; GATE-000-R3.md FROZEN), then items 1-4 in order,
one push per item, the workflow push LAST and ISOLATED (a 403/404 on it is the
token's workflow scope — stop that item and report; items 1-3 must already be
landed); then vlog #23 + the ledger refresh per the snapshot convention +
PROJECT_STATE + the Stonk mirror + the CHECKLIST ticks; artefact_lock.json
regenerated in the SAME commit as any file it covers; the ledger 31-line header
slim deferred to a later round; corrective cap 2 then disclose and stop;
whitespace disclose-only; no history rewrite; do NOT tick Gate 000 closed — the
architect reviews after this round. English only. Mandatory template. No Gate 001.
No engine code.

## Verbatim block (as relayed by USER)

ARCHITECT: AUDIT-CI round. RULING 21 VERIFIED by me at 3f6e6ace (truncated:false):
RULING-21.md 229cdf75/5269, index 885d50a3/30070, lock 66632c36/42074, GATE frozen
5c5a8228/59958, registers+CHECKLIST unchanged. All five stale surfaces synced
INCLUDING the two you sweep-caught beyond my enumeration; 'awaited' correctly kept
as true present tense. The durable rule worked on first application. Credit.
NOTE: the main tree read served the PRE-RULING-21 state — stale again. Explicit SHA
only.

GATE LEGALITY (state in the assessment): tests over Docs CSV/markdown are AUDIT
TOOLING — no Stonk src/ code, no market logic, no data pipeline, no network
ingestion. Do-not-build items 1/4/7/8 untouched. Docs CI validates research
artefacts; Stonk CI (Gate 001) validates the engine skeleton. Different repos.
TOOLCHAIN: Python 3.11 + pytest. NOT Vitest (TypeScript tool; this project is Python).

FIRST ACTION: commit this block VERBATIM to
specs/architect_specs/assessments/AUDIT-CI.md + ONE line to ASSESSMENT_INDEX.md.
GATE-000-R3.md FROZEN. Add an AUDIT-CI section to CHECKLIST.md.

## ORDER (one push per item; the workflow push is LAST and ISOLATED)
1. review/gate-000/artefact_lock.json — path -> sha256 for: all 6 register CSVs,
   both commit_ledger parts, register_manifest.md, primary_extracts.md,
   CHECKLIST.md, ASSESSMENT_INDEX.md, RESEARCH_LOCK.md, PROJECT_STATE.md.
   GENERATED mechanically from the landed bytes at the current head. Small file.
   THIS IS THE HIGHEST-VALUE ITEM: it automates the read-back that has consumed
   most of this project. Every drift class we have hit — va/ba, NEPAL->NEPSE,
   dropped quotes, dropped rows, truncation, duplicated lines, the doubled paren —
   becomes a CI failure instead of a manual diff.
2. Docs/tests/test_artefacts.py — pytest, stdlib + pytest only, NO network:
   PER REGISTER FILE: strict parse (skip #-preamble, one 11-col header, every row
     exactly 11 fields, zero malformed); preamble declared count == measured;
     source_id unique + expected series range; no empty required field;
     source_url non-empty; status in the 9-value taxonomy;
     NPT INVARIANT instant(accessed_at_npt) == instant(accessed_at_utc) for EVERY
     row (the R3.4b3 repair — 76 rows were wrong; lock it against regression);
     PRIMARY_CONFIRMED rows have official* source_type + non-N/A exact_quote.
   CROSS-FILE: unique IDs across all files, zero duplicates, counts == manifest.
   CROSS-SURFACE: every register count declared in verified_facts / RESEARCH_LOCK /
     PROJECT_STATE / data_source_inventory / all preambles == measured;
     primary_extracts section set == the PRIMARY_CONFIRMED regulatory row set and
     each extract quote byte-identical to its register row; CHECKLIST tick states
     consistent with PROJECT_STATE's claims.
   LEDGER: every row exactly 5 fields; no duplicate labels; every SHA 12-hex.
   LOCK: every artefact_lock entry == the file's recomputed sha256.
   DESIGN RULES (binding):
   - DO NOT hardcode 198 or 18. Derive from the CSVs; assert AGREEMENT between
     surfaces. A fixed number breaks on every future register addition.
   - HONEST CAVEAT to record in the test docstring: manifest and CSVs are produced
     by the same generator, so manifest-agreement alone is partly tautological.
     The LOCK HASH is the independent guard; agreement catches partial pushes.
   - Split into a second test file if the payload approaches the ~52KB cap.
3. Docs/tests/README.md — how to run (pytest -q), what each invariant protects,
   the incident class it came from. Small.
4. LAST, ISOLATED: .github/workflows/audit.yml — on push + pull_request,
   ubuntu-latest, actions/checkout, actions/setup-python 3.11, pip install pytest,
   pytest -q. REPORT-ONLY (non-blocking) for now. NO network in the test run.
   IF THIS PUSH RETURNS 403/404: that is the token's `workflow` scope, NOT your
   error. STOP that item, report it, and I will give the USER the YAML to add via
   the GitHub UI. Items 1-3 must already be landed so the round is not lost.

## THEN
Vlog #23 (this round + the stale-main incident + the tautology caveat). Ledger
refresh per the snapshot convention. PROJECT_STATE + Stonk mirror. CHECKLIST ticks.
Regenerate artefact_lock.json in the SAME commit as any file it covers changes.

DEFERRED, do NOT do now: the ledger 31-line header slim. Separate concern, noted
for a later round. Scope discipline.

Constraints unchanged: no prefix on a live path; one push per file; baseline-
derived; programmatic extraction for Devanagari/quotes/URLs/SHAs; corrective cap 2
then disclose and stop; whitespace disclose-only; no history rewrite. Do NOT tick
Gate 000 closed — I review after this round. English only. Mandatory template.
No Gate 001. No engine code.

REPORT: the lock entry count, the test count, per-invariant pass/fail on the
current repo state, and whether the workflow push succeeded or was scope-blocked.
