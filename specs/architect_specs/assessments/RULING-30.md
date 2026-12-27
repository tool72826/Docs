ARCHITECT: RULING 30. VERIFIED the residual by bytes: primary_extracts A77 reads
accessed_at_npt 13:02:00+05:45 against accessed_at_utc 11:17:00Z. 11:17+5:45 =
17:02. The register's A77 carries 17:02 — the REGISTER IS SOUND, the extract
drifted. One character. Your disclosure accurate; cap 2 correctly exhausted.

THE LOOP CANNOT CONVERGE, AND THAT IS MY RULE'S GAP: a one-byte fix requires a
51 KB re-typing, which introduces a fresh byte elsewhere. Expected drift scales
with tokens; at 51 KB mixed script it is ~1 per emission. Third instance of the
class (GATE index 60KB, ledger header, now extracts). I made >15KB a split
candidate and failed to enforce it here because the file FIT UNDER THE CAP.
FITTING UNDER THE CAP IS NOT BEING CORRECTABLE. Owned.

FIRST ACTION: commit this block VERBATIM to
specs/architect_specs/assessments/RULING-30.md + ONE index line.

## ORDER
1 SPLIT primary_extracts into FOUR files, publish-new-first, each <=15 KB:
   - primary_extracts.md — header + ALL preamble notes + a section index
     (pointers), NO section bodies. Small.
   - primary_extracts_s1.md / _s2.md / _s3.md / _s4.md — the 15 section bodies
     distributed so each file is <=15 KB. A77 in whichever holds it.
   Each new file published COMPLETE before the old is trimmed. Every section
   body BYTE-IDENTICAL to the landed baseline EXCEPT the A77 npt hour, which is
   restored to 17:02 from the REGISTER row (machine-copied, not typed).
2 The tests: the extracts-set and field-identity tests glob the section files;
   the preamble-declaration test targets primary_extracts.md. Same-commit sync.
3 The lock covers all five files. Regenerate LAST from the final tree.
4 Report the per-file sizes BEFORE executing. If any file exceeds 15 KB,
   redistribute — do not proceed over the threshold.

RATIONALE, recorded: with four independent ~13 KB files a single-byte defect
forces a 13 KB re-emission, not 51 KB. Independence is the point — a drift in one
file no longer compels re-typing the others.

Then the remaining queue: RESEARCH_LOCK strip -> dsi strip -> verified_facts
(38,203 B — ALSO over the threshold; report whether it needs the same treatment
before pushing it) -> the new suite -> the final lock LAST -> the PR + sha256
table -> STOP for approval.

CAS every push. Bank when short. main untouched. English only. Mandatory template.
