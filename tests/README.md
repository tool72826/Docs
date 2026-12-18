# Docs artefact tests — how to run, what each invariant protects

## How to run

```
pytest -q
```

Python 3.11+, stdlib + pytest only, NO network — every read is local to the
repository checkout (gate legality: these tests are AUDIT TOOLING over the
Docs research artefacts — no Stonk src/ code, no market logic, no data
pipeline). CI: `.github/workflows/audit.yml` runs the suite on every push and
pull_request (REPORT-ONLY, non-blocking, for now).

## Invariant -> what it protects -> the incident class it came from

| Test | Protects | Origin incident class |
| --- | --- | --- |
| `test_register_strict_parse` (x6 files) | `#`-preamble skipped, exactly one 11-column header, every data row exactly 11 fields, zero malformed | The R3.5e truncation incident (the 49-row part-2 payload truncated at the ~52KB emission cap — the 29-physical-vs-48-declared gap); the dropped/unterminated-quote rows class (rows silently parsing as >5 fields) |
| `test_register_preamble_count_and_series` | line-1 declared count == measured; measured IDs == the declared ID ranges in order; the cross-file total declaration == measured | The stale-preamble class ("136 rows" wording, R3.4c1); the RULING 13 four-file split count-sync |
| `test_register_required_fields` | no empty required field (all columns except `notes`); `source_url` non-empty | Dropped/blank fields in re-emissions |
| `test_register_status_taxonomy` | every `status` in the 9-value taxonomy — DERIVED from the verified_facts taxonomy line, never hardcoded | Invented/renamed statuses |
| `test_register_npt_invariant` | `instant(accessed_at_npt) == instant(accessed_at_utc)` for EVERY row | The R3.4b3 NPT repair (76 generator-origin rows carried wrong Nepal-time values) |
| `test_register_primary_confirmed_shape` | PRIMARY_CONFIRMED rows: `official*` source_type + a non-N/A exact_quote | The tagging rule (PRIMARY_CONFIRMED reserved for fetched official text) |
| `test_cross_file_unique_ids` | zero cross-file duplicate source_ids | The register splits (every row in exactly one file at every instant) |
| `test_manifest_agreement` / `_totals` | manifest per-file counts, ordered ID lists, per-file + overall status totals, bytes and sha256 == recomputed from the actual CSVs | RULING 12 (the manifest settled the 29-vs-48 question with bytes); the register-touch-without-regen class; the dropped-ID-token manifest corrective (the missing `A85,` at dffbdab4) |
| `test_extracts_set_and_quotes` | extract section set == the PRIMARY_CONFIRMED regulatory row set; each quote/status byte-identical to its register row | The va/ba Devanagari drift (कारोवार vs कारोबार — the A73/A74 correctives); the R3.5b sync rule |
| `test_extracts_field_identity` | every machine-copied extract field byte-identical to its register row (extension beyond the mandated set+quote check) | The AUDIT-CI disclosed finding (the A67 notes predate the register's R3.5d deep-pass addendum, a strict-prefix relationship) - resolved at the GREEN-SUITE round by the full programmatic regeneration at fe6d2e7b |
| `test_cross_surface_counts_verified_facts` / `_research_lock` / `_project_state` / `_data_source_inventory` | every current register-count declaration on each surface == measured (declaration, breakdown, PRIMARY_CONFIRMED, the verified_facts status table) | The stale-surface class; the AUDIT-CI disclosed finding (data_source_inventory still declaring the R3.5e four-file split 160 = 60+29+20+51 against the measured 198) - resolved at the GREEN-SUITE round by the six-file count sync at 99ad2015 |
| `test_extracts_preamble_declaration` | the extracts R4 preamble note (total, per-part list, PC split) == measured | The R4 ORDER 6 count-sync pass |
| `test_checklist_project_state_consistency` | every PROJECT_STATE checklist/section completion claim has its CHECKLIST section fully ticked | The lock-runs-behind-the-checklist class (RULING 18/21 lineage) |
| `test_ledger_format` | every ledger row exactly 5 fields; labels unique across both parts; every SHA 12-hex | The RULING 11 sanitise class (CSV-escape collapses), the 100-char summary cap, the dropped-duplicate-line class (s10/s11), SHA digit swaps |
| `test_artefact_lock` / `_manifest_agreement` | the lock key set == the derived covered set (globbed registers + ledgers + the fixed surfaces); every entry == the recomputed sha256 of the landed bytes; the lock's register values == the manifest's sha256 lines | **This round's own live incident**: the lock's first landing carried 8 fabricated SHA tails beyond the 16-char generation-log prefixes (corrective 1 at 43215dd4) — the exact corruption class the lock automates; also catches any covered file changing without lock regeneration in the same commit (the partial-push class) |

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
(21 entries since the GATE-001-audit evidence surface): the 6 register CSVs,
both commit_ledger parts, register_manifest.md, primary_extracts.md,
CHECKLIST.md, ASSESSMENT_INDEX.md, RESEARCH_LOCK.md, PROJECT_STATE.md,
the five research surfaces - research/verified_facts.md, research/conflicts.md,
research/cost_tax_model.md, research/data_source_inventory.md,
research/regulatory_timeline.md - the frozen
specs/architect_specs/GATE-000-R3.md (GATE-001 rider: the freeze is
mechanically enforced, not just declared) - and
review/gate-001/skeleton_extracts.md (GATE-001-audit ORDER 5: the
merge-blocker evidence surface built from the Stonk branch bytes,
now lock-guarded).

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
