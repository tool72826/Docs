# PROJECT_STATE — STONK / Docs

Last updated: 2026-12-05 (R3.4a session; this update's own commit timestamp is authoritative) — timestamps use GitHub server time (see Repos §Clock note)
Maintainer: GLM (implementer, GitHub `tool72826`). This file is the cross-session memory; read it first on session start. Mirrored to STONK/PROJECT_MEMORY.md.

## Current gate
**GATE 000 (Research Lock)** — research complete, verdict **PASS_WITH_CONDITIONS**; published to both repos on 2026-12-03 (05:12–06:24 UTC / 10:57–12:09 NPT). Gate 000 remains **OPEN**; no Gate 001; no engine code. Current round: **R3** (verdict **REVISION_REQUIRED**, relayed by USER on 2026-12-04 after commit 35908c5f 00:22:31Z) — **IN PROGRESS**. End state after all R3 checklist boxes are ticked: **WAITING_ARCHITECT_REVIEW** (no self-approval: Gate 000 closes only on the Architect's verdict relayed by the user).

**R3 protocol (durable spec)**: the R3 verdict is committed VERBATIM as `specs/architect_specs/GATE-000-R3.md` (Step 0, 669bba4, 2026-12-04T03:20:25Z). All R3 execution reads that file only, never chat context; one item per session; push after each item; check off each completed item in the spec file and push; architect assessment blocks are appended to that file verbatim and executed from there.

**R3 progress (verified at explicit SHAs, never main):**
- **Step 0 DONE** (669bba4): spec committed verbatim — the durable spec that ended the spec-persistence failure mode.
- **R3.1 DONE** (a5590dc + correction 91b35d0 + tick 81a577a): ShareHub API suite registered as D14 (status LOCATED; source_type user_provided_inventory) in source_register_part2.csv + ShareHub section in research/data_source_inventory.md with mandatory caveats (isAdjust non-functional → unadjusted prices; time=ALL monthly bars; ms vs s timestamps; 918-security mini-screener snapshot policy). Register 137 rows at 91b35d0 (baseline + D14).
- **R3.2 DONE** (c464222 + L13-fix 22c7754 + tick 9ad82d6; architect inputs 9d0f5ea, b861401): viking303 registered as two rows — D15 Kaggle floorsheet backfill (CC0) + D16 GitHub ongoing daily — both SOURCE_CONFIRMED with directly-fetched exact_quotes; viking303 inventory section with schema-A/B (2026-07-23), dedup-key and merolagani-provenance caveats. Architect CLOSED AND ACCEPTED at 9ad82d6 ("Register = 60 + 79 = 139 rows").
- **R3.3 DONE** (43ac3a5 + 8db516e + tick c8f88ae; architect input 6fe475c): 23 misused PRIMARY_CONFIRMED rows re-tagged SOURCE_CONFIRMED (status+notes fields only; all other fields byte-identical; D05/D06 KEPT PRIMARY_CONFIRMED — official NRB pages fetched and quoted; part 1 untouched, 0 misused tags); research/verified_facts.md updated with the 8-status taxonomy, counts computed by parsing both CSVs (139 = 60 + 79; PRIMARY_CONFIRMED 25→2, SOURCE_CONFIRMED 2→25) and the verbatim ZERO-build-critical sentence. Architect ACCEPTED AND CLOSED at c8f88ae.
- **R3.4 SPLIT (architect, binding, 2026-12-05)**: R3.4 is too large for one session — split into R3.4a (PROJECT_STATE.md rewrite + Stonk mirror) / R3.4b (review/gate-000/verification_log.md + ADR-0009) / R3.4c (RESEARCH_LOCK.md update + inventory hygiene + LOCATED 9th-status taxonomy; the existing R3.4 SCOPE ADDITION blocks are bound to R3.4c). Split block appended verbatim (09213444) and applied to the checklist (765e659c).
- **R3.4a DONE (this session, 2026-12-05)**: PROJECT_STATE.md rewritten to the true current state (this file — stale BLOCKED/WAITING_R3_SPEC status and §R3 fragments removed; counts corrected; commit table completed through c8f88ae and this session); Stonk/PROJECT_MEMORY.md mirror updated and verified via get_commit full patch.
- **NEXT UNCHECKED: R3.4b.** Remaining checklist: R3.4b, R3.4c, R3.5a, R3.5b, R3.5c, R3.6 (record only).

R3 acknowledgments (from the R3 verdict, unchanged): R2.1 verified; C-02 resolution accepted (0.36/0.33/0.31/0.27/0.24 since 2024-05-14; pre-2081 0.40/0.37/0.34/0.30/0.27); AS-0001 permanently withdrawn; C-03/C-07 accepted as SECONDARY_VERIFIED; literature R1.6 SATISFIED; RL-on-NEPSE L01 accepted.

## Repos
- `tool72826/Docs` (public) — https://github.com/tool72826/Docs — audit surface. **File inventory (recounted 2026-12-05 at c8f88ae): 18 files on `main`** — root ×5 (README.md, RESEARCH_LOCK.md, PROJECT_STATE.md, source_register.csv, source_register_part2.csv); research/ ×5 (conflicts.md, cost_tax_model.md, data_source_inventory.md, regulatory_timeline.md, verified_facts.md); research/literature/ ×2 (nepse_market_studies.md, rl_trading_literature.md); architecture/ ×1 (architecture_constraints.md); decisions/ ×1 (decisions.md); review/gate-000/ ×2 (MANIFEST.md — remains the frozen d5-era snapshot of the original 16-file delivery; review_pack.md); safety/ ×1 (compliance.md); specs/architect_specs/ ×1 (GATE-000-R3.md). The earlier "16 research/state files / 17 files on `main`" figure was stale — accurate only at 35908c5f (after the R2.1 register split, before Step 0) because it pre-dated the Step-0 spec-file commit; the recount at c8f88ae gives 18.
- `tool72826/Stonk` (private) — https://github.com/tool72826/Stonk — GitHub displays the contract name STONK as "Stonk". 3 files: PROJECT_MEMORY.md (mirror), README.md, .gitignore. **No engine code exists.**
- Both repos were created manually by the USER on 2026-12-03T04:47–04:48Z, after `create_repository` returned 403 (the connected GitHub integration lacks repo-creation scope).
- Tooling note (re-confirmed 2026-12-05): `get_file_contents` on both repos fails — the contents API returns 64-hex SHA-256 blob SHAs and the connected GitHub tool validates 40-hex SHA-1. Pushes (`push_files`), `list_commits`, `get_commit` (incl. full patches) and directory listings work. Docs file content is verified via raw fetch **at an explicit commit SHA** (raw on `main` can serve stale content — binding verification rule); Stonk (private, no raw fallback) is verified via `get_commit` full patches. Local staging: `download/gate-000/`; this session's working copies under `work/docs/`.
- Clock note (2026-12-03T10:58Z): the ~3 h skew observed earlier (d7) was an artifact of the previous sandbox instance; current instances match GitHub server time within ~1–3 min. GitHub commit timestamps remain authoritative.

## Blockers
1. ~~Repos could not be created (403 — no repo-creation scope)~~ **RESOLVED 2026-12-03**: repos created manually by USER; staged bundle pushed as the initial content of both repos.
2. ~~Web research budget exhausted (15 calls)~~ **RESOLVED 2026-12-03** (verification session, 11 web calls).
3. ~~R1.1–R1.6 spec lost in session context handoff~~ **RESOLVED by the durable-spec protocol**: the R1 fix list itself was never recovered, but its un-delivered substance (R2.2–R2.4) was re-issued by the Architect under R3.3/R3.4 and is executed from the committed spec file. The durable-spec protocol (Step 0 verbatim commit before execution; session protocol = spec file first, never chat context) prevents recurrence.
4. **Google Drive — RESOLVED FOR READ (2026-12-05, per architect)**: DriveAbout.Get and file listing succeed; account quota 15 GB, ~238 KB used. **Write operations UNTESTED.** DVC remote configuration remains **DEFERRED to Gate 002** per the do-not-build list — no Drive write attempts before then.
5. ~~R3 verdict lost in the R3-intake session's context exhaustion BEFORE the Step-0 commit (third spec-persistence occurrence: R1 full, R2 partial, R3 pre-Step-0)~~ **RESOLVED 2026-12-04 by the durable-spec protocol**: USER re-pasted the verdict; GLM committed it verbatim at Step 0 (669bba4) and executed R3.1 onward strictly from the committed file, pushing after each item. The spec-loss failure mode is closed: all architect input is appended verbatim to the spec file before execution.

## Done (history)
- **Research session** (2026-12-03 03:46–05:10 UTC): passes A (rules) + B (costs/tax) — 60-source register with verbatim quotes; C (data) inventory + feasibility; D (literature) candidates; E (architecture) constraints + ADR-0001..0007.
- **Publish session** (2026-12-03 05:12–06:24 UTC): bundle pushed (d1–d5 Docs, s1–s2 Stonk); SHA-256 MANIFEST published; WAITING_ARCHITECT_REVIEW set.
- **R1 intake** (2026-12-03 ~10:05–10:20 UTC): Architect round R1 relayed; fix list lost (superseded — Blockers #3); ADR-0008 Workflow Amendment v2.1 recorded; blocked state published (d7/s3).
- **Verification session** (2026-12-03 10:36–10:45 UTC, 11 web calls): C-02 RESOLVED (commission 0.36/0.33/0.31/0.27/0.24 since 2024-05-14; pre-2081 0.40/0.37/0.34/0.30/0.27); C-03 RESOLVED (pre-2026-04-20 time-tiered 4%/5%/6% circuit breakers); C-07 RESOLVED at secondary level (close-out 20% of trade value, T+1 EDIS, 5 sources); C-01 improved (IRD FY 2083/84 rate page located, PDF pending); all literature citations verified; RL-on-NEPSE EXISTS (TUCL 2022 Double-DQN thesis [L01]; RG BFI RL paper [L02]); register 60→136 rows (d9–d12).
- **R2 round** (2026-12-03 15:16 UTC – 2026-12-04 00:22 UTC): R2.1 DONE & verified — register rebuilt as part 1 (60 rows) + part 2 (+76 rows; 136 total), generator provenance append_register_v2.py, pushes d13–d16 + 6 corrective pushes d17–d22 (every slip caught by read-back verification), final state byte-identical (35908c5f). R2.2–R2.4 text lost mid-session; re-issued under R3.3/R3.4.
- **R3 intake + blocked-state sessions** (2026-12-04 ~01:20–02:41 UTC): verdict arrived after 35908c5f; intake session context-exhausted before Step 0 (Blockers #5 — resolved same day); blocked state published (d23, s5).
- **R3 execution, Step 0 → R3.3** (2026-12-04 03:20 UTC – 2026-12-05 01:21 UTC): Step 0 (669bba4); R3.1 (d25–d27); R3.2 (d28–d32, architect inputs 9d0f5ea + b861401, L13 fix 22c7754, tick 9ad82d6); R3.3 (d33–d36; re-tags 43ac3a5, verified_facts 8db516e, tick c8f88ae; architect input 6fe475c). The Architect verified and closed each round at explicit SHAs.
- **R3.4a (this session, 2026-12-05)**: architect R3.3-closure block appended verbatim (d37, 09213444); R3.4 split applied (d38, 765e659c); PROJECT_STATE.md rewritten (d39, this file); Stonk mirror updated (s6); [x] R3.4a ticked (d40). No engine code.

**Register status counts (recomputed 2026-12-05 by parsing both CSVs at 43ac3a5/c8f88ae): 139 data rows = 60 (part 1: A01–B23) + 79 (part 2: A38–A57, B24–B32, D01–D16, L01–L34).** By status: PRIMARY_CONFIRMED 2 (D05, D06 — official NRB pages fetched and quoted); SOURCE_CONFIRMED 25; SECONDARY_VERIFIED 34; SECONDARY 65; PRIMARY_PENDING 4; CONFLICTED 5; UNKNOWN 3; LOCATED 1 (D14 ShareHub); ASSUMPTION 0. ZERO build-critical regulatory facts are PRIMARY_CONFIRMED: trading week, price band, circuit breakers, CGT, commission and close-out penalty all remain SECONDARY_VERIFIED pending official texts (R3.5a/R3.5b fetches).

## Key findings (one-liners)
- Week/hours: Mon–Fri from 2026-04-06 (was Sun–Thu); sessions unchanged (11:00–15:00, pre-open 10:30–11:00).
- Band ±15% and new circuit breakers (5% first-2h→15min halt; 8%→day close) both effective 2026-04-20.
- CGT conflict RESOLVED: three date-windowed regimes; current (≥2026-09-22): 5% short / 3.75% long (resident individuals, final tax, WACC basis). R3.5b will settle the residual 10%/7.5% claims and the gazette date.
- SEBON (Aug 2026) suspended AI-based order entry → engine is decision-support only (already contract policy).
- T+2 stands; intraday/short/SLB/margin not live (draft regs Nov 2026).
- Data spine: ShareHub D14 (LOCATED) primary daily SPINE; viking303 D15 (Kaggle, CC0) historical floorsheet backfill + D16 (GitHub) ongoing daily floorsheet + prices — same upstream (merolagani), NOT independent corroboration of each other; D16 license NOT cleared (vs D15 CC0).

## Decisions (see decisions/decisions.md)
ADR-0001 research-first (fixed); ADR-0002 long-only+cash; ADR-0003 human tickets/no auto orders; ADR-0004 effective-dated configs; ADR-0005 backtester single truth; ADR-0006 offline/bandit RL sequencing; ADR-0007 interim assumptions AS-0001..AS-0005 (AS-0001 permanently withdrawn per R3; AS-0002..AS-0005 need Architect); ADR-0008 Workflow Amendment v2.1 (ACCEPTED — USER directive 2026-12-03); **ADR-0009 PENDING — to be added at R3.4b (recording R2/R3, the durable-spec session protocol, and the ENGLISH-ONLY rule).**

## Open conflicts / conditions for Architect (updated 2026-12-05)
C-02 commission schedule RESOLVED (accepted in R3); C-03 pre-Apr-2026 circuit breakers RESOLVED (accepted as SECONDARY_VERIFIED); C-07 close-out magnitude RESOLVED at secondary level (accepted). **Remaining open**: C-01 primary confirmation (IRD FY 2083/84 PDF B25; Nepal Gazette 50% CGT exemption text; Asoj-5-vs-Bhadra-31 date residual; the 2026-09-22 10%/7.5% claims vs the 5%/3.75% window — R3.5b) and primary texts for C-02 (SEBON commission directive), C-07 (CDSC bylaw), NEPSE week/band/CB notices and SEBON AI-order directive (R3.5a fetches; else Gate 002 queue). AS-0002..AS-0005 approvals remain the Architect's. R3.6 record-only items: universe-size discrepancy 362 (D09 NepView) vs 918 (ShareHub mini-screener) vs ~272 listed equities; L02 Nepal provenance inferred, not confirmed.

## Commits (Gate 000, 2026-12-03 → 2026-12-05, branch `main` in both repos; SHAs + timestamps are GitHub server values fetched via `list_commits`/`get_commit`)
| ID | Repo | Commit SHA | Content — timestamp (UTC) |
| --- | --- | --- | --- |
| d1 | Docs | `7e865b0a5e24f75a116759c222d06464ae11653488792614a9497b7f8bf85654` | README.md (repo init; published status) — 2026-12-03T05:12:16Z |
| d2 | Docs | `8d01243a85545b427f064d8aa0b839390b59f05865bf6ac208029c4958bdee40` | source_register.csv + RESEARCH_LOCK.md — 2026-12-03T05:15:29Z |
| d3 | Docs | `ae9ff1886027fd7d0091a8bd48429d26b456ebdc3731914bf278553d8acfbbf1` | research/{verified_facts, conflicts, cost_tax_model, regulatory_timeline, data_source_inventory}.md — 2026-12-03T05:24:50Z |
| d4 | Docs | `5aabe57f8c7bba8dbfb7d8ebf9bc7250fde7030f2456c389cb75ca2f72b7539f` | research/literature/×2 + architecture/ + safety/ + decisions/ — 2026-12-03T05:52:22Z |
| s1 | Stonk | `09345543c2b98f5c2f8e0c0449fb0893e0e97fbd513ca1f2ed234b90200c0e69` | README.md + .gitignore (repo init) — 2026-12-03T05:16:04Z |
| d5 | Docs | `42adba2937a43dc9d1fccd4b198219058aa784227ccdffbf0de0b3963647a6c3` | review/gate-000/review_pack.md + PROJECT_STATE.md + MANIFEST.md — 2026-12-03T06:10:45Z |
| s2 | Stonk | `0bafaa32772291d08d684cd3fded8caa10dfa8981fef65035e65fd48ebcc5dbc` | PROJECT_MEMORY.md (mirror) — 2026-12-03T06:12:43Z |
| d6 | Docs | `35c64d5054647d962f6aa08121e5099fe4f739c61f60ba3d47f2e1b97fb8162a` | MANIFEST.md typo fix (cost_tax_model.md hash char 2; content sha256-verified OK) — 2026-12-03T06:24:43Z |
| d7 | Docs | `1906c424808ca39119f618afc361a3daf37af149bcf5ab0f5587f0b54eaa95fa` | PROJECT_STATE.md (R1 intake, BLOCKED) + decisions/decisions.md (ADR-0008) — 2026-12-03T10:11:23Z |
| s3 | Stonk | `0af53039a189c78946d760d1078de1ed4de7d1b149aff93a6ef8b785fc4f1e13` | PROJECT_MEMORY.md mirror update — 2026-12-03T10:12:26Z |
| d8 | Docs | `1af6bfab817bc220a8db946b7085426d8291613bae31e131766d8a878257d71c` | PROJECT_STATE.md + decisions/decisions.md timestamp corrections (GitHub server time) — 2026-12-03T10:27:59Z |
| s4 | Stonk | `a2ff07be612dba7a3b5cbb9ab0093c3e3c9fb5d1072d88c441c3996260f485a0` | PROJECT_MEMORY.md mirror update (timestamps + SHAs) — 2026-12-03T10:35:27Z |
| d9 | Docs | `6a08c71372d71730d69bd33609b9b9aca245fb2a96a8bda2bc689f56be6e2e65` | research/conflicts.md + verified_facts.md (C-02/C-03/C-07 resolved, C-01 improved) — 2026-12-03T11:18:23Z |
| d10 | Docs | `368f83c4ddbacbbb8f0c0898eab85efc777d6ddf9e13faf207b98b58fc775f89` | research/{cost_tax_model, regulatory_timeline, data_source_inventory}.md (verification pass) — 2026-12-03T15:04:36Z |
| d11 | Docs | `d50bf00320d9c026ae70ee6b560fcd5348062fc51b8c6689735f0536ae0f5662` | research/literature/×2 rewritten (all citations VERIFIED; RL-on-NEPSE ANSWERED) — 2026-12-03T15:10:01Z |
| d12 | Docs | `45763be94c7e662acc8f12bc5a58c407f3f309794a611d585691942796f4168e` | PROJECT_STATE.md (verification-session log) — 2026-12-03T15:12:14Z |
| d13 | Docs | `03ecc677d792b205bd1a9fea9ccc6eaf5edd9e755da2af22b1fe0b16e5899ca2` | source_register.csv part 1 of 2 (byte-identical repush) — 2026-12-03T15:16:02Z |
| d14 | Docs | `e09e5f5281ca1ddc67ce9c5803350c8ef6c0493387b6f1e524e24cf0b5e46988` | source_register.csv + part-2 link comment block (rows unchanged) — 2026-12-03T15:54:35Z |
| d15 | Docs | `a88e37e55c67f9edf6f8b08ed2e9cd2b98f99150b9a2ff25e3b5b73473d53b54` | source_register.csv fix 3 transcription slips (A11/A19/B02) — 2026-12-03T16:04:39Z |
| d16 | Docs | `6c65882fbb5d67bbfc97d681d83d10428f71ee9bfe56dd92a463593e0810bb36` | source_register_part2.csv +76 rows (A38–A57, B24–B32, D01–D13, L01–L34) — 2026-12-03T16:16:41Z |
| d17 | Docs | `015c8c77e7f2625e333f59b03759ea9bb3ba566005d89867d2da886bfb4df83b` | part2 fix B32 double-space — 2026-12-03T16:37:47Z |
| d18 | Docs | `86c44f673e85992c1fc3a0a00278dd9e236b305d8ca0e3a01edbf33b8453d568` | part2 fix L33 CSV-quoting — 2026-12-03T17:13:52Z |
| d19 | Docs | `178f8bd934ff5b1f9027580b35d8c510fa69ac5f70e924c937fedc2fc088973e` | part2 fixes B29/L07/L12/L14 — 2026-12-03T17:20:53Z |
| d20 | Docs | `ee47db53c7207537d9cdb2ef32202b857d49780bfbd8f6872ed6325fec62817f` | part2 fix L15 URL — 2026-12-03T17:26:36Z |
| d21 | Docs | `d3f79d229d915a9495e9fb730885a8e761d4edcdbe5d3644d98067189fd83bed` | part2 fix D07 claim field — 2026-12-03T17:30:43Z |
| d22 | Docs | `35908c5fffe66b94a5b93ae0fc64aeea9e412f39d3af6ff7bb3ceba239b06edb` | part2 fix A49 year; register complete: 136 rows byte-identical to generator — 2026-12-04T00:22:31Z |
| d23 | Docs | `7f8bd54b076f1e044edaf32e1a87cb4241b99cf52a802cfaae2d1d78763c0d24` | PROJECT_STATE.md (R3 intake: WAITING_R3_SPEC; R3 fragments preserved; commit table completed to 35908c5f) — 2026-12-04T02:28:22Z |
| s5 | Stonk | `850a070f366c12d12f513f80a82f8d8aaa66b197b2b2ee5a4d13bc6b10c82f08` | PROJECT_MEMORY.md mirror catch-up (R2 round + R3 intake state) — 2026-12-04T02:40:41Z |
| d24 | Docs | `669bba410de852cbc475dbd0c553f6217a5a094b3e2e64c28dcb026504e43aca` | Step 0 — GATE-000-R3.md architect spec committed VERBATIM (durable spec) — 2026-12-04T03:20:25Z |
| d25 | Docs | `a5590dc08ef41f082efeb0a321320fcbf9cd87d12ba7c3175a87db7e19cde034` | R3.1 — ShareHub registered as D14 (part2 CSV + inventory section, mandatory caveats) — 2026-12-04T05:56:17Z |
| d26 | Docs | `91b35d086d2af411ccd861291ccbd0de4cdbcb481395d7923f66c425da551d30` | R3.1 corrected — part2 fix 2 transcription slips (A39, L14); 77 rows byte-identical to baseline + D14 — 2026-12-04T06:10:11Z |
| d27 | Docs | `81a577abd0bdb062c330f4f6d3601d3cdd2cd819204857620b8c8536c1f88f65` | R3.1 done — tick R3.1 — 2026-12-04T06:14:35Z |
| d28 | Docs | `9d0f5ea885b7bc337871d88de9698dd531a19b0ad4b2b7201108f1e882bb3734` | GATE-000-R3 — architect R3.2 clarification (binding) + R3.4 scope addition appended — 2026-12-04T09:00:22Z |
| d29 | Docs | `c464222d8ada489afd11da6734ce5ee9efb23e2bd6e7ce6e231e23e1a961476f` | R3.2 — viking303 D15 + D16 registered SOURCE_CONFIRMED + inventory section — 2026-12-04T09:37:16Z |
| d30 | Docs | `b861401e5d5b7fdd15abaf525e1baecf841b36ff265a4782e1905dacd5e15efe` | GATE-000-R3 — architect assessment of R3.2 (ACCEPTED IN SUBSTANCE) + R3.2-FIX + ratified findings + R3.4 scope addition + verification rule — 2026-12-04T12:01:53Z |
| d31 | Docs | `22c7754336bd5b0ba0553209276e69348aced19b03a7b2525d4596ec29ce620a` | R3.2-FIX — L13 exact_quote restored to 81a577a baseline — 2026-12-04T13:07:31Z |
| d32 | Docs | `9ad82d6f9eca215d4cbbfb008ea9e1d7254f62d6d46252ac6e139f4eff9c6001` | R3.2 done — tick R3.2 (full-row diff verified vs 81a577a baseline) — 2026-12-04T16:45:57Z |
| d33 | Docs | `6fe475cc2c8bdd374ec9bd6750008b4950f5772cbb3ecdc4991b5c11348853f6` | GATE-000-R3 — architect assessment of R3.2 closure (CLOSED AND ACCEPTED) + R3.3 clarification (binding taxonomy, minimal-diff scope) + verification rule refinement — 2026-12-04T17:06:16Z |
| d34 | Docs | `43ac3a5a4a24226da93176d66ebd7b99627796011b4e7c2c3b16642494bf4193` | R3.3 — 23 misused PRIMARY_CONFIRMED rows re-tagged SOURCE_CONFIRMED (status+notes only; D05/D06 kept; part 1 untouched) — 2026-12-04T17:24:01Z |
| d35 | Docs | `8db516eb71f9d72b5762aa6dc77085a98079bced0be6e6b51a5e51199de196da` | R3.3 — verified_facts.md 8-status taxonomy + parsed counts (139 = 60 + 79) + ZERO sentence — 2026-12-04T17:30:12Z |
| d36 | Docs | `c8f88ae82a413d0f6760334b0659536ab7c362b6699a25736e33fefd9d6581b7` | R3.3 done — tick R3.3 (one character) — 2026-12-05T01:21:57Z |
| d37 | Docs | `09213444cbdc1fc70ddfeea63b27b1b19166f9f4532c5d48b12cf850b1cd1380` | GATE-000-R3 — append architect assessment of R3.3 closure (ACCEPTED AND CLOSED) verbatim — 2026-12-05T01:43:35Z |
| d38 | Docs | `765e659c9ae278012e9881c4ff783749f87b8d4922810facaa5ae5e551415c5e` | GATE-000-R3 — apply R3.4 split (checklist R3.4a/R3.4b/R3.4c; scope additions bound to R3.4c) — 2026-12-05T01:46:10Z |
| d39 | Docs | (this commit) | PROJECT_STATE.md rewrite (R3.4a): stale BLOCKED/WAITING_R3_SPEC status and §R3 fragments removed; counts corrected; commit table completed |
| s6 | Stonk | (follows d39) | PROJECT_MEMORY.md mirror catch-up (R3.4a state) |
| d40 | Docs | (follows s6) | GATE-000-R3 — tick [x] R3.4a |

A file cannot contain its own commit SHA: d1–d36 SHAs + timestamps were fetched via `list_commits`/`get_commit` (authenticated API); d37/d38 SHAs are this session's verified push responses (read-back verified at the explicit SHAs); the d39/s6/d40 SHAs are recorded in the session report to USER and will be logged here at the next session start.

## Next steps (ordered)
1. GLM (next session, one item per session): **R3.4b** — create `review/gate-000/verification_log.md` (read-back method, slips found and fixed across d13–d22, raw-URL verification procedure) and add ADR-0009 to decisions/decisions.md (recording R2/R3, the durable-spec session protocol, and the ENGLISH-ONLY rule).
2. GLM (subsequent sessions, in order): R3.4c (RESEARCH_LOCK.md update + inventory hygiene: intro citing BOTH register CSVs, "Last updated" line refresh, "Known data risks" date header refresh, LOCATED formalised as the 9th status — D14 stays LOCATED, do not re-tag); R3.5a official texts (NEPSE week/band/CB notices, SEBON AI-order + commission directives, CDSC bylaw; else UNKNOWN with attempt evidence + proposed config-driven assumption for Architect approval); R3.5b CGT primary (IRD FY 2083/84 PDF + Nepal Gazette; settle Asoj-5-vs-Bhadra-31 and the 2026-09-22 10%/7.5% claims); R3.5c corporate-action adjustment formula + ex-date rule; R3.6 record-only items; then set WAITING_ARCHITECT_REVIEW and mirror to Stonk.
3. GLM (Gate 002 fetch queue, on gate opening): IRD FY 2083/84 PDF (B25); Nepal Gazette 50% CGT exemption text; SEBON commission directive (C-02 primary); CDSC bylaw (C-07 primary); NEPSE notice texts (week/band/CB); SEBON AI-order directive text.
4. On APPROVED: Gate 001 — skeleton + CI, reachability tests only, branch `gate/001-skeleton`; scope as fixed by the Architect.
5. USER: no pending re-paste. Google Drive read access confirmed (15 GB quota, ~238 KB used); write path untested — DVC remote setup deferred to Gate 002 per do-not-build.

## Do-not-build reminder
No engine code, no order automation, no data pipelines, no RL, no corporate-action adjustment logic until the corresponding gates pass (full list in RESEARCH_LOCK.md).
