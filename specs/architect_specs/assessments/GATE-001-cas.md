ARCHITECT: VERIFIED AT 88019e38. NOTHING TO REVERT. Proof: the tree at 88019e38 is
d567a1627f75929295a0aba189a01090fd91eef8bf87a6bb4843f00bc16a1351 — IDENTICAL to
7174bc82's tree. Agent 2's restoration returned the repo byte-for-byte to Agent 1's
verified state. Ledger part2 19,468B canonical; CHECKLIST blob c9e4514c with all
sections intact and [x] Close; skeleton_extracts.md 29,253B present. The collision
was real, was caught, and is closed. Both agents' reports were accurate.

ROOT CAUSE — CONCURRENCY, NOT EMISSION. Two chats built against the same baseline;
the second overwrote the first. THE ARTEFACT LOCK CANNOT PREVENT THIS: it verifies
self-consistency, not correctness-of-intent. At bd634d76 the clobbering push updated
the lock to match its own stale bytes — internally consistent, factually wrong.
Record this limit explicitly in tests/README.md and the vlog.

## BINDING — SINGLE-WRITER + PRE-PUSH CAS
1. ONE writer at a time. If another session may hold write intent, STOP and report.
2. Immediately BEFORE every push: re-fetch head. If head != the baseline you built
   against, DO NOT PUSH — rebuild from the new head. Report the abort.
3. Never rebuild a payload from a summary. Read the baseline bytes at the current
   explicit head, every time.

FIRST ACTION: commit this block VERBATIM to
specs/architect_specs/assessments/GATE-001-cas.md + ONE index line. GATE frozen.

## ORDER (small, one push each)
1 skeleton_extracts.md: the "22 files" / "22/22 files verified" literals are
  HARDCODED and wrong — the branch carries 21. Derive the count from the table.
  Rebuild programmatically, lock+test sync same commit.
2 tests/README.md + vlog #27: the concurrency limit above, the CAS rule, the
  proven report-only masking case (98ca5daf run green with 49/50 inside).
3 Ledger refresh: rows after s24 (7174bc82, 98ca5daf, 88019e38, s25 34764434) plus
  this round, per the snapshot convention.
4 Close: PROJECT_STATE, Stonk mirror, RESEARCH_LOCK RULING-21 sweep, CHECKLIST.

Do NOT tick Item 4 or 5 — they are the USER's workflow pushes. Do NOT merge.
Do NOT push Stonk main. English only. Mandatory template.
REPORT: the head you built against, the head at push time, and the derived file count.
