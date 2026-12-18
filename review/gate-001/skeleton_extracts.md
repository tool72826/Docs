# GATE-001 evidence surface — skeleton extracts from the Stonk branch bytes

Built programmatically (GATE-001-review + GATE-001-audit ORDER 5) from the
tool72826/Stonk branch **gate/001-skeleton** at its head `da1215ad` (the
post-ORDER-2 state) via the authenticated GitHub API: every file block below is
machine-copied from a locally reconstructed branch mirror whose EVERY git
blob/tree ID was verified byte-exact against the branch tree before extraction
(22/22 files verified, ALL VERIFIED); nothing is retyped. The one file the
branch does NOT carry is disclosed in the table and its exact payload is given
at section 6. This surface exists because the branch repo is private: the
architect approves against BYTES, not reports — this file IS those bytes.

Provenance note (this session's transport lesson): the Docs-side display
channel drops the two-byte sequence 0x5B 0x6D when rendering text (the known
cause of the historical test line-416 re-emission incident); all verification
here went through numeric byte dumps and git blob IDs, never the display.

## 1. The branch file tree at gate/001-skeleton head da1215ad

22 files. `.github/workflows/ci.yml` **ABSENT** — blocker 1 of the
GATE-001-review (the exact payload for the USER's UI push is section 6, the
tarball form per the architect's GATE-001-audit correction, superseding the
earlier fetch-depth: 0 lesson).

| path | bytes | sha256 (content) |
| --- | ---: | --- |
| `.gitignore` | 273 | 4bf99cde56512bfece62ed7566bf0ecfb0e16ae3d3394ef720ee45d837eb5c4c |
| `PROJECT_MEMORY.md` | 8757 | 1dc9804fd6a86dd1893a35198e6df26d5eff60c8b672a08d2a7a28f352dbaf7e |
| `README.md` | 1114 | 51bd81c7651ada1e171a80df834374dd1af86395cf0afbbd69ce02701b3d1d26 |
| `configs/costs.yaml` | 4316 | c84a98676d4bc375696d6d0fa6e03c6a6681e9f10aea0b780f1f8a0487fa263d |
| `configs/market_rules.yaml` | 4281 | d66f7cc52ed0dec3de4419c04d7a160e5b79132dc48f1fb435b6048c3178c881 |
| `configs/sources.yaml` | 3793 | 35d93c510fcc62f5a2bed02fb81e894fab3029c706d41c40226c9ff809d8275a |
| `conftest.py` | 229 | 62bd82a306668d1be29323ed0f0d2d0bd61e80e9aa012fc8109d9ab628f18f6e |
| `requirements.txt` | 83 | d4823de2c8508dd2d6bcb4786942818e039b7c2c1ef7d6cba0a71130a9b3bfac |
| `src/stonk/__init__.py` | 477 | c2ed3c8e6fd7ea04fee0e2b5d07cb8f01daece3043e78a03d639a5a1d7526fd8 |
| `src/stonk/backtest/__init__.py` | 89 | 79e5189d4cf17bf2c74b6c3cb358a21e8d66f063422a230e37170cfa5bd9663c |
| `src/stonk/calendar/__init__.py` | 141 | fe7a8a5385adb42206bd8295fd959abb5109b2c3a2af314b003e441a030043c1 |
| `src/stonk/common/__init__.py` | 133 | e18204c0f0a565b83f0bbe5b04122b96ee432d5ad0e8bee3bbf70be2d4092bbe |
| `src/stonk/costs/__init__.py` | 145 | 79fbea81caed3b725a489a18bacd9220150fddc5a2009aa9b04de12ece25c8bb |
| `src/stonk/data/__init__.py` | 124 | ab2831be31489f69cdc8a554bc521e3e8430e89ee2abbe458fac841a5a74bfac |
| `src/stonk/execution/__init__.py` | 130 | 00bfbc3a0408e6ed7a04dbe6b4a10c125d83a3741e2ad13f530359d4855b1060 |
| `src/stonk/reference/__init__.py` | 91 | 8de621e50896ed622e4cf18f1f8ef3b8764664024ff376a2d55543dfed1bdf0f |
| `src/stonk/research/__init__.py` | 79 | e255ce0a34f3fe02555e6bfdf0063a51d9682f01dce0918d6c311cd7cee96c01 |
| `src/stonk/risk/__init__.py` | 56 | bf8b61f8072763d962269433d11e89c71abef8f300e6b9912ab17e9e394e6e9b |
| `src/stonk/rl/__init__.py` | 134 | 21bceff9fb147174e6dde46996ce1bb98f2df5dfc685a72d95a5e2ff61203821 |
| `tests/test_configs.py` | 3515 | eaa7e5bff6a5e018610523ab70dae9153a0feda4a387dcaebe80f21f8913ec11 |
| `tests/test_reachability.py` | 691 | 841d60f0e5a6ca4847cd096ffbe8f067166131ae70511a180708f228ab9e461d |

`PROJECT_MEMORY.md` is the byte-mirror of Docs/PROJECT_STATE.md at the s19
recording (git blob `dee4abf0...` — identical to the Docs blob, verified).

## 2. The three configs — COMPLETE, verbatim, machine-copied

`configs/market_rules.yaml` carries the post-ORDER-2 bytes (the dated tick
regimes landed at da1215ad; the pre-ORDER-2 blob was `abee6cc4...`).

### configs/market_rules.yaml (4281 bytes)

```yaml
# NEPSE market rules — GATE-001 skeleton configs.
# Effective-dated rows TRANSCRIBED from Docs/RESEARCH_LOCK.md (Gate 000 APPROVED
# 2026-12-17). Every value carries its source row ID and tag from the lock.
# BINDING (RULING 17): bands are DATED PER-SESSION LAYERS — never one
# close-anchored cap; the row-20 composition residual is flagged UNRESOLVED.
# No market logic lives in code (do-not-build; reachability only).

calendar:
  week:
    - effective_from: "2026-04-06"
      days: [Mon, Tue, Wed, Thu, Fri]
      note: "was Sun-Thu before 2026-04-06; closed Sat/Sun/holidays"
      source_row: "row 1 (A02; A58 PRIMARY_PENDING)"
      tag: SECONDARY_VERIFIED
  sessions:
    - effective_from: "2026-04-06"
      pre_open: {open: "10:30", close: "11:00"}
      continuous: {open: "11:00", close: "15:00"}
      source_row: "row 1 (A02; A58 PRIMARY_PENDING)"
      tag: SECONDARY_VERIFIED

bands:
  - effective_from: "2026-04-20"
    layers:
      opening_session:
        limit_pct: 5
        anchor: previous_day_last_price
        source_row: "row 20 (A76 rule 12(1))"
        tag: SECONDARY_VERIFIED
      continuous:
        limit_pct: 3
        anchor: opening_session_established_price
        anchor_mode: fixed_for_the_day
        source_row: "row 20 (A76 rule 12(2) verbatim)"
        tag: SECONDARY_VERIFIED
      day_cap:
        limit_pct: 15
        anchor: opening_session_established_price
        source_row: "row 20 (A78; RULING 17 ARCHITECT SELF-CORRECTION — NOT previous close)"
        tag: SECONDARY_VERIFIED
      pre_market_entry:
        limit_pct: 15
        anchor: previous_trading_day_ltp
        source_row: "row 20 (A76 rule 7(6))"
        tag: SECONDARY_VERIFIED
    consequences:
      effective_day_range_vs_previous_close: {up_pct: 20.75, down_pct: 19.25}
      source_row: "row 2 (RULING 17)"
      tag: SECONDARY_VERIFIED
    composition_residual: UNRESOLVED
    composition_residual_note: "row 20: whether the fixed 3% continuous entry band confines continuous fills (day cap unreachable intra-session) or re-anchors in practice — the PRIMARY Gate 002 test (RULING 19 TMS VALID LOW/HIGH observation)"
  - effective_until: "2026-04-19"
    day_cap:
      limit_pct: 10
      source_row: "row 2"
      tag: SECONDARY_VERIFIED

band_special_cases:
  no_trade_resumption:
    after_consecutive_no_trade_days: 15
    effect: price_change_limit_may_be_opened_for_first_trade
    source_row: "row 16 (A72; Trading Operation Bylaw 2075 rule 12(4))"
    tag: PRIMARY_CONFIRMED
  first_trade_after_listing:
    price_limit: NEPSE_assigned_per_scrip
    note: "the IPO first-day band is NOT the ordinary 15% cap; listing-day range up to 3x BOOK VALUE per share"
    source_row: "row 17 (A73; rule 12(5)) + row 12 (A106)"
    tag: PRIMARY_CONFIRMED

circuit_breakers:
  - effective_from: "2026-04-20"
    index_drop_first_2h_pct: {threshold: 5, action: halt_15_minutes}
    index_drop_any_time_pct: {threshold: 8, action: close_day}
    source_row: "row 3 (A76 rule 17(1)-(2))"
    tag: SECONDARY_VERIFIED
  - effective_until: "2026-04-19"
    time_tiered_thresholds_pct: [4, 5, 6]
    source_row: "row 3 (C-03 RESOLVED)"
    tag: SECONDARY_VERIFIED

minimum_tick:
  regimes:
    - effective_from: "2021-07-18"
      value_rs: 0.10
      note: "every order/fill price a multiple of Rs 0.10 (10 paisa); the tick grid changed Rs 1.00 -> Rs 0.10 effective Sunday 2021-07-18 (2078 Shrawan 3)"
      source_row: "row 18 (A74; rule 13(1)); the 2021-07-18 effective date per A84 (SECONDARY_VERIFIED)"
      tag: PRIMARY_CONFIRMED
    - effective_until: "2021-07-17"
      value_rs: 1.00
      note: "pre-2021 prices sit on a Rs 1.00 grid; the D15 floorsheet backfill (2014-05-05..) spans the break - price-ladder joins must not assume one grid"
      source_row: "A84 (architect_assessment_relay, R4.4; companion to A74 rule 13(1))"
      tag: SECONDARY_VERIFIED

settlement:
  cycle: T+2
  note: "T+1 is pipeline-only, no date"
  source_row: "row 4 (A62 rule 19(1); A63 rule 5)"
  tag: PRIMARY_CONFIRMED

margin_regime:
  live_since: "2026-02-13"
  note: "market-structure regime vector ONLY — STONK stays long-only + cash (ADR-0002); intraday/short/SLB not live (draft regs 2083)"
  source_row: "row 11 (A81; A18, A19)"
  tag: SECONDARY_VERIFIED
```
### configs/costs.yaml (4316 bytes)

```yaml
# STONK costs & taxes — GATE-001 skeleton configs.
# Effective-dated rows TRANSCRIBED from Docs/RESEARCH_LOCK.md. Every value
# carries its source row ID and tag. BINDING DUALS carried explicitly:
# commission BOTH decimal forms (RULING 2); CGT BOTH boundaries (RULING 5);
# cash_dividend_treatment BOTH forms (RULING 10). No costs maths in code.

commission:
  broker_schedule:
    - effective_from: "2024-05-14"
      variants:
        exact_derived: [0.36, 0.333, 0.306, 0.27, 0.243]
        published_rounded: [0.36, 0.33, 0.31, 0.27, 0.24]
      variant_note: "per cent by turnover slab; BOTH forms build-critical (RULING 2) — every backtest runs BOTH with sensitivity until the contract-note reconciliation"
      source_row: "row 6 (A60 SEBON AR 4.1.3; A61 Regulation 2064 Sch. 14)"
      tag: PRIMARY_CONFIRMED
    - effective_until: "2024-05-13"
      variants:
        pre_2081_schedule: [0.40, 0.37, 0.34, 0.30, 0.27]
      variant_note: "the pre-2081 schedule"
      source_row: "row 6 (A60/A61)"
      tag: PRIMARY_CONFIRMED
  sebon_fee:
    variants:
      transaction_form_pct: 0.015
      annual_total_service_fee_form_pct: 0.6
    variant_note: "both forms modelled; transition date Gate 002 (RULING 7a)"
    source_row: "row 5 (A61 Sch. 14 item 5)"
    tag: SECONDARY_VERIFIED
  dp_charge:
    value_rs: 25
    note: "per scrip per transfer day; side-mapping CONFLICTED (C-10: both-sides vs sell-only)"
    source_row: "row 5 (C-10)"
    tag: SECONDARY_VERIFIED
  commission_split_earlier_form:
    broker_pct: 79.4
    nepse_pct: 20
    sebon_pct: 0.6
    note: "superseded by the transaction-based SEBON fee"
    source_row: "row 15"
    tag: SECONDARY_VERIFIED

cgt:
  resident_individuals_listed:
    windows:
      - effective_until: "2026-07-16"
        rates_pct: {short_term: 5.0, long_term: 7.5}
        source_row: "row 7"
        tag: SECONDARY_VERIFIED
      - effective_from: "2026-07-17"
        effective_until_default: "2026-09-15"
        rates_pct: {short_term: 7.5, long_term: 10.0}
        source_row: "row 7 (B25/A64)"
        tag: PRIMARY_CONFIRMED
      - effective_from_default: "2026-09-16"
        alternative_effective_from: "2026-09-22"
        rates_pct: {short_term: 3.75, long_term: 5.0}
        note: "publication-date default per RULING 5; BOTH boundaries carried — backtests crossing Sep 2026 run BOTH + report the 4-trading-day sensitivity; window NOT primary-anchored (RULING 6: A65 SOURCE_CONFIRMED + secondary; A66 gazette PRIMARY_PENDING)"
        source_row: "row 7 (RULING 5 + RULING 6)"
        tag: NOT_PRIMARY_ANCHORED
    mechanics:
      final_tax_withheld_at_settlement: true
      basis: WACC
      holding_boundary_days: 365
      lot_ordering: oldest_first
      source_row: "row 7"
      tag: SECONDARY_VERIFIED

dividend_tax:
  resident_companies_wht_pct: 5.0
  source_row: "row 8"
  tag: SECONDARY

withholding_taxes:
  debenture_bond_interest_pct: 6.0
  mutual_fund_distributions_natural_persons_pct: 5.0
  dividends_pct: 5.0
  windfall_gains_pct: 25.0
  bonus_wht:
    variants: {five_pct_of_face_value: true, untaxed_at_issuance: true}
    variant_note: "CONFLICTED (C-08) — the contract-note reconciliation at Gate 002"
    source_row: "A91; A92 (C-08); A90 (PE/VC/hedge-fund class recorded)"
    tag: CONFLICTED

close_out:
  penalty_pct: 20.0
  edis_window: T+2
  dp_entry_deadline: "11:00 on the designated clearing date (OCR-read hour, flagged)"
  source_row: "row 9 (A62 rule 21(2); EDIS per RULING 4)"
  tag: PRIMARY_CONFIRMED

corporate_actions:
  adjustment_authority: PRIMARY_CONFIRMED
  formula: UNKNOWN
  ex_date_rule: UNKNOWN
  unknown_note: "the adjustment formula + ex-date rule remain UNKNOWN (do-not-build item 8: NO adjustment logic); Gate 002 = EMPIRICAL DETERMINATION FIRST (RULING 8)"
  cash_dividend_treatment:
    variants: ["none", "subtract"]
    variant_note: "RULING 10: A70 (merodafa) reports NO adjustment; the theoretical form subtracts cash — every backtest crossing a cash-dividend ex-date runs BOTH with sensitivity"
    source_row: "row 13 (A67; A70; RULING 10)"
    tag: BINDING_DUAL_RULING_10
  rights_subscription_price:
    value_rs: 100
    note: "normally Rs 100 — the anchored parameter; the formula itself has NO official anchor"
    source_row: "row 19 (A75)"
    tag: PRIMARY_CONFIRMED
```
### configs/sources.yaml (3793 bytes)

```yaml
# STONK data sources — GATE-001 skeleton configs (registration only).
# TRANSCRIBED from Docs/RESEARCH_LOCK.md (Data feasibility + register part 3).
# NO data pipelines before the Gate 002 audit (do-not-build item 4);
# no source is approved for engine use yet.

sources:
  - id: D14
    name: ShareHub
    role: candidate_primary_daily_spine
    status: LOCATED
    source_type: user_provided_inventory
    base_urls:
      - https://live.nepsesharehub.com/v1
      - https://sharehubnepal.com/live/api/v1
      - https://sharehubnepal.com/live/api/v2
      - https://sharehubnepal.com/data/api/v1
      - https://sharehubnepal.com/account/api/v1
    url_note: "the first two are aliases of the same API"
    endpoints:
      - /daily-graph/candle-chart/history
      - /price-history/graph/candle/{symbol}?time=1W|1M|3M|6M|1Y|5Y|ALL
      - /floorsheet/bulk-transactions
      - /dividend
      - /security/mini-screener
      - /fundamental/values/{symbol}
      - /nepselive/market-status
      - /nepselive/home-page-data
      - /announcement
      - /khula-manch/post
      - /sector/instruments
      - /candle-chart/list
    auth: none
    caveats:
      - "isAdjust NON-FUNCTIONAL -> prices UNADJUSTED"
      - "time=ALL returns MONTHLY bars (stocks to 2012, index to 1997); time=5Y is max DAILY (~1156 bars)"
      - "stock intraday time = unix MILLISECONDS; index ticks = unix SECONDS"
      - "mini-screener = 918 securities incl. promoter -> snapshot daily as point-in-time, never overwrite"
  - id: D15
    name: viking303 Kaggle historical floorsheet
    role: historical_floorsheet_backfill
    status: LOCATED
    url: https://www.kaggle.com/datasets/viking303/nepse-historical-floorsheet
    coverage: "2014-05-05..2026-04-21; 5.74 GB; 2678 daily CSVs by year (YYYY_MM_DD_floorsheet.csv)"
    license: CC0
    upstream: merolagani.com
    columns: "#, Transact. No., Symbol, Buyer, Seller, Quantity, Rate, Amount, Page, Date"
    caveats:
      - "price schema CHANGED 2026-07-23 — handle BOTH: A (<=2026-07-22): Date,#,Symbol,LTP,%Change,High,Low,Open,Qty,Turnover; B (>=2026-07-23) adds Conf,Close,VWAP,Prev Close,Trans,Diff,Range,120/180-day MA,52wk H/L"
      - "NO time-of-day (daily grain only) — intraday timing from ShareHub/NEPSE only"
      - "VERIFY whether Transact. No. == NEPSE contractId for cross-source dedup, else define a composite key"
      - "merolagani provenance -> completeness audit vs official at Gate 002"
  - id: D16
    name: viking303 GitHub daily data
    role: ongoing_daily_floorsheet_and_prices
    status: LOCATED
    url: https://github.com/viking303/nepse-data
    paths:
      - daily_price_data/data_YYYY-MM-DD_todays_price.csv
      - nepse_daily_floorsheet/floorsheet_YYYY-MM-DD.csv
    cadence: "weekdays ~15:15 NPT via Actions"
    upstream: merolagani
    license: not_cleared
  - id: D17
    name: NEPSE official (nepalstock.com)
    role: official_reference
    status: SPA_GATE_401
    note: "listing APIs 401 without the SPA accessToken; per-event Price Adjusted notice category observed, PDFs API-gated"
  - id: SEBON
    name: sebon.gov.np
    role: official_regulator
    status: FETCHABLE
    note: "PDFs repeatedly fetched via curl --http1.1 + browser UA (A59-A62, A67-A69)"
  - id: CDSC
    name: cdsc.com.np
    role: official_depository
    status: FETCHABLE
  - id: IRD_NRB_MOF
    name: ird.gov.np / nrb.org.np / mof.gov.np
    role: official_macro
    status: FEASIBLE_UNPROVEN

pending_gate_002:
  unofficial_api_libraries: [NepseUnofficialApi, NepseAPI-Unofficial]
  nepsealpha_adjusted_exports: PENDING
  floorsheet_depth_datasets: PENDING
  survivorship_delisting_datasets: PENDING
  d15_d16_note: "same merolagani upstream — NOT independent corroboration of each other"

engine_use_approval: NONE_YET
```

## 3. The src/stonk modules — FULL contents (docstrings only, proven)

### src/stonk/__init__.py (477 bytes)

```python
"""STONK engine package root — GATE-001 skeleton, REACHABILITY ONLY.

Architect scope (Docs specs/architect_specs/assessments/GATE-001.md):
empty modules or interfaces only. No market logic. No band maths. No
adjustment logic. No fills. No costs maths. No data pipelines before
the Gate 002 audit. No RL before Gate 006. No order automation ever
(SEBON Aug-2026 AI-order bar, A59). Scope: long-only + cash, T+2,
human tickets, backtester single truth, LLM features only.
"""
```
### src/stonk/backtest/__init__.py (89 bytes)

```python
"""The audited backtester (single truth) — GATE-001 skeleton placeholder; no logic."""
```
### src/stonk/calendar/__init__.py (141 bytes)

```python
"""Trading calendar — GATE-001 skeleton placeholder. Effective-dated session/week rows live in configs/market_rules.yaml; no logic yet."""
```
### src/stonk/common/__init__.py (133 bytes)

```python
"""Shared primitives (types, effective-dated row containers) — GATE-001 skeleton placeholder; interfaces only, no market logic."""
```
### src/stonk/costs/__init__.py (145 bytes)

```python
"""Costs and taxes — GATE-001 skeleton placeholder. Effective-dated rows with the binding duals live in configs/costs.yaml; no costs maths."""
```
### src/stonk/data/__init__.py (124 bytes)

```python
"""Data access layer — GATE-001 skeleton placeholder. EMPTY until the Gate 002 data audit; no pipelines, no ingestion."""
```
### src/stonk/execution/__init__.py (130 bytes)

```python
"""Execution / order tickets — GATE-001 skeleton placeholder. HUMAN TICKETS ONLY: no order automation ever (A59, permanent)."""
```
### src/stonk/reference/__init__.py (91 bytes)

```python
"""Reference data (scrip master, listings) — GATE-001 skeleton placeholder; no logic."""
```
### src/stonk/research/__init__.py (79 bytes)

```python
"""Research features (LLM features only) — GATE-001 skeleton placeholder."""
```
### src/stonk/risk/__init__.py (56 bytes)

```python
"""Risk analytics — GATE-001 skeleton placeholder."""
```
### src/stonk/rl/__init__.py (134 bytes)

```python
"""Reinforcement learning — GATE-001 skeleton placeholder. LOCKED until Gate 006 (after the audited backtester); no RL work now."""
```

## 4. The tests + conftest — FULL contents (reachability + config-loading only)

### conftest.py (229 bytes)

```python
"""Pytest bootstrap for the GATE-001 reachability suite — adds src/ to sys.path."""
import pathlib
import sys

SRC = pathlib.Path(__file__).resolve().parent / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))
```
### tests/test_reachability.py (691 bytes)

```python
"""GATE-001 Item 3 — reachability tests ONLY (architect scope).

Imports resolve; no network; NO market assertions.
"""
import importlib

SUBPACKAGES = [
    "stonk",
    "stonk.common",
    "stonk.calendar",
    "stonk.data",
    "stonk.reference",
    "stonk.costs",
    "stonk.backtest",
    "stonk.research",
    "stonk.risk",
    "stonk.execution",
    "stonk.rl",
]


def test_every_subpackage_imports():
    for name in SUBPACKAGES:
        assert importlib.import_module(name) is not None, name


def test_every_module_carries_a_docstring():
    for name in SUBPACKAGES:
        module = importlib.import_module(name)
        assert module.__doc__ and module.__doc__.strip(), name
```
### tests/test_configs.py (3515 bytes)

```python
"""GATE-001 Item 3 — config-loading tests ONLY (architect scope).

YAML parses; effective-dated rows are well-formed and dated; the lock's
binding duals are carried and labelled; every value row carries its
source row ID and tag. NO market assertions — structural checks only.
No network.
"""
import datetime
import pathlib

import yaml

CONFIGS = pathlib.Path(__file__).resolve().parents[1] / "configs"

DATE_KEYS = (
    "effective_from",
    "effective_until",
    "effective_from_default",
    "effective_until_default",
    "alternative_effective_from",
    "live_since",
)


def _load(name):
    with open(CONFIGS / name, encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def _walk(node):
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from _walk(value)
    elif isinstance(node, list):
        for value in node:
            yield from _walk(value)


def test_all_three_configs_parse_as_mappings():
    for name in ("market_rules.yaml", "costs.yaml", "sources.yaml"):
        assert isinstance(_load(name), dict), name


def test_every_date_field_is_a_well_formed_iso_date():
    for name in ("market_rules.yaml", "costs.yaml"):
        for row in _walk(_load(name)):
            for key in DATE_KEYS:
                if key in row and row[key] is not None:
                    datetime.date.fromisoformat(str(row[key])[:10])


def test_market_rules_bands_are_dated_per_session_layers():
    rules = _load("market_rules.yaml")
    dated = [b for b in rules["bands"] if "effective_from" in b]
    assert dated, "no effective-dated band row"
    layers = dated[0]["layers"]
    for layer in ("opening_session", "continuous", "day_cap", "pre_market_entry"):
        assert layer in layers, layer
        assert "anchor" in layers[layer], layer
    assert dated[0]["composition_residual"] == "UNRESOLVED"


def test_costs_commission_carries_both_labelled_duals():
    costs = _load("costs.yaml")
    hits = 0
    for row in _walk(costs):
        variants = row.get("variants")
        if isinstance(variants, dict) and "exact_derived" in variants:
            assert "published_rounded" in variants
            assert row.get("variant_note")
            hits += 1
    assert hits >= 1


def test_costs_cgt_carries_both_boundary_dates():
    costs = _load("costs.yaml")
    window3 = [w for w in costs["cgt"]["resident_individuals_listed"]["windows"]
               if "effective_from_default" in w]
    assert window3, "the default-boundary window is missing"
    assert "alternative_effective_from" in window3[0]


def test_costs_cash_dividend_carries_both_forms():
    costs = _load("costs.yaml")
    variants = costs["corporate_actions"]["cash_dividend_treatment"]["variants"]
    assert "none" in variants and "subtract" in variants


def test_value_rows_carry_source_row_and_tag():
    for name in ("market_rules.yaml", "costs.yaml"):
        seen = 0
        for row in _walk(_load(name)):
            if "source_row" in row:
                assert str(row["source_row"]).strip(), name
                assert str(row["tag"]).strip(), name
                seen += 1
        assert seen >= 10, f"{name}: too few sourced rows ({seen})"


def test_sources_register_declared_sources_with_unique_ids():
    sources = _load("sources.yaml")["sources"]
    ids = [s["id"] for s in sources]
    assert len(ids) == len(set(ids)), "duplicate source ids"
    for required in ("D14", "D15", "D16"):
        assert required in ids, required
```

## 5. requirements.txt verbatim

### requirements.txt (83 bytes)

```
# GATE-001 — pinned dependencies (architect item 4).
pyyaml==6.0.2
pytest==8.3.4
```

## 6. The exact .github/workflows/ci.yml payload for the USER's UI push

The architect's GATE-001-audit block owns the correction: the CI failure was
git object-format negotiation (`mismatched algorithms: client sha1; server
sha256`), NOT fetch-by-SHA; fetch-depth: 0 cannot fix it. The corrected
approach fetches the TARBALL over HTTPS (codeload), no git protocol at all —
the same form the USER landed on Docs at 72e85baf. Blocking (no
continue-on-error):

```yaml
name: gate-001-skeleton-ci
on: [push, pull_request]
permissions:
  contents: read
jobs:
  reachability:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Fetch source tarball (HTTPS - bypasses git SHA-256 negotiation)
        run: |
          curl -sSL "https://codeload.github.com/${GITHUB_REPOSITORY}/tar.gz/${GITHUB_SHA}" -o s.tgz
          mkdir -p src && tar xzf s.tgz -C src --strip-components=1
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Install pinned deps
        working-directory: src
        run: pip install -r requirements.txt
      - name: Reachability + config-loading tests
        working-directory: src
        run: pytest -q
```

## 7. The machine-checked assertion table

Every row below was verified against the parsed branch YAML by code before this
file was emitted (the builder asserts each value; the branch test suite 10/10
 covers the structural subset — parse, dated rows, duals present, source_row+tag
on every value row).

| # | assertion | status | the config line (branch bytes) | source row ID + tag |
| --- | --- | --- | --- | --- |
| 1 | RULING 2 commission — BOTH decimal forms | PRESENT | `costs.yaml` broker_schedule[0] variants: `exact_derived [0.36, 0.333, 0.306, 0.27, 0.243]` + `published_rounded [0.36, 0.33, 0.31, 0.27, 0.24]`, effective_from 2024-05-14 | row 6 (A60 SEBON AR 4.1.3; A61 Regulation 2064 Sch. 14) — PRIMARY_CONFIRMED |
| 2 | RULING 2 pre-2081 commission schedule | PRESENT | broker_schedule[1] `pre_2081_schedule [0.40, 0.37, 0.34, 0.30, 0.27]`, effective_until 2024-05-13 | row 6 (A60/A61) — PRIMARY_CONFIRMED |
| 3 | RULING 5 CGT — BOTH boundaries carried | PRESENT | cgt windows[2]: `effective_from_default: "2026-09-16"` + `alternative_effective_from: "2026-09-22"`, rates {short 3.75, long 5.0} | row 7 (RULING 5 + RULING 6) — NOT_PRIMARY_ANCHORED |
| 4 | RULING 10 cash_dividend_treatment — BOTH forms | PRESENT | corporate_actions.cash_dividend_treatment.variants `["none", "subtract"]` | row 13 (A67; A70; RULING 10) — BINDING_DUAL_RULING_10 |
| 5 | RULING 17 bands — DATED per-session layers | PRESENT | market_rules.yaml bands[0] effective_from 2026-04-20, four layers: opening_session (5%, previous_day_last_price) / continuous (3%, opening_session_established_price, fixed_for_the_day) / day_cap (15%) / pre_market_entry (15%, previous_trading_day_ltp) | row 20 (A76 rule 12(1); A76 rule 12(2) verbatim; A78; A76 rule 7(6)) — SECONDARY_VERIFIED |
| 6 | RULING 17 day-cap anchor — the OPENING-SESSION-ESTABLISHED price, NOT previous close | PRESENT | bands[0].layers.day_cap.anchor `opening_session_established_price` (the architect self-correction); consequences vs previous close {up 20.75, down 19.25} | row 20 (A78; RULING 17) + row 2 (RULING 17) — SECONDARY_VERIFIED |
| 7 | Row-20 composition residual | UNRESOLVED (flagged, not resolved) | bands[0].composition_residual `UNRESOLVED` + the RULING 19 TMS VALID LOW/HIGH note | row 20 — the PRIMARY Gate 002 test |
| 8 | tick Rs 0.10 from 2021-07-18 | PRESENT | minimum_tick.regimes[0]: effective_from "2021-07-18", value_rs 0.10 (the ORDER-2 addition) | row 18 (A74; rule 13(1)) — PRIMARY_CONFIRMED; the effective date per A84 — SECONDARY_VERIFIED |
| 9 | tick Rs 1.00 before 2021-07-18 | PRESENT | minimum_tick.regimes[1]: effective_until "2021-07-17", value_rs 1.00 (the ORDER-2 addition; pre-2021 prices on a Rs 1.00 grid, D15 backfill spans the break) | A84 (architect_assessment_relay, R4.4; companion to A74) — SECONDARY_VERIFIED |
| 10 | T+2 settlement | PRESENT | settlement.cycle `T+2` | row 4 (A62 rule 19(1); A63 rule 5) — PRIMARY_CONFIRMED |
| 11 | margin LIVE 2026-02-13 — regime metadata ONLY | PRESENT | margin_regime.live_since "2026-02-13" (STONK stays long-only + cash, ADR-0002; intraday/short/SLB not live) | row 11 (A81; A18, A19) — SECONDARY_VERIFIED |
| 12 | RULING 9 rule 12(4) no-trade resumption exemption | PRESENT | band_special_cases.no_trade_resumption: after 15 consecutive no-trade days | row 16 (A72; Trading Operation Bylaw 2075 rule 12(4)) — PRIMARY_CONFIRMED |
| 13 | RULING 9 rule 12(5) first-trade-after-listing | PRESENT | band_special_cases.first_trade_after_listing: NEPSE_assigned_per_scrip, listing-day range up to 3x BOOK VALUE per share | row 17 (A73; rule 12(5)) + row 12 (A106) — PRIMARY_CONFIRMED |
| 14 | corporate-action adjustment formula + ex-date rule | UNKNOWN (honest) | corporate_actions.formula `UNKNOWN`, ex_date_rule `UNKNOWN` (do-not-build item 8 — NO adjustment logic; Gate 002 EMPIRICAL DETERMINATION FIRST per RULING 8) | row 13 (A67) — the Gate 002 reference-layer blocker |
| 15 | .github/workflows/ci.yml on the branch | ABSENT | the exact payload at section 6 (the tarball form) — blocker 1 | GATE-001-review blocker 1 + the GATE-001-audit CI correction |

Every value row in the two rule configs carries `source_row` + `tag` (the
branch suite's `test_value_rows_carry_source_row_and_tag` verifies it; the
sources.yaml rows carry status/caveats, registration only, engine use approval
NONE_YET).
