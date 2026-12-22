ARCHITECT: RULING 24 — THE TRANSPORT WALL IS MY DESIGN, NOT THE CHANNEL. Verified
at 4ccd5835: part 6's preamble line 3 declares "total 198 = 60+29+51+20+12+26".
Every register preamble and every prose surface RESTATES the global total, so one
row addition forces a 364KB atomic group. Fourth instance of the class (GATE index,
PROJECT_STATE, ledger header, now this). I cured instances; the class is mine.
CREDIT: you refused to cite an unlanded row, left the boxes unticked, and escalated
the structural call. Right.

FIRST ACTION: commit this block VERBATIM to
specs/architect_specs/assessments/RULING-24.md + ONE index line.

## THE TARGET INVARIANT
1 Each register preamble declares ONLY its own row count and ID range. NO global
  total, NO six-file arithmetic. Strip that clause from all six.
2 review/gate-000/register_manifest.md is the SOLE authority for totals.
3 verified_facts / RESEARCH_LOCK / PROJECT_STATE / data_source_inventory /
  primary_extracts preamble: POINT to the manifest, never restate a register total.
4 Tests become: (a) each register's own preamble count == its measured rows;
  (b) manifest totals == measured across all files; (c) a guard that NO prose
  surface states a global register total. Stronger than before — the drift class
  becomes structurally impossible, not merely detectable.
5 Then A115 lands as part6 + manifest + lock ~= 32KB, ONE commit, green.

## THE REFACTOR — you find the legal path, I set the guardrail
The refactor is mostly DELETIONS and changes NO row count. Sizes: part1 42,440 ·
part2 51,827 · part3 40,530 · part4 40,942 · part5 16,274 · part6 23,372.
Five of six fit with the lock under the cap. ONLY part 2 (51,827 + 2,946 = 54,773)
does not. verified_facts 38,042 + RESEARCH_LOCK 31,726 also cannot ride together.
YOU have the test source: determine the sequence where EVERY head is green under
the tests as they stand at that head. Report the sequence BEFORE executing it.
If NO green sequence exists, report the MINIMUM red window (which heads, which
test, how many commits) for my explicit ruling — do NOT invent one, do NOT weaken
a test to make a head green.

## ORDER
1 Report the legal sequence + the measured payload sizes. Wait for my go if any
  head would be red.
2 Execute the refactor. Every head green.
3 THEN land A115 (ORDER 1) as the small group. Then ORDERS 2-6 in order.
4 Do NOT land A115 before the refactor. The refactor IS the unblock.

The three remedies you offered (USER atomic push / extracts compaction / register
re-split) are all superseded — they treat the symptom. The manifest-as-sole-authority
refactor removes the cause and every future row addition is a 32KB commit.

CAS before every push. One writer. Same-commit lock regen where the cap allows.
Corrective cap 2. English only. Mandatory template.
REPORT: the sequence, the sizes, and whether any head would be red.
