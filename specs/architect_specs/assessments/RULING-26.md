ARCHITECT: RULING 26 — BRANCH STAGING + ONE MERGE. The path neither of us saw.
Verified cb11ce2a: main is the ONLY branch. You framed "the API channel" as push-to-
main; it is not. The API pushes to a BRANCH file-by-file, each under cap. One merge
then lands the whole tree atomically. PROVEN in this project: gate/001-skeleton ->
PR #1 -> merge 46215c33. I framed PATH A as user credentials and missed it. Owned.

MY RED-WINDOW OBJECTION WAS ABOUT MAIN. A branch is a staging surface — red there is
expected and bounded; main's guard stays live throughout. That distinction was mine
to state and I did not.
DESIGN COLLISION I OWN: RULING 13 ordered publish-new-first; the cross-file unique-ID
test came later at AUDIT-CI. My later test blocks my earlier pattern ON MAIN. On a
branch it is a non-issue.
CREDIT: you stopped at the gate, proved every head with real pytest, weakened
nothing, handed over a verified final state. Right.

FIRST ACTION: commit this block VERBATIM to
specs/architect_specs/assessments/RULING-26.md + ONE index line (on MAIN, small).

ORDER
1 CREATE branch gate/002-refactor from main at cb11ce2a.
2 PUSH the verified PATH A final state to that branch, file-by-file or in groups
  under the ~52,123 B cap. part2 rides ALONE (51,659 B — it fits solo). CAS against
  the BRANCH head before each push. Branch intermediate heads MAY be red — that is
  what a branch is for; disclose the red sets, do not chase them.
  A BRANCH IS A SCRATCH PATH: the "never a prefix on a live path" rule protects MAIN.
  This is consistent with it, not a violation.
3 The FINAL branch tree must equal your verified PATH A final state: 57/57 green,
  data rows and all 15 extract sections byte-identical. Run the suite on the final
  branch tree and report it.
4 OPEN a PR to main. Report: the branch head SHA, the per-file sha256 list, the
  final-tree suite result, and the PR number. STOP — the merge is MINE to approve
  after I verify the branch's final tree by bytes.
5 On my approval the USER merges. main goes green -> green in one commit.
6 THEN A115 (part6 + manifest + lock, ~33 KB, one main commit), then RULING-23
  ORDERS 2-6, then the close.

NO test weakened. NO red on main. NO user credentials needed. The PATH A payload you
already built and verified IS the branch's target tree — reuse it, do not rebuild.
CAS before every push. One writer. Corrective cap 2. English only. Mandatory template.
REPORT: branch head, per-file sha256s, final-tree suite, PR number.
