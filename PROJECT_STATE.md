# PROJECT_STATE — STONK / Docs

Last updated: 2026-12-17 (GATE-001 session — Gate 000 APPROVED by the architect (verified at 8e738c8b) and CLOSED; the GATE-001 round (skeleton + CI, reachability only) executing: the rider landed at 245e2242 via the disclosed 2a83f485 -> 3862d197 -> 245e2242 emission chain; this first-action recording; the skeleton + CI on the Stonk branch gate/001-skeleton and the audit.yml blocking flip follow this push; this update's own commit timestamp is authoritative) — timestamps use GitHub server time.
Maintainer: GLM (implementer, GitHub `tool72826`). This file is the cross-session memory; read it first on session start. Mirrored to STONK/PROJECT_MEMORY.md (s18). COMPACT since 2026-12-13 per RULING 15: current state only — history lives in the vlog, the ledger and the assessments (pointers at the end).

## Current gate
**GATE 000 (Research Lock)** — research complete, verdict **PASS_WITH_CONDITIONS** (published 2026-12-03). Gate 000 remains **OPEN** — it closes only on the Architect's verdict relayed by the user. Round **R3** (verdict REVISION_REQUIRED, 2026-12-04): R3 checklist COMPLETE (2026-12-12). Round **R4 (registration)**: ORDER 1-8 COMPLETE + ACCEPTED (2026-12-14/15). Round **AUDIT-CI (audit tooling, 2026-12-16)**: ORDER 1-3 COMPLETE + ORDER 4 scope-blocked with the USER's GitHub-UI fallback (the workflow landed via the USER at 9f951ba). Round **GREEN-SUITE (the audit-tooling CI green round, 2026-12-17)**: COMPLETE — the two disclosed CI findings resolved at their roots (ORDER 1 the data_source_inventory six-file count sync at 99ad2015; ORDER 2 the primary_extracts regeneration at fe6d2e7b after the disclosed c3b90c6d -> da1e2040 -> fe6d2e7b emission chain), the lock extended to 19 entries + the test covered-set strengthening (ORDER 3 at 136549db), the suite re-run **50/50 PASS** (ORDER 4). **Gate 000 APPROVED by the architect 2026-12-17 (verified at 8e738c8b) — CLOSED.** Round **GATE-001 (skeleton + CI, REACHABILITY ONLY)**: EXECUTING on the architect's block (assessments/GATE-001.md) — the rider landed (the lock 19 -> 20 entries, GATE-000-R3.md frozen-locked at 245e2242 via the disclosed emission chain; the line-419 assert-message residual deviation disclosed under the cap-2 stop); this first-action recording (the block verbatim + the index line + the CHECKLIST GATE-001 section + the verdict recorded in RESEARCH_LOCK, PROJECT_STATE and the Stonk mirror); the skeleton + CI building on the Stonk branch **gate/001-skeleton** (NOT merged — the architect approves the merge); the Docs audit.yml flipping to BLOCKING this session. **Status: GATE-001 IN PROGRESS.**

## Register (measured truth; the manifest is the completeness surface)
Six files, **198 data rows = 60 (part 1) + 29 (part 2) + 51 (part 3) + 20 (part 4) + 12 (part 5) + 26 (part 6)**; **PRIMARY_CONFIRMED 18** (15 regulatory + 3 data-source); zero cross-file duplicates; every file MATCHES its preamble. Unchanged at the GREEN-SUITE round (no register touch -> no manifest regen; the ORDER 2 extracts regeneration was the A67 sync, not a register change). `review/gate-000/register_manifest.md` is the mechanical completeness surface — **on any conflict with this file, the MANIFEST WINS** (architect RULING 12).

## CI
- `review/gate-000/artefact_lock.json` — **20 entries** (the 19 GREEN-SUITE entries + the GATE-001 rider: specs/architect_specs/GATE-000-R3.md — the freeze MECHANICALLY ENFORCED at 245e2242, landed via the disclosed 2a83f485 -> 3862d197 -> 245e2242 emission chain). BINDING: regenerate IN THE SAME COMMIT as any covered file change (the tests enforce it).
- `tests/test_artefacts.py` — 50 tests, stdlib + pytest only, no network, every count derived per run. **50/50 PASS at the GREEN-SUITE head** — the two AUDIT-CI disclosed findings resolved at their roots (the data_source_inventory four-file 160 declaration; the A67 extracts notes strict-prefix). `tests/README.md` documents the resolution.
- `.github/workflows/audit.yml` — LANDED via the USER's GitHub UI push (9f951ba), REPORT-ONLY non-blocking; flipping to BLOCKING this session per the GATE-001 scope (continue-on-error removed; the suite green, so red = a real regression).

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
1. **GATE-001 (executing)** — the skeleton + CI on tool72826/Stonk branch gate/001-skeleton (reachability only; NOT merged — the architect approves the merge), the Docs audit.yml blocking flip, the close sweep (vlog #25 + the ledger refresh + the RULING-21 sync + the Stonk mirror + the CHECKLIST ticks).
2. The architect's merge approval on gate/001-skeleton + the USER's full branch protection on BOTH repos (the GATE-001 USER ACTION: require PR, require status checks green, require branches up to date, enforce for admins).
3. Gate 002 top items carried from the lock: the official-host band-structure confirmation (A58, PRIMARY_PENDING — the most simulator-breaking fact is NOT primary-anchored) + the row-20 composition test (the RULING 19 TMS observation); the corporate-action EMPIRICAL DETERMINATION FIRST plan (RULING 8); the A66 gazette text; the C-08..C-11 contract-note/directive residuals.

## Pointers (all history lives there; not duplicated here)
- Vlog: `review/gate-000/verification_log.md` (sections A-E + entries 1-14) + `verification_log_part2.md` (entries 15-21) + `verification_log_part3.md` (entries 22-24; #24 = the GREEN-SUITE session).
- Ledger: `review/gate-000/commit_ledger.csv` (part 1: s0-s15 + d1-d307, byte-frozen) + `review/gate-000/commit_ledger_part2.csv` (the ACTIVE file, d308 onward; recorded through d361 + s17 at the GREEN-SUITE refresh; this session's own close commits land at the NEXT refresh).
- Assessments: `specs/architect_specs/assessments/` (file-per-assessment; GATE-001.md = the Gate 000 APPROVED verdict + the GATE-001 scope) + `specs/architect_specs/ASSESSMENT_INDEX.md` (the authoritative index per RULING 15).
- Specs: `specs/architect_specs/GATE-000-R3.md` (FROZEN snapshot, lock-guarded since the GATE-001 rider) + `specs/architect_specs/CHECKLIST.md` (live ticks — the R3 + R4 + AUDIT-CI + GREEN-SUITE sections all-ticked; the GATE-001 section added this session, ticked as its items land).
- Research state: `RESEARCH_LOCK.md` (Gate 000 CLOSED on the architect's APPROVED verdict 2026-12-17; the GATE-001 round recorded), `research/` (verified_facts; conflicts; cost_tax_model; regulatory_timeline), `review/gate-000/` (primary_extracts.md, register_manifest.md, MANIFEST.md, review_pack.md, artefact_lock.json), `decisions/`, `architecture/`, `safety/`, `tests/`.
- Stonk repo: `tool72826/Stonk` (private; PROJECT_MEMORY.md = byte-mirror of this file, s19 at this recording; the Gate-001 skeleton + CI landing on the branch **gate/001-skeleton** — NOT merged, the architect approves the merge).
