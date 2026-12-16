# PROJECT_STATE — STONK / Docs

Last updated: 2026-12-16 (AUDIT-CI session, the audit-tooling CI round — the artefact lock + the 50-test pytest suite + the tests README landed; the workflow push scope-blocked at the token's workflow scope with the GitHub-UI fallback handed to the USER; two pre-existing drift findings the suite caught on its first run disclosed for the architect's ruling; this update's own commit timestamp is authoritative) — timestamps use GitHub server time.
Maintainer: GLM (implementer, GitHub `tool72826`). This file is the cross-session memory; read it first on session start. Mirrored to STONK/PROJECT_MEMORY.md (s17). COMPACT since 2026-12-13 per RULING 15: current state only — history lives in the vlog, the ledger and the assessments (pointers at the end).

## Current gate
**GATE 000 (Research Lock)** — research complete, verdict **PASS_WITH_CONDITIONS** (published 2026-12-03). Gate 000 remains **OPEN** — it closes only on the Architect's verdict relayed by the user. Round **R3** (verdict REVISION_REQUIRED, 2026-12-04): R3 checklist COMPLETE (2026-12-12). Round **R4 (registration)**: ORDER 1-8 COMPLETE + ACCEPTED (2026-12-14/15). Round **AUDIT-CI (audit tooling, 2026-12-16)**: ORDER 1-3 COMPLETE — the artefact lock at `review/gate-000/artefact_lock.json` (14 entries; 43215dd4 after its corrective), the pytest suite at `tests/test_artefacts.py` (50 tests; 48 passing, 2 REAL pre-existing findings disclosed), the tests README at `tests/README.md`; ORDER 4 (the report-only GitHub workflow) SCOPE-BLOCKED at push (HTTP 403, the token's workflow scope — the pre-briefed class; the YAML handed to the USER to add via the GitHub UI; items 1-3 landed so the round is not lost). **Status: WAITING_ARCHITECT_REVIEW** — the architect reviews the AUDIT-CI round and rules on the two CI findings.

## Register (measured truth; the manifest is the completeness surface)
Six files, **198 data rows = 60 (part 1) + 29 (part 2) + 51 (part 3) + 20 (part 4) + 12 (part 5) + 26 (part 6)**; **PRIMARY_CONFIRMED 18** (15 regulatory + 3 data-source); zero cross-file duplicates; every file MATCHES its preamble. Unchanged at the AUDIT-CI round (no register touch → no manifest regen, no extracts sync). `review/gate-000/register_manifest.md` is the mechanical completeness surface — **on any conflict with this file, the MANIFEST WINS** (architect RULING 12).

