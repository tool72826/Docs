# PROJECT_STATE — STONK / Docs

Last updated: 2026-12-03T10:58:00Z / 2026-12-03T16:43:00+05:45 (NPT) — timestamps use GitHub server time (see Repos §Clock note)
Maintainer: GLM (implementer, GitHub `tool72826`). This file is the cross-session memory; read it first on session start. Mirrored to STONK/PROJECT_MEMORY.md.

## Current gate
**GATE 000 (Research Lock)** — research complete, verdict **PASS_WITH_CONDITIONS**; **published to both repos on 2026-12-03 (05:12–06:24 UTC / 10:57–12:09 NPT)**. **Architect verdict received (relayed by USER between commits d6 06:24:43Z and d7 10:11:23Z — est. ~10:00 UTC / ~15:45 NPT): revision round R1 with numbered fixes R1.1–R1.6**, delivered together with Workflow Amendment v2.1 (recorded as ADR-0008). **Status: BLOCKED — WAITING_R1_SPEC**: the R1.1–R1.6 fix text was not preserved across the session context handoff and exists nowhere GLM can read (evidence: Blockers #3). Per ADR-0008 #3, GLM executes the Architect spec and does not define scope itself, so no fixes were invented or executed. Gate 000 remains open; no Gate 001 work; overall status **WAITING_ARCHITECT_REVIEW** (no self-approval: Gate 000 closes only on the Architect's verdict relayed by the user). **Standing research queue executed 2026-12-03 (see Done): C-02/C-03/C-07 RESOLVED, literature verified, RL-on-NEPSE answered — Gate 000 evidence strengthened while the R1 spec is awaited.**

## Repos
- `tool72826/Docs` (public) — https://github.com/tool72826/Docs — audit surface: 15 research/state files + delivery MANIFEST at review/gate-000/ (16 files on `main`).
- `tool72826/Stonk` (private) — https://github.com/tool72826/Stonk — GitHub displays the contract name STONK as "Stonk". Contains PROJECT_MEMORY.md (mirror), README.md, .gitignore. **No engine code exists.**
- Both repos were created manually by the USER on 2026-12-03T04:47–04:48Z, after `create_repository` returned 403 (the connected GitHub integration lacks repo-creation scope).
- Tooling note (2026-12-03): `get_file_contents` on both repos fails — the contents API returns 64-hex SHA-256 blob SHAs and the connected GitHub tool validates 40-hex SHA-1. Pushes (`push_files`), commit listings (`list_commits`) and directory listings work; remote file content is verified via `list_commits`/`get_commit` or taken from the local staging copy (`download/gate-000/`, sha256-verified in sync with the delivered bundle).
- Clock note (updated 2026-12-03T10:58Z): the ~3 h skew observed earlier (d7: content stamped "07:10Z" by the sandbox was committed at 10:11:23Z per GitHub) was an artifact of the **previous sandbox instance**. The current instance matches GitHub server time within ~1 min (s4: content stamped 10:32:00Z was committed at 10:35:27Z; subsequent date checks concur). GitHub commit timestamps remain authoritative.

## Blockers
1. ~~Repos could not be created (403 — no repo-creation scope)~~ **RESOLVED 2026-12-03**: repos created manually by USER; staged bundle pushed as the initial content of both repos (commits below).
2. ~~Web research budget exhausted (15 calls)~~ **RESOLVED 2026-12-03 (verification session, 11 web calls)**: literature verification + queued source verification executed — see Done; 76 new register rows (A38–A57, B24–B32, D01–D13, L01–L34).
3. **R1.1–R1.6 spec lost in session context handoff (BLOCKED; recorded 2026-12-03 ~10:05 UTC, GitHub time)**: the Architect's Gate 000 revision list (fixes R1.1–R1.6) reached GLM only in a chat message truncated by the session context limit. Searched, not found: Docs repo (no commit after d6 at 06:24:43Z; no open issues), Stonk repo (no commit after s2), local staging `download/gate-000/` (all files pre-date the verdict), `upload/` (empty), Google Drive (scope denied, #4). Verbatim re-paste requested from USER. Until it arrives no R1 fixes are executed — GLM does not fabricate or self-define scope (ADR-0008 #3).
4. **Google Drive plugin lacks scopes (2026-12-03)**: every Drive call returns 403 `ACCESS_TOKEN_SCOPE_INSUFFICIENT` — the plugin was connected without all permission boxes checked (re-probed this session, 10:35 UTC: still denied). Amendment v2.1 (ADR-0008 #4) designates Drive (15 GB) the primary DVC remote. USER action needed: disconnect and reconnect the plugin on the Plugins page with all permissions granted; no Drive operations until then.

## Done
- **Research session** (2026-12-03 03:46–05:10 UTC): passes A (rules) + B (costs/tax) — 60-source register with verbatim quotes; C-01 (CGT) resolved as date-windowed regimes; C-02/C-03/C-07 open. C (data): inventory + feasibility (audit = Gate 002). D (literature): candidate bibliography published UNVERIFIED with queued queries. E (architecture): constraints, ADR-0001..0007, safety/compliance.
- **Publish session** (2026-12-03 05:12–06:24 UTC): bundle pushed as 7 commits (d1–d5 Docs, s1–s2 Stonk); SHA-256 manifest published at Docs/review/gate-000/MANIFEST.md; WAITING_ARCHITECT_REVIEW set in both repos. Local staging copy kept at `download/gate-000/`.
- **R1 intake session** (2026-12-03 ~10:05–10:20 UTC / ~15:50–16:05 NPT, GitHub time): USER relayed Architect verdict = Gate 000 revision round R1 (fixes R1.1–R1.6; text lost — Blockers #3) + Workflow Amendment v2.1 → recorded as ADR-0008; §Commits completed with d5/d6/s2 SHAs (fetched via `list_commits`); BLOCKED state published (d7, s3). No R1 fixes executed (spec unavailable); no Gate 001 work. MANIFEST.md remains the frozen snapshot of the 19-file Gate 000 delivery (d5, typo-fix d6); post-delivery deltas are tracked in §Commits.
- Fact tag counts (register rows, after the verification pass): SECONDARY 65 / SECONDARY_VERIFIED 34 / PRIMARY_CONFIRMED 25 / CONFLICTED 5 (legacy claims A11, A12, B09, B11, B15 — captured at access time; the underlying conflicts C-02/C-03 are RESOLVED in conflicts.md and C-01's gazette-date residual is open) / PRIMARY_PENDING 4 (A33, A34, B19, B25) / UNKNOWN 3 (136 rows total).
- **Verification session** (2026-12-03 10:36–10:45 UTC / 16:21–16:30 NPT, 11 web calls: 8 search batches + 3 fetches):
  - **C-02 RESOLVED**: current commission = **0.36/0.33/0.31/0.27/0.24** (min Rs 10) effective Jestha 1, 2081 (2024-05-14) via SEBON's 10% cut (board decision announced 2024-05-07); the 0.40/0.37/0.34 "Jestha-2081" figures were the PRE-2081 schedule [B24, A45 broker rate card, B31, B04, A46, A47, A48]. AS-0001 factually superseded (resolved schedule is ~10% lower); Architect decision on ADR-0007/AS-0001 pending.
  - **C-03 RESOLVED**: pre-2026-04-20 circuit breakers were time-tiered 4% (11:00–12:00 → 20-min halt) / 5% (12:00–13:00 → 40-min halt) / 6% (after 13:00 → day stop), active at least through 2025-09-18 [A38–A41].
  - **C-07 RESOLVED (secondary, 5 sources)**: close-out penalty = 20% of trade value; EDIS deadline T+1 [A24, A50–A53]; FY-wise close-out breakdown + Auto-EDIS feasibility (Nov 2026) [A25].
  - **C-01 improved**: IRD FY 2083/84 rate page located (PDF pending, B25); gazette publication of the 50% exemption corroborated (B28, B29); 21-point plan dated 2026-09-14 (B32); gazette-date residual (Asoj 5 vs Bhadra 31) still open.
  - **Literature verified (D)**: all offline-RL/safe-RL/RL-trading citations confirmed with venues and links (BCQ, CQL, IQL, Decision Transformer, d3rlpy, FinRL, Qlib, Garcia & Fernández, Alshiekh, C51, IQN, Nevmyvaka, Kolm & Ritter). **RL-on-NEPSE: EXISTS** (TUCL 2022 Double-DQN thesis on 4 NEPSE banks [L01]; RG BFI RL paper [L02]). NEPSE studies verified: weak-form inefficiency (multiple), ML forecasting incl. Malla 2026 XGBoost walk-forward (arXiv:2601.08896), herding (SAGE 2025), GARCH (incl. NRB-hosted), calendar anomalies (Joshi 2005, NRB-hosted), China analogs.
  - **Data sources (C)**: NRB forex API v1 verified (base URL + GET /rates) [D05]; NepseAPI-Unofficial verified (MIT, active 2026-11-25, MCP server, educational-use clause) [D01]; zeutonx/NEPSE-Data Kaggle dataset verified (655 cos since 1997, dividends, corporate actions — survivorship audit target vs ≈362 listed [D03, D09]); NepseAlpha floorsheet-history (stock+broker) [D07]; NEPSE official paid DATA API exists [D11]; licensed provider Source Code [D12].
  - Files updated: source_register.csv (60→136 rows), conflicts.md, verified_facts.md, cost_tax_model.md (worked example recomputed: friction ≈ 1.52% of sale value), regulatory_timeline.md, data_source_inventory.md, literature/×2. Register access times are per-search-batch estimates within the 10:36–10:45 UTC window (anchors: s4 commit 10:35:27Z; post-pass check 10:45:16Z).

## Key findings (one-liners)
- Week/hours: Mon–Fri from 2026-04-06 (was Sun–Thu); sessions unchanged (11:00–15:00, pre-open 10:30–11:00).
- Band ±15% and new circuit breakers (5% first-2h→15min halt; 8%→day close) both effective 2026-04-20.
- CGT conflict RESOLVED: three date-windowed regimes; current (≥2026-09-22): 5% short / 3.75% long (resident individuals, final tax, WACC basis).
- SEBON (Aug 2026) suspended AI-based order entry → engine is decision-support only (already contract policy).
- T+2 stands; intraday/short/SLB/margin not live (draft regs Nov 2026).

## Decisions (see decisions/decisions.md)
ADR-0001 research-first (fixed); ADR-0002 long-only+cash; ADR-0003 human tickets/no auto orders; ADR-0004 effective-dated configs; ADR-0005 backtester single truth; ADR-0006 offline/bandit RL sequencing; ADR-0007 interim assumptions AS-0001..AS-0005 (all PROPOSED, need Architect); ADR-0008 Workflow Amendment v2.1 (ACCEPTED — USER directive 2026-12-03).

## Open conflicts / conditions for Architect (updated 2026-12-03)
~~C-02 commission schedule~~ RESOLVED (0.36/0.33/0.31/0.27/0.24 since 2024-05-14); ~~C-03 pre-Apr-2026 circuit breakers~~ RESOLVED (time-tiered 4%/5%/6%); ~~C-07 close-out magnitude~~ RESOLVED at secondary level (20%, 5 sources); **remaining open**: C-01 primary confirmation (IRD PDF B25; gazette text + Asoj-5-vs-Bhadra-31 date residual) and primary texts for C-02 (SEBON directive) / C-07 (CDSC bylaw) / calendar-band notices — all queued as Gate 002 fetches. AS-0001..AS-0005 approvals (AS-0001 now factually superseded by the C-02 resolution — decision is the Architect's). Literature verification plan: EXECUTED.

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
| d8 | Docs | `1af6bfab817bc220a8db946b7085426d8291613bae31e131766d8a878257d71c` | PROJECT_STATE.md + decisions/decisions.md: timestamp corrections to GitHub server time (sandbox clock ~3 h behind), d7/s3 SHAs logged |
| s4 | Stonk | `a2ff07be612dba7a3b5cbb9ab0093c3e3c9fb5d1072d88c441c3996260f485a0` | PROJECT_MEMORY.md mirror update (timestamps + SHAs) |
| d9 | Docs | `6a08c71372d71730d69bd33609b9b9aca245fb2a96a8bda2bc689f56be6e2e65` | research/conflicts.md + research/verified_facts.md (verification pass: C-02/C-03/C-07 resolved, C-01 improved) |
| d10 | Docs | `368f83c4ddbacbbb8f0c0898eab85efc777d6ddf9e13faf207b98b58fc775f89` | research/{cost_tax_model, regulatory_timeline, data_source_inventory}.md (verification pass) |
| d11 | Docs | `d50bf00320d9c026ae70ee6b560fcd5348062fc51b8c6689735f0536ae0f5662` | research/literature/×2 rewritten (all citations VERIFIED; RL-on-NEPSE ANSWERED) |
| d12 | Docs | (this commit) | PROJECT_STATE.md (verification-session log; commit table completion) |
| d13 | Docs | (follows d12) | source_register.csv: +76 verification-pass rows (A38–A57, B24–B32, D01–D13, L01–L34) — large-file push |
| s5 | Stonk | (follows d13) | PROJECT_MEMORY.md mirror update |

A file cannot contain its own commit SHA: the d5/d6/s2/d7/s3/d8/s4/d9/d10/d11 SHAs above were fetched via `list_commits` / push results (latest fetch this session, 11:12 UTC); the d12/d13/s5 SHAs are recorded in the session report to USER (chat log) and will be logged here at next session start.

## Next steps (ordered)
1. **USER**: re-paste the Architect's R1.1–R1.6 fix list verbatim (lost in context handoff — Blockers #3).
2. **USER**: reconnect the Google Drive plugin with all permissions granted (Blockers #4; required for the ADR-0008 #4 DVC remote).
3. GLM: on receipt of the R1.1–R1.6 list, execute exactly the specified fixes; push deltas to Docs after each task completion (ADR-0008 #1); return to WAITING_ARCHITECT_REVIEW. No Gate 001.
4. GLM (Gate 002 fetch queue, on gate opening): IRD FY 2083/84 PDF (B25); Nepal Gazette text for the 50% CGT exemption + Asoj-5-vs-Bhadra-31 date (C-01); SEBON commission directive (C-02 primary); CDSC bylaw (C-07 primary); NEPSE notice texts (week/band/CB); SEBON AI-order directive text.
5. On APPROVED: Gate 001 — skeleton + CI, reachability tests only, branch `gate/001-skeleton`; scope as fixed by the Architect (review_pack §11 was a proposal).

## Do-not-build reminder
No engine code, no order automation, no data pipelines, no RL, no corporate-action adjustment logic until the corresponding gates pass (full list in RESEARCH_LOCK.md).
