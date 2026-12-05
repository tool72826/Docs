# Decisions Log — Gate 000

ADR format: ID, date, status, decision, rationale, sources. Statuses: PROPOSED (needs Architect approval) unless already fixed by contract.

## ADR-0001 Research-first gate discipline — FIXED (contract)
No engine code before Gate 000 lock approval. All facts tagged PRIMARY_CONFIRMED / SECONDARY_VERIFIED / CONFLICTED / UNKNOWN / ASSUMPTION. Build-critical facts require PRIMARY_CONFIRMED or approved ASSUMPTION.

## ADR-0002 Long-only + cash scope — PROPOSED (ratified by findings)
Scope limited to long-only, cash account, T+2 trades. Intraday/short/margin/SLB excluded until enacted and re-audited (currently draft regulations only [A18, A19, A20, A21, A23]). Rationale: no live framework exists; backtester complexity and audit burden would explode before the baseline is proven.

## ADR-0003 Human tickets only; no automated/AI orders — PROPOSED (now also a regulatory constraint)
No auto-execution, no TMS integration, no AI-placed orders. Rationale: contract policy; reinforced by the Aug 2026 SEBON directive suspending AI-based order entry [A13, A14] and the absence of any official trading API [A16]. LLMs produce features/analysis only.

## ADR-0004 Effective-dated market-rules configs — PROPOSED
All regime-dependent values (trading week, sessions, bands, circuit breakers, settlement cycle, commission schedule, CGT windows, IPO opening range) live in dated config rows (effective_from/effective_to), never in code. Rationale: 2026 alone saw regime switches on 2026-04-06, 2026-04-20, 2026-07-17, 2026-09-22 (see regulatory_timeline.md). Tests must cover both sides of each switch.

## ADR-0005 Backtester as the single source of truth — PROPOSED
One audited backtester owns costs, settlement, bands/halts, calendar, corporate actions, liquidity caps, walk-forward. No signal or RL result is citable unless produced through it (contract, Gate 003).

## ADR-0006 Offline/contextual-bandit RL sequencing — PROPOSED
Contextual bandit first, then offline constrained RL (BCQ/CQL/IQL/DT family) trained only on logged data from the audited backtester; safe-RL constraints (CVaR, shielding-inspired ticket gates) around policy outputs. Rationale: no simulator realism before Gate 003 = no offline RL before Gate 006 (contract). Literature verification still pending (literature/).

## ADR-0007 Interim cost assumptions (pending resolution of C-01/C-02/C-07) — PROPOSED
- AS-0001: commission = Jestha-2081 Schedule A (0.40/0.37/0.34, min Rs 10) until C-02 resolves.
- AS-0002: CGT windows per B.1 (5%/3.75% current) for forward modelling; windowed rates for backtests crossing 2026-07-17/2026-09-22.
- AS-0003: close-out penalty = 20% of trade value, scenario-only, never baseline cost (C-07).
All three require Architect approval before Gate 003 cost-module sign-off.

## ADR-0008 Workflow Amendment v2.1 — ACCEPTED (USER directive, 2026-12-03, effective immediately)
1. **Docs push cadence**: push to Docs on EVERY task completion (research deltas, review packs, audit reports, CI evidence, PROJECT_STATE updates) — continuous public audit trail.
2. **Engine-code gating**: STONK receives engine code only after the Architect verdict APPROVED / APPROVED_WITH_CONDITIONS is relayed by USER. No engine code before approval; no self-approval; no merge on GLM's own verdict.
3. **Scope authority**: the Architect defines gate scope and numbered required fixes; GLM executes the spec and reports evidence. GLM does not propose or recommend scope for approval.
4. **Storage**: Google Drive (15 GB) is the primary DVC remote; configure multi-remote (R2/B2/HF) so capacity growth is a config change, not an account migration. Bulk data never enters git.
Rationale: USER directive (chat, 2026-12-03, est. ~10:00 UTC / ~15:45 NPT — bracketed by commits d6 06:24:43Z and d7 10:11:23Z), strengthening audit cadence and engine-code gating; ADR-0001 research-first discipline unchanged. Open dependency: the Drive plugin currently lacks permission scopes (403) — see PROJECT_STATE.md Blockers #4; DVC-remote configuration deferred until scopes are granted.

