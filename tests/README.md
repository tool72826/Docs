# Docs artefact tests — how to run and what each invariant protects

## How to run

From the repo root (or any directory containing `review/gate-000/`):

```
python3 -m pytest tests/ -q
```

Toolchain: Python 3.11, stdlib + pytest only, NO network access — every read is
local to the checkout. 50 tests.

## What each invariant protects (and the incident class it came from)

| Test | Protects | Incident class it locks out |
| --- | --- | --- |
| `test_register_strict_parse` | 11-field header + 11 fields per row in every register CSV | Dropped/duplicated/miscounted rows — the R3.5e Blocker #7 class (declared-but-absent rows) |
| `test_register_preamble_count_and_series` | every file's line-1 preamble: declared count == measured; declared ID ranges == measured IDs in order; total == sum of parts == cross-file measured total | Preamble/rows drift (the 29-vs-48 measurement; the stale part-2 preamble) |
| `test_register_required_fields` | non-empty required fields (all but `notes`) + non-empty `source_url` | Silent evidence gaps |
| `test_register_status_taxonomy` | every `status` value in the 9-value R3.3 taxonomy | Tag drift (PRIMARY_CONFIRMED vs SECONDARY_VERIFIED confusion) |
| `test_register_npt_invariant` | `accessed_at_utc == accessed_at_npt` instants for every row | R3.4b3: 76 generator-origin rows carried a +5:45-shifted NPT value |
| `test_register_primary_confirmed_shape` | PRIMARY_CONFIRMED rows: `source_type` starts `official`, `exact_quote` non-empty and not N/A | PRIMARY_CONFIRMED without an official first-party text (R3.3 rule) |
| `test_cross_file_unique_ids` | unique source_ids across all parts | Cross-file duplicates after a split/trim |
| `test_manifest_agreement` / `test_manifest_totals` | manifest sections == measured per file: counts, ordered IDs, statuses, bytes, sha256; totals + unique + status totals | Register changed without manifest regeneration; partial pushes |
| `test_extracts_set_and_quotes` / `_field_identity` | primary_extracts.md sections == the regulatory PRIMARY_CONFIRMED set; every machine-copied field byte-identical to its register row | The va/ba Devanagari drift; hand-splice drift (R3.5b sync rule) |
| `test_extracts_preamble_declaration` | extracts preamble latest note: six-file total + per-part counts + PC split vs verified_facts | Stale preamble surface (the R4 extension landing while the preamble still declared four files) |
| `test_cross_surface_counts_*` (verified_facts / RESEARCH_LOCK / PROJECT_STATE / data_source_inventory) | the CURRENT (pre-`Prior:`) declaration of row counts, per-part breakdown, status totals, PC count on every governance surface | Stale-surface class: a surface still declaring the R3.5e four-file split after the R4 six-file extension (AUDIT-CI disclosed finding 1) |
| `test_checklist_project_state_consistency` | every PROJECT_STATE claim of a checklist/section COMPLETE/all-ticked corresponds to a CHECKLIST section whose boxes are all `[x]` | The GREEN-SUITE partial-push class: PROJECT_STATE recorded completion while CHECKLIST boxes were unticked |
| `test_ledger_format` | 5 fields, `d`/`s` labels, unique across parts, 12-hex SHAs | Ledger row drift after the two-file split (RULING 20) |
| `test_artefact_lock` / `_manifest_agreement` | the lock key set == the derived covered set (globbed registers + ledgers + the fixed surfaces); every entry == the recomputed sha256 of the landed bytes; the lock's register values == the manifest's sha256 lines | **This round's own live incident**: the lock's first landing carried 8 fabricated SHA tails beyond the 16-char generation-log prefixes (corrective 1 at 43215dd4) — the exact corruption class the lock automates; also catches any covered file changing without lock regeneration in the same commit (the partial-push class) |

## Standing honesty caveats

The same-generator tautology: the register CSVs and register_manifest.md are
produced by the same generator, so manifest agreement alone cannot catch a
generator-side bug. The LOCK HASH
(`review/gate-000/artefact_lock.json`) is the independent guard: it pins the
landed bytes of every covered artefact and is re-verified on every run. The
agreement checks catch PARTIAL PUSHES and STALE SURFACES, not
generator-side corruption.

## The lock regeneration rule (binding)

`review/gate-000/artefact_lock.json` must be regenerated IN THE SAME COMMIT as
any covered file changes. The lock does not cover itself. The covered set
(20 entries since the GATE-001 rider): the 6 register CSVs,
both commit_ledger parts, register_manifest.md, primary_extracts.md,
CHECKLIST.md, ASSESSMENT_INDEX.md, RESEARCH_LOCK.md, PROJECT_STATE.md,
the five research surfaces - research/verified_facts.md, research/conflicts.md,
research/cost_tax_model.md, research/data_source_inventory.md,
research/regulatory_timeline.md - and the frozen
specs/architect_specs/GATE-000-R3.md (GATE-001 rider: the freeze is
mechanically enforced, not just declared).

## Disclosed findings - resolved at the root (GREEN-SUITE round, 2026-12-17)

The suite landed with 2 real failures — both disclosed to the architect, both
resolved at the root by the GREEN-SUITE round:

1. **data_source_inventory four-file declaration** (stale surface, fixed at
   99ad2015): the inventory's line-3 current declaration still carried the
   R3.5e four-file split (160 = 60+29+20+51) after the R4 six-file extension
   (198 = 60+29+51+20+12+26). Fixed by syncing the current declaration to the
   measured six-file state; the historical chain preserved as `Prior:`.
2. **primary_extracts A67 notes strict-prefix** (fixed at fe6d2e7b): the A67
   extract section's `notes` field was a strict prefix of the register value
   (pre-dating the R3.5d deep-pass addendum). Fixed by the full programmatic
   regeneration of primary_extracts.md from the register per the R3.5b sync
   rule — all 15 sections machine copies, no hand-splice.

No test was weakened to make the suite green. The covered-set extension
(GATE-001 rider) adds a path to the derived set — a strengthening extension.
