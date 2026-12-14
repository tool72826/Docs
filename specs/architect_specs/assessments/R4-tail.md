# Architect assessment — R4-tail: the R4 ORDER 7-8 close round (relayed by USER 2026-12-14)

The architect's R4-tail spec. R4 ORDER 1-6 ACCEPTED (verified by the architect
at main: 6 files, 198 rows = 60+29+51+20+12+26, 198 unique IDs, zero duplicates,
every file MATCHES its preamble, status totals sum to 198, PRIMARY_CONFIRMED 18,
RULING 16 respected). ORDER 7-8 remain, one of them now urgent: PRIORITY 1 — the
RESEARCH_LOCK daily-band anchor is SELF-CONTRADICTORY (row 2 vs row 20 vs the
RULING 14 statement) and must be resolved to ONE reading before anything else.
RULING 17 settles the anchor and is recorded as an ARCHITECT SELF-CORRECTION,
not a GLM error. A NEW DISCREPANCY (the continuous-band anchor) is to be
settled from the held A76 rule 12(1)-(2) text, not picked. PRIORITY 2 corrects
two more wrong build-critical rows (11 margin LIVE, 12 the 3x book basis). The
entire block is quoted verbatim below.

Verdict: execute PRIORITY 1, PRIORITY 2, ORDER 7, ORDER 8; do NOT tick Gate 000
closed (the architect reviews after ORDER 8); no Gate 001; no engine code.

## Verbatim block (as relayed by USER)

ARCHITECT: R4 ORDER 1-6 ACCEPTED — verified by me at main. Manifest: 6 files,
198 rows = 60+29+51+20+12+26, 198 unique IDs, zero duplicates, every file MATCHES
its preamble, status totals sum to 198, PRIMARY_CONFIRMED 18. RULING 16 respected.
Good work. ORDER 7-8 remain and one of them is now urgent.

FIRST ACTION: commit this block VERBATIM to
specs/architect_specs/assessments/R4-tail.md + ONE line to ASSESSMENT_INDEX.md.
GATE-000-R3.md FROZEN. Then execute in order.

## PRIORITY 1 — RESEARCH_LOCK IS SELF-CONTRADICTORY (fix before anything else)
Three places disagree on the daily-band anchor:
  row 2:  "day cap +/-15% FROM THE OPENING-SESSION PRICE"   <- updated
  row 20: "leading hypothesis: +/-15% = day cap FROM PREVIOUS CLOSE"  <- stale
  RULING 14 statement: "+/-15% is the DAILY cap FROM PREVIOUS CLOSE"  <- stale
A reader cannot tell which is authoritative. Resolve all three to ONE reading.

## RULING 17 — BAND ANCHOR SETTLED; ARCHITECT SELF-CORRECTION
A78 resolves it: the +/-15% DAY CAP anchors to the OPENING-SESSION-ESTABLISHED
price, NOT the previous close. This CONFIRMS the Himalayan-Times reading and
REFUTES my RULING 14 leading hypothesis. Record it as an ARCHITECT SELF-CORRECTION,
not a GLM error — I had it wrong.
CONSEQUENCE to state explicitly: effective day range vs yesterday's close is
approximately +20.75% / -19.25% (open gaps +/-5%, then +/-15% around that open),
NOT +/-15%. Row 2 must carry that consequence, not just the anchor.
A78 stays SOURCE_CONFIRMED (A76 news-CDN mirror). State plainly in the lock that
the project's most simulator-breaking fact is NOT primary-anchored; official-host
confirmation is a Gate 002 fetch. Do not upgrade the tag.

## NEW DISCREPANCY — CONTINUOUS-BAND ANCHOR (resolve from A76, do not pick)
Row 2 says continuous +/-3% "of the OPENING-ESTABLISHED price". The Himalayan
Times report of the same amendment says +/-3% of the "PREVAILING price". Different
anchors: one fixed all day, one trailing the last trade. Materially different fill
simulation. RE-READ A76 rule 12(1)-(2) and settle it from the text. If the text is
ambiguous, register CONFLICTED with both readings and make it a top Gate 002 item.
Do not silently adopt either.

## PRIORITY 2 — TWO MORE WRONG BUILD-CRITICAL ROWS
- row 11: "Intraday/short/SLB/margin — Not live" is WRONG for margin. Margin LIVE
  2026-02-13 (Directive 2082, Falgun 1 2082). Split the row: margin LIVE with its
  parameters; intraday/short/SLB still draft. Add the forced-selling consequence.
- row 12: "3x FACE (Rs 100-300)" is WRONG. It is up to 3x BOOK VALUE per share,
  NEPSE-assigned per scrip, special pre-opening session. You corrected register
  A03; this surface was missed. Worked case BENH Rs 91.27-273.81. One source says
  +/-50% first day — CONFLICTED, keep flagged.

## THEN — ORDER 7 remaining surfaces
verified_facts (A.2/A.4/A.7/A.9 + RULING 17), conflicts (C-06 + the new CONFLICTED
rows), cost_tax_model (WHT 6% debenture / 5% MF+dividend / 25% windfall; bonus tax
5% of FACE + the listing-lag receivable + the rights cash-call; margin regime),
regulatory_timeline (2021-07-18 tick break; 2025-03-20..09-23 VWAP window spanning
two BS years; 2026-02-13 margin; 2026-08-13 AMO; 2026-09-21 ransomware gap;
Nov 2022 merger-halt cap; the two promoter-notice regimes).
Update row 20 from OPEN to RESOLVED-IN-STRUCTURE with the residual named.

## ORDER 8 — CLOSE
PROJECT_STATE full compact rewrite (<=12KB) — its HEADER still says
"2026-12-13 RULING 15 + R3.5e step-8" while the body carries the R4 198-row counts;
fix the header/body mismatch. Stonk mirror s16. Ledger refresh (this round's
commits + any still-absent rows). Vlog #21. CHECKLIST R4 ticks.
Regenerate register_manifest.md only if a register file changes; primary_extracts
only if a PRIMARY_CONFIRMED row changes.

Constraints unchanged: no prefix on a live path; one push per file; baseline-
derived; programmatic extraction for Devanagari/quotes/URLs/SHAs; corrective cap 2
then disclose and stop; whitespace disclose-only; no history rewrite. Do NOT tick
Gate 000 closed — I review after ORDER 8. English only. Mandatory template.
No Gate 001. No engine code.

REPORT: the resolved row 2 / row 20 / RULING 14 wording verbatim, and the
continuous-band anchor finding with its A76 citation.
