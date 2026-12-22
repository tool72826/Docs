ARCHITECT: RULING 25. Verified at 11f871a3 — every size in your report matches the
tree. Report accurate; the source-proof + per-head simulation + hold was right.

REJECTED: the 8-red-head window. During a red window a real regression is
indistinguishable from expected refactor noise — the guard goes blind when it is
most needed. That is the one thing it exists to prevent.

THE MISS, MINE AND YOURS: you tested two generations. There is a third —
a TRANSITION test: (declares AND matches) OR (no declaration AND pointer present).
Wrong number fails both branches. No clause + no pointer fails both. Every DEFECT
still fails; only the FORM is relaxed. That is expand-contract, not weakening. My
"no weakening" guardrail failed to distinguish relaxing correctness from admitting
a valid form. Owned.

## PATH A — if the USER has local push credentials (ask, do not assume)
Hand over the built canonical payloads for ONE atomic USER commit. No cap, no red,
no splits. Report the file list + per-file sha256 for their verification. STOP.

## PATH B — all-green, no red head anywhere
B1 SPLIT part2 (publish-new-first, RULING-13 form): new file COMPLETE first, then
   trim. Each emission ~26KB + lock — both lock-carrying, both green.
B2 SPLIT primary_extracts likewise (~25KB each). Both files have been lock-incapable
   since R3.5e — a RECURRING defect, not a one-time cost. This ends it.
B3 LAND THE TRANSITION TEST + the guard's positive half (pointer required). Green
   at the current head (all surfaces still declare correctly).
B4 STRIP the restatements, one lock-carrying commit per file/group. Every head green
   under the transition test. Now every file fits with the lock.
B5 TIGHTEN to the strict guard (no declaration permitted). Green — all stripped.
B6 THEN A115 (part6 + manifest + lock ~32KB), then RULING-23 ORDERS 2-6.

Report the B1-B6 sequence with measured sizes BEFORE executing. If any head would
still be red, STOP and report — do not proceed, do not weaken.

Data rows and extract sections BYTE-IDENTICAL throughout. CAS before every push.
One writer. Corrective cap 2. English only. Mandatory template.
REPORT: which path, the sequence, the sizes, and the per-head green proof.
