# RL / Offline-RL / Safe-RL Literature — Gate 000 (UNVERIFIED candidate bibliography)

**Status: NO CITATION IN THIS FILE IS VERIFIED YET.** The web research budget (15 calls) for this session was consumed by the regulatory/cost passes (A–B). This file lists the candidate reading set from model knowledge only; every citation must be verified (title, authors, year, venue, actual findings) before any claim built on it enters later gates. Verification queries are queued for the next research session. This file is intentionally published in the public Docs repo so the Architect can see exactly what is and is not verified.

## Verification plan (next session)
1. Search each candidate citation (title + authors); confirm venue/year and at least one authoritative link (arXiv, publisher, official docs).
2. Specifically answer: **does any published paper apply reinforcement learning to NEPSE data?** (No such paper was encountered during the A–C pass; absence of evidence so far, not evidence of absence.)
3. Tag each verified item PRIMARY/SECONDARY in the source register and move it to the verified section.

## Candidates (to verify — treat as UNVERIFIED)

### Offline RL algorithms (Gate 006 candidates)
- BCQ — Batch-Constrained Q-learning (Fujimoto et al., ~2019).
- CQL — Conservative Q-Learning (Kumar et al., ~2020).
- IQL — Implicit Q-Learning (Kostrikov et al., ~2021).
- Decision Transformer (Chen et al., ~2021).
- d3rlpy — offline deep RL library (Seno & Imai, ~2021/2022). Relevant for implementation maturity/coverage of the above algorithms.

### RL for trading (execution / portfolio / hedging)
- Market making / optimal execution with RL (Nevmyvaka et al., ~2006, early quantitative treatment).
- Deep RL hedging (Kolm et al., ~2019).
- FinRL / FinRL-Meta (Liu et al., ~2020–2022) — RL library/framework for finance.
- Qlib (Yang et al., ~2020, Microsoft) — quantitative investment platform; candidate feature/backtest backbone.

### Safe RL (risk constraints — contract requires safe/conservative treatment)
- Safe RL survey (Garcia & Fernandez, ~2015).
- CVaR-constrained policy gradients; distributional RL (C51, QR-DQN — Bellemare et al., ~2017; Dabney et al., ~2018).
- Shielding (Alshiekh et al., ~2018) — relevant to the human-ticket / kill-switch design.

## NEPSE academic literature
- No NEPSE-specific academic study (efficiency, momentum, herding, volatility, ML) has been verified in this pass. A targeted literature search (Google Scholar / journal databases) is queued: queries for "Nepal Stock Exchange efficiency", "NEPSE momentum", "herding Nepal", "machine learning NEPSE forecasting", "reinforcement learning Nepal stock".
- Practitioner/secondary coverage of NEPSE mechanics is strong (see source_register.csv, A-series) but is not academic literature.

## Gate 006 sequencing (from the contract, not from literature)
Contextual bandit first → offline constrained RL on the audited backtester only. No RL before Gates 002–005 pass. LLM = features only, never the trader.
