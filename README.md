# Docs — STONK Public Research & Audit Surface

Public documentation, research and audit repository for **STONK**, a private quantitative research/decision-support engine for the Nepal Stock Exchange (NEPSE). This repo contains **no engine code** and **no trading automation**. It is the audit trail the Architect reviews, gate by gate.

## Status
- Gate 000 (Research Lock): research complete, verdict **PASS_WITH_CONDITIONS**; published 2026-12-03 — status **WAITING_ARCHITECT_REVIEW**. See [PROJECT_STATE.md](PROJECT_STATE.md) and [RESEARCH_LOCK.md](RESEARCH_LOCK.md).

## Start here
1. [PROJECT_STATE.md](PROJECT_STATE.md) — session memory, current gate, blockers, next steps
2. [RESEARCH_LOCK.md](RESEARCH_LOCK.md) — Gate 000 verdict, build-critical facts, conditions, do-not-build list
3. [source_register.csv](source_register.csv) — every source with verbatim quotes, access times (UTC/NPT), per-claim status
4. [review/gate-000/review_pack.md](review/gate-000/review_pack.md) — Architect review pack

## Research index
- [research/verified_facts.md](research/verified_facts.md) — facts tagged PRIMARY_CONFIRMED / SECONDARY_VERIFIED / CONFLICTED / UNKNOWN
- [research/conflicts.md](research/conflicts.md) — conflicts register (incl. the resolved CGT rate conflict)
- [research/cost_tax_model.md](research/cost_tax_model.md) — effective-dated fees/commission/CGT model
- [research/regulatory_timeline.md](research/regulatory_timeline.md) — dated regulatory changes (2024–2026)
- [research/data_source_inventory.md](research/data_source_inventory.md) — data source inventory & audit status
- [research/literature/](research/literature/) — RL/offline-RL/safe-RL and NEPSE-studies bibliographies (UNVERIFIED until the queued pass runs)

## Governance
- [architecture/architecture_constraints.md](architecture/architecture_constraints.md)
- [decisions/decisions.md](decisions/decisions.md) — ADR-0001..0007
- [safety/compliance.md](safety/compliance.md) — compliance posture (incl. the Aug 2026 SEBON AI-order directive)

## Ground rules
- Facts are tagged; build-critical facts require PRIMARY_CONFIRMED or approved ASSUMPTION. No self-approval: gates close only on the Architect's verdict relayed by the user.
- No secrets, tokens, credentials, personal accounts or holdings in any repo. No bulk raw market data here (sanitized samples ≤50 rows only).
- This repository is research documentation only. Nothing here is investment advice, and no component of the project places orders: the engine is decision support with human-approved tickets only.
