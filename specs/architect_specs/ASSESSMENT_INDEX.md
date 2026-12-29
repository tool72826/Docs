# ASSESSMENT INDEX — architect assessments (authoritative)

This file is the authoritative assessment index. It SUPERSEDES the ASSESSMENT
INDEX region inside GATE-000-R3.md, which is frozen as a historical snapshot at
59,958 bytes and is NOT to be edited.

Architect RULING 15 (2026-12-13, binding, permanent — verbatim in
specs/architect_specs/assessments/RULING-15.md): the root cause of the repeated
assessment-index emission drifts was the FULL-INDEX re-emission. The DURABLE RULE:
LIVE-INDEX APPEND-ONLY — every new assessment lands VERBATIM as its own file in
specs/architect_specs/assessments/ and the ONLY index mutation is the ONE new line
appended at the end (the full historical line never re-emitted). ASSESSMENT_INDEX.md
is a LIVE, lock-covered file: the lock regenerated in the SAME commit as any append
where the single-call cap allows (the standing exceptions are the branch rounds,
where the lock regenerates LAST from the final tree per RULING-29). The INDEX itself
is a drift surface like any other: line-1 drift is drift. The archive split at
GATE-001-indexfix: ASSESSMENT_INDEX_archive.md carries the frozen pre-GATE-001-era
rows (R3.5a3 through RULING-21) and is NEVER re-emitted.

Legend: (P) = the assessment triggered a PROJECT_STATE / PROJECT_MEMORY state change
on the Stonk repo (its own mirror convention); each line names its own evidence
surface. Entries carry the relay date, not a landing date.

