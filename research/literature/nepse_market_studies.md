# NEPSE Market Studies — Gate 000

**Status (2026-12-03 verification pass, 10:36–10:45 UTC): all queued literature queries executed and registered (L01–L17, L32–L34).** The earlier "verification not performed" status is superseded. NEPSE market-behavior literature EXISTS and is now verified at the citation level; individual papers' full texts and effect sizes remain to be read at the relevant gates (002/004/006).

## RL on NEPSE (see rl_trading_literature.md)
**EXISTS:** TUCL 2022 Double-DQN thesis on four NEPSE commercial banks [L01]; ResearchGate deep-RL BFI trading paper [L02].

## Verified findings (citation level)

### Weak-form efficiency — INEFFICIENT (multiple independent studies)
- **Risal (SEBON-hosted)** [L09]: "The study concluded that the Nepalese stock market is inefficient in weak form indicating that future price movements can be predicted based on their past price" — normality, autocorrelation, run and unit-root tests; cited 14×.
- NepJOL studies [L10, L11]: random-walk testing; weak-form inefficiency (L11 also cites Dongol 2011's random-walk analysis).
- Recent RG study (overall index + sub-indices) [L08].
- Implication for STONK: efficiency is testable on the audited dataset; regime switches (week 2026-04-06, band 2026-04-20, CGT windows) must be controlled in any test — studies predating them measure different regimes.

### ML forecasting on NEPSE (multiple, incl. walk-forward)
- **Malla 2026** [L04, arXiv:2601.08896]: XGBoost one-step-ahead NEPSE index log-return forecasting **with walk-forward validation** (lagged returns to 30 days, rolling volatility, RSI-14); cited 6× — the closest methodological precedent to STONK's planned evaluation discipline.
- Pokhrel et al. 2022 [L06, ScienceDirect]: comparative DL models (CNN/LSTM family) for next-day NEPSE index close; cited 65×.
- Zhao et al. 2021 [L05, ACM]: 17 ML models compared on ADBL movement.
- SSRN [L03]: global vs traditional feature sets for NEPSE return prediction.
- News-headlines DL direction study [L07].
- TUCL Double-DQN trading thesis [L01] (also listed under RL).

### Herding — present among retail investors
- RG study (attitudinal factors; cites Risal & Khatiwada 2019: herding common among Nepali retail investors, especially in bull markets) [L12].
- Giri & Gurung 2025 [L13, SAGE]: herding across uptrends/downtrends + firm size.

### Volatility (GARCH family) — well-studied
- GARCH-family NEPSE index volatility dynamics [L14]; ARCH/GARCH on NEPSE returns [L15]; **NRB-hosted ARIMA/GARCH NEPSE forecasting** [L16] (reviews 2003–2009 GARCH(1,1) work).

### Calendar anomalies
- **Joshi 2005** [L17, NRB Economic Review / MPRA]: NEPSE daily data Feb 1995–Dec 2004 — **day-of-week anomaly present (not weak-form efficient w.r.t. it)**; holiday effect disappearing; turn-of-month effect noted; cited 11×. Note: pre-2011 regime (Sun–Thu week, no circuit breakers then) — effects must be re-tested under current regimes at Gate 004.

### China analogs (banded, retail-dominated market literature)
- Huang 2023 [L32, Pacific-Basin Finance Journal]: momentum/contrarian on the GEM under the registration-based system.
- "Retail Investors and Momentum" [L33, VoxChina]: momentum–retail link where retail dominates.
- Ge 2024 [L34, SSRN]: news co-mention momentum spillovers in China.
- Use as structural priors for momentum/flow hypotheses at Gate 004 — NOT as evidence about NEPSE.

## Regime caveats (apply to every study above)
Any study using pre-2026-04-06 data measures a Sun–Thu week; pre-2026-04-20 a ±10% band with time-tiered 4%/5%/6% circuit breakers; pre-2024-05-14 a higher commission schedule; and the three CGT windows change holding-period incentives from 2026-07-17. STONK's own tests must carry this regime metadata (ADR-0004).

## What remains open for later gates
- Full-text reads + effect sizes of each verified study (Gate 004 signal design; Gate 006 RL design).
- L02 (RG BFI RL paper) provenance/venue confirmation; L20 (IQL) arXiv ID; L30 (Kolm & Ritter) full text — all noted in the register.
