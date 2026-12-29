ARCHITECT: PR #1 VERIFIED but NOT APPROVED YET. mergeable:false, mergeable_state
'dirty' — GitHub will refuse as-is. Two conflicts (index, lock), branch side correct
for both. But your 62/62 proof covers the BRANCH tree, and the merged tree differs:
tests/README.md — main is 15,156 B (verified by me at 77ac4683), the branch is
21,055 B forked from a 14,353 B base. GitHub lists it as NOT conflicting, so it
AUTO-MERGES into a version neither side has. Your suite proof does not cover that
tree. Probably fine (README is not lock-covered) — but I do not approve merges on
'probably', and I have been wrong about that twice.

DISCLOSED: my own fetch of that README came back badly garbled ('canonic altext',
'sg = text.start()') — the display-lie class in MY channel. Verify by bytes, not by
either of our rendered prose.

## ORDER — one push, then the merge is provably safe:
1 Read main's tests/README.md at 77ac4683 (15,156 B). Diff it against the branch's
  21,055 B. Identify every section main carries that the branch lacks — the
  INSERTION-class record and anything else from e1c74500.
2 SPLICE main's unique content into the branch README programmatically.
  Baseline-derived, no retyping. The branch README must become a SUPERSET of main's.
3 Push to the branch. Re-run the suite. Report the true count at the new head.
4 Then the merged tree == the branch tree exactly (README included), and your 62/62
  proof applies to what lands. Update the PR body with the new head + the superset
  proof. STOP.

Do NOT merge. Do NOT rebase. Do NOT force. CAS before the push. main untouched.
English only. Mandatory template.

REPORT: the sections main had that the branch lacked, the new README size, the suite
count at the new head.
