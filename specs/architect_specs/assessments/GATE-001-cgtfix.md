ARCHITECT: MERGE BLOCKED — a build-critical defect I found by reading the configs
myself. Everything else verified clean; the USER's four items are all complete.

FIRST ACTION: commit this block VERBATIM to
specs/architect_specs/assessments/GATE-001-cgtfix.md + ONE index line.

## THE DEFECT — all three CGT windows have short_term and long_term SWAPPED
configs/costs.yaml on gate/001-skeleton as landed:
  window 1 short 5.0 / long 7.5; window 2 short 7.5 / long 10.0;
  window 3 short 3.75 / long 5.0.
THE PRIMARY TEXT SAYS THE OPPOSITE. B25 (IRD FY2083/84 schedule, PRIMARY_CONFIRMED)
verbatim: "...तीन सय पैसट्टी दिनभन्दा बढी अवधि... सात दशमलव पाँच ... तीन सय पैसट्ठी
दिन वा सोभन्दा कम... दश प्रतिशत" — MORE than 365 days = 7.5; 365 or FEWER = 10.
A64 confirms independently: "३६५ दिन भन्दा बढी... ७.५ प्रतिशत र ३६५ दिन वा सोभन्दा
कम... १० प्रतिशत".
CORRECT MAPPING (short = ≤365d, long = >365d):
  window 1 (≤2026-07-16): short 7.5, long 5.0
  window 2 (2026-07-17→): short 10.0, long 7.5
  window 3 (2026-09-16→): short 5.0, long 3.75
ROOT CAUSE: RESEARCH_LOCK row 7 writes "5/7.5 → 7.5/10 → 3.75/5" in LONG/SHORT
order; you mapped the pairs positionally into short_term/long_term keys. An
ambiguous slash notation became two named fields, reversed. This inverts the
365-day cliff — the backtester would reward early selling. Green tests cannot catch
it: no test asserts the semantic direction.

## ORDER
1 Fix configs/costs.yaml on the BRANCH: the three rate pairs to the correct mapping
  above. Baseline-derived, minimal diff, nothing else changes. Verify against the
  B25/A64 quotes PROGRAMMATICALLY, not from the lock's slash notation.
2 RESEARCH_LOCK row 7: replace the ambiguous "5/7.5" notation with explicit
  long_term/short_term labels so this cannot recur. No rate VALUE changes — the
  lock's numbers were right, only its notation was ambiguous. Same-commit lock regen.
3 Add a test asserting the DIRECTION: for every CGT window, short_term rate >
  long_term rate. That is the invariant the swap violated and no test covered.
4 Vlog #29: the defect, the primary-text proof, the root cause, the new guard.
5 Ledger + PROJECT_STATE + Stonk mirror per the snapshot convention.

Do NOT merge. Do NOT push Stonk main. CAS before every push. Correctives compose
ONLY from the verified canonical. English only. Mandatory template.
REPORT: the three corrected rate pairs verbatim and the new direction test.
