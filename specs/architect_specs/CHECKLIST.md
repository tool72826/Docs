# STONK checklists

# Compiled by the architect; edited only as instructed. Every tick is a single box-character change; text never edited.

# R3 checklist — closed 2026-12-12 (all boxes [x]; the register R4-verified at the manifest)

# R4 checklist — closed 2026-12-15 (all boxes [x])

# AUDIT-CI checklist — closed 2026-12-16 (all boxes [x])

# GREEN-SUITE checklist — closed 2026-12-17 (all boxes [x])

# GATE-001 checklist - added at the GATE-001 FIRST ACTION (Gate 000 APPROVED by the architect at 8e738c8b
# and CLOSED on that verdict; the round = the RIDER + the first action + the skeleton + CI on the Stonk branch
# gate/001-skeleton + the Docs audit.yml blocking flip; one push per item; the branch is NOT merged - the
# architect approves the merge; GATE-000-R3.md frozen AND lock-guarded).

[x] GATE-001 FIRST ACTION - assessments/GATE-001.md (architect block verbatim) + ONE
    ASSESSMENT_INDEX.md line + this GATE-001 section + the APPROVED verdict recorded in
    RESEARCH_LOCK + PROJECT_STATE + the Stonk mirror + the same-commit artefact_lock
    regeneration (20 entries).
[x] RIDER - GATE-000-R3.md added to artefact_lock.json (19 -> 20 entries) - the freeze
    mechanically enforced, not just declared; the covered set + the tests README synced in
    the same commit (the disclosed 2a83f485 -> 3862d197 -> 245e2242 emission chain; the
    line-419 assert-message residual deviation disclosed under the cap-2 stop).
[x] Item 1 - Python 3.11+ skeleton on the Stonk branch gate/001-skeleton: src/stonk/
    {common,calendar,data,reference,costs,backtest,research,risk,execution,rl}/__init__.py
    - EMPTY modules or interfaces only; no market logic, no band maths, no adjustment
    logic, no fills, no costs maths.
[x] Item 2 - configs/{market_rules,costs,sources}.yaml - effective-dated rows transcribed
    from RESEARCH_LOCK; the binding duals carried explicitly (commission RULING 2 both
    decimal forms; CGT RULING 5 both boundaries; cash_dividend_treatment RULING 10 both
    forms; bands RULING 17 dated per-session layers with the row-20 composition residual
    flagged UNRESOLVED); every value carrying its source row ID and tag.
[x] Item 3 - tests/ - reachability + config-loading only: imports resolve, YAML parses,
    effective-dated rows well-formed and dated, no network; NO market assertions.
[ ] Item 4 - pinned deps (requirements.txt) + the GitHub Actions CI on Stonk.
[ ] Item 5 - the Docs audit.yml flipped to BLOCKING (continue-on-error removed) -
    the suite green, so red = a real regression.
[x] Close - vlog #25 + the ledger refresh per the snapshot convention + PROJECT_STATE +
    the Stonk mirror + the RESEARCH_LOCK session-scoped surface sync (RULING 21 durable
    rule) + these CHECKLIST ticks. The merge of gate/001-skeleton awaits the architect.
