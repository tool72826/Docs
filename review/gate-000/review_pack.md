# Gate 000 Review Pack — Research Lock

For: ARCHITECT review. Prepared by GLM (implementer, GitHub `tool72826`), 2026-12-03T05:15:00Z (11:00 NPT); published to https://github.com/tool72826/Docs on 2026-12-03 (delivery session 05:12–05:55 UTC / 10:57–11:40 NPT) — status **WAITING_ARCHITECT_REVIEW**.

## 1. Verdict requested
Approve / reject the Gate 000 research lock: **PASS_WITH_CONDITIONS** per [RESEARCH_LOCK.md](../../RESEARCH_LOCK.md). No self-approval — this pack exists for your verdict.

## 2. What was executed
- Full secondary-source research pass on topics A (rules) and B (costs/tax); data-source inventory (C) to audit-depth feasibility; architecture decisions (E); literature (D) inventoried with explicit UNVERIFIED status (session web budget of 15 calls was consumed by A–C; verification queries queued and documented).
- 60 sources registered with verbatim quotes, access times (UTC + NPT) and per-claim status: [source_register.csv](../../source_register.csv).
- Research session: 2026-12-03, 03:46–05:10 UTC (09:31–10:55 NPT), 4 search batches + 11 fetches.

## 3. Key resolved facts (build-critical)
1. **Calendar:** Mon–Fri trading from 2026-04-06 (Cabinet 2026-04-05; was Sun–Thu 11:00–15:00); sessions: pre-open 10:30–11:00 (±5% band), continuous 11:00–15:00. [A01, A02, A03]
2. **Bands:** ±10% → **±15%** on 2026-04-20. [A02, A04, A05, A06, A08]
3. **Circuit breakers (new, 2026-04-20):** ±5% within first 2 hours → 15-min halt; ±8% any time → market closes for day. Old regimes CONFLICTED (C-03). [A02, A07, A08, A09]
4. **Settlement:** T+2 (T+1 pipeline-only). [A22, A24, A21]
5. **CGT (C-01 resolved):** resident individuals, listed: long_term 5 / short_term 7.5 (≤2026-07-16) → long_term 7.5 / short_term 10 (2026-07-17–09-21) → **long_term 3.75 / short_term 5 (≥2026-09-22)**; final tax; withheld at settlement; WACC basis; oldest-lot-first; 365-day boundary from buy settlement. [B01, B02, B03, B04, B12, B14]
6. **Fees:** SEBON 0.015% both sides; DP Rs 25/scrip/transfer day; commission split 79.4/20/0.6. Commission schedule CONFLICTED (C-02): 0.40/0.37/0.34 (Jestha 2081) vs 0.36/0.33 (checked 2026-08-19). [B04, B05, B06, B07, B08, B09, B11]
7. **Compliance (hard constraint):** SEBON Aug 2026 directive suspended AI-based order entry; no official TMS API. [A13, A14, A16]
8. **Scope:** intraday/short/SLB/margin not live (draft Intraday Regulations 2083, published 2026-11-05, comments closed 2026-11-20). [A18, A19]
9. **IPO listing-day range (from Feb 2026):** face value to 3× face (Rs 100–300, positive-NW issuers). [A03]

## 4. Conflicts
- RESOLVED: C-01 (CGT — date-windowed regimes), C-04 (hours — 9–5 was office hours), C-05 (news rate-swap reporting error), C-06 (IPO range change).
- OPEN: C-02 (commission schedule), C-03 (pre-Apr-2026 circuit breakers), C-07 (close-out 20% single-source). Details and evidence: [research/conflicts.md](../../research/conflicts.md).

## 5. Data feasibility
Feasible pending Gate 002 audit: official sources located (nepalstock.com, sebon.gov.np incl. IPO application lists, cdsc.com.np, nrb.org.np) but not fetched this session; unofficial APIs (NepseUnofficialApi, NepseAPI-Unofficial), NepseAlpha exports, floorsheet depth, survivorship datasets: PENDING. Corporate-action adjustment formula: UNKNOWN (Gate 002 blocker). [research/data_source_inventory.md](../../research/data_source_inventory.md)

