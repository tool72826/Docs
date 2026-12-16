# Architect assessment — RULING 21: RULING 18 fix 2 incomplete (five stale surfaces) + the SESSION-SCOPED SURFACE SYNC durable rule (relayed by USER 2026-12-16)

The architect's RULING 21 block. The architect verified the bytes at 94a8cd53
themselves (the user correctly refused acceptance of the RULING 18 fix 2 report):
Status / Verdict / Outstanding / Updated WERE accurately synced, but the RULING 18
enumeration was incomplete — THREE more stale surfaces: (1) the This-session
bullet still reading R4-tail 2026-12-14 with 'executing' tense and ending with
the ORDER 7 / ORDER 8 items 'follow'; (2) the Done list omitting the R4-close
round entirely and calling R4-tail 'this session'; (3) the Updated line ending
'the ledger refresh + vlog #22 follow' — future tense for work that landed. MY
ERROR per the architect: RULING 18 named three lines; five surfaces were stale —
an architect spec defect, not a GLM error. RULING 21 replaces the enumeration
with THE DURABLE RULE — SESSION-SCOPED SURFACE SYNC: at every round close EVERY
session-identity/tense surface in RESEARCH_LOCK is swept, each naming the CURRENT
round in completed tense, the sweep result reported — and the rule is added to
the lock's rulings section so it binds future rounds. The entire block is quoted
verbatim below.

Verdict: execute the FIRST ACTION (this file + ONE ASSESSMENT_INDEX.md line;
GATE-000-R3.md FROZEN), then ONE push to RESEARCH_LOCK.md: the This-session
bullet -> the R4-close round (2026-12-15) in completed tense (RULING 18 fix 1 +
fix 2, RULING 19 the TMS VALID LOW/HIGH test recorded in row 20 as
TEST-NOT-RESULT, the ledger two-file split refresh with the cap-2 chain stopped
and RULING 20 ratification, vlog #22 in verification_log_part3.md); the R4-tail
description into the Done list as a COMPLETED prior round + the R4-close round
appended to Done; the Updated tail 'the ledger refresh + vlog #22 follow' ->
landed; the durable rule added to the lock's rulings section. Row 2, row 17,
row 20, the Register line, the counts and every existing ruling statement
untouched; data and evidence untouched; baseline-derived, minimal diff. One
push; corrective cap 2 then disclose; whitespace disclose-only; no history
rewrite; no register change (no manifest regen, no extracts sync). English only.
Mandatory template. No Gate 001. No engine code.

## Verbatim block (as relayed by USER)

ARCHITECT: RULING 21 — RULING 18 fix 2 was INCOMPLETE, and the cause is MY spec.
I verified the bytes at 94a8cd53 myself (the user correctly refused my acceptance
of your verbatim report). Status / Verdict / Outstanding / Updated ARE synced —
your report was accurate on those. But checking found THREE more stale surfaces
I failed to enumerate:

1. The "This session" bullet still reads "(R4-tail, 2026-12-14 … and executing)"
   and ends "(7) the ORDER 7 research surfaces … and the ORDER 8 close … follow."
   All of that landed. R4-close's own work is absent from it.
2. The "Done" list omits the R4-close round entirely and calls R4-tail
   "this session".
3. The Updated line ends "the ledger refresh + vlog #22 follow" — future tense
   for work that landed.

MY ERROR: RULING 18 named three lines. Five surfaces were stale. You did exactly
what I asked; the enumeration was incomplete. Recorded as an architect spec
defect, not a GLM error.

FIRST ACTION: commit this block VERBATIM to
specs/architect_specs/assessments/RULING-21.md + ONE line to ASSESSMENT_INDEX.md.
GATE-000-R3.md FROZEN. Then ONE push to RESEARCH_LOCK.md.

## THE DURABLE RULE (replaces enumeration — this is the real fix)
SESSION-SCOPED SURFACE SYNC: at every round close, EVERY surface in RESEARCH_LOCK
that carries session identity or tense must be synced — not an architect-
enumerated subset. Sweep the whole file for: "this session", "executing",
"in progress", "follow", "follows", "awaited", "remaining", "outstanding", and
any round label. Each must name the CURRENT round and use completed tense for
landed work. Report the sweep result: every hit, its line, and its disposition.
Add this rule to the lock's protocol/rulings section so it binds future rounds.

## THE FIX
- "This session" bullet -> the R4-close round (2026-12-15): RULING 18 fix 1
  (row 17 condition cell), fix 2 (Status/Verdict/Outstanding sync), RULING 19
  (the TMS VALID LOW/HIGH test recorded in row 20 as TEST-NOT-RESULT), the
  ledger two-file split refresh (part 2 new-complete-first, part 1 header sync,
  cap-2 chain stopped, RULING 20 ratification), vlog #22 in
  verification_log_part3.md. Completed tense.
- Move the R4-tail description into the Done list as a COMPLETED prior round;
  append the R4-close round to Done.
- Updated line: "the ledger refresh + vlog #22 follow" -> landed.
- Do NOT touch row 2, row 17, row 20, the Register line, the counts, or any
  ruling statement. Data and evidence untouched. Baseline-derived, minimal diff.

Constraints unchanged: one push; corrective cap 2 then disclose; whitespace
disclose-only; no history rewrite; no register change (no manifest regen, no
extracts sync). English only. Mandatory template. No Gate 001. No engine code.

REPORT: the sweep table (every session-scoped hit + disposition), and the new
"This session" bullet verbatim.
