# Safety & Compliance — Gate 000

## Regulatory compliance
1. **No AI/automated order placement.** SEBON directive (Aug 2026) suspends AI-based order entry; NEPSE is directed to identify and prevent such orders [A13, A14, A15]. STONK is decision-support only; every order is a human-approved ticket entered manually by the user.
2. **No unofficial-automation of TMS/MeroShare.** No official trading API exists [A16]; no scraping or automation of broker systems will be built or documented here.
3. **Data terms of use.** Before any data pipeline is built (Gate 002), each source's terms (NEPSE, CDSC, ShareSansar, MeroLagani, NepseAlpha, unofficial GitHub APIs) must be reviewed and logged. Unverified-ToS sources are not approved for engine use.
4. **Regulatory re-audit triggers:** enactment of intraday/short/SLB/margin regulations, T+1 switch, further band/CB changes, tax law changes, any change to the AI-order directive.

## Repo hygiene (enforced from Gate 000)
- **No secrets, tokens, credentials, .env files, personal accounts or personal holdings** in either repo. Ever.
- **No bulk raw market data in Docs** — Docs carries sanitized samples only (≤50 rows), claims, sources, schemas, CI evidence, code excerpts and STONK commit hashes.
- **Alpha parameters stay private** (STONK only); Docs describes them in pseudocode at most.
- STONK stays private; Docs is the public audit surface. Branch discipline: gate work on `gate/NNN-*`; CI green; no engine merge before approval.
- Timestamps in Asia/Kathmandu (NPT, UTC+5:45) alongside UTC.

## Operational safety (for later gates, fixed by contract)
- Kill switch, journal, dashboard, human approval before any ticket is actionable (Gate 005).
- LLM = features, never the trader; RL = decision layer, not alpha oracle; no auto TMS orders.
- Settlement-failure risk (EDIS close-out) is modelled, and tickets must respect the EDIS window (A.8).
