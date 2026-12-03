# PROJECT_STATE — STONK / Docs

Last updated: 2026-12-03T05:55:00Z / 2026-12-03T11:40:00+05:45 (NPT)
Maintainer: GLM (implementer, GitHub `tool72826`). This file is the cross-session memory; read it first on session start. Mirrored to STONK/PROJECT_MEMORY.md.

## Current gate
**GATE 000 (Research Lock)** — research complete, verdict **PASS_WITH_CONDITIONS**; **published to both repos on 2026-12-03 (05:12–05:55 UTC / 10:57–11:40 NPT)**. Status: **WAITING_ARCHITECT_REVIEW**. No self-approval: Gate 000 closes only on the Architect's verdict relayed by the user.

## Repos
- `tool72826/Docs` (public) — https://github.com/tool72826/Docs — audit surface: 15 research/state files + delivery MANIFEST at review/gate-000/ (16 files on `main`).
- `tool72826/Stonk` (private) — https://github.com/tool72826/Stonk — GitHub displays the contract name STONK as "Stonk". Contains PROJECT_MEMORY.md (mirror), README.md, .gitignore. **No engine code exists.**
- Both repos were created manually by the USER on 2026-12-03T04:47–04:48Z, after `create_repository` returned 403 (the connected GitHub integration lacks repo-creation scope).

## Blockers
1. ~~Repos could not be created (403 — no repo-creation scope)~~ **RESOLVED 2026-12-03**: repos created manually by USER; staged bundle pushed as the initial content of both repos (commits below).
2. **Web research budget exhausted (15 calls)** in the research session: literature verification (D) and primary-source fetches (NEPSE notice, SEBON directive text, Finance Act 2083/Gazette/IRD, CDSC bylaws, NepseUnofficialApi / NepseAPI-Unofficial repos, NepseAlpha export, NRB endpoints) remain queued. First research action next session.

## Done
- **Research session** (2026-12-03 03:46–05:10 UTC): passes A (rules) + B (costs/tax) — 60-source register with verbatim quotes; C-01 (CGT) resolved as date-windowed regimes; C-02/C-03/C-07 open. C (data): inventory + feasibility (audit = Gate 002). D (literature): candidate bibliography published UNVERIFIED with queued queries. E (architecture): constraints, ADR-0001..0007, safety/compliance.
- **Publish session** (2026-12-03 05:12–05:55 UTC): bundle pushed as 7 commits (d1–d5 Docs, s1–s2 Stonk); SHA-256 manifest published at Docs/review/gate-000/MANIFEST.md; WAITING_ARCHITECT_REVIEW set in both repos. Local staging copy kept at `download/gate-000/`.
- Fact tag counts (register rows): SECONDARY_VERIFIED 28 / SECONDARY 21 / CONFLICTED 5 / UNKNOWN 3 / PRIMARY_PENDING 3 (60 rows total).

## Key findings (one-liners)
- Week/hours: Mon–Fri from 2026-04-06 (was Sun–Thu); sessions unchanged (11:00–15:00, pre-open 10:30–11:00).
- Band ±15% and new circuit breakers (5% first-2h→15min halt; 8%→day close) both effective 2026-04-20.
- CGT conflict RESOLVED: three date-windowed regimes; current (≥2026-09-22): 5% short / 3.75% long (resident individuals, final tax, WACC basis).
- SEBON (Aug 2026) suspended AI-based order entry → engine is decision-support only (already contract policy).
- T+2 stands; intraday/short/SLB/margin not live (draft regs Nov 2026).

## Decisions (see decisions/decisions.md)
ADR-0001 research-first (fixed); ADR-0002 long-only+cash; ADR-0003 human tickets/no auto orders; ADR-0004 effective-dated configs; ADR-0005 backtester single truth; ADR-0006 offline/bandit RL sequencing; ADR-0007 interim assumptions AS-0001..AS-0005 (all PROPOSED, need Architect).

## Open conflicts / conditions for Architect
C-02 commission schedule; C-03 pre-Apr-2026 circuit breakers; C-07 close-out magnitude; primary confirmation of C-01 CGT windows + gazette date (Asoj 5 vs Bhadra 31, 2083); AS-0001..AS-0005 approvals; literature verification plan.

## Commits (Gate 000 delivery, 2026-12-03, branch `main` in both repos)
| ID | Repo | Commit SHA | Content |
| --- | --- | --- | --- |
| d1 | Docs | `7e865b0a5e24f75a116759c222d06464ae11653488792614a9497b7f8bf85654` | README.md (repo init; published status) |
| d2 | Docs | `8d01243a85545b427f064d8aa0b839390b59f05865bf6ac208029c4958bdee40` | source_register.csv + RESEARCH_LOCK.md |
| d3 | Docs | `ae9ff1886027fd7d0091a8bd48429d26b456ebdc3731914bf278553d8acfbbf1` | research/{verified_facts, conflicts, cost_tax_model, regulatory_timeline, data_source_inventory}.md |
| d4 | Docs | `5aabe57f8c7bba8dbfb7d8ebf9bc7250fde7030f2456c389cb75ca2f72b7539f` | research/literature/×2 + architecture/ + safety/ + decisions/ |
| s1 | Stonk | `09345543c2b98f5c2f8e0c0449fb0893e0e97fbd513ca1f2ed234b90200c0e69` | README.md + .gitignore (repo init) |
| d5 | Docs | (this commit) | review/gate-000/review_pack.md + PROJECT_STATE.md + review/gate-000/MANIFEST.md |
| s2 | Stonk | (follows d5) | PROJECT_MEMORY.md (mirror) |

A file cannot contain its own commit SHA: the d5/s2 SHAs are recorded in the delivery report (chat log to USER) and will be logged here at next session start.

## Next steps (ordered)
1. **ARCHITECT**: review [review/gate-000/review_pack.md](review/gate-000/review_pack.md) — verdict APPROVED / APPROVED_WITH_CONDITIONS / REVISION_REQUIRED / BLOCKED (relay via USER).
2. GLM (next research session): run the queued primary/literature verification queries; update register/facts; commit deltas to Docs.
3. On APPROVED: Gate 001 — skeleton + CI, reachability tests only, branch `gate/001-skeleton`.

## Do-not-build reminder
No engine code, no order automation, no data pipelines, no RL, no corporate-action adjustment logic until the corresponding gates pass (full list in RESEARCH_LOCK.md).
