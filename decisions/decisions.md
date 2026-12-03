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
