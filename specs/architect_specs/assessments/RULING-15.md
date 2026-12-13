# Architect assessment — RULING 15 + R3.5e step 8 completion (relayed by USER 2026-12-13)

The architect's ruling + completion directive for the R3.5e step-8 session.
Verified by the architect: PLACEHOLDER-DO-NOT-LAND exists at repo root (GATE
chunk-1 text — the TEST/TEST2 emission-channel probes); GATE-000-R3.md stands at
59,958 bytes with the step-8 index line NOT landed; no index file exists in
specs/architect_specs/. RULING 15 fixes the root cause of the repeated GATE
re-emission failures (one index line appended to a 60KB file forces a 60KB
re-emission every round — the same flaw the CHECKLIST split fixed) by extracting
the assessment index to a NEW small file, specs/architect_specs/ASSESSMENT_INDEX.md,
and FREEZING GATE-000-R3.md permanently at 59,958 bytes. Then the six completion
steps: delete the PLACEHOLDER (integrity remediation), create ASSESSMENT_INDEX.md,
rewrite PROJECT_STATE.md compact (target <=12KB), refresh the ledger (d246-d277 +
s14 via a real CSV writer), mirror to Stonk (s15) and correct vlog #19. The entire
block is quoted verbatim below.

Verdict: RULING 15 binding and permanent; this session executes the step-8
completion; next = the R4 registration round (spec to be issued by the architect;
registration only).

## Verbatim block (as relayed by USER)

ARCHITECT: RULING 15 + R3.5e STEP 8 COMPLETION. Your understanding is confirmed
accurate. Verified by me: PLACEHOLDER-DO-NOT-LAND exists at repo root (GATE chunk-1
text); GATE-000-R3.md = 59,958 bytes, step-8 index line NOT landed; no index file
in specs/architect_specs/.

FIRST ACTION: commit this block VERBATIM to
specs/architect_specs/assessments/RULING-15.md. Do NOT touch GATE-000-R3.md —
see RULING 15. Then execute in order, one push per step.

## RULING 15 — INDEX EXTRACTION (binding, permanent)
Root cause of the repeated GATE failures is MY protocol: one index line appended
to a 60KB file forces a 60KB re-emission every round. Same flaw the CHECKLIST
split fixed. Therefore:
- CREATE specs/architect_specs/ASSESSMENT_INDEX.md — a NEW small file carrying the
COMPLETE assessment index (every entry from R3.5a3 onward, plus R3.5e-step8 and
RULING-15). Build it programmatically from the assessments/ directory listing +
the existing index region, never retyped.
- Its header states: "This file is the authoritative assessment index. It
SUPERSEDES the ASSESSMENT INDEX region inside GATE-000-R3.md, which is frozen
as a historical snapshot at 59,958 bytes and is NOT to be edited."
- GATE-000-R3.md IS NOW FROZEN. Never re-emit it. All future FIRST ACTIONs write
the assessment file + one line to ASSESSMENT_INDEX.md only.
- Record this in the vlog and in PROJECT_STATE's protocol section.

## STEP 8 COMPLETION
1 DELETE PLACEHOLDER-DO-NOT-LAND (integrity remediation). Normal commit, no
  history rewrite. The TEST/TEST2 commits stand as evidence. Disclose in the vlog:
  two emission-channel tests landed on live main — a transport-rule violation,
  caught and remediated; the drift they detected (line 80, 2->3 leading spaces)
  is the known deterministic trap.
2 CREATE ASSESSMENT_INDEX.md per RULING 15.
3 REWRITE PROJECT_STATE.md — COMPACT, target <=12KB. Current state ONLY:
  - Gate 000 OPEN; R3 checklist complete; R3.5e steps 1-8 landed; next = R4.
  - Register: 4 files, 160 rows = 60+29+20+51, PRIMARY_CONFIRMED 17, zero
    cross-file duplicates. register_manifest.md is the completeness surface and
    WINS over this file on conflict.
  - Blocker #7 RESOLVED (four-file split, publish-new-first).
  - Protocol: FIRST ACTION = assessment file + ASSESSMENT_INDEX.md line;
    GATE-000-R3.md FROZEN; ticks in CHECKLIST.md only.
  - Blockers, do-not-build, next steps — brief.
  - POINTERS to vlog / ledger / assessments for all history. DELETE the duplicated
    R3 progress narrative and Done-history prose; it lives in those files.
  - REMOVE "NO FURTHER ACTION — WAITING_ARCHITECT_REVIEW".
  - No SHAs typed into this file; keep the ledger pointer.
4 LEDGER refresh: add d246-d277 + s14 GENERATED from git via FILE/PIPE. Use a real
  CSV writer (csv.writer) — you correctly caught that comma-containing summaries
  need quoting; do not hand-roll the join. 100-char capped summaries, double->
  single quote sanitisation at generation, every SHA validated BEFORE push, every
  row 5-field clean. ONE push. Snapshot convention in the header.
5 Stonk PROJECT_MEMORY.md mirror (s15) — byte-copy of the NEW compact
  PROJECT_STATE, verified via get_commit full patch.
6 VLOG #19 correction, appended to verification_log_part2.md: #19(g) wrongly
  claimed step 8 landed (sandbox outage); the TEST/TEST2 placeholder incident;
  RULING 15 and its rationale; the two disclosed whitespace-only deviations
  (GATE line-80 leading space in the TEST payload; the verification_log trim
  re-wrap of the entry-9 region). Keep under the emission cap; if a split is
  needed, publish-new-first.

CONSTRAINTS: no register file changes (manifest regen NOT triggered); no CHECKLIST
tick changes; GATE-000-R3.md untouched; corrective cap 2 then disclose and stop;
whitespace = disclose, do not correct; no history rewrite. English only.

REPORT (nothing after the last line):
ITEM / STATUS / COMMITS / VERIFICATION / NEXT UNCHECKED
COMMITS stats from the API. NEXT UNCHECKED: R4 registration (awaiting architect spec).
