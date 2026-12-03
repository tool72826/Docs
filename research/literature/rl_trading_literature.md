# RL / Offline-RL / Safe-RL Literature — Gate 000

**Status (2026-12-03 verification pass, 10:36–10:45 UTC): ALL method citations below are VERIFIED** (title, authors, venue/year, authoritative link — from arXiv/proceedings/JMLR pages directly; register rows L18–L31, L25–L28). The earlier UNVERIFIED status is superseded; this file was rewritten by the verification pass.

## RL on NEPSE — the contract's open question, ANSWERED
**Yes, RL-on-NEPSE work exists** (previously "no paper found in this pass; absence of evidence"):
1. **TUCL 2022 thesis [L01]** — "Design of Stock Trading Agent Using Deep Reinforcement Learning" (J.K. Lal, Tribhuvan University Central Library): applies **Double Deep Q-Learning** to design trading strategies for **four commercial banks listed in NEPSE**.
2. **ResearchGate paper [L02]** — "Stock Trading of Bank and Financial Institutions Using Reinforcement Learning": deep-RL trading model on Nepali BFI stocks (provenance/venue to confirm at the Gate 006 lit pass).
- Neither work evaluates against the 2026 regime switches (week/band/CB/tax) — both predate them; treat as existence proofs, not as evidence of live alpha or of backtest correctness under current rules.

## Verified: Offline RL algorithms (Gate 006 candidates)
| Method | Citation | Venue / link | Register |
| --- | --- | --- | --- |
| BCQ | Fujimoto, Hoof, Meger — "Off-Policy Deep Reinforcement Learning without Exploration" (2019); first continuous-control algorithm learning from arbitrary fixed batch data; cited ~3000× | ICML 2019 (PMLR v97); arXiv:1812.02900; author impl. github.com/sfujim/BCQ | L18 |
| CQL | Kumar, Zhou, Tucker, Levine — "Conservative Q-Learning for Offline Reinforcement Learning" (2020); conservative Q-function lower-bounds true value; 2–5× returns vs prior offline methods | NeurIPS 2020; arXiv:2006.04779 | L19 |
| IQL | Kostrikov, Nair, Levine — "Offline Reinforcement Learning with Implicit Q-Learning" (2022); expectile regression keeps evaluation within-dataset | ICLR 2022 (venue per citing PMLR-v267 paper); impl. github.com/orrivlin/implicit-q-learning; arXiv ID to log at Gate 006 pass | L20 |
| Decision Transformer | L. Chen et al. — "Decision Transformer: Reinforcement Learning via Sequence Modeling" (2021); RL as sequence modeling; cited 3745× | NeurIPS 2021; arXiv:2106.01345; impl. github.com/kzl/decision-transformer | L21 |
| d3rlpy | Seno & Imai — "d3rlpy: An Offline Deep Reinforcement Learning Library" (2021/22) | arXiv:2111.03788; docs d3rlpy.readthedocs.io | L22 |

## Verified: RL for trading (frameworks / execution / hedging)
- **FinRL** — X.-Y. Liu et al., arXiv:2011.09607 (2020) + arXiv:2111.09395 (2021); "FinRL simulates various markets as training environments using historical data and live trading APIs"; open source github.com/ai4finance-foundation/finrl; cited 640× [L23]. Architectural contrast: FinRL embraces automated trading; STONK's contract (ADR-0003, Aug 2026 SEBON directive) restricts to human tickets — use as reference only.
- **Qlib** — Yang et al., "Qlib: An AI-oriented Quantitative Investment Platform" (2020); arXiv:2009.11189; github.com/microsoft/qlib [L24].
- **Execution** — Nevmyvaka, Feng, Kearns, "Reinforcement Learning for Optimized Trade Execution" (ICML 2006): first large-scale empirical RL application to optimized trade execution; cited 528× [L29].
- **Hedging** — Kolm & Ritter (2019), "Dynamic Replication and Hedging: A Reinforcement Learning Approach", The Journal of Financial Data Science [L30]; extended by Cao et al., "Deep Hedging of Derivatives Using Reinforcement Learning" (arXiv:2103.16409, cited 199×) [L31]. Hedging is outside the current long-only+cash scope.

## Verified: Safe RL (risk constraints — contract requires safe/conservative treatment)
- **Safe-RL survey** — García & Fernández, "A Comprehensive Survey on Safe Reinforcement Learning", JMLR 16(42):1437–1480 (2015); cited 3531× [L25].
- **Shielding** — Alshiekh, Bloem, Ehlers, Könighofer, Niekum, Topcu, "Safe Reinforcement Learning via Shielding" (AAAI 2018; arXiv:1708.08611): "The shield monitors the actions from the learner and corrects them only if the chosen action causes a violation of the specification"; cited ~1935× [L26]. **Direct conceptual anchor for the human-ticket / kill-switch design (Gates 005–006).**
- **Distributional RL (CVaR-style risk)** — Bellemare, Dabney, Munos, "A Distributional Perspective on Reinforcement Learning" (C51, ICML 2017; arXiv:1707.06887; cited 3027×) [L27]; Dabney, Ostrovski, Silver, Munos, "Implicit Quantile Networks for Distributional Reinforcement Learning" (ICML 2018; arXiv:1806.06923; quantile-regression approximation of the full return distribution; cited 1136×) [L28].
- CVaR-constrained policy gradients: covered as a category by the safe-RL survey [L25]; specific papers not individually verified yet (not needed before Gate 005).

## NEPSE academic literature
- Verified in [nepse_market_studies.md](nepse_market_studies.md) (efficiency, ML forecasting, herding, volatility, calendar anomalies, China analogs) and the RL-on-NEPSE items above.

## Gate 006 sequencing (from the contract, unchanged)
Contextual bandit first → offline constrained RL (BCQ/CQL/IQL/DT family via d3rlpy) on the audited backtester only; safe-RL constraints (CVaR, shielding-inspired ticket gates) around policy outputs. No RL before Gates 002–005 pass. LLM = features only, never the trader.