## 6. Cost/tax summary
Effective-dated model published: [research/cost_tax_model.md](../../research/cost_tax_model.md). Interim assumptions AS-0001..AS-0003 need your approval before Gate 003 cost-module sign-off.

## 7. Compliance
Decision-support only; no AI/automated orders (regulatory, not preference); no secrets/personal data/bulk raw data in Docs; branch/CI discipline. [safety/compliance.md](../../safety/compliance.md)

## 8. RL summary
Contextual bandit → offline constrained RL (BCQ/CQL/IQL/DT, d3rlpy) on the audited backtester only. Literature citations UNVERIFIED (queued); no RL-on-NEPSE paper found in this pass (question remains open, not answered negatively). [research/literature/](../../research/literature/)

## 9. Open questions for Architect
1. Approve AS-0001 (higher commission schedule as interim) and AS-0002 (CGT windows for backtests)?
2. Approve long-only + cash scope (ADR-0002) and human-tickets-only (ADR-0003)?
3. Approve Gate 001 scope as drafted (skeleton + CI, reachability tests only)?
4. Accept literature verification deferral to next session (before Gate 004/006 work) or require it before Gate 001?

## 10. Commits and URLs
- **Public audit surface (this repo): https://github.com/tool72826/Docs**
- **Private engine repo: https://github.com/tool72826/Stonk** (GitHub displays the contract name STONK as "Stonk"; contains only PROJECT_MEMORY.md, README.md, .gitignore — no engine code exists)
- Repos were created manually by the USER on 2026-12-03T04:47–04:48Z after the connected integration returned 403 on repo creation (no repo-creation scope; evidence in [PROJECT_STATE.md](../../PROJECT_STATE.md) §Blockers).
- Delivery commits (branch `main`, 2026-12-03, 05:12–05:55 UTC / 10:57–11:40 NPT):

| ID | Repo | Commit SHA | Content |
| --- | --- | --- | --- |
| d1 | Docs | `7e865b0a5e24f75a116759c222d06464ae11653488792614a9497b7f8bf85654` | README.md (repo init; published status) |
| d2 | Docs | `8d01243a85545b427f064d8aa0b839390b59f05865bf6ac208029c4958bdee40` | source_register.csv (60 sources) + RESEARCH_LOCK.md |
| d3 | Docs | `ae9ff1886027fd7d0091a8bd48429d26b456ebdc3731914bf278553d8acfbbf1` | research/{verified_facts, conflicts, cost_tax_model, regulatory_timeline, data_source_inventory}.md |
| d4 | Docs | `5aabe57f8c7bba8dbfb7d8ebf9bc7250fde7030f2456c389cb75ca2f72b7539f` | research/literature/×2, architecture/, safety/, decisions/ |
| s1 | Stonk | `09345543c2b98f5c2f8e0c0449fb0893e0e97fbd513ca1f2ed234b90200c0e69` | README.md + .gitignore (repo init) |
| d5 | Docs | this commit | review/gate-000/review_pack.md + PROJECT_STATE.md + review/gate-000/MANIFEST.md |
| s2 | Stonk | follows d5 | PROJECT_MEMORY.md (private mirror) |

- A file cannot contain its own commit SHA: the d5/s2 SHAs are recorded in the delivery report (chat log to USER) and will be logged into PROJECT_STATE.md §Commits at next session start.
- SHA-256 manifest of the 18 delivered payload files (15 Docs + 3 Stonk): [MANIFEST.md](MANIFEST.md) — published at `Docs/review/gate-000/MANIFEST.md`; the manifest itself is not self-listed.

## 11. Gate 001 scope (proposed, for approval)
Python 3.11+ skeleton (module layout per architecture_constraints.md §6), pinned deps, GitHub Actions CI, reachability/config-loading tests only, effective-dated configs seeded from this lock, branch `gate/001-skeleton`, CI green evidence to Docs, merge on approval.

## 12. Do-not-build list
See RESEARCH_LOCK.md §Do-not-build (engine code, order automation, data pipelines, RL, corp-action adjustment, hard-coded costs, post-2026 band/halt fills on pre-2026 data, T+1/intraday mechanics).
