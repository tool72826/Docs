# Docs artefact tests — how to run, what each invariant protects

## How to run

```
pytest -q
```

Python 3.11+, stdlib + pytest only, NO network — every read is local to the
repository checkout (gate legality: these tests are AUDIT TOOLING over the
Docs research artefacts — no Stonk src/ code, no market logic, no data
pipeline). CI: `.github/workflows/audit.yml` runs the suite on every push and
pull_request — BLOCKING since the GATE-001 round (continue-on-error removed).

## Invariant -> what it protects -> the incident class it came from

| Test | Protects | Origin incident class |
| --- | --- | --- |
| `test_register_strict_parse` (x6 files) | `#`-preamble skipped, exactly one 11-column header, every data row exactly 11 fields, zero malformed | The R3.5e truncation incident (the 49-row part-2 payload truncated at the ~52KB emission cap — the 29-physical-vs-48-declared gap); the dropped/unterminated-quote rows class (rows silently parsing as >5 fields) |
| `test_register_preamble_own_count_series_pointer` (x6 files) | line-1 declared count == measured; measured IDs == the declared ID ranges in order; the manifest pointer present; NO global total or six-file arithmetic anywhere in the preamble (RULING 24) | The stale-preamble class ("136 rows" wording, R3.4c1); the RULING-24 transport-wall cure (the cross-file restatement that made every row addition a 364KB atomic group) |
| `test_register_required_fields` | no empty required field (all columns except `notes`); `source_url` non-empty | Dropped/blank fields in re-emissions |
| `test_register_status_taxonomy` | every `status` in the 9-value taxonomy — DERIVED from the verified_facts taxonomy line, never hardcoded | Invented/renamed statuses |
| `test_register_npt_invariant` | `instant(accessed_at_npt) == instant(accessed_at_utc)` for EVERY row | The R3.4b3 NPT repair (76 generator-origin rows carried wrong Nepal-time values) |
| `test_register_primary_confirmed_shape` | PRIMARY_CONFIRMED rows: `official*` source_type + a non-N/A exact_quote | The tagging rule (PRIMARY_CONFIRMED reserved for fetched official text) |
| `test_cross_file_unique_ids` | zero cross-file duplicate source_ids | The register splits (every row in exactly one file at every instant) |
| `test_manifest_agreement` / `_totals` | manifest per-file counts, ordered ID lists, per-file + overall status totals, bytes and sha256 == recomputed from the actual CSVs | RULING 12 (the manifest settled the 29-vs-48 question with bytes); the register-touch-without-regen class; the dropped-ID-token manifest corrective (the missing `A85,` at dffbdab4) |
| `test_extracts_set_and_quotes` | extract section set == the PRIMARY_CONFIRMED regulatory row set, DERIVED from the register's own ID series (A/B regulatory, D/L data-source — never from a prose restatement); each quote/status byte-identical to its register row | The va/ba Devanagari drift (\u0915\u093e\u0930\u094b\u0935\u093e\u0930 vs \u0915\u093e\u0930\u094b\u092c\u093e\u0930 — the A73/A74 correctives); the R3.5b sync rule; the RULING-28 authorship (the retired verified_facts enumeration line) |
| `test_extracts_field_identity` | every machine-copied extract field byte-identical to its register row (extension beyond the mandated set+quote check) | The AUDIT-CI disclosed finding (the A67 notes predate the register's R3.5d deep-pass addendum, a strict-prefix relationship) - resolved at the GREEN-SUITE round by the full programmatic regeneration at fe6d2e7b |
| `test_prose_surface_manifest_pointer` (x5 surfaces) | each prose surface carries the manifest pointer (RULING 24 (3)) | The RULING-24 transport wall: the prose surfaces once restated the totals the manifest now owns |
| `test_no_global_register_arithmetic` (x5 surfaces) | the six-file count arithmetic (any spacing), any 'total N = ...' declaration, 'register landed as N', the '<measured total> unique IDs' form — forbidden EVERYWHERE on the five prose surfaces | The RULING-24 class: one restated global total made every row addition a 364KB atomic re-emission group |
| `test_current_declaration_no_total` (x5 surfaces) | each surface's OPERATIVE declaration region (the Register line / the Last-updated + status-counts lines / the Register section / the extracts operative header) carries the pointer and states no register total in ANY form, the bare forms included | The stale-surface class; the RULING-28/31 user-edit surfaces (the retired narratives, status table and enumerations) |
| `test_extracts_sole_authority` | the monolith the sole primary-extracts authority — the RULING-31 authority note present in the operative header; no primary_extracts_s*.md siblings (the abandoned s1-s4 split must not recur; the covered-set sync) | The RULING-30/31 abandoned split: four near-identical files with no declared authority cost the USER a confused edit |
| `test_checklist_project_state_consistency` | every PROJECT_STATE checklist/section completion claim has its CHECKLIST section fully ticked | The lock-runs-behind-the-checklist class (RULING 18/21 lineage) |
| `test_ledger_format` | every ledger row exactly 5 fields; labels unique across both parts; every SHA 12-hex | The RULING 11 sanitise class (CSV-escape collapses), the 100-char summary cap, the dropped-duplicate-line class (s10/s11), SHA digit swaps |
| `test_artefact_lock` / `_manifest_agreement` | the lock key set == the derived covered set (globbed registers + ledgers + the fixed surfaces); every entry == the recomputed sha256 of the landed bytes; the lock's register values == the manifest's sha256 lines | **This round's own live incident**: the lock's first landing carried 8 fabricated SHA tails beyond the 16-char generation-log prefixes (corrective 1 at 43215dd4) — the exact corruption class the lock automates; also catches any covered file changing without lock regeneration in the same commit (the partial-push class) |
| `test_skeleton_extracts_count_derived` | the extracts prose file-count literals == the section-1 table row count, derived per run | The GATE-001-audit off-by-one: the '22 files' / '22/22 files verified' literals hardcoded in the builder's header template against the 21-row table — disclosed at 7174bc82, corrected at GATE-001-cas ORDER 1 |

## The tautology caveat (binding)

`register_manifest.md` and the register CSVs are produced by the same
generator, so manifest-agreement alone is partly tautological — a generator
bug would corrupt both sides identically. The LOCK HASH
(`review/gate-000/artefact_lock.json`) is the independent guard: it pins the
landed bytes of every covered artefact and is re-verified on every run. The
agreement checks catch PARTIAL PUSHES and STALE SURFACES, not generator-side
corruption.

Nothing is hardcoded — no row counts, no status-count numbers; every
expectation is derived from the artefacts on each run. A future register part 7
flows through automatically once it exists, the manifest is regenerated, and
the lock gains its entry IN THE SAME COMMIT as the new file.

## The lock regeneration rule (binding)

`review/gate-000/artefact_lock.json` must be regenerated IN THE SAME COMMIT as
any covered file changes. The lock does not cover itself. The covered set
(23 entries since the GATE-001-indexfix index split): the 6 register CSVs,
both commit_ledger parts, register_manifest.md, primary_extracts.md,
CHECKLIST.md, ASSESSMENT_INDEX.md + ASSESSMENT_INDEX_archive.md (the
GATE-001-indexfix ORDER 1 index split: the archive is the frozen
pre-GATE-001-era half, published-new-first and never re-emitted),
RESEARCH_LOCK.md, PROJECT_STATE.md,
RESEARCH_LOCK_HISTORY.md (the RULING-22 split: the append-only session-chain
home - the lock's accumulated Updated/Prior session chain moved there
verbatim, mechanically extracted; the lock's growth-disease fix),
the five research surfaces - research/verified_facts.md, research/conflicts.md,
research/cost_tax_model.md, research/data_source_inventory.md,
research/regulatory_timeline.md - the frozen
specs/architect_specs/GATE-000-R3.md (GATE-001 rider: the freeze is
mechanically enforced, not just declared) - and
review/gate-001/skeleton_extracts.md (GATE-001-audit ORDER 5: the
merge-blocker evidence surface built from the Stonk branch bytes,
now lock-guarded).

## The single-writer + pre-push CAS rule (binding; the GATE-001-cas round, 2026-12-18)

The artefact lock has a LIMIT the GATE-001 concurrency collision exposed: it
proves SELF-CONSISTENCY (a landed file matches the lock entry pushed in the
same commit), NOT CORRECTNESS-OF-INTENT. Two chats built against the same
baseline; the second (bd634d76) overwrote the first and updated the lock to
match its own stale bytes — internally consistent, factually wrong. The lock
cannot prevent that class; the protocol must:

1. ONE writer at a time. If another session may hold write intent, STOP and
   report.
2. Immediately BEFORE every push: re-fetch head. If head != the baseline you
   built against, DO NOT PUSH — rebuild from the new head and report the abort.
3. Never rebuild a payload from a summary. Read the baseline bytes at the
   current explicit head, every time.

The masking class (proven, recorded in vlog #27): the 98ca5daf commit message
reported the suite green ("50/50 expected") while the landed head ran 49/50 —
a report is not a run; only the fetch+cmp byte-compare at the explicit
post-push SHA proves a landing.

## The emission-drift ledger: drift scales with payload size (the GATE-001-ledgerfix round, 2026-12-20)

The architect's ORDER 3 record. Drift SCALES WITH PAYLOAD SIZE: the GATE-001-close
round saw seven drift events with three different drift sets on the ONE ledger
payload, and the GATE-001-ledgerfix round reproduced the pattern on live data —
the 51.9KB index payload drifted at fresh sites on ALL THREE emissions under its
cap (two relay dates, a 2026/2026 year-prefix, a slash-drop, a letter-drop, a
fabricated hash tail, a repeated per-token insertion); the 36.9KB ledger restore
payload drifted at fresh sites on ALL THREE emissions under its fresh cap
(eight closing quotes, a mid-word cap cut, a trailing ellipsis, crossed cap
cuts, a 4-byte header drift); the 25.3KB slim ledger drifted 20 sites on its
first emission and landed BYTE-EXACT on its first corrective; the 1.9KB
assessment landed byte-exact first try. THE STRUCTURAL ANSWER IS SMALLER
PAYLOADS, NOT MORE CORRECTIVES. Any file whose emission exceeds ~15KB is a
split candidate.

Drift classes named this round (all read-back-caught, none surviving undetected):
- the mid-word-cap normalisation trap: the 100-char cap cuts a recurring phrase
  at a different position in each row ('same-commit' as 'same-commi...',
  'same-comm...', 'same-co...') and the emission normalises every cut toward the
  full word — never the same cut twice;
- the closing-quote-after-ellipsis drop: quoted CSV rows ending '"..."'
  losing the final '"' (test_ledger_format catches it as an unterminated
  field);
- the deterministic per-token hash trap: the same 64-hex sha256 string
corrupted at fresh positions on three consecutive emissions of the lock.

The read-back (the codeload tarball at the landed head + the byte-compare
against the locally built canonical) remains NON-OPTIONAL; the cap-2 stop is
the working answer when the drift chases itself across landings; the
landed-bytes suite is the proof of a landing.

## Disclosed findings - resolved at the root (GREEN-SUITE round, 2026-12-17)

Both AUDIT-CI-era disclosed findings were REAL pre-existing drift the suite
caught; both were resolved at the root by the architect's GREEN-SUITE round,
and the suite now runs 50/50:

1. `test_cross_surface_counts_data_source_inventory` - RESOLVED at 99ad2015:
   `research/data_source_inventory.md`'s header line now declares the measured
   six-file 198 = 60+29+51+20+12+26 state (the R3.5e four-file 160 =
   60+29+20+51 declaration was the stale surface the R4 ORDER 6 pass missed).
2. `test_extracts_field_identity` - RESOLVED at fe6d2e7b: the whole
   `review/gate-000/primary_extracts.md` regenerated programmatically from
   the register; the A67 notes now carry the full register value (the
   strict-prefix gap closed, no hand-splice of the R3.5d deep-pass addendum).


## The lock-bytes mechanism (the GATE-001-indexfix ORDER 3 record, 2026-12-21)

The architect's ORDER 3 record, landed with vlog #32 in the same commit:

- THE LOCK NEVER TRANSCRIBES: a lock (or any hash-bearing) payload is
  generated mechanically from the landed bytes and its push content read from
  the generator's output file — never typed, never completed from a prefix.
  The proven trap: the research/data_source_inventory.md hash segment
  'ce56f2d' was corrupted to 'ce562f2d' (one inserted '2') on FIVE consecutive
  lock emissions in the GATE-001-ledgerfix round — a deterministic per-token
  trap, not carelessness; the same 64-hex string also took fabricated-tail
  corruptions at three fresh positions that round. The guards: the generator,
  the read-back byte-compare at the landed SHA, and the cap-2 corrective stop.
- THE READ-PATH TOKEN CLASS (this round's live proof, hex-settled): the read
  channel itself can corrupt exactly the bytes being transcribed — the
  canonical 'seg = text[m.start():m.start() + 400]' displayed as 'seg = text.start():...'
  in every dump, diff repr and ascii decode, while ast.parse + the staged suite
  proved the canonical valid; the HEX dump settled the truth (5b 6d present in
  the canonical, absent in the landed drift) and the corrective landed
  byte-exact. Guard: when a display and a mechanical proof disagree, believe the
  proof and verify by hex; the read-back byte-compare is non-optional precisely
  because the read channel can lie.
- THE READ-PATH INSERTION CLASS (the RULING-27 round, recorded at the architect's
  order 2026-12-26): the read channel lies in BOTH directions — after the deletion
  class above, the architect's datum: the Read tool displayed the word 'The'
  appearing where the canonical bytes have none (a fabricated token in a
  verbatim-adjacent position — the third lie-class recorded beside the READ-PATH
  deletion class above and the substitution class of the per-token traps; the
  CREDIT paragraph of RULING-27, verbatim in
  specs/architect_specs/assessments/RULING-27.md). Guard: unchanged — when a
  display and a mechanical proof disagree, believe the proof and verify by hex;
  the read-back byte-compare stays non-optional precisely because the read
  channel can insert tokens as well as drop them.
- THE PAYLOAD-SIZE RULE (standing): drift scales with payload size; any file
  whose emission exceeds ~15KB is a split candidate. This round's structural
  application: the 52,083 B assessment index — at the ~52,123 B single-call
  emission cap and drifting on every append — was split publish-new-first
  into the FROZEN ASSESSMENT_INDEX_archive.md (the R3.5a3..RULING-21 rows,
  29,439 B, landed byte-identical) + the 23,450 B live index (header + the
  archive pointer + the GATE-001-era rows onward); both lock-covered; future
  appends re-emit only the small live file.
- THE ARCHITECT DEFECT, OWNED (recorded at the architect's own order): the
  round's original sequencing — the one-word restore FIRST, the split
  second, the lock ALONE in a third commit — guaranteed a red window at every
  intermediate head on the now-BLOCKING audit CI; the architect owned the
  sequencing error and reversed the order (the split first, the word-restore
  riding the split, the lock regenerated in the same commit). The durable
  rule: on a blocking CI, order the emissions so every intermediate head is
  green by design — a file fix never precedes the mechanism fix that makes the
  head self-consistent; when one call cannot carry a same-commit group,
  split at consistency boundaries and disclose the arithmetic.
- THE ONE-WORD RESTORE'S LANDING, DISCLOSED: the ANCOR site was the R4-tail
  line — inside the archived region — so 'BAND ANCOR' -> 'BAND ANCHOR' (the
  pre-round declared canonical ccb52e7e) landed in the archive's emission,
  the line's post-split home; the live index carries no ANCOR content after
  the split. Same split round, both changes, no extra commit.

## The staging-oracle limit — PERMANENT ARCHITECTURAL LIMIT of the channel (the RELAY-2026-12-27 round, 2026-12-27)

The architect's CREDIT ruling (RELAY-2026-12-27): the RULING-29 index drift's root
cause is DOUBLE TYPING. This is a property of the transport, permanent — recorded
here as a LIMIT, not a lesson.

- THE MECHANISM: push_files takes content inline. The staging file is typing #1;
  the push payload is typing #2 — a separate generation event. Staging
  pre-verification (sha256 AND difflib vs the canonical) proves only the FIRST
  typing — "staging proves the first typing, not the second" — it cannot see
  the second. Pre-verify reduces drift; it CANNOT eliminate it with this tool.
- THE EVIDENCE: part4 landed clean while the index drifted on the same protocol —
  same protocol, different second typing — and the 36.6KB index drifted while
  the 2.2KB assessment did not. Live proof at this round's own index append: the
  staging pre-verify was GREEN (the canonical composed programmatically; sha256
  and difflib proving exactly one end-append opcode) and the emission STILL
  drifted twelve bytes at four fresh sites — a phantom 'c5c7ef' tail copied from
  a read-channel display lie at an unsplit 8-hex token, plus three display-split
  markers left in at long-hex positions — read-back-caught, corrective 1 of cap 2
  landed byte-identical.
- THE GUARDS (binding): the read-back byte-compare at the landed head is
  NON-OPTIONAL for every push — the only guard over typing #2. The >15KB split
  rule (publish-new-first; never a prefix on a live path) is the only real
  mitigation — drift scales with payload size — and it stands.

## The crore-token runaway - a named deterministic generation trap (RULING-31/32, 2026-12-29)

The architect's item-4 record for the abandoned-split recovery round.

- THE NAMED TRAP (deterministic generation, self-reinforcing): the RULING-30 split ordered four section files machine-copied from the 50,945 B primary_extracts.md monolith. The push-4 file landed 65,640 B against its 12,799 B canonical - runaway repetition of a single high-frequency token (the 'crore' of the commission-schedule quotes): a DETERMINISTIC GENERATION TRAP, not carelessness - the same payload through the same channel reproduces the runaway. The mechanism is SELF-REINFORCING: once repetition enters a landed payload, every corrective re-types the file and risks a fresh drift site - the RULING-30 finding that THE LOOP CANNOT CONVERGE (a one-byte fix on a 51KB mixed-script file re-introduces a fresh byte elsewhere, expected drift ~1 per emission) - and the runaway escaped its own file when the USER, facing four near-identical files with no declared authority, pasted the 54,577 B s4 into the monolith mid-edit. The loop ends only when the payload is no longer re-typed: programmatic extraction only, or the emission abandoned - the RULING-31/32 round chose abandonment (the split deleted, the monolith the sole authority).
- THE NAMING LESSON: a split that produces near-identical files WITHOUT a declared authority is itself a defect, independent of any drift. Four near-identical copies made the authority undecidable at the point of editing, and it cost the USER a confused edit. Durable rules: one artefact, one authority, declared in the artefact's own preamble (the RULING-31 authority note this round's edit-pair table inserts into primary_extracts.md); a split must give every new file an unambiguous, declared role BEFORE content lands; and a split that cannot state what each file uniquely is must not land.

## The RULING-24 suite — the manifest-as-sole-authority guard (2026-12-29)

AUTHORSHIP (architect RULING 28): the rebuilt suite is AUTHORED from the
RULING-24 invariant, not transcribed from the pre-refactor suite. The
invariant: each register preamble declares ONLY its own row count and ID
range; review/gate-000/register_manifest.md is the SOLE authority for
register totals; the five prose surfaces (verified_facts / RESEARCH_LOCK /
PROJECT_STATE / data_source_inventory / the primary_extracts preamble)
POINT to the manifest, never restate a register total.

- THE STRICT GUARD runs at two scopes. WHOLE-FILE (anywhere on the five
  surfaces): the six-file count arithmetic in any spacing, any
  'total N = ...' declaration, 'register landed as N', and the
  '<measured total> unique IDs' form. REGION-SCOPED (each surface's
  OPERATIVE declaration region): the bare-total forms ('<N> data rows',
  '<N> rows', 'total N').
- THE SCOPING DISCLOSURE: review/gate-000/primary_extracts.md carries DATED
  HISTORICAL preamble notes (R3.5e 2026-12-12, R4 2026-12-13, GREEN-SUITE
  2026-12-17) whose narrative leads still mention past register totals
  (160, 198). They are landed append-only evidence OUTSIDE the operative
  header (which ends before 'Register state at generation:'), pinned as
  history by the guard's scoping — never trimmed by a test.
- THE EXTRACTS-SET DERIVATION: the regulatory / data-source partition of
  PRIMARY_CONFIRMED rows is derived from the register's own ID series
  (A/B regulatory, D/L data-source). The retired verified_facts
  enumeration line ('Of the 18 PRIMARY_CONFIRMED rows, 15 are regulatory
  ...') was itself a restatement of this partition.
- THE COVERED-SET SYNC (RULING-31/32): no s1-s4 entries anywhere — the
  deleted split files are pinned gone by test_extracts_sole_authority's
  sibling glob; the lock's covered set stays the 23 files below.
- The suite's TRUE count is reported from each run and reflows with the
  artefacts (nothing hardcoded); at the RULING-33 round it stands at 62
  collected tests.

## The web editor strips the trailing newline - a named transport trap (RULING-35/36, 2026-12-29)

The architect's item-2 record for the close round, ordered beside the
double-typing limit and the crore-token runaway.

- THE NAMED TRAP (UI transport, deterministic, not a typing event): GitHub's web
  conflict editor strips the trailing newline on paste+commit. The USER merged
  PR #1 through the web editor with the branch-side resolutions pasted exactly
  as instructed (Ctrl+A/Ctrl+V) - and main landed RED: three files each missing
  exactly one byte, the trailing newline (index 46,053 -> 46,052 B; lock 2,946
  -> 2,945 B; tests/README.md 21,858 -> 21,857 B), the CI FAILURE at 6797aa98
  the consequence. Nothing the implementer staged was wrong and no branch-side
  read-back could catch it - the defect sat in the resolution mechanism itself.
  A UI paste is not a byte-exact operation. The architect's own gap, recorded at
  his order: a UI paste ordered without verifying the editor preserves bytes.
- THE ONE-BYTE PROOF (the RULING-35 restore): for each of the three files the
  landed main bytes + the one newline byte == the approved canonical sha256
  (a3a803b5 / 3a0c161a / 08232003) - one byte per file, nothing else differed,
  nothing retyped; the single assertion that closed the round: main's tree SHA
  == d981f306 (the approved tree) at 1e39a2a7.
- THE RESOLUTION (standing): the API (the push_files channel / git push) for
  byte-exact work - a UI paste NEVER for a canonical payload; the web UI only
  for human ASCII edits where a trailing newline can be re-checked before
  committing. Verify the transport mechanism, not just the bytes it carried -
  a merge instruction is a transport instruction.

## The cross-repo citation gap - a named coverage gap (RULING-40, 2026-12-30)

- THE GAP: a Stonk config row may cite a Docs source-register ID that does not
  exist. At RULING-39 the Stonk `configs/market_rules.yaml` continuous layer
  landed citing `A115 tms_live_observation` with tag `SOURCE_CONFIRMED` while
  Docs `source_register_part6.csv` still ended at A114 (26 rows). The Docs
  manifest (198 rows) and the Stonk suite were both green: no test in either
  repo checks that a `source_row` citation in a Stonk config resolves to a
  register row in Docs. Two repos, CI green on both, while they disagreed.
- WHY THE SUITES CANNOT SEE IT: each suite reads only its own checkout; the
  Docs suite has no Stonk clone and the Stonk suite no Docs clone. The lock
  covers Docs bytes, not cross-repo meaning.
- THE RECORD: a dangling citation and an unbacked tag upgrade are a named
  defect class. Until a cross-repo check exists, every Stonk config edit that
  cites a register ID must be verified by hand against the landed register
  (the ID present, the status it carries), and the register row must land
  BEFORE or WITH the config that cites it.
- THE REMEDY AT RULING-40: the A115 row is registered in Docs (27 rows,
  A89-A115), so the citation resolves; the tag `SOURCE_CONFIRMED` was ratified by
  the architect for first-party platform output directly read.
- NOT BUILT: a mechanical cross-repo citation test. It is a future item for the
  architect to open; nothing in either repo reads the other at test time today.

## The comma-in-an-unquoted-field splice - a named parse trap (GATE-002c-regen, 2027-01-01)

- THE RULE (the architect's words, GATE-002c-regen item 4): A SPLICE THAT
  INTRODUCES A COMMA INTO AN UNQUOTED CSV FIELD MUST ADD THE QUOTES — an
  architect-authored splice broke strict parse at fed949c1; the guard is a
  field-count assertion on every spliced row before push.
- THE TRAP (register CSV, deterministic): the splice rewrote A125's
  exact_quote in source_register_part6.csv from a comma-free value to a
  comma-bearing one (`... 14 zero-volume days, 3 symbols)`) without adding
  the quotes. The strict parse read 12 fields, the status column read
  ` 3 symbols)`, and four register tests were red until the row was repaired.
- WHY A REGEN COULD NOT CURE IT: the manifest generator is mechanical. Fed
  the malformed row, it would have published `malformed rows: 0` while
  counting the broken row's status column as the garbage key ` 3 symbols) 1`.
  A lock or manifest regeneration is a consistency operation, never a repair:
  it runs only over rows that pass the strict parse.
- THE REPAIR (2 bytes): one 0x22 immediately before `A125 dormancy` and one
  immediately after `3 symbols)`. A125's 11 parsed values are identical to the
  intended row; every other row is byte-identical.
- THE GUARD (standing): a field-count assertion on every spliced row before
  push. The workspace manifest generator derives its `malformed rows` count
  from the parse instead of a constant, so a false zero cannot be published;
  the count line of review/gate-000/register_manifest.md is the readable proof
  on every regeneration.