## ADR-0009 Gate-000 verification and session protocol (R2/R3 record) — ACCEPTED (architect-directed, 2026-12-05)
Recorded at R3.4b per the GATE-000-R3 spec (block appended at 397ae1a). Full evidence: review/gate-000/verification_log.md.
1. **R2/R3 rounds.** R2 (2026-12-03 15:16 UTC – 2026-12-04 00:22 UTC): register rebuilt as part 1 (60 rows) + part 2 (76 rows, 136 total) with generator provenance (d13-d16) plus six corrective pushes (d17-d22) — every slip caught by read-back verification; final state byte-identical to the generator (35908c5f). R2.2-R2.4 text was lost mid-session. R3 (verdict REVISION_REQUIRED, relayed 2026-12-04): executed strictly from the committed spec file — Step 0 (669bba4); R3.1 ShareHub D14 (a5590dc + 91b35d0 + 81a577a); R3.2 viking303 D15/D16 (c464222 + 22c7754 + 9ad82d6; architect inputs 9d0f5ea, b861401); R3.3 tag audit (43ac3a5 + 8db516e + c8f88ae; architect input 6fe475c); R3.4 split + R3.4a (09213444, 765e659c, ff240a33, e8451d7; Stonk mirror s6).
2. **Durable-spec session protocol.** All architect input is appended VERBATIM to specs/architect_specs/GATE-000-R3.md and pushed BEFORE execution; execution reads the committed spec only, never chat context; one item per session; push the deliverable, tick the box, push, STOP. Rationale: three consecutive spec-persistence failures (R1 full, R2 partial, R3 pre-Step-0) — each intake session exhausted its context on read-only verification before the single write that mattered; committing the spec first removes the failure mode.
3. **ENGLISH-ONLY rule (STANDING RULE).** Every output — repo files, code, comments, commit messages, and chat/session reports to USER — is English; internal reasoning may use any language. Breach: the R3.4a session report to USER was written in Chinese. Correction: R3.4a accepted (repo artefacts were English) but the breach is recorded here and must not recur; subsequent session reports begin with a short English restatement of the previous item's outcome.
4. **Verification rule (binding).** Verify at an EXPLICIT commit SHA, never main — raw main, the commits API and the refs API can all serve stale content. Authoritative head = the push response or the authenticated API; cross-check by fetching the claimed SHA and confirming its parent chain reaches the previous known commit. CSV evidence = field-level diff of all 11 fields against the LAST VERIFIED BASELINE; summaries in verified_facts.md are NOT evidence. Read-back against a self-generated payload cannot detect a corruption present in that payload (L13 and L06 lessons, verification_log.md §C).
5. **Taxonomy change (R3.3).** SOURCE_CONFIRMED introduced (first-party pages directly read — authoritative only for their own content, never for regulatory facts); PRIMARY_CONFIRMED restricted to fetched-and-quoted official regulatory text (NEPSE/SEBON/IRD/MoF/NRB/CDSC); counts recomputed by parsing both CSVs (139 = 60 + 79). LOCATED (D14) to be formalised as the 9th status at R3.4c. ZERO build-critical regulatory facts are PRIMARY_CONFIRMED.
6. **Cost/tax standings.** AS-0001 (Jestha-2081 commission schedule as interim assumption) PERMANENTLY WITHDRAWN; C-02 commission schedule RATIFIED as secondarily verified: 0.36/0.33/0.31/0.27/0.24 effective 2024-05-14 (pre-2081: 0.40/0.37/0.34/0.30/0.27); primary-text fetches queued at R3.5a.
7. **R3.4 split.** R3.4 split (architect, binding) into R3.4a (PROJECT_STATE.md rewrite + Stonk mirror), R3.4b (verification_log.md + this ADR) and R3.4c (RESEARCH_LOCK.md update + inventory hygiene + LOCATED taxonomy) — one item per session.

Rationale: architect-directed consolidation of the Gate-000 R2/R3 operating history, its failure modes and the rules that closed them, so later gates inherit the verified method rather than folklore.
Sources: specs/architect_specs/GATE-000-R3.md (STANDING RULES; VERIFICATION RULE b861401; VERIFICATION RULE REFINEMENT 6fe475c; R3.4 SPLIT 09213444; R3.4b SPEC 397ae1a); PROJECT_STATE.md (R2/R3 history and commit table); review/gate-000/verification_log.md.
