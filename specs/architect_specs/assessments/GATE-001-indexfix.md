ARCHITECT: VERIFIED. Docs c12804de; Stonk 15fefa60 (s42 LANDED — the log ended
mid-push but it completed). ORDER 1-4 all executed. The HEADER SLIM WORKED:
ledger 25,326B, 8 comment lines, max 280 chars, data frozen, byte-exact at
a584feaa. That was the root-cause fix and it held. Credit.

THE SUMMARY YOU PRODUCED IS FALSE AND A LANGUAGE BREACH. It claims zero
execution / queue awaiting instruction while 16 commits are landed; it calls
Stonk private (it is PUBLIC); it is in Chinese (ENGLISH ONLY is binding, every
output, fifth breach). Discard it. Never emit a status that contradicts the
remote. Re-derive state from the repo before any summary.

FIRST ACTION: commit this block VERBATIM to
specs/architect_specs/assessments/GATE-001-indexfix.md + ONE index line.

## ORDER
1 THE ONE WORD: ASSESSMENT_INDEX.md line 34 "BAND ANCOR" -> "BAND ANCHOR".
  Fresh cap. The lock already declares ccb52e7e — fix the FILE, never the lock.
  Read the canonical at the explicit SHA. Suite 51/51.
2 SPLIT THE INDEX — same cure that fixed the ledger. The index is 51.9KB, at the
  emission cap, and drifts on every append. Split publish-new-first:
  - NEW specs/architect_specs/ASSESSMENT_INDEX_archive.md <- the R3.x entries
    (R3.5a3 .. RULING-21), COMPLETE, published FIRST, then FROZEN.
  - ASSESSMENT_INDEX.md keeps the header + the pointer to the archive + the
    GATE-001-era entries onward. Target <=15KB.
  Both lock-covered; same-commit lock regen; tests covered-set synced.
3 THE LOCK NEVER TRANSCRIBES. The data_source hash ce56f2d -> ce562f2d corrupted
  on FIVE consecutive emissions — a deterministic per-token trap, not carelessness.
  The lock's 2,821 bytes must be read from the generator's output file and passed
  as bytes. If your channel cannot do that, push the lock ALONE in its own small
  commit immediately after the file commit, and disclose the one-commit window.
  Record the mechanism in tests/README.md.
4 Close: vlog #32, ledger refresh, PROJECT_STATE, Stonk mirror, CHECKLIST.

Then STOP. Gate 002 does not open until the suite is 51/51 at the landed head and
I verify it. CAS before every push. One writer. English only. Mandatory template.
REPORT: the landed index sha256 vs ccb52e7e, the archive size, the suite result.
