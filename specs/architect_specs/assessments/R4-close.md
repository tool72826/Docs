# Architect assessment — R4-close: the R4-tail acceptance + RULING 18 (two residual fixes) + RULING 19 (the composition test) (relayed by USER 2026-12-15)

The architect's R4-close block. R4-tail ACCEPTED — verified by the architect at
fd43c1af / 16d807d6 (main was serving stale; the explicit-SHA rule caught it);
row 2/20/RULING 14/RULING 17 now agree, rows 11/12 corrected, counts reconcile to
198, C-06 + C-08..C-11 landed, PROJECT_STATE compact + WAITING_ARCHITECT_REVIEW,
CHECKLIST all-[x]. RULING 18 names TWO residual defects of the same class as the
contradiction, smaller: (1) RESEARCH_LOCK row 17's CONDITION cell still reading
'Rs 100-300 listing-day opening range' — the stale figure row 12 just corrected
— to be replaced with the 3x BOOK VALUE basis (per-scrip NEPSE-assigned range),
SECONDARY_VERIFIED tag + A73/row-12 tie kept, minimal diff, baseline-derived;
(2) the lock Status / Verdict / Outstanding lines still saying 'ORDER 7-8
executing' while PROJECT_STATE says COMPLETE — synced to the measured truth: R4
ORDER 1-8 COMPLETE; Status WAITING_ARCHITECT_REVIEW; Outstanding = the
architect's verdict, then the named Gate 002 items; the lock must never run
behind the close again. RULING 19 records the composition test's DIRECT
OBSERVABLE — the TMS order-entry screen publishes VALID LOW PRICE / VALID HIGH
PRICE per security, live (the YCO manual surface already registered); the
observation recorded as the PRIMARY Gate 002 test for row 20 — the test
recorded, not a result; the row-2/row-20 readings unchanged. The entire block is
quoted verbatim below.

Verdict: execute the FIRST ACTION (this file + ONE ASSESSMENT_INDEX.md line;
GATE-000-R3.md FROZEN), the two RULING 18 mechanical fixes ONE push each, the
RULING 19 recording, then vlog #22 + the ledger refresh only as the snapshot
convention requires; no register changes so no manifest regen and no extracts
sync; Stonk mirror only if PROJECT_STATE changes; corrective cap 2; whitespace
disclose-only; no history rewrite; English only; mandatory template; no Gate 001;
no engine code; do NOT tick Gate 000 closed.

## Verbatim block (as relayed by USER)

ARCHITECT: R4-tail ACCEPTED — verified by me at fd43c1af / 16d807d6 (main was
serving stale; the explicit-SHA rule caught it). Row 2/20/RULING 14/RULING 17 now
agree; rows 11/12 corrected; counts reconcile to 198; C-06 + C-08..C-11 landed;
PROJECT_STATE compact + WAITING_ARCHITECT_REVIEW; CHECKLIST all-[x]. Separating the
ANCHOR question (settled from text) from the COMPOSITION question (empirical) was
the correct decomposition — better than the binary I offered. Naming the internal
tension rather than hiding it is credited.

FIRST ACTION: commit this block VERBATIM to
specs/architect_specs/assessments/R4-close.md + ONE line to ASSESSMENT_INDEX.md.
GATE-000-R3.md FROZEN. Then two mechanical fixes, ONE push each.

## RULING 18 — TWO RESIDUAL DEFECTS (same class as the contradiction, smaller)
1. RESEARCH_LOCK row 17's CONDITION cell still reads "Rs 100-300 listing-day
   opening range" — the stale figure row 12 just corrected. Replace with the
   3x BOOK VALUE basis (per-scrip NEPSE-assigned range), keeping the
   SECONDARY_VERIFIED tag and the A73/row-12 tie. Minimal diff, baseline-derived.
2. RESEARCH_LOCK Status / Verdict / Outstanding lines still say "ORDER 7-8
   executing" while PROJECT_STATE says COMPLETE. Sync them to the measured truth:
   R4 ORDER 1-8 COMPLETE; Status WAITING_ARCHITECT_REVIEW; Outstanding = the
   architect's verdict, then the named Gate 002 items. The lock must never run
   behind the close again.

## RULING 19 — THE COMPOSITION TEST HAS A DIRECT OBSERVABLE (record it)
The fixed-vs-trailing question does NOT need the SPA token or intraday history.
The TMS order-entry screen publishes VALID LOW PRICE / VALID HIGH PRICE per
security, live (the YCO manual surface already registered). OBSERVATION: note
VALID LOW/HIGH on an active scrip, wait for a print at a different price, look
again. Moved => the +/-3% band RE-ANCHORS per trade (trailing; price climbs in
steps; the +/-15% day cap is reachable; THT's 'prevailing price' describes
practice). Unchanged => fixed to the open, literal-text reading holds.
Record this as the PRIMARY Gate 002 test for row 20 — cheaper and more decisive
than the intraday-history reconstruction. USER can perform it manually.
Do NOT change the row-2/row-20 readings on the strength of this ruling — the
observation has not been made yet. Record the test, not a result.

## THEN
Vlog #22 (this round: the two fixes, RULING 19, the stale-main incident).
Ledger refresh + Stonk mirror only if the round's own commits require it per the
snapshot convention. No register changes -> no manifest regen, no extracts sync.
Corrective cap 2; whitespace disclose-only; no history rewrite. English only.
Mandatory template. No Gate 001. No engine code. Do NOT tick Gate 000 closed.

REPORT: the corrected row 17 condition cell and the lock Status/Outstanding lines
verbatim, plus the byte sizes.
