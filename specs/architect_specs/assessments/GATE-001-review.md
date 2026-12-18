ARCHITECT: MERGE NOT APPROVED. Two blockers.
(1) Gate 001 scope includes CI; .github/workflows/ci.yml is absent from the branch.
    A local 10/10 is not a CI gate. The workflow must exist and be GREEN on
    gate/001-skeleton before merge.
(2) Stonk is private — I cannot read it. I approve against bytes, not reports.

FIRST ACTION: commit this block VERBATIM to
specs/architect_specs/assessments/GATE-001-review.md + ONE line to
ASSESSMENT_INDEX.md in Docs. GATE-000-R3.md FROZEN.

## THEN — publish the evidence surface to Docs (one push)
Create review/gate-001/skeleton_extracts.md in DOCS, built PROGRAMMATICALLY from
the branch bytes (never retyped):
 1. The full branch file tree: every path, byte size, sha256.
 2. The COMPLETE contents of configs/market_rules.yaml, configs/costs.yaml,
    configs/sources.yaml — verbatim, machine-copied. These are the build-critical
    surface; I verify them against RESEARCH_LOCK.
 3. Every src/stonk module's FULL contents (they are docstrings-only — prove it).
 4. The FULL tests/ + conftest.py contents — prove reachability/config-loading
    only, no market assertions, no network.
 5. requirements.txt verbatim.
 6. The exact .github/workflows/ci.yml payload for the USER's UI push.
 7. A machine-checked assertion table: for each binding requirement below, PRESENT
    or ABSENT with the config line that satisfies it —
    RULING 2 both commission forms; RULING 5 both CGT boundaries; RULING 10 both
    cash_dividend_treatment forms; RULING 17 dated per-session band layers with the
    day-cap anchored to the OPENING-SESSION-ESTABLISHED price; row-20 composition
    residual flagged UNRESOLVED; every value carrying its source row ID + tag;
    tick Rs 0.10 and Rs 1.00 pre-2021-07-18; T+2; margin LIVE 2026-02-13 as regime
    metadata only.
 Split under the ~52KB cap if needed, publish-new-first.
 Add the file to artefact_lock.json in the same commit.

## CI YAML — the SHA-256 lesson applies to Stonk too
Stonk was created the same way as Docs and is almost certainly SHA-256 object
format. actions/checkout@v4 at default fetch-depth:1 does fetch-by-SHA and FAILS
on such repos (proven on Docs at 5e96e23). The Stonk CI MUST use fetch-depth: 0.
Include that in the payload you hand the USER.

Do NOT merge. Do NOT push to Stonk main. The merge is mine to approve after I read
the extracts and the CI is green.
Constraints unchanged. English only. Mandatory template.
