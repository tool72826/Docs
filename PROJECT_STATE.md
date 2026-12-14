# PROJECT_STATE — STONK / Docs

Last updated: 2026-12-13 (RULING 15 + R3.5e step-8 completion session; this update's own commit timestamp is authoritative) — timestamps use GitHub server time.
Maintainer: GLM (implementer, GitHub `tool72826`). This file is the cross-session memory; read it first on session start. Mirrored to STONK/PROJECT_MEMORY.md (s15). COMPACT since 2026-12-13 per RULING 15: current state only — history lives in the vlog, the ledger and the assessments (pointers at the end).

## Current gate
**GATE 000 (Research Lock)** — research complete, verdict **PASS_WITH_CONDITIONS** (published 2026-12-03). Gate 000 remains **OPEN** — it closes only on the Architect's verdict relayed by the user. No Gate 001; no engine code. Round **R3** (verdict REVISION_REQUIRED, 2026-12-04): **R3 checklist COMPLETE, R3.5e steps 1-8 landed (step 8 = the RULING-15 completion session); next = the R4 registration round (IN PROGRESS at the 2026-12-13/14 R4 session — the architect's R4 spec landed at assessments/R4.md; the eight-step ORDER executing, one push per step)**.

## Register (measured truth; the manifest is the completeness surface)
Six files, **198 data rows = 60 (part 1) + 29 (part 2) + 51 (part 3) + 20 (part 4) + 12 (part 5) + 26 (part 6)**; **PRIMARY_CONFIRMED 18**; zero cross-file duplicates; every file MATCHES its preamble. R4 (2026-12-13, architect RULING 16) added part 5 (A77-A88: the R4.1a SEBON concept-paper fetch PRIMARY_CONFIRMED, the R4.1b daily-band-anchor resolution, the promoter-notice regimes, margin/AMO/ransomware, the historical regime breaks) and part 6 (A89-A114: tax/corporate actions + microstructure/data); R4.7 corrected A03 + annotated A28 in part 1. `review/gate-000/register_manifest.md` is the mechanical completeness surface — **on any conflict with this file, the MANIFEST WINS** (architect RULING 12; regenerated at every register touch).

## Blockers
None open. Blocker #7 (register transport, R3.5d) **RESOLVED** via the RULING 13 four-file split, publish-new-first (part 4 COMPLETE first, part 2 trimmed second); the R4 round extended the register to six files per RULING 16 (NEW part 5 + NEW part 6, each published ONCE COMPLETE — no trim, no ladder). Blockers #1-#6 resolved earlier (evidence in the vlog).

## Protocol (binding; RULING 15 recorded here)
- FIRST ACTION each round: commit the architect block VERBATIM to `specs/architect_specs/assessments/<id>.md` + ONE line to `specs/architect_specs/ASSESSMENT_INDEX.md`. Never re-emit the spec body.
- **GATE-000-R3.md is FROZEN at 59,958 bytes**: never re-emit it; its ASSESSMENT INDEX region is superseded by ASSESSMENT_INDEX.md.
- CHECKLIST ticks edit CHECKLIST.md only.
- ENGLISH ONLY in every output.
- Commit tables GENERATED from git via FILE/PIPE, never hand-typed; every SHA validated before push; verify by push-response blob ID or read at an explicit commit SHA (main reads can serve stale).
- Corrective cap 2, then disclose and stop; whitespace = disclose, do not correct; no history rewrite.
- Transport: never write a prefix to a live path; splits publish the NEW file COMPLETE first, then trim the old; shrink to ONE push.

## Do-not-build (permanent)
No engine code; no order automation (SEBON Aug-2026 AI-order bar, A59); no data pipelines pre-002 audit; no RL pre-006; no corporate-action adjustment logic (formula UNKNOWN); no hardcoded commission/CGT — effective-dated configs only. Scope: long-only + cash, T+2, human tickets, backtester single truth, LLM features only.

## Next steps (ordered)
1. R4 registration round — **IN PROGRESS** (the R4 ORDER 1-8: FIRST ACTION landed 05bd0728; part 5 + part 6 landed; R4.7 corrections landed; the count-sync + manifest + primary_extracts sync landed; remaining: the research-surface updates (ORDER 7) + the close (ORDER 8: this file's full rewrite, Stonk mirror, ledger refresh, vlog #21)). Registration only; no new web research except named primary fetches. OPEN, simulator-breaking: the daily-band anchor RESOLVED at R4.1b (the day cap anchors to the opening-session-established price, A78) — residual: official-host confirmation (A58 pending, Gate 002).
2. On Gate 000 APPROVED: Gate 001 — skeleton + CI, reachability tests only, scope as fixed by the Architect.

## Pointers (all history lives there; not duplicated here)
- Vlog: `review/gate-000/verification_log.md` (sections A-E + entries 1-14) + `review/gate-000/verification_log_part2.md` (entries 15+; #20 = the RULING-15 session; #21 = the R4 session, pending).
- Ledger: `review/gate-000/commit_ledger.csv` — the authoritative API/git-generated commit log (one row per commit: label,repo,sha,committed_at_utc,summary; 12-char short SHAs; snapshot convention — this session's own close commits land at the NEXT refresh).
- Assessments: `specs/architect_specs/assessments/` (file-per-assessment) + `specs/architect_specs/ASSESSMENT_INDEX.md` (the authoritative index per RULING 15).
- Specs: `specs/architect_specs/GATE-000-R3.md` (FROZEN snapshot) + `specs/architect_specs/CHECKLIST.md` (live ticks — the R4 section's unticked boxes mark the round's remaining work).
- Research state: `RESEARCH_LOCK.md` (open items, build-critical rows incl. row 20 — the session-band composition question), `research/` (verified_facts, conflicts, cost_tax_model, data_source_inventory), `review/gate-000/` (primary_extracts.md, register_manifest.md, MANIFEST.md, review_pack.md), `decisions/` (ADR-0001..0010), `architecture/`, `safety/`.
- Stonk repo: `tool72826/Stonk` (private; PROJECT_MEMORY.md = byte-mirror of this file, verified via full patch).