R3.5a3 (relayed 2026-11-27): the first session-state snapshot — the R3.5a/a2/a3
mechanism-record lines below; the 8d01243a register canonical. Superseded by the
FROZEN archive. In the archive at ASSESSMENT_INDEX_archive.md.
R3.5b (relayed 2026-11-28): the 8-file R3.5b spec - the first R3.5b line at the
GATE-000-R3 index region; the first PROJECT_MEMORY mirror to the Stonk repo. In
the archive at ASSESSMENT_INDEX_archive.md.
R3.5c (relayed 2026-12-02): the three-file split remedy - the register
re-organisation RULING 9; the R3.5c deep-pass state; the s4a/s4b mirror form. In
the archive at ASSESSMENT_INDEX_archive.md.
R3.5c-tail (relayed 2026-12-04): the R3.5c-tail spec - the D/L part-3 relocation
resolved through the block-7 transport failure; the register 155-row state; the
7 deviation fixes; the A31 re-tag; the RULING 9 session record. In the archive at
ASSESSMENT_INDEX_archive.md.
R3.5c-tail2 (relayed 2026-12-06): the 16-hour recovery session - the 49-row
part-2 preamble defect surfaced and repaired; the RULING 10 cash-dividend
carry-both; the RULING 11 ledger sanitise; the A72-A75 insertions; the register
159-row state; the first gate artefacts (verification_log, review_pack,
MANIFEST). In the archive at ASSESSMENT_INDEX_archive.md.
R3.5d (relayed 2026-12-07): the deep-pass spec - the 31-row deep pass across
A62/A63/A64/A67 and the A59 directive points; the RULING 12 manifest (the
mechanical completeness surface); the RULING 13 four-file split; the 160-row
register state. In the archive at ASSESSMENT_INDEX_archive.md.
R3.5e (relayed 2026-12-08): the R3.5e spec - the architect's R3.5d review
(ACCEPTED in full, RULING 11 DISCHARGED) + RULINGS 12/13/14 recorded + the
R3.5e execution round (the count-sync pass + the first verified state). In the
archive at ASSESSMENT_INDEX_archive.md.
R3.5e-step8 (relayed 2026-12-09): the R3.5e step 8 - the second gate artefact
refresh; the register 160-row state confirmed; the A59 exact_quote restoration
(the Devanagari देखता->देखि error class); the A61/A62/A63 correction round
recorded; the 15-file R3.5e verified state. In the archive at
ASSESSMENT_INDEX_archive.md.
R4 (relayed 2026-12-11): the registration round - the R4 registration items
(ORDER 1-8), the A115 reserve, the 198-row six-file register state, the RULING 16
approval of the R4 close. In the archive at ASSESSMENT_INDEX_archive.md.
R4-tail (relayed 2026-12-12): the R4-tail spec - the A76 fourth-amendment
session-bands recording, the 15-primary-extracts regeneration, the RULING 17
band-anchor self-correction, the RULING 18 close-order discipline, the 198-row
state held. In the archive at ASSESSMENT_INDEX_archive.md.
RULING-15 (relayed 2026-12-13): THE ASSESSMENT-INDEX RULE — live-index
append-only, verbatim blocks as their own files, the ONE-line append the only
index mutation; the index a lock-covered drift surface; the archive split rule;
the (P) legend. Superseded by the FROZEN archive. In the archive at
ASSESSMENT_INDEX_archive.md.
RULING-21 (relayed 2026-12-14): THE RESEARCH_LOCK SESSION-CHAIN SPLIT — the
RULING 20 lock-growth assessment; the RESEARCH_LOCK_HISTORY.md append-only home
(lock-covered); the RESEARCH_LOCK.md slim lock retains ONLY the current state
+ the ONE history pointer; the RULING 21 durable rule (every round's session
record lands there). Superseded by the FROZEN archive. In the archive at
ASSESSMENT_INDEX_archive.md.
R4-close (relayed 2026-12-14): the R4 close - the vlog #20 entry; the ledger
refresh (s0-s15 + d1-d307 through d307 + the 6 assessment commits d300-d305);
the PROJECT_STATE update; the Stonk mirror; the RULING 17/18 record; the gate
artefacts refreshed; the 198-row state. In the archive at
ASSESSMENT_INDEX_archive.md.
AUDIT-CI (relayed 2026-12-15): THE AUDIT-CI ROUND — the audit-tooling CI suite
(ORDER 1-4: the artefact lock, tests/test_artefacts.py, tests/README.md, the
USER's blocking audit.yml); the register parse invariants; the two disclosed
findings (the R3.5e four-file-split declaration on data_source_inventory; the
A67 strict-prefix notes gap). In the archive at ASSESSMENT_INDEX_archive.md.
GREEN-SUITE (relayed 2026-12-16): THE GREEN-SUITE ROUND — the two disclosed
findings resolved at their roots (the data_source_inventory six-file count sync
at 99ad2015; the whole-file programmatic extracts regeneration at fe6d2e7b);
the lock coverage extended to the five research surfaces (19 entries); the
suite target 50/50 PASS. In the archive at ASSESSMENT_INDEX_archive.md.
GATE-001 (relayed 2026-12-16): GATE 000 APPROVED AND CLOSED — the architect's
APPROVED verdict on the R3 research pass (verified at 8e738c8b); the GATE-001
round (the RIDER: GATE-000-R3.md lock-guarded; the skeleton on the Stonk branch
gate/001-skeleton; the Docs audit.yml blocking flip); the 51/51 suite. In the
archive at ASSESSMENT_INDEX_archive.md.
GATE-001-cas (relayed 2026-12-18): THE SINGLE-WRITER + CAS ROUND — the
98ca5daf concurrency collision (two chats building against one baseline); the
SINGLE-WRITER + PRE-PUSH CAS protocol (permanent); the artefact-lock
self-consistency limit recorded; the s27 masking class (a report is not a run);
the A76 word-restore; the 22/22 skeleton. In the archive at
ASSESSMENT_INDEX_archive.md.
GATE-001-audit (relayed 2026-12-19): THE AUDIT REVIEW ROUND — the
review_pack.md + skeleton_extracts.md evidence surfaces; the 23-entry lock; the
merge-blocker assessment; the GATE-001-review verdict NOT APPROVED (the merge
awaited the byte-verified skeleton extracts). In the archive at
ASSESSMENT_INDEX_archive.md.
GATE-001-review (relayed 2026-12-19): THE MERGE DECISION — NOT APPROVED, the
merge deferred to the architect's byte verification; the evidence pack verified;
the merge-blocker assessment. Superseded by the FROZEN archive. In the archive at
ASSESSMENT_INDEX_archive.md.
GATE-001-branchsync (relayed 2026-12-19): THE BRANCH-SYNC ROUND — the RULING-27
SHA rider + the branch-sync state; the six register preambles + the
RESEARCH_LOCK.md + PROJECT_STATE.md + data_source_inventory.md surfaces brought
to the branch at main's current bytes; the 51/51 suite on main. Superseded by
the FROZEN archive. In the archive at ASSESSMENT_INDEX_archive.md.
GATE-001-indexfix (relayed 2026-12-20): THE INDEX-FIX ROUND — the assessment
index split (the FROZEN archive + the 23,450 B live index); the ONE word-restore
landed in its post-split home; the two emission drifts read-back-caught and
corrected under cap 2; the 51/51 suite; the index emission cap. Superseded by
the FROZEN archive. In the archive at ASSESSMENT_INDEX_archive.md.
GATE-001-close (relayed 2026-12-19): THE GATE-001 CLOSE — the USER's merge of
PR #1 at 46215c33; the 19 added files; the clean 3-way resolution; the CGT
defect cured at 2ca6ce01; the direction guard at 99823f24; the ledger refresh
through s42 + d468; the Stonk mirror to main. In the archive at
ASSESSMENT_INDEX_archive.md.
RULING-22 (relayed 2026-12-20): THE LOCK SPLIT — the RESEARCH_LOCK_HISTORY.md
append-only session-chain home (lock-covered); the RESEARCH_LOCK.md slim lock;
the RULING 21 durable rule applied; the 22-entry lock. In the archive at
ASSESSMENT_INDEX_archive.md.
GATE-001-ledgerfix (relayed 2026-12-20): THE EMISSION-DRIFT LEDGER — the drift
classes named (the mid-word-cap trap; the closing-quote-after-ellipsis drop;
the deterministic per-token hash trap); drift scales with payload size; the
>15KB split rule; the ledger part-2 slim form; the 51/51 suite at the landed
head. In the archive at ASSESSMENT_INDEX_archive.md.
RULING-23 (relayed 2026-12-21): THE GATE-002 COMPOSITION ROUND — the RULING 19
TMS observation (the USER's primary empirical evidence); the RULING 26-order
precursor; the register-sync transport wall (the ~375KB atomic group vs the
~52,123 B single-call cap) reported for the architect's structural ruling; the
boxes held unticked pending landings. In the archive at ASSESSMENT_INDEX_archive.md.
RULING-24 (relayed 2026-12-22): THE TRANSPORT-WALL CURE — the manifest as the
SOLE authority for register totals; every register preamble and every prose
surface points at the manifest, never restating the global total (the 364KB
atomic-group class removed at the root); the new-suite invariant (a) each
register's own preamble count == measured (b) manifest totals == measured (c)
a guard that NO prose surface states a global register total. In the archive at
ASSESSMENT_INDEX_archive.md.
RULING-25 (relayed 2026-12-23): THE PATH SEQUENCING RULING — the branch plan
(PATH A the USER's local push credentials; PATH B the B1-B6 all-green
sequence); the transition test; the report-before-execution + stop-if-red
gates; the byte-identity + CAS + corrective-cap constraints. In the archive at
ASSESSMENT_INDEX_archive.md.
RULING-26 (relayed 2026-12-23): THE BRANCH STAGING + ONE MERGE — the API channel
pushes to a BRANCH file-by-file under the ~52,123 B cap, ONE merge lands the
whole tree atomically (proven in-project: gate/001-skeleton -> PR #1 -> merge
46215c33); ORDER 2 the PATH A final state to gate/002-refactor (the registers
stripped per RULING 24, the manifest regenerated, PROJECT_STATE pointing at the
manifest), ORDER 3 the final tree == the verified PATH A state, the PR +
per-file sha256, STOP - the merge the architect's. In the archive at
ASSESSMENT_INDEX_archive.md.
RULING-27 (relayed 2026-12-23): THE Q4 PRE-VERIFY PROTOCOL — the binding
pre-verify (staging first, sha256 + difflib vs the canonical, push only on
identity); the drift classes live-proven (the staging-oracle limit: staging
proves the first typing, not the second); the Q4 part2 order; the RELAY-<date>
numbering ratification for unnumbered blocks; the Q4/Q3 VERBATIM-GAP ruling (the
record = the landed assessments + the commit messages; nothing reconstructed
from paraphrase). In the archive at ASSESSMENT_INDEX_archive.md.
RULING-28 (relayed 2026-12-24): THE LOST CANONICAL — path_a_tree gone to the
sandbox recycle; the verification basis SEMANTIC, not hash-oracle (data rows /
section bodies byte-identical to the landed baseline; ONLY the restatement
clauses removed, replaced by the manifest pointer; the new suite green at the
final tree); the Q5 primary_extracts strip; the true-count rule (report the
rebuilt suite's true count, never force 57). In the archive at
ASSESSMENT_INDEX_archive.md.
RULING-29 (relayed 2026-12-25): THE FINAL-LOCK RULE — the branch lock
regenerates LAST from the final tree (the transition red disclosed, not
chased); the ITEM-6 sync (the RULING-27/28 assessments to the branch at main's
current bytes); the index emission halved (one emission, not two). In the
archive at ASSESSMENT_INDEX_archive.md.
RULING-30 (relayed 2026-12-27): THE SPLIT ORDERED — the A77 residual verified by
bytes (primary_extracts A77 reads accessed_at_npt 13:02:00+05:45 against
accessed_at_utc 11:17:00Z; 11:17+5:45 = 17:02; the register's A77 carries 17:02
— the REGISTER SOUND, the extract drifted; one character; the disclosure
accurate, cap 2 correctly exhausted); THE LOOP CANNOT CONVERGE, THE ARCHITECT'S
RULE GAP OWNED — a one-byte fix requires a 51 KB re-typing introducing a fresh
byte elsewhere (expected drift ~1 per emission at 51 KB mixed script; the third
instance of the class: GATE index 60KB, ledger header, now extracts; >15KB a
split candidate NOT enforced because the file fit under the cap — fitting
under the cap is not being correctable); THE ORDER — 1 SPLIT primary_extracts
into FOUR section files publish-new-first each <=15 KB (primary_extracts.md =
header + ALL preamble notes + a section index of pointers, NO section bodies,
small; primary_extracts_s1..s4 = the 15 section bodies distributed so each file
is <=15 KB, A77 in whichever holds it; every section body BYTE-IDENTICAL to the
landed baseline EXCEPT the A77 npt hour restored to 17:02 from the REGISTER row,
machine-copied not typed), 2 the tests sync same-commit (the extracts-set and
field-identity tests glob the section files; the preamble-declaration test
targets primary_extracts.md), 3 the lock covers all five files, regenerated
LAST from the final tree, 4 the per-file sizes reported BEFORE executing
(redistribute if any file exceeds 15 KB — do not proceed over the threshold);
RATIONALE recorded — four independent ~13 KB files make a single-byte defect a
13 KB re-emission, not 51 KB (independence the point); then the remaining
queue: RESEARCH_LOCK strip -> dsi strip -> verified_facts (38,203 B, ALSO over
the threshold — report whether it needs the same treatment before pushing it)
-> the new suite -> the final lock LAST -> the PR + sha256 table -> STOP for
approval; CAS every push, bank when short, main untouched — verbatim in
specs/architect_specs/assessments/RULING-30.md.
RULING-31 (relayed 2026-12-28): THE ABANDONED-SPLIT RECOVERY — the user's
monolith landing verified by bytes at 904ee342 (review/gate-000/primary_extracts.md
50,945 B, the A77 accessed_at_npt the single byte 13:02->17:02, one occurrence,
otherwise byte-identical to the 50e2f1cf RULING-30 baseline and equal to the
RELAY-2026-12-27 banked canonical 903a0371; the UTC dual 11:17:00Z consistent,
the register A77 row sound throughout); the split DELETED not repaired — the
s1-s4 near-identical files with no declared authority the root defect, the
54,577 B s4 crore-token runaway must not survive, the monolith THE SOLE
extracts authority; the remaining strips routed to the USER as exact ASCII edit
pairs computed from the landed bytes at the explicit head (the monolith preamble
authority note; the RESEARCH_LOCK Updated line + the Register restatement -> the
manifest pointer; the data_source_inventory Last-updated + the six-part
enumeration -> the manifest pointer; the verified_facts Last-updated + the
status-counts block -> the manifest pointer); after the user's edits: the new
suite, the tests covered-set sync (drop s1-s4), the final lock LAST, the PR +
sha256 table, STOP; tests/README.md to carry the crore-token runaway as a
named deterministic generation trap with its self-reinforcing mechanism + the
naming lesson (a split creating near-identical files without a declared
authority is itself a defect); the monolith never pushed by the implementer —
verbatim in specs/architect_specs/assessments/RULING-31.md.
RULING-32 (relayed 2026-12-29): THE ABANDONED-SPLIT RECOVERY EXECUTION ORDER - the
user's monolith edit VERIFIED by the architect by bytes (review/gate-000/primary_extracts.md
50,945 B, blob e5092d07 was d6b923ad, sha256 903a0371 == the canonical; red count
11 -> 10; the extract item CLOSED; branch a2ab1ec5, main 77ac4683 untouched);
CREDIT - refusing the delete-workaround AND holding items 2/4 rather than
publishing an edit-pair table declaring un-deleted files deleted; OPTION 1
APPROVED - the USER approves the four delete_file calls (the abandoned split's
artifacts, s4 the 54,577 B runaway): delete s4 FIRST, then s3, s2, s1; CAS
before each, read-back after each (target gone, nothing else moved), one call
per file, a fresh refusal = STOP and report; then item 2 the EDIT-PAIR TABLE
(exact find-text + replacement per surface computed from the landed bytes at
the explicit head, ASCII only, unambiguous full paths, the monolith's A77 fix
EXCLUDED; surfaces: primary_extracts.md preamble, RESEARCH_LOCK.md,
data_source_inventory.md, verified_facts.md); then item 4 tests/README.md (the
crore-token runaway as a named deterministic generation trap with its
self-reinforcing mechanism + the naming lesson: a split producing near-identical
files without a declared authority is itself a defect, it cost the USER a
confused edit); then item 3 after the user's edits (the new suite, the covered-set
sync dropping s1-s4, the final lock LAST, the PR + sha256 table, STOP for
approval) - verbatim in specs/architect_specs/assessments/RULING-32.md.
RULING-33 (relayed 2026-12-29): ITEM 3 EXECUTE - the content work ruled DONE
(six registers stripped, four prose surfaces stripped, four split files deleted,
the monolith correct); 1 the four user-edit surfaces verified semantically per
RULING 28 (data rows + section bodies byte-identical to the pre-edit baselines,
ONLY the intended spans changed, every deviation reported; three exact size
matches are strong but not a diff); 2 THE NEW SUITE authored from the
RULING-24 invariant, not transcription (the strict guard: no prose surface
states a global register total, each carries the manifest pointer; each
register's own preamble count == its measured rows; manifest totals ==
measured; the TRUE test count reported, not forced to 57); 3 the tests
covered-set sync (the s1-s4 entries dropped, the files deleted); 4 THE FINAL
LOCK regenerated LAST from the final tree; 5 the PR to main + the per-file
sha256 table + the data byte-identity proof, STOP - the merge the
architect's by bytes; tests/README.md split candidacy noted, NOT now -
verbatim in specs/architect_specs/assessments/RULING-33.md.
