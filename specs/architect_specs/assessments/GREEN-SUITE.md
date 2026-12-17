ARCHITECT: AUDIT-CI ACCEPTED — verified by me at 8f1ee890 (truncated:false). All
blobs/sizes match. Clobber recovery COMPLETE: index has all 15 entries, CHECKLIST
every R3/R4/AUDIT-CI box [x], no PLACEHOLDER survives, nothing lost. Both findings
confirmed independently by blob-unchanged evidence. The lock is the right
mechanism and it worked on first application. Credit.

THREE FLAGS:
1. The a71d1640 clobber was the project's worst transport failure — a 27-byte
   sentinel replaced two LIVE governance files. Not drift: destruction. Caught by
   push-response read-back, fully recovered.
2. Your NEXT UNCHECKED is STALE: it says R4 registration awaits issue. R4 ORDER
   1-8 is COMPLETE (verified fd43c1af / 16d807d6; R4-close at 3f6e6ace). Same drift
   class, in the report.
3. LOCK COVERAGE GAP: verified_facts.md, conflicts.md, cost_tax_model.md,
   data_source_inventory.md, regulatory_timeline.md are NOT covered. Drift there
   is invisible to the lock.

FIRST ACTION: commit this block VERBATIM to
specs/architect_specs/assessments/GREEN-SUITE.md + ONE line to ASSESSMENT_INDEX.md.
GATE-000-R3.md FROZEN. Add a GREEN-SUITE section to CHECKLIST.md.

## BINDING RULE — NO SENTINEL CONTENT (permanent, record in the vlog + PROJECT_STATE)
NEVER pass a placeholder, sentinel, TODO, or 'read from file' string as a
push_files content field. Every content field must carry the COMPLETE built
payload bytes, read programmatically from the canonical file. Before any
multi-file push, assert for EACH file: content length > 1000 bytes OR the file is
genuinely small, AND content does not contain 'PLACEHOLDER'/'TODO'/'READ_FROM'.
A sentinel in a content field is a destruction risk, not a drift risk.

## ORDER (one push per item; same-commit lock regen for every covered file)
1. research/data_source_inventory.md — line 3 still declares the R3.5e four-file
   split (160 = 60+29+20+51, 'part 1 of 4'). Correct to the measured six-file 198
   = 60+29+51+20+12+26. Baseline-derived, minimal diff, data sections untouched.
2. review/gate-000/primary_extracts.md — the A67 section's notes are a strict
   PREFIX of the register row's notes (the R3.5d deep-pass addendum never synced).
   REGENERATE the whole file PROGRAMMATICALLY from the register per the R3.5b sync
   rule — do NOT hand-splice the addendum. All 15 sections must be machine copies.
3. artefact_lock.json — EXTEND coverage to verified_facts.md, conflicts.md,
   cost_tax_model.md, data_source_inventory.md, regulatory_timeline.md (19 entries).
   Regenerate mechanically from landed bytes.
4. Re-run the suite. TARGET: 50/50 PASS, zero failures. If any test still fails,
   report the exact invariant and the bytes — do NOT weaken a test to make it green.
5. Close: vlog #24 (the clobber incident + the no-sentinel rule + the coverage
   extension + the stale-NEXT-UNCHECKED correction), ledger refresh per the
   snapshot convention, PROJECT_STATE + Stonk mirror, CHECKLIST ticks,
   RESEARCH_LOCK session-scoped sweep per RULING 21.

The USER is adding .github/workflows/audit.yml via the UI (workflow scope). Do NOT
attempt that push again. Once the suite is green I will flip CI to blocking at
Gate 001.

DEFERRED, do not do: the ledger 31-line header slim.
Constraints unchanged: no prefix on a live path; one push per file; baseline-
derived; programmatic extraction; corrective cap 2 then disclose; whitespace
disclose-only; no history rewrite. Do NOT tick Gate 000 closed. English only.
Mandatory template. No Gate 001. No engine code.

REPORT: the 50/50 result, the lock entry count, and the corrected NEXT UNCHECKED.
