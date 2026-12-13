# PROJECT_STATE — STONK / Docs

Last updated: 2026-12-13 (RULING 15 + R3.5e step-8 completion session; this update's own commit timestamp is authoritative) — timestamps use GitHub server time.
Maintainer: GLM (implementer, GitHub `tool72826`). This file is the cross-session memory; read it first on session start. Mirrored to STONK/PROJECT_MEMORY.md (s15). COMPACT since 2026-12-13 per RULING 15: current state only — history lives in the vlog, the ledger and the assessments (pointers at the end).

## Current gate
**GATE 000 (Research Lock)** — research complete, verdict **PASS_WITH_CONDITIONS** (published 2026-12-03). Gate 000 remains **OPEN** — it closes only on the Architect's verdict relayed by the user. No Gate 001; no engine code. Round **R3** (verdict REVISION_REQUIRED, 2026-12-04): **R3 checklist COMPLETE; R3.5e steps 1-8 landed (step 8 = the RULING-15 completion session); next = the R4 registration round (spec to be issued by the architect; registration only)**.

## Register (measured truth; the manifest is the completeness surface)
Four files, **160 data rows = 60 (part 1) + 29 (part 2) + 20 (part 4) + 51 (part 3)**; **PRIMARY_CONFIRMED 17**; zero cross-file duplicates; every file MATCHES its preamble. `review/gate-000/register_manifest.md` is the mechanical completeness surface — **on any conflict with this file, the MANIFEST WINS** (architect RULING 12; regenerated at every register touch).

## Blockers
None open. Blocker #7 (register transport, R3.5d) **RESOLVED** via the RULING 13 four-file split, publish-new-first: part 4 COMPLETE first, part 2 trimmed second; every row in exactly one file at every instant. Blockers #1-#6 resolved earlier (evidence in the vlog). The TEST/TEST2 emission-channel probes on PLACEHOLDER-DO-NOT-LAND (a disclosed transport-rule violation on live main) were remediated by the file's deletion this session; the commits stand as evidence.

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
1. R4 registration round — awaiting the architect's spec (`specs/architect_specs/assessments/R4.md` when issued). Registration only; no new web research except named primary fetches. Already verified, to register without re-research: margin LIVE 2026-02-13; tick Rs 1 -> Rs 0.10 on 2021-07-18; AMO live 2026-08-13; VWAP close 2025-03-20 -> 09-23; bonus listing lag; block/odd-lot floorsheet contamination (lilami OFF-exchange); IPO range 3x BOOK not face; promoter notice 2-regime transition. OPEN, simulator-breaking: the ±15% daily-band anchor — opening-session price vs previous close; re-read A76 rule 12.
2. On Gate 000 APPROVED: Gate 001 — skeleton + CI, reachability tests only, scope as fixed by the Architect.

## Pointers (all history lives there; not duplicated here)
- Vlog: `review/gate-000/verification_log.md` (sections A-E + entries 1-14) + `review/gate-000/verification_log_part2.md` (entries 15+; #20 = the RULING-15 session: the #19 correction, the TEST/TEST2 incident, the index extraction).
- Ledger: `review/gate-000/commit_ledger.csv` — the authoritative API/git-generated commit log (one row per commit: label,repo,sha,committed_at_utc,summary; 12-char short SHAs; snapshot convention — this session's own close commits land at the NEXT refresh).
- Assessments: `specs/architect_specs/assessments/` (file-per-assessment) + `specs/architect_specs/ASSESSMENT_INDEX.md` (the authoritative index per RULING 15).
- Specs: `specs/architect_specs/GATE-000-R3.md` (FROZEN snapshot) + `specs/architect_specs/CHECKLIST.md` (live ticks).
- Research state: `RESEARCH_LOCK.md` (open items, build-critical rows incl. row 20 — the session-band composition question), `research/` (verified_facts, conflicts, cost_tax_model, data_source_inventory), `review/gate-000/` (primary_extracts.md, register_manifest.md, MANIFEST.md, review_pack.md), `decisions/` (ADR-0001..0010), `architecture/`, `safety/`.
- Stonk repo: `tool72826/Stonk` (private; PROJECT_MEMORY.md = byte-mirror of this file, verified via full patch).
