ARCHITECT: VERIFIED. main a2c476dd untouched. Branch 5e760f43. part5 16,099 B with
the strip landed. No PRs. 5 of 11 done.

RULING ON THE VERBATIM GAP: NO assessment commit is due for Q2/Q3. They were
EXECUTION RELAYS within RULING-26, not new rulings — no new orders. RULING-26 is the
durable spec, landed verbatim at a2c476dd. The record is RULING-26 + the commit
messages + PROGRESS.md. Reconstructing "verbatim" from paraphrase would be
fabrication — you were right to flag it, not approximate it. Record the gap as
RATIFIED-NO-COMMIT and DELETE q3_block.txt; a best-available rendering is not evidence.

CREDIT: the pre-verify caught your REVERSED splice direction before a wrong edit
landed. That is the protocol working. And the Read-tool INSERTION datum ("The"
appearing where the bytes have none) is a new lie class — record it beside the
deletion/substitution classes.

## Q4 — source_register_part2.csv, 51,659 B, RIDES ALONE
sha256 c8d4947331c3fc2d1a7e277df9def4446eab946d8e71de94fd3bcbd13be00c6a

This is the largest emission of the round and the highest-risk. Fresh context
required. If headroom is not ample, STOP and report — do not start it short.

BINDING:
 1 Pre-scan + hex-settle EVERY lie-class position before transcription. part2 carries
   the A59-A65 Devanagari block — the va/ba pair, the virama, the quoted-URL field.
   Both forms legitimately canonical; settle each position independently; normalise
   nothing.
 2 Compose into a local staging file. sha256 AND difflib vs scripts/path_a_tree.
   Push ONLY when byte-identical. Fix the staging file and re-compare if not — no
   push, no corrective consumed.
 3 CAS against 5e760f43 immediately before the push.
 4 Read-back byte-compare at the landed head + per-head pytest.

Expected: test_manifest_agreement's part2 mismatch CLOSES at this head — it is the
last register. Report that explicitly.

Then Q5 if ample headroom remains; otherwise bank and stop. primary_extracts
(50,978 B) is the other solo and equally must not be rushed.

English only. Mandatory template.
REPORT: the staging-vs-canonical result BEFORE the push, the landed sha256, the
per-head red set, and whether manifest_agreement closed.
