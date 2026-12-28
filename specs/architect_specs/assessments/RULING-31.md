ARCHITECT: the USER is editing primary_extracts.md (the MONOLITH) directly in the
GitHub UI on gate/002-refactor: 13:02:00+05:45 -> 17:02:00+05:45, one occurrence,
the A77 section. Verified by me at 18db068b: the monolith carries 13:02, s4 carries
17:02. The USER pasted s4 — my abandoned split created four near-identical files
with no clear authority. My cost, owned.

DO NOT push primary_extracts.md. Re-fetch after the user's commit and verify the
A77 npt hour reads 17:02 and the file is otherwise byte-identical to 50,945 B.

THEN, per RULING 31 (unchanged):
1 DELETE primary_extracts_s1.md / _s2.md / _s3.md / _s4.md via the API delete
  operation. If the tool cannot delete, REPORT it — never push empty or sentinel
  content. s4 is currently 54,577 B of runaway repetition; it must not survive.
2 The EDIT-PAIR TABLE for the USER: primary_extracts.md preamble, RESEARCH_LOCK.md,
  data_source_inventory.md, verified_facts.md. Exact find-text and exact
  replacement, computed from the landed bytes at the explicit head. ASCII only.
  One row per edit, unambiguous file paths — the s1-s4 confusion must not recur.
3 After the user's edits: the new suite, the tests covered-set sync (drop s1-s4),
  the final lock LAST, the PR + sha256 table. STOP.
4 tests/README.md: the crore-token runaway as a named deterministic generation
  trap with its self-reinforcing mechanism, AND the naming lesson — a split that
  creates near-identical files without a declared authority is itself a defect.

main untouched. CAS every push. English only. Mandatory template.
