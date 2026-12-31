ARCHITECT: VERIFIED at fed949c1. All six splices landed: A123 claim+exact_quote,
A125 claim+exact_quote, row 13 pipe escaped, item 8 synced. All four old strings
absent. RESEARCH_LOCK 32,777 B = 32,700 +76 (item 8) +1 (backslash) — the escape is
present by byte arithmetic; the commit-patch rendering dropped the backslash in BOTH
lines and I nearly called it unlanded. Display lie in MY channel, disclosed.
Stonk untouched 1dd4d233.

Main RED at fed949c1 (audit failure 19:15:26Z) — the expected window: two lock-covered
files edited via UI, no same-commit regen possible.

## ORDER — ONE push
1 Read the landed bytes of source_register_part6.csv and RESEARCH_LOCK.md at fed949c1.
2 Regenerate review/gate-000/register_manifest.md from the landed CSVs and
  review/gate-000/artefact_lock.json from the landed tree. ONE commit, both files.
  Do NOT retype part6 or RESEARCH_LOCK. Do NOT change any row or clause.
3 Verify row 13 now renders exactly 5 cells (the escaped pipe counts as content).
4 Read-back byte-compare, suite at the landed head, CI conclusion from the API.

Then REPORT verbatim: the corrected A123/A125 exact_quote fields, row 13's escaped
fragment, item 8's opening clause, the suite count, the CI conclusion. I verify by bytes.

No config, no engine code, no tier upgrades, no ex-date rule, no 2016 tiers.
The RULING 10 dual stays BINDING — equity cash-only and the combined divisor are
unmeasured; mirror tier. Corrective cap 2. English only. Mandatory template.

ARCHITECT: VERIFIED at fed949c1. A125's exact_quote is unquoted AND comma-bearing —
12 fields, status reads " 3 symbols)". THE DEFECT IS MINE: I authored a splice that
added a comma to a previously comma-free unquoted field without adding quotes. Owned.
A123 well-formed. RESEARCH_LOCK 32,777 B, one backslash, row 13 five cells, item 8
synced — all correct.

CREDIT: you refused to regenerate the sole-authority manifest from known-malformed
bytes and PROVED the ordered regen leaves 4 red. Option C would have published
" 3 symbols) 1" as a status key under a hardcoded "malformed rows: 0". You caught a
lie before it became authoritative.

## OPTION B AUTHORIZED, with a hard stop
1 ONE commit: part6 (the 2-byte quoting repair) + register_manifest.md + artefact_lock.json
  + the FIRST ACTION assessment + its index line.
  The repair: insert one 0x22 immediately before "A125 dormancy" and one immediately
  after "3 symbols)". NOTHING else. Assert A125's 11 parsed values identical to the
  landed row's intended values, and every other row byte-identical.
2 HARD STOP: if the part6 assembly fails byte-verify against the canonical TWICE,
  STOP and ask the USER for the two UI edits (option A). Do not attempt a third.
3 RIDER — the generator defect you found: manifest_gen.py HARDCODES "malformed rows: 0".
  DERIVE it from the parse instead. Byte-neutral today (after the repair every row is
  11 fields), and it makes the false statement impossible in future. Same commit.
4 Record in tests/README.md: A SPLICE THAT INTRODUCES A COMMA INTO AN UNQUOTED CSV
  FIELD MUST ADD THE QUOTES — an architect-authored splice broke strict parse at
  fed949c1; the guard is a field-count assertion on every spliced row before push.
5 Read-back byte-compare, suite at the landed head (expect 65/65), CI conclusion
  from the API (retry after the quota reset; a cached actions page is not evidence).

REPORT verbatim: A125's repaired raw field, its 11 parsed values, the manifest's
part6 status line and malformed count, the suite count, the CI conclusion.
No config, no engine code, no tier upgrades, no ex-date rule. RULING 10 dual stays
BINDING. Corrective cap 2. English only. Mandatory template.
