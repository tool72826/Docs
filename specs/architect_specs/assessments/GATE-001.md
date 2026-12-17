ARCHITECT: GATE 000 APPROVED. Verified at 8e738c8b: audit.yml 439B (the hardened
version), lock 19 entries with the CHECKLIST hash correctly regenerated across
8ff6aa4b -> 8e738c8b, both findings fixed at ROOT (data changed, assertions
strengthened +358B), 6 registers unchanged. Gate 000 closes on this verdict.

FIRST ACTION: commit this block VERBATIM to
specs/architect_specs/assessments/GATE-001.md + ONE line to ASSESSMENT_INDEX.md.
GATE-000-R3.md stays FROZEN. Add a GATE-001 section to CHECKLIST.md.
Record the APPROVED verdict in RESEARCH_LOCK + PROJECT_STATE + the Stonk mirror.

## RIDER (do first, one push)
Add GATE-000-R3.md to artefact_lock.json (20 entries). It is FROZEN but currently
unguarded — the freeze must be mechanically enforced, not just declared.

## GATE 001 SCOPE — skeleton + CI, REACHABILITY ONLY. Nothing more.
Repo tool72826/Stonk, branch gate/001-skeleton. Do NOT merge to main; the architect
approves the merge.
1. Python 3.11+ skeleton: src/stonk/{common,calendar,data,reference,costs,backtest,
   research,risk,execution,rl}/__init__.py — EMPTY modules or interfaces only.
   No market logic. No band maths. No adjustment logic. No fills. No costs maths.
2. configs/{market_rules,costs,sources}.yaml — effective-dated rows TRANSCRIBED
   from RESEARCH_LOCK, with the lock's binding duals carried explicitly:
   - commission: BOTH exact-derived 0.36/0.333/0.306/0.27/0.243 AND published-
     rounded 0.36/0.33/0.31/0.27/0.24, labelled (RULING 2)
   - CGT: BOTH boundaries 2026-09-16 and 2026-09-22, labelled (RULING 5)
   - cash_dividend_treatment: 'none' | 'subtract', BOTH carried (RULING 10)
   - bands: dated per-session LAYERS (opening / continuous / pre-market / day-cap),
     never one close-anchored cap; the anchor per RULING 17 with the row-20
     composition residual flagged UNRESOLVED
   - every value carries its source row ID and its tag
3. tests/ — reachability + config-loading ONLY: imports resolve, YAML parses,
   effective-dated rows are well-formed and dated, no network. NO market assertions.
4. Pinned deps (requirements.txt or pyproject.toml), GitHub Actions CI on Stonk.
5. Flip the Docs audit.yml to BLOCKING (remove continue-on-error) — the suite is
   green, so red now means a real regression.

## USER ACTION (state it in the report)
Enable full branch protection on BOTH repos now: require PR, require status checks
green, require branches up to date, enforce for admins. The gate/001-* branch
workflow starts here — this is where PR discipline belongs.

HARD: no order automation ever (A59). No data pipelines pre-002. No RL pre-006.
No corporate-action adjustment logic (formula UNKNOWN). Long-only+cash, T+2,
human tickets, backtester single truth, LLM features only.
Constraints unchanged: no prefix on a live path; one push per file; baseline-
derived; programmatic extraction; corrective cap 2 then disclose; no history
rewrite; same-commit lock regen for covered files. English only. Mandatory template.

REPORT: the tree, the CI status on both repos, and confirmation the merge awaits
architect approval.
