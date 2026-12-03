# PROJECT_STATE — STONK / Docs

Last updated: 2026-12-03T10:20:00Z / 2026-12-03T16:05:00+05:45 (NPT) — timestamps use GitHub server time (see Repos §Tooling note)
Maintainer: GLM (implementer, GitHub `tool72826`). This file is the cross-session memory; read it first on session start. Mirrored to STONK/PROJECT_MEMORY.md.

## Current gate
**GATE 000 (Research Lock)** — research complete, verdict **PASS_WITH_CONDITIONS**; **published to both repos on 2026-12-03 (05:12–06:24 UTC / 10:57–12:09 NPT)**. **Architect verdict received (relayed by USER between commits d6 06:24:43Z and d7 10:11:23Z — est. ~10:00 UTC / ~15:45 NPT): revision round R1 with numbered fixes R1.1–R1.6**, delivered together with Workflow Amendment v2.1 (recorded as ADR-0008). **Status: BLOCKED — WAITING_R1_SPEC**: the R1.1–R1.6 fix text was not preserved across the session context handoff and exists nowhere GLM can read (evidence: Blockers #3). Per ADR-0008 #3, GLM executes the Architect spec and does not define scope itself, so no fixes were invented or executed. Gate 000 remains open; no Gate 001 work; overall status **WAITING_ARCHITECT_REVIEW** (no self-approval: Gate 000 closes only on the Architect's verdict relayed by the user).

## Repos
- `tool72826/Docs` (public) — https://github.com/tool72826/Docs — audit surface: 15 research/state files + delivery MANIFEST at review/gate-000/ (16 files on `main`).
- `tool72826/Stonk` (private) — https://github.com/tool72826/Stonk — GitHub displays the contract name STONK as "Stonk". Contains PROJECT_MEMORY.md (mirror), README.md, .gitignore. **No engine code exists.**
- Both repos were created manually by the USER on 2026-12-03T04:47–04:48Z, after `create_repository` returned 403 (the connected GitHub integration lacks repo-creation scope).
- Tooling note (2026-12-03): `get_file_contents` on both repos fails — the contents API returns 64-hex SHA-256 blob SHAs and the connected GitHub tool validates 40-hex SHA-1. Pushes (`push_files`), commit listings (`list_commits`) and directory listings work; remote file content is verified via `list_commits`/`get_commit` or taken from the local staging copy (`download/gate-000/`, sha256-verified in sync with the delivered bundle).
- Clock note (2026-12-03): the GLM sandbox UTC clock runs ~3 h behind GitHub server time (evidence: content timestamped "07:10Z" by the sandbox was committed at 10:11:23Z per GitHub — commit d7). GitHub commit timestamps are authoritative; all times in this file are on GitHub time.

## Blockers
1. ~~Repos could not be created (403 — no repo-creation scope)~~ **RESOLVED 2026-12-03**: repos created manually by USER; staged bundle pushed as the initial content of both repos (commits below).
2. **Web research budget exhausted (15 calls)** in the research session: literature verification (D) and primary-source fetches (NEPSE notice, SEBON directive text, Finance Act 2083/Gazette/IRD, CDSC bylaws, NepseUnofficialApi / NepseAPI-Unofficial repos, NepseAlpha export, NRB endpoints) remain queued. First research action next session.
3. **R1.1–R1.6 spec lost in session context handoff (BLOCKED; recorded 2026-12-03 ~10:05 UTC, GitHub time)**: the Architect's Gate 000 revision list (fixes R1.1–R1.6) reached GLM only in a chat message truncated by the session context limit. Searched, not found: Docs repo (no commit after d6 at 06:24:43Z; no open issues), Stonk repo (no commit after s2), local staging `download/gate-000/` (all files pre-date the verdict), `upload/` (empty), Google Drive (scope denied, #4). Verbatim re-paste requested from USER. Until it arrives no R1 fixes are executed — GLM does not fabricate or self-define scope (ADR-0008 #3).
4. **Google Drive plugin lacks scopes (2026-12-03)**: every Drive call returns 403 `ACCESS_TOKEN_SCOPE_INSUFFICIENT` — the plugin was connected without all permission boxes checked. Amendment v2.1 (ADR-0008 #4) designates Drive (15 GB) the primary DVC remote. USER action needed: disconnect and reconnect the plugin on the Plugins page with all permissions granted; no Drive operations until then.

## Done
- **Research session** (2026-12-03 03:46–05:10 UTC): passes A (rules) + B (costs/tax) — 60-source register with verbatim quotes; C-01 (CGT) resolved as date-windowed regimes; C-02/C-03/C-07 open. C (data): inventory + feasibility (audit = Gate 002). D (literature): candidate bibliography published UNVERIFIED with queued queries. E (architecture): constraints, ADR-0001..0007, safety/compliance.
- **Publish session** (2026-12-03 05:12–06:24 UTC): bundle pushed as 7 commits (d1–d5 Docs, s1–s2 Stonk); SHA-256 manifest published at Docs/review/gate-000/MANIFEST.md; WAITING_ARCHITECT_REVIEW set in both repos. Local staging copy kept at `download/gate-000/`.
- Fact tag counts (register rows): SECONDARY_VERIFIED 28 / SECONDARY 21 / CONFLICTED 5 / UNKNOWN 3 / PRIMARY_PENDING 3 (60 rows total).
- **R1 intake session** (2026-12-03 ~10:05–10:20 UTC / ~15:50–16:05 NPT, GitHub time): USER relayed Architect verdict = Gate 000 revision round R1 (fixes R1.1–R1.6; text lost — Blockers #3) + Workflow Amendment v2.1 → recorded as ADR-0008; §Commits completed with d5/d6/s2 SHAs (fetched via `list_commits`); BLOCKED state published (d7, s3). No R1 fixes executed (spec unavailable); no Gate 001 work. MANIFEST.md remains the frozen snapshot of the 19-file Gate 000 delivery (d5, typo-fix d6); post-delivery deltas are tracked in §Commits.

## Key findings (one-liners)
- Week/hours: Mon–Fri from 2026-04-06 (was Sun–Thu); sessions unchanged (11:00–15:00, pre-open 10:30–11:00).
- Band ±15% and new circuit breakers (5% first-2h→15min halt; 8%→day close) both effective 2026-04-20.
- CGT conflict RESOLVED: three date-windowed regimes; current (≥2026-09-22): 5% short / 3.75% long (resident individuals, final tax, WACC basis).
- SEBON (Aug 2026) suspended AI-based order entry → engine is decision-support only (already contract policy).
- T+2 stands; intraday/short/SLB/margin not live (draft regs Nov 2026).

## Decisions (see decisions/decisions.md)
ADR-0001 research-first (fixed); ADR-0002 long-only+cash; ADR-0003 human tickets/no auto orders; ADR-0004 effective-dated configs; ADR-0005 backtester single truth; ADR-0006 offline/bandit RL sequencing; ADR-0007 interim assumptions AS-0001..AS-0005 (all PROPOSED, need Architect); ADR-0008 Workflow Amendment v2.1 (ACCEPTED — USER directive 2026-12-03).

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
| d5 | Docs | `42adba2937a43dc9d1fccd4b198219058aa784227ccdffbf0de0b3963647a6c3` | review/gate-000/review_pack.md + PROJECT_STATE.md + review/gate-000/MANIFEST.md |
| s2 | Stonk | `0bafaa32772291d08d684cd3fded8caa10dfa8981fef65035e65fd48ebcc5dbc` | PROJECT_MEMORY.md (mirror) |
| d6 | Docs | `35c64d5054647d962f6aa08121e5099fe4f739c61f60ba3d47f2e1b97fb8162a` | MANIFEST.md typo fix (cost_tax_model.md hash char 2, ebe3→ede3; file content sha256-verified OK) |
| d7 | Docs | `1906c424808ca39119f618afc361a3daf37af149bcf5ab0f5587f0b54eaa95fa` | PROJECT_STATE.md (R1 intake, BLOCKED, §Commits completion) + decisions/decisions.md (ADR-0008) |
| s3 | Stonk | `0af53039a189c78946d760d1078de1ed4de7d1b149aff93a6ef8b785fc4f1e13` | PROJECT_MEMORY.md (mirror update) |
| d8 | Docs | (this commit) | PROJECT_STATE.md + decisions/decisions.md: timestamp corrections to GitHub server time (sandbox clock ~3 h behind), d7/s3 SHAs logged |
| s4 | Stonk | (follows d8) | PROJECT_MEMORY.md mirror update (timestamps + SHAs) |

A file cannot contain its own commit SHA: the d5/d6/s2/d7/s3 SHAs above were fetched via `list_commits` (session start, ~10:04 UTC GitHub time); the d8/s4 SHAs are recorded in the session report to USER (chat log) and will be logged here at next session start.

## Next steps (ordered)
1. **USER**: re-paste the Architect's R1.1–R1.6 fix list verbatim (lost in context handoff — Blockers #3).
2. **USER**: reconnect the Google Drive plugin with all permissions granted (Blockers #4; required for the ADR-0008 #4 DVC remote).
3. GLM: on receipt of the R1.1–R1.6 list, execute exactly the specified fixes; push deltas to Docs after each task completion (ADR-0008 #1); return to WAITING_ARCHITECT_REVIEW. No Gate 001.
4. GLM (standing queue — first research action of the next research window): primary/literature verification queries; update register/facts; commit deltas to Docs.
5. On APPROVED: Gate 001 — skeleton + CI, reachability tests only, branch `gate/001-skeleton`; scope as fixed by the Architect (review_pack §11 was a proposal).

## Do-not-build reminder
No engine code, no order automation, no data pipelines, no RL, no corporate-action adjustment logic until the corresponding gates pass (full list in RESEARCH_LOCK.md).
