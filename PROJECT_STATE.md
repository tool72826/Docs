# PROJECT_STATE — STONK / Docs

Last updated: 2026-12-17 (GREEN-SUITE session, the audit-tooling CI green round — the two disclosed AUDIT-CI findings resolved at their roots (the data_source_inventory six-file count sync; the primary_extracts full programmatic regeneration), the artefact lock extended to 19 entries with the five research surfaces, the suite re-run 50/50; the no-sentinel rule recorded; the disclosed emission chains recorded in vlog #24; this update's own commit timestamp is authoritative) — timestamps use GitHub server time.
Maintainer: GLM (implementer, GitHub `tool72826`). This file is the cross-session memory; read it first on session start. Mirrored to STONK/PROJECT_MEMORY.md (s18). COMPACT since 2026-12-13 per RULING 15: current state only — history lives in the vlog, the ledger and the assessments (pointers at the end).

## Current gate
**GATE 000 (Research Lock)** — research complete, verdict **PASS_WITH_CONDITIONS** (published 2026-12-03). Gate 000 remains **OPEN** — it closes only on the Architect's verdict relayed by the user. Round **R3** (verdict REVISION_REQUIRED, 2026-12-04): R3 checklist COMPLETE (2026-12-12). Round **R4 (registration)**: ORDER 1-8 COMPLETE + ACCEPTED (2026-12-14/15). Round **AUDIT-CI (audit tooling, 2026-12-16)**: ORDER 1-3 COMPLETE + ORDER 4 scope-blocked with the USER's GitHub-UI fallback (the workflow landed via the USER at 9f951ba). Round **GREEN-SUITE (the audit-tooling CI green round, 2026-12-17)**: COMPLETE — the two disclosed CI findings resolved at their roots (ORDER 1 the data_source_inventory six-file count sync at 99ad2015; ORDER 2 the primary_extracts regeneration at fe6d2e7b after the disclosed c3b90c6d -> da1e2040 -> fe6d2e7 emission chain), the lock extended to 19 entries + the test covered-set strengthening (ORDER 3 at 136549db), the suite re-run **50/50 PASS** (ORDER 4). **Status: WAITING_ARCHITECT_REVIEW** — the architect reviews the GREEN-SUITE round; per the GREEN-SUITE block, on Gate 000 APPROVED the architect flips the CI to blocking at Gate 001.

## Register (measured truth; the manifest is the completeness surface)
Six files, **198 data rows = 60 (part 1) + 29 (part 2) + 51 (part 3) + 20 (part 4) + 12 (part 5) + 26 (part 6)**; **PRIMARY_CONFIRMED 18** (15 regulatory + 3 data-source); zero cross-file duplicates; every file MATCHES its preamble. Unchanged at the GREEN-SUITE round (no register touch -> no manifest regen; the ORDER 2 extracts regeneration was the A67 sync, not a register change). `review/gate-000/register_manifest.md` is the mechanical completeness surface — **on any conflict with this file, the MANIFEST WINS** (architect RULING 12).

## CI
- `review/gate-000/artefact_lock.json` — **19 entries** (the 6 register CSVs, both commit_ledger parts, register_manifest.md, primary_extracts.md, CHECKLIST.md, ASSESSMENT_INDEX.md, RESEARCH_LOCK.md, PROJECT_STATE.md + the GREEN-SUITE ORDER 3 extension: the five research surfaces — verified_facts.md, conflicts.md, cost_tax_model.md, data_source_inventory.md, regulatory_timeline.md). BINDING: regenerate IN THE SAME COMMIT as any covered file change (the tests enforce it).
- `tests/test_artefacts.py` — 50 tests, stdlib + pytest only, no network, every count derived per run. **50/50 PASS at the GREEN-SUITE head** — the two AUDIT-CI disclosed findings resolved at their roots (the data_source_inventory four-file 160 declaration; the A67 extracts notes strict-prefix). `tests/README.md` documents the resolution.
- `.github/workflows/audit.yml` — LANDED via the USER's GitHub UI push (9f951ba), REPORT-ONLY non-blocking; the architect flips it to blocking at Gate 001.

## Blockers
None open.

## Protocol (binding; RULING 15 recorded here)
- FIRST ACTION each round: commit the architect block VERBATIM to `specs/architect_specs/assessments/<id>.md` + ONE line to `specs/architect_specs/ASSESSMENT_INDEX.md`. Never re-emit the spec body.
- **GATE-000-R3.md is FROZEN at 59,958 bytes**: never re-emit it; its ASSESSMENT INDEX region is superseded by ASSESSMENT_INDEX.md.
- CHECKLIST ticks edit CHECKLIST.md only.
- **NO-SENTINEL-CONTENT RULE (architect GREEN-SUITE, permanent)**: never a placeholder, sentinel, TODO or 'read from file' string as a push content field — every content field carries the COMPLETE payload bytes read programmatically from the canonical; pre-push assert: content length > 1000 bytes (or the file genuinely small) AND no PLACEHOLDER/TODO/READ_FROM tokens (rule-text mentions of the tokens are the disclosed exemption class; a sentinel in a content field is a DESTRUCTION risk, not a drift risk).
- ENGLISH ONLY in every output.
- Commit tables GENERATED from git via FILE/PIPE, never hand-typed; every SHA validated before push; verify by push-response blob ID or read at an explicit commit SHA (main reads can serve stale).
- Corrective cap 2, then disclose and stop; whitespace = disclose, do not correct; no history rewrite.
- Transport: never write a prefix to a live path; splits publish the NEW file COMPLETE first, then trim the old; shrink to ONE push.
- artefact_lock.json regenerated IN THE SAME COMMIT as any covered file change (AUDIT-CI ORDER 1; the GREEN-SUITE ORDER 3 extension of the covered set to 19).

## Do-not-build (permanent)
No engine code; no order automation (SEBON Aug-2026 AI-order bar, A59); no data pipelines pre-002 audit; no RL pre-006; no corporate-action adjustment logic (formula UNKNOWN); no hardcoded commission/CGT — effective-dated configs only. Scope: long-only + cash, T+2, human tickets, backtester single truth, LLM features only.

## Next steps (ordered)
1. **WAITING_ARCHITECT_REVIEW** — the GREEN-SUITE round (COMPLETE: the suite 50/50, the lock 19 entries, the two findings resolved at their roots; the disclosed emission chains in vlog #24; one standing whitespace deviation disclosed — the vlog #23/#24 separator newline).
2. On Gate 000 APPROVED: Gate 001 — skeleton + CI, reachability tests only, scope as fixed by the Architect; the architect flips the CI to blocking there (the suite is green).
3. Gate 002 top items carried from the lock: the official-host band-structure confirmation (A58, PRIMARY_PENDING — the most simulator-breaking fact is NOT primary-anchored) + the row-20 composition test (the RULING 19 TMS observation); the corporate-action EMPIRICAL DETERMINATION FIRST plan (RULING 8); the A66 gazette text; the C-08..C-11 contract-note/directive residuals.

## Pointers (all history lives there; not duplicated here)
- Vlog: `review/gate-000/verification_log.md` (sections A-E + entries 1-14) + `verification_log_part2.md` (entries 15-21) + `verification_log_part3.md` (entries 22-24; #24 = the GREEN-SUITE session).
- Ledger: `review/gate-000/commit_ledger.csv` (part 1: s0-s15 + d1-d307, byte-frozen) + `review/gate-000/commit_ledger_part2.csv` (the ACTIVE file, d308 onward; recorded through d361 + s17 at the GREEN-SUITE refresh; this session's own close commits land at the NEXT refresh).
- Assessments: `specs/architect_specs/assessments/` (file-per-assessment) + `specs/architect_specs/ASSESSMENT_INDEX.md` (the authoritative index per RULING 15).
- Specs: `specs/architect_specs/GATE-000-R3.md` (FROZEN snapshot) + `specs/architect_specs/CHECKLIST.md` (live ticks — the R3 + R4 + AUDIT-CI sections all-ticked; the GREEN-SUITE section all-ticked at this close).
- Research state: `RESEARCH_LOCK.md` (the RULING 21 session-scoped surface sync applied at this close; WAITING_ARCHITECT_REVIEW on the GREEN-SUITE round), `research/` (verified_facts; conflicts; cost_tax_model; regulatory_timeline), `review/gate-000/` (primary_extracts.md, register_manifest.md, MANIFEST.md, review_pack.md, artefact_lock.json), `decisions/`, `architecture/`, `safety/`, `tests/`.
- Stonk repo: `tool72826/Stonk` (private; PROJECT_MEMORY.md = byte-mirror of this file, s18).