## CI (new at AUDIT-CI)
- `review/gate-000/artefact_lock.json` — path → sha256 for the 14 covered artefacts (the 6 register CSVs, both commit_ledger parts, register_manifest.md, primary_extracts.md, CHECKLIST.md, ASSESSMENT_INDEX.md, RESEARCH_LOCK.md, PROJECT_STATE.md). BINDING: regenerate IN THE SAME COMMIT as any covered file change (the tests enforce it).
- `tests/test_artefacts.py` — 50 tests, stdlib + pytest only, no network, every count derived per run (nothing hardcoded). Current: **48 pass / 2 FAIL — both REAL pre-existing drift findings awaiting the architect's ruling**: (1) `research/data_source_inventory.md` still declares the R3.5e four-file split (160 = 60+29+20+51) against the measured six-file 198 (the stale-surface class; the R4 ORDER 6 count-sync pass missed it); (2) the A67 section's notes in `review/gate-000/primary_extracts.md` predate the register row's R3.5d deep-pass addendum (a strict prefix; the R3.5b sync rule not triggered at R3.5d). `tests/README.md` documents how to run, the invariant→incident table, the tautology caveat (manifest agreement partly tautological — the LOCK HASH is the independent guard), and the lock regeneration rule.
- `.github/workflows/audit.yml` — NOT LANDED: the push is scope-blocked (403, the token's workflow scope). The prepared payload: on push + pull_request, ubuntu-latest, actions/checkout@v4, actions/setup-python@v5 Python 3.11, pip install pytest (runner setup only), pytest -q, REPORT-ONLY non-blocking (continue-on-error), no network in the test run. The USER adds it via the GitHub UI.

## Blockers
None open. (The ORDER 4 scope-block is not a blocker — the fallback is the GitHub-UI path; items 1-3 landed so the round is not lost.)

## Protocol (binding; RULING 15 recorded here)
- FIRST ACTION each round: commit the architect block VERBATIM to `specs/architect_specs/assessments/<id>.md` + ONE line to `specs/architect_specs/ASSESSMENT_INDEX.md`. Never re-emit the spec body.
- **GATE-000-R3.md is FROZEN at 59,958 bytes**: never re-emit it; its ASSESSMENT INDEX region is superseded by ASSESSMENT_INDEX.md.
- CHECKLIST ticks edit CHECKLIST.md only.
- ENGLISH ONLY in every output.
- Commit tables GENERATED from git via FILE/PIPE, never hand-typed; every SHA validated before push; verify by push-response blob ID or read at an explicit commit SHA (main reads can serve stale).
- Corrective cap 2, then disclose and stop; whitespace = disclose, do not correct; no history rewrite.
- Transport: never write a prefix to a live path; splits publish the NEW file COMPLETE first, then trim the old; shrink to ONE push.
- artefact_lock.json regenerated IN THE SAME COMMIT as any covered file change (AUDIT-CI ORDER 1).

## Do-not-build (permanent)
No engine code; no order automation (SEBON Aug-2026 AI-order bar, A59); no data pipelines pre-002 audit; no RL pre-006; no corporate-action adjustment logic (formula UNKNOWN); no hardcoded commission/CGT — effective-dated configs only. Scope: long-only + cash, T+2, human tickets, backtester single truth, LLM features only.

## Next steps (ordered)
1. **WAITING_ARCHITECT_REVIEW** — the AUDIT-CI round (ORDER 1-3 landed; ORDER 4 scope-blocked with the UI fallback) + the architect's ruling on the two CI findings (the data_source_inventory four-file declaration; the A67 extracts notes prefix drift).
2. On Gate 000 APPROVED: Gate 001 — skeleton + CI, reachability tests only, scope as fixed by the Architect.
3. Gate 002 top items carried from the lock: the official-host band-structure confirmation (A58, PRIMARY_PENDING — the most simulator-breaking fact is NOT primary-anchored) + the empirical session-band composition check (the RULING 19 TMS observation); the corporate-action EMPIRICAL DETERMINATION FIRST plan (RULING 8); the A66 gazette text; the C-08..C-11 contract-note/directive residuals.

## Pointers (all history lives there; not duplicated here)
- Vlog: `review/gate-000/verification_log.md` (sections A-E + entries 1-14) + `verification_log_part2.md` (entries 15-21) + `verification_log_part3.md` (entries 22-23; #22 = the R4-close session; #23 = the AUDIT-CI session).
- Ledger: `review/gate-000/commit_ledger.csv` (part 1: s0-s15 + d1-d307, byte-frozen) + `review/gate-000/commit_ledger_part2.csv` (the ACTIVE file, d308 onward; recorded through d348 at the AUDIT-CI refresh; the snapshot convention — this session's own close commits land at the NEXT refresh).
- Assessments: `specs/architect_specs/assessments/` (file-per-assessment) + `specs/architect_specs/ASSESSMENT_INDEX.md` (the authoritative index per RULING 15).
- Specs: `specs/architect_specs/GATE-000-R3.md` (FROZEN snapshot) + `specs/architect_specs/CHECKLIST.md` (live ticks — the R3 + R4 sections all-ticked; the AUDIT-CI section all-ticked at this close).
- Research state: `RESEARCH_LOCK.md` (the RULING 21 session-scoped surface sync applied at this close; WAITING_ARCHITECT_REVIEW on the AUDIT-CI round), `research/` (verified_facts; conflicts; cost_tax_model; regulatory_timeline), `review/gate-000/` (primary_extracts.md, register_manifest.md, MANIFEST.md, review_pack.md, artefact_lock.json), `decisions/`, `architecture/`, `safety/`, `tests/`.
- Stonk repo: `tool72826/Stonk` (private; PROJECT_MEMORY.md = byte-mirror of this file, s17).
