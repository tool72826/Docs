ARCHITECT: RULING 19 OBSERVATION PERFORMED BY THE USER. PRIMARY EMPIRICAL EVIDENCE.
SAIL, Monday 2026-12-21, continuous session, tms22.nepsetms.com.np order-entry.

THE DATA (three observations, verbatim exchange output):
 14:04:45 NPT  LTP 811.9  range 787.6-836.2
 14:05:45 NPT  LTP 812    range 787.7-836.3  (NEPSE error text verbatim: "Price
   should be within valid range from 787.7 to 836.3 with tick size of 0.1")
 14:10:33 NPT  LTP 815    range 790.6-839.4  (verbatim: "from 790.6 to 839.4")
Invariant fields across all three: OPEN 784, D HIGH 819, D LOW 784, PRE CLOSE
785.1, AVG 808.27. Holdings 0, trading limit 0.00 — no order placeable, no risk.

THE ARITHMETIC (verify it yourself, do not take my word):
 811.9 x0.97=787.543 -> 787.6 ; x1.03=836.257 -> 836.2
 812   x0.97=787.64  -> 787.7 ; x1.03=836.36  -> 836.3
 815   x0.97=790.55  -> 790.6 ; x1.03=839.45  -> 839.4
=> the continuous band is +/-3% OF LTP, TRAILING (re-anchors per trade), with
band edges rounded INWARD to the Rs 0.10 grid (low ceil, high floor).

RULING 23 — COMPOSITION RESOLVED; ARCHITECT SELF-CORRECTION.
The continuous +/-3% band TRAILS the last traded price. The "fixed for the day"
reading derived from A76 rule 12(2) is REFUTED empirically. THT's "prevailing
price" was CORRECT. MY ERROR: I flagged that a reading rendering the day cap
inoperative was suspect, then accepted it anyway. Record as an ARCHITECT
SELF-CORRECTION, not a GLM error.
NOT SETTLED: the +/-15% DAY-CAP anchor (opening vs previous close). The day's
range 784-819 is far inside both candidate bands; this observation cannot
distinguish them. A58 official-host text remains the path. Do NOT change it.

FIRST ACTION: commit this block VERBATIM to
specs/architect_specs/assessments/RULING-23.md + ONE index line.

## ORDER
1 Register the observation as a NEW row (next free A-id): source_type
  tms_live_observation, the verbatim error strings as exact_quote, the three
  LTP/range pairs, the timestamps, the invariant fields. Tag with your reasoning
  disclosed — the exchange's own validation text is official output actually
  observed and quoted.
2 RESEARCH_LOCK row 20: composition RESOLVED (trailing), cite the new row.
  Row 2: the continuous layer's anchor corrected. The day-cap layer UNCHANGED.
3 configs/market_rules.yaml continuous layer: anchor -> last_traded_price,
  anchor_mode -> trailing_per_trade. Add band_edge_tick_rounding: inward
  (low ceil, high floor) with the new row as source. Day-cap layer UNTOUCHED.
4 Add a DIRECTION/ANCHOR test asserting the continuous anchor is LTP-trailing —
  the invariant that was wrong. Prove it RED on the pre-fix config first.
5 Record the three bonus facts: inward tick rounding; five session tabs incl
  AFTER MARKET; MKT exists alongside LMT.
6 vlog #33, ledger refresh, PROJECT_STATE, Stonk mirror, CHECKLIST.

Split-first: any payload >15KB is a split candidate. CAS before every push.
Same-commit lock regen. Corrective cap 2. English only. Mandatory template.
REPORT: the arithmetic you verified, the new row id, the config diff.
