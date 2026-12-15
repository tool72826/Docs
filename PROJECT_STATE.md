# PROJECT_STATE — STONK / Docs

Last updated: 2026-12-15 (R4-tail session, ORDER 8: the R4-tail close — RULING 17 recorded across the surfaces, the research surfaces synced, this rewrite, the Stonk s16 mirror, the ledger refresh, vlog #21, the CHECKLIST ticks; this update's own commit timestamp is authoritative) — timestamps use GitHub server time.
Maintainer: GLM (implementer, GitHub `tool72826`). This file is the cross-session memory; read it first on session start. Mirrored to STONK/PROJECT_MEMORY.md (s16). COMPACT since 2026-12-13 per RULING 15: current state only — history lives in the vlog, the ledger and the assessments (pointers at the end).

## Current gate
**GATE 000 (Research Lock)** — research complete, verdict **PASS_WITH_CONDITIONS** (published 2026-12-03). Gate 000 remains **OPEN** — it closes only on the Architect's verdict relayed by the user. No Gate 001; no engine code. Round **R3** (verdict REVISION_REQUIRED, 2026-12-04): **R3 checklist COMPLETE (2026-12-12)**. Round **R4 (registration)**: **ORDER 1-8 COMPLETE** — ORDER 1-6 ACCEPTED by the architect at main (2026-12-14: 6 files, 198 rows, PRIMARY_CONFIRMED 18, RULING 16 respected); ORDER 7-8 landed at the R4-tail session (2026-12-14/15, assessments/R4-tail.md): RULING 17 — the ±15% day cap anchors to the OPENING-SESSION-ESTABLISHED price, an ARCHITECT SELF-CORRECTION of RULING 14's previous-close hypothesis (effective day range vs yesterday's close ≈ +20.75%/−19.25%, NOT ±15%); the continuous-band anchor settled from the held A76 rule 12(2) verbatim text (±3% of the opening-established price, FIXED for the day; the THT 'prevailing price' reading refuted at the text level; the composition tension = the top Gate 002 residual); RESEARCH_LOCK rows 11/12 corrected (margin LIVE 2026-02-13 with the Directive 2082 parameter set + the forced-selling regime vector; the IPO listing-day range up to 3x BOOK VALUE per share, BENH Rs 91.27-273.81); row 20 OPEN → RESOLVED-IN-STRUCTURE with the residual named. **Status: WAITING_ARCHITECT_REVIEW** — the architect reviews the completed R4 round.

## Register (measured truth; the manifest is the completeness surface)
Six files, **198 data rows = 60 (part 1) + 29 (part 2) + 51 (part 3) + 20 (part 4) + 12 (part 5) + 26 (part 6)**; **PRIMARY_CONFIRMED 18**; zero cross-file duplicates; every file MATCHES its preamble. R4 (2026-12-13/14, architect RULING 16) added part 5 (A77-A88: the R4.1a SEBON concept-paper fetch PRIMARY_CONFIRMED, the R4.1b daily-band-anchor resolution, the promoter-notice regimes, margin/AMO/ransomware, the historical regime breaks) and part 6 (A89-A114: tax/corporate actions + microstructure/data); R4.7 corrected A03 + annotated A28 in part 1; the R4-tail round changed NO register rows (status counts unchanged). `review/gate-000/register_manifest.md` is the mechanical completeness surface — **on any conflict with this file, the MANIFEST WINS** (architect RULING 12; regenerated at every register touch).

## Blockers
None open. Blocker #7 (register transport, R3.5d) **RESOLVED** via the RULING 13 four-file split, publish-new-first; the R4 round extended the register to six files per RULING 16 (NEW part 5 + NEW part 6, each published ONCE COMPLETE — no trim, no ladder). Blockers #1-#6 resolved earlier (evidence in the vlog).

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
1. **WAITING_ARCHITECT_REVIEW** — the R4 round (ORDER 1-8) is COMPLETE; the architect's verdict is awaited via the USER.
2. On Gate 000 APPROVED: Gate 001 — skeleton + CI, reachability tests only, scope as fixed by the Architect.
3. Gate 002 top items carried from the lock: the official-host band-structure confirmation (A58, PRIMARY_PENDING — the most simulator-breaking fact is NOT primary-anchored) + the empirical session-band composition check from intraday data; the corporate-action EMPIRICAL DETERMINATION FIRST plan (RULING 8); the A66 gazette text; the C-08..C-11 contract-note/directive residuals.

## Pointers (all history lives there; not duplicated here)
- Vlog: `review/gate-000/verification_log.md` (sections A-E + entries 1-14) + `review/gate-000/verification_log_part2.md` (entries 15+; #20 = the RULING-15 session; #21 = the R4 round).
- Ledger: `review/gate-000/commit_ledger.csv` — the authoritative API/git-generated commit log (one row per commit: label,repo,sha,committed_at_utc,summary; 12-char short SHAs; snapshot convention — this session's own close commits land at the NEXT refresh).
- Assessments: `specs/architect_specs/assessments/` (file-per-assessment) + `specs/architect_specs/ASSESSMENT_INDEX.md` (the authoritative index per RULING 15).
- Specs: `specs/architect_specs/GATE-000-R3.md` (FROZEN snapshot) + `specs/architect_specs/CHECKLIST.md` (live ticks — the R4 section all-ticked at the R4-tail close).
- Research state: `RESEARCH_LOCK.md` (the build-critical table — row 2 carries RULING 17 with the +20.75%/−19.25% consequence and the not-primary-anchored statement; row 20 RESOLVED-IN-STRUCTURE with the Gate 002 residual named; the RULING 17 statement paragraph), `research/` (verified_facts A.2/A.4/A.7/A.9 synced; conflicts C-06 + C-08..C-11; cost_tax_model open items 15-18; regulatory_timeline with the R4 regime breaks), `review/gate-000/` (primary_extracts.md, register_manifest.md, MANIFEST.md, review_pack.md), `decisions/` (ADR-0001..0010), `architecture/`, `safety/`.
- Stonk repo: `tool72826/Stonk` (private; PROJECT_MEMORY.md = byte-mirror of this file, verified via full patch).
