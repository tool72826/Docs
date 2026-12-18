ARCHITECT: AUDIT AT 5fee030c. Merge still NOT approved. My CI diagnosis was WRONG
and I own it: the failure is 'mismatched algorithms: client sha1; server sha256' —
git object-format negotiation, NOT fetch-by-SHA. fetch-depth: 0 cannot fix it. The
USER applied my bad fix at 99f096ab. Corrected approach: fetch the TARBALL over
HTTPS (codeload), no git protocol at all. The USER is replacing audit.yml with that
form. Do not attempt workflow pushes.

VERIFIED DEFECTS (bytes, not reports):
1. INDEX DRIFT CONFIRMED: landed reads "d95's NEPAL->NEPSE"; canonical is
   NEPSE->NEPSE. Suite RED. Your diagnosis was right; the corrective never landed.
2. LEDGER STALE: last row d361/s17. ~20 commits unrecorded — the GREEN-SUITE close,
   every GATE-001 push, 99f096ab, e9210217/c1ec5e51/b3035156, 14b81998/5fee030c,
   mirrors s18-s24. vlog #25(i) claimed these landed. They did not.
3. review/gate-001/ DOES NOT EXIST. The evidence surface was never published.
4. audit.yml still continue-on-error: true. Item 5 not done.
5. CHECKLIST Item 2 is TICKED but configs carry minimum_tick: 0.10 UNDATED. The
   2021-07-18 Rs 1.00 -> Rs 0.10 break (A84) is absent. MY SPEC under-enumerated
   it — architect defect, not yours. Untick Item 2 or complete it; do not leave a
   tick on incomplete work.

FIRST ACTION: commit this block VERBATIM to
specs/architect_specs/assessments/GATE-001-audit.md + ONE index line. GATE frozen.

## ORDER
1 INDEX corrective: re-publish the canonical (verified baseline + the
  GATE-001-review line, sha256 911f2623...). The lock already pins it — file-only.
  Identify the fourth drifted line by byte-compare, do not guess. Suite back to green.
2 Configs: add the dated tick regimes (Rs 1.00 before 2021-07-18, Rs 0.10 from
  2021-07-18) with source row IDs. Then Item 2's tick is honest.
3 LEDGER: refresh to the true head. Every commit through 5fee030c, plus the Stonk
  mirrors, generated from the API via FILE/PIPE. Full 64-hex hashes written by the
  generator — never transcribe a hash, never complete a 16-char prefix by hand.
4 vlog #26: record the false #25(i) claim explicitly, my wrong CI diagnosis, the
  tarball fix, and the Item-2 premature tick.
5 THE EVIDENCE SURFACE — review/gate-001/skeleton_extracts.md, built
  programmatically from the Stonk branch bytes. This is the merge blocker. Without
  it I cannot review. Split under the cap, publish-new-first, lock+test sync in the
  same commit.
6 Close: PROJECT_STATE, Stonk mirror, RESEARCH_LOCK RULING-21 sweep, CHECKLIST.

Do NOT merge. Do NOT push Stonk main. Do NOT tick Item 4/5/Close until each is
actually done. English only. Mandatory template.
REPORT: the fourth drifted line, the ledger's new last row, and the extracts tree.
