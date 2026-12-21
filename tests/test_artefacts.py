"""Docs research-artefact invariants — the AUDIT-CI pytest suite (architect ORDER 2).

Gate legality: these tests are AUDIT TOOLING over the Docs repo's CSV/markdown
research artefacts. No Stonk src/ code, no market logic, no data pipeline, no
network access (stdlib + pytest only; every read is local to the checkout).

HONEST CAVEAT (binding, per the architect's design rule): the register CSVs and
register_manifest.md are produced by the same generator, so manifest-agreement
alone is partly tautological — a generator bug would corrupt both sides
identically. The LOCK HASH (review/gate-000/artefact_lock.json) is the
independent guard: it pins the landed bytes of every covered artefact and is
re-verified here on every run. The agreement checks catch PARTIAL PUSHES and
STALE SURFACES, not generator-side corruption.

Every count is DERIVED from the artefacts on each run; nothing is hardcoded (no
198, no 18) — a future register addition reflows every assertion automatically.

Incident classes locked here (mapped to their origin in tests/README.md): the
va/ba Devanagari drift, dropped/duplicated rows, dropped or unterminated quotes,
truncated summaries, the 100-char ledger cap, the NPT timezone repair regression
(R3.4b3: 76 generator-origin rows), the fabricated-SHA-tail class (this round's
artefact_lock corrective 1), and the stale-surface class (a surface still
declaring the four-file split).
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path

import pytest


def _repo_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "review" / "gate-000").is_dir():
            return parent
    raise RuntimeError("repo root not found (expected review/gate-000 above tests/)")


REPO = _repo_root()
REG_FILES = sorted(REPO.glob("source_register*.csv"))
LEDGER_FILES = sorted(REPO.glob("review/gate-000/commit_ledger*.csv"))
LOCK_PATH = REPO / "review" / "gate-000" / "artefact_lock.json"

HEADER = ["source_id", "claim", "source_url", "source_type", "accessed_at_utc",
          "accessed_at_npt", "exact_quote", "status", "affects_module",
          "confidence", "notes"]
REQUIRED = [c for c in HEADER if c != "notes"]  # notes is the only optional field


# ---------------------------------------------------------------- register IO

def load_register(path: Path):
    lines = [l for l in path.read_text(encoding="utf-8").splitlines()
             if not l.startswith("#")]
    rows = [r for r in csv.reader(lines) if r and r != [""]]
    return rows[0], rows[1:]


def declared_count_and_ranges(path: Path):
    first = path.read_text(encoding="utf-8").splitlines()[0]
    m = re.search(r"\(this file\):.*?(\d+) rows \(([^)]+)\)", first)
    assert m, f"{path.name}: line-1 preamble count/ranges not parseable"
    return int(m.group(1)), [rng.strip() for rng in m.group(2).split(",")]


def declared_total(path: Path):
    m = re.search(r"total (?:register rows: )?(\d+) = ([^.;]+)",
                  path.read_text(encoding="utf-8"))
    assert m, f"{path.name}: preamble total declaration not found"
    parts = [int(re.match(r"\s*(\d+)", seg).group(1))
             for seg in m.group(2).split("+")]
    return int(m.group(1)), parts


def expand_range(rng: str):
    m = re.fullmatch(r"([A-Z]+)(\d+)-([A-Z]+)(\d+)", rng.replace(" ", ""))
    assert m and m.group(1) == m.group(3), f"bad range {rng!r}"
    return [f"{m.group(1)}{i:02d}" for i in range(int(m.group(2)), int(m.group(4)) + 1)]


def status_taxonomy():
    for line in (REPO / "research/verified_facts.md").read_text(
            encoding="utf-8").splitlines():
        if line.startswith("Tags (R3.3 taxonomy"):
            return re.findall(r"`([A-Z_]+)`", line)
    raise AssertionError("status taxonomy line not found in verified_facts.md")


@pytest.fixture(scope="module")
def registers():
    return {p: load_register(p) for p in REG_FILES}


@pytest.fixture(scope="module")
def measured_status_totals(registers):
    totals: dict[str, int] = {}
    for _, data in registers.values():
        for row in data:
            totals[row[7]] = totals.get(row[7], 0) + 1
    return totals


def _per_file_status(path: Path, status: str) -> int:
    return sum(1 for row in load_register(path)[1] if row[7] == status)


# ------------------------------------------------- PER REGISTER FILE (x N)

@pytest.mark.parametrize("path", REG_FILES, ids=lambda p: p.name)
def test_register_strict_parse(path):
    header, data = load_register(path)
    assert header == HEADER, f"{path.name}: header mismatch"
    bad = [i for i, row in enumerate(data) if len(row) != 11]
    assert not bad, f"{path.name}: rows with field count != 11: {bad}"
    assert data, f"{path.name}: no data rows"


@pytest.mark.parametrize("path", REG_FILES, ids=lambda p: p.name)
def test_register_preamble_count_and_series(path):
    _, data = load_register(path)
    declared, ranges = declared_count_and_ranges(path)
    assert declared == len(data), \
        f"{path.name}: preamble declares {declared}, measured {len(data)}"
    expected_ids: list[str] = []
    for rng in ranges:
        expected_ids += expand_range(rng)
    ids = [row[0] for row in data]
    assert ids == expected_ids, f"{path.name}: measured IDs != preamble ranges"
    total, parts = declared_total(path)
    assert sum(parts) == total, f"{path.name}: preamble total breakdown != total"
    assert total == sum(len(load_register(p)[1]) for p in REG_FILES), \
        f"{path.name}: preamble total != measured cross-file total"


@pytest.mark.parametrize("path", REG_FILES, ids=lambda p: p.name)
def test_register_required_fields(path):
    _, data = load_register(path)
    for row in data:
        for idx, col in enumerate(HEADER):
            if col in REQUIRED:
                assert row[idx].strip(), \
                    f"{path.name} {row[0]}: empty required field {col}"
    assert all(row[2].strip() for row in data), f"{path.name}: empty source_url"


@pytest.mark.parametrize("path", REG_FILES, ids=lambda p: p.name)
def test_register_status_taxonomy(path):
    _, data = load_register(path)
    taxonomy = status_taxonomy()
    assert taxonomy, "taxonomy parsed empty"
    for row in data:
        assert row[7] in taxonomy, \
            f"{path.name} {row[0]}: status {row[7]!r} not in taxonomy"


@pytest.mark.parametrize("path", REG_FILES, ids=lambda p: p.name)
def test_register_npt_invariant(path):
    """R3.4b3 regression lock: 76 generator-origin rows once carried wrong NPT."""
    _, data = load_register(path)
    for row in data:
        utc = datetime.fromisoformat(row[4])
        npt = datetime.fromisoformat(row[5])
        assert utc == npt, \
            f"{path.name} {row[0]}: utc {row[4]} != npt {row[5]}"


@pytest.mark.parametrize("path", REG_FILES, ids=lambda p: p.name)
def test_register_primary_confirmed_shape(path):
    _, data = load_register(path)
    for row in data:
        if row[7] == "PRIMARY_CONFIRMED":
            assert row[3].startswith("official"), \
                f"{path.name} {row[0]}: PC source_type {row[3]!r} not official*"
            assert row[6].strip() not in ("", "N/A"), \
                f"{path.name} {row[0]}: PC exact_quote empty or N/A"


# ------------------------------------------------------------- CROSS-FILE

def test_cross_file_unique_ids(registers):
    all_ids = [row[0] for _, data in registers.values() for row in data]
    assert len(all_ids) == len(set(all_ids)), "cross-file duplicate source_ids"


def _parse_manifest():
    text = (REPO / "review/gate-000/register_manifest.md").read_text(
        encoding="utf-8")
    sections = {}
    for m in re.finditer(
            r"### (\S+\.csv) \((\d+) data rows measured; preamble declares (\d+);"
            r" ([^)]*)\) - (MATCH|MISMATCH)\n(.*?)(?=###|\Z)", text, re.S):
        name, measured, declared, ranges, verdict, body = m.groups()
        idm = re.search(r"ordered source_id list \(\d+\):\n((?:  .*\n)+)", body)
        ids = []
        if idm:
            ids = [tok.strip() for tok in idm.group(1).replace("\n", "").split(",")]
        sm = re.search(r"statuses: (.+)", body)
        statuses = {k: int(v) for k, v in
                    re.findall(r"([A-Z_]+) (\d+)", sm.group(1))}
        sections[name] = {
            "measured": int(measured), "declared": int(declared),
            "verdict": verdict, "ids": ids, "statuses": statuses,
            "sha256": re.search(r"sha256: ([0-9a-f]{64})", body).group(1),
            "bytes": int(re.search(r"bytes: (\d+)", body).group(1)),
        }
    return sections


def test_manifest_agreement(registers):
    sections = _parse_manifest()
    assert len(sections) == len(REG_FILES), \
        f"manifest sections {len(sections)} != register files {len(REG_FILES)}"
    for path in REG_FILES:
        sec = sections[path.name]
        _, data = load_register(path)
        declared, _ = declared_count_and_ranges(path)
        assert sec["verdict"] == "MATCH", f"{path.name}: manifest verdict"
        assert sec["measured"] == sec["declared"] == declared == len(data), \
            f"{path.name}: counts disagree manifest={sec['measured']} " \
            f"declared={sec['declared']} preamble={declared} measured={len(data)}"
        assert sec["ids"] == [row[0] for row in data], \
            f"{path.name}: manifest ordered ID list != measured"
        measured_statuses = {}
        for row in data:
            measured_statuses[row[7]] = measured_statuses.get(row[7], 0) + 1
        assert sec["statuses"] == measured_statuses, \
            f"{path.name}: manifest statuses != measured"
        raw = path.read_bytes()
        assert sec["bytes"] == len(raw), f"{path.name}: manifest bytes != actual"
        assert sec["sha256"] == hashlib.sha256(raw).hexdigest(), \
            f"{path.name}: manifest sha256 != recomputed (register changed " \
            "without manifest regeneration, or emission drift)"


def test_manifest_totals(registers, measured_status_totals):
    text = (REPO / "review/gate-000/register_manifest.md").read_text(
        encoding="utf-8")
    all_rows_ = [row for _, data in registers.values() for row in data]
    fm = re.search(r"files: (\d+); total measured data rows: (\d+)", text)
    assert fm and int(fm.group(1)) == len(REG_FILES)
    assert int(fm.group(2)) == len(all_rows_), "manifest total != measured"
    um = re.search(
        r"unique source_ids: (\d+); cross-file duplicate IDs: (\S+)", text)
    assert um and int(um.group(1)) == len({r[0] for r in all_rows_})
    assert um.group(2) == "NONE"
    tm = re.search(r"status totals \(all files\): (.+)", text)
    declared = {k: int(v) for k, v in re.findall(r"([A-Z_]+) (\d+)", tm.group(1))}
    assert declared == measured_status_totals, \
        f"manifest status totals {declared} != measured {measured_status_totals}"


# ------------------------------------------------------- PRIMARY_EXTRACTS

def _regulatory_and_datasource_pc_ids():
    """Derive the regulatory/data-source split from verified_facts.md (the line
    'Of the N PRIMARY_CONFIRMED rows, 15 are regulatory ... and 3 are
    data-source facts')."""
    for line in (REPO / "research/verified_facts.md").read_text(
            encoding="utf-8").splitlines():
        if line.startswith("Of the ") and "PRIMARY_CONFIRMED rows" in line:
            head = line.split(" are data-source facts")[0]
            reg = re.findall(r"\b([ADLB]\d{2})\b", head.split("regulatory", 1)[1])
            tail = line.split(" are data-source facts", 1)[1]
            ds = re.findall(r"\b([ADLB]\d{2})\b", tail)
            n_of = int(re.match(r"Of the (\d+)", line).group(1))
            n_reg = int(re.search(r"(\d+) are regulatory", line).group(1))
            n_ds = int(re.search(r"(\d+) are data-source", line).group(1))
            return n_of, n_reg, reg, n_ds, ds
    raise AssertionError("regulatory/data-source PC enumeration line not found")


def _extract_sections():
    text = (REPO / "review/gate-000/primary_extracts.md").read_text(
        encoding="utf-8")
    out = {}
    for m in re.finditer(r"^## ([A-Z]+\d+) — PRIMARY_CONFIRMED\n(.*?)(?=^## |\Z)",
                         text, re.M | re.S):
        sid, body = m.group(1), m.group(2)
        fields = dict(re.findall(
            r"^(source_id|source_url|source_type|status|affects_module|"
            r"confidence|exact_quote|notes): (.*)$", body, re.M))
        am = re.search(r"^accessed_at_utc: (\S+)  accessed_at_npt: (\S+)$",
                       body, re.M)
        out[sid] = {"fields": fields,
                    "utc": am.group(1) if am else None,
                    "npt": am.group(2) if am else None}
    return out


def test_extracts_set_and_quotes(registers):
    n_of, n_reg, reg, n_ds, ds = _regulatory_and_datasource_pc_ids()
    pc = {row[0]: row for _, data in registers.values() for row in data
          if row[7] == "PRIMARY_CONFIRMED"}
    assert n_of == len(pc), "verified_facts 'Of the N' != measured PC rows"
    assert n_reg == len(reg) and n_ds == len(ds)
    assert set(reg) | set(ds) == set(pc), "regulatory + data-source != PC set"
    extracts = _extract_sections()
    assert set(extracts) == set(reg), \
        f"extract sections != regulatory PC set: missing={set(reg)-set(extracts)} " \
        f"extra={set(extracts)-set(reg)}"
    for sid, sec in extracts.items():
        assert sec["fields"]["exact_quote"] == pc[sid][6], \
            f"{sid}: extract quote != register exact_quote (Devanagari drift?)"
        assert sec["fields"]["status"] == pc[sid][7], \
            f"{sid}: extract status != register status"


def test_extracts_field_identity(registers):
    """Extension beyond the mandated set+quote check: every machine-copied field
    of an extract section must stay byte-identical to its register row (the
    R3.5b sync rule). KNOWN STANDING FINDING at suite-landing time: the A67
    notes predate the register's R3.5d deep-pass addendum (a strict-prefix
    relationship) — reported to the architect, fix pending their ruling."""
    pc = {row[0]: dict(zip(HEADER, row))
          for _, data in registers.values() for row in data
          if row[7] == "PRIMARY_CONFIRMED"}
    extracts = _extract_sections()
    for sid, sec in extracts.items():
        row = pc[sid]
        for field, value in sec["fields"].items():
            assert value == row[field], \
                f"{sid}.{field}: extract != register (extract {len(value)} chars " \
                f"vs register {len(row[field])} chars)"
        assert sec["utc"] == row["accessed_at_utc"], f"{sid}: accessed utc drift"
        assert sec["npt"] == row["accessed_at_npt"], f"{sid}: accessed npt drift"


# ---------------------------------------------------------- CROSS-SURFACE

def _measured_totals(registers):
    return sum(len(data) for _, data in registers.values())


def test_cross_surface_counts_verified_facts(registers, measured_status_totals):
    text = (REPO / "research/verified_facts.md").read_text(encoding="utf-8")
    current = text.split("Prior:")[0]
    m = re.search(r"(\d+) data rows = ((?:\d+ \+ )+\d+)", current)
    assert m, "verified_facts current declaration not parseable"
    mt = _measured_totals(registers)
    assert int(m.group(1)) == mt, \
        f"verified_facts declares {m.group(1)} rows, measured {mt}"
    per = [int(x) for x in m.group(2).split("+")]
    assert sum(per) == mt and len(per) == len(REG_FILES), \
        f"verified_facts breakdown {per} != measured"
    pc = int(re.search(r"PRIMARY_CONFIRMED (\d+)", current).group(1))
    assert pc == measured_status_totals.get("PRIMARY_CONFIRMED", 0), \
        "verified_facts PRIMARY_CONFIRMED count != measured"
    # the status table lives in the 'Register status counts' region, after the
    # in-line Prior: history chain — parse the contiguous table block there
    assert "Register status counts" in text, "verified_facts table region missing"
    seg = text.split("Register status counts", 1)[1]
    table_lines = []
    for line in seg.splitlines():
        if line.startswith("|"):
            table_lines.append(line)
        elif table_lines:
            break
    table = {}
    totals_row = None
    for line in table_lines:
        tm = re.match(r"\| ([A-Z_]+) \|" + r" (\d+) \|" * 6 + r" (\d+) \|", line)
        if tm:
            table[tm.group(1)] = [int(tm.group(i)) for i in range(2, 9)]
        tr = re.match(r"\| \*\*Total data rows\*\* \|" + r" \*\*(\d+)\*\* \|" * 6
                      + r" \*\*(\d+)\*\* \|", line)
        if tr:
            totals_row = [int(tr.group(i)) for i in range(1, 8)]
    assert table, "verified_facts status table not parsed"
    for status, counts in table.items():
        measured_per_part = [_per_file_status(p, status) for p in REG_FILES]
        assert counts[:6] == measured_per_part, \
            f"verified_facts table row {status} per-part {counts[:6]} " \
            f"!= measured {measured_per_part}"
        assert counts[6] == measured_status_totals.get(status, 0), \
            f"verified_facts table row {status} total != measured"
    assert totals_row is not None, "verified_facts totals row not parsed"
    assert totals_row[:6] == [len(load_register(p)[1]) for p in REG_FILES]
    assert totals_row[6] == mt


def test_cross_surface_counts_research_lock(registers, measured_status_totals):
    reg_line = None
    for line in (REPO / "RESEARCH_LOCK.md").read_text(
            encoding="utf-8").splitlines():
        if line.startswith("- **Register:**"):
            reg_line = line
            break
    assert reg_line, "RESEARCH_LOCK Register line not found"
    mt = _measured_totals(registers)
    total = int(re.match(r"- \*\*Register:\*\* (\d+) data rows", reg_line).group(1))
    assert total == mt, \
        f"RESEARCH_LOCK Register line declares {total}, measured {mt}"
    parts = [int(x) for x in re.findall(r"(\d+) \(part \d", reg_line)]
    assert len(parts) == len(REG_FILES) and sum(parts) == mt, \
        f"RESEARCH_LOCK per-part breakdown {parts} != measured total {mt}"
    sc_text = re.search(r"status counts: (.*?);", reg_line).group(1)
    sc = {k: int(v) for k, v in re.findall(r"([A-Z_]+) (\d+)", sc_text)}
    assert sc == measured_status_totals, \
        f"RESEARCH_LOCK status counts {sc} != measured {measured_status_totals}"
    unique = int(re.search(r"(\d+) unique IDs", reg_line).group(1))
    assert unique == mt, "RESEARCH_LOCK unique IDs != measured total"


def test_cross_surface_counts_project_state(registers, measured_status_totals):
    text = (REPO / "PROJECT_STATE.md").read_text(encoding="utf-8")
    mt = _measured_totals(registers)
    m = re.search(r"(\d+) data rows = ", text)
    assert m, "PROJECT_STATE register declaration not found"
    total = int(m.group(1))
    assert total == mt, f"PROJECT_STATE declares {total}, measured {mt}"
    seg = text[m.start():m.start() + 400]
    parts = [int(x) for x in re.findall(r"(\d+) \(part \d", seg)]
    assert len(parts) == len(REG_FILES) and sum(parts) == mt, \
        f"PROJECT_STATE per-part breakdown {parts} != measured total {mt}"
    pc = int(re.search(r"PRIMARY_CONFIRMED (\d+)", text).group(1))
    assert pc == measured_status_totals.get("PRIMARY_CONFIRMED", 0), \
        "PROJECT_STATE PRIMARY_CONFIRMED count != measured"


def test_cross_surface_counts_data_source_inventory(registers):
    """The pre-audit inventory's CURRENT register declaration. KNOWN STANDING
    FINDING at suite-landing time: this surface still declares the R3.5e
    four-file split (160 = 60+29+20+51) — exactly the stale-surface class this
    test exists to catch; reported to the architect, fix pending their ruling."""
    text = (REPO / "research/data_source_inventory.md").read_text(encoding="utf-8")
    current = text.split("Prior:")[0]
    m = re.search(r"register landed as (\d+) = ((?:\d+ \+ )+\d+)", current)
    assert m, "data_source_inventory current declaration not parseable"
    declared_total = int(m.group(1))
    declared_parts = [int(x) for x in m.group(2).split("+")]
    mt = _measured_totals(registers)
    assert declared_total == mt, \
        f"data_source_inventory declares {declared_total} rows, measured {mt} " \
        f"(stale surface: the four-file-split declaration predates the R4 " \
        "six-file extension)"
    assert sum(declared_parts) == declared_total


def test_extracts_preamble_declaration(registers):
    text = (REPO / "review/gate-000/primary_extracts.md").read_text(encoding="utf-8")
    preamble = text.split("\n## ")[0]
    anchors = list(re.finditer(r"(\d+) data rows across the SIX-file split",
                               preamble))
    assert anchors, "extracts R4 preamble note not found"
    anchor = anchors[-1]
    mt = _measured_totals(registers)
    assert int(anchor.group(1)) == mt, \
        "extracts preamble latest note total != measured"
    tail = preamble[anchor.start():]
    parts = {int(p): int(n) for p, n in
             re.findall(r"part (\d) = [a-z_.0-9]+, (\d+) rows", tail)}
    assert len(parts) == len(REG_FILES), "extracts preamble part-list arity"
    assert parts == {i + 1: len(load_register(p)[1])
                     for i, p in enumerate(REG_FILES)}, \
        "extracts preamble per-part counts != measured"
    n_of, n_reg, reg, n_ds, ds = _regulatory_and_datasource_pc_ids()
    pm = re.search(r"PRIMARY_CONFIRMED (\d+) = (\d+) regulatory", tail)
    assert pm, "extracts preamble PC declaration not found"
    assert int(pm.group(1)) == n_of, "extracts preamble PC total != verified_facts"
    assert int(pm.group(2)) == n_reg == len(reg), \
        "extracts preamble regulatory count != enumerated set"


# ------------------------------------------- CHECKLIST vs PROJECT_STATE

def test_checklist_project_state_consistency():
    claims = []
    for m in re.finditer(
            r"(\S+)\s+(checklist|section)\s*(?:COMPLETE|all-ticked)",
            (REPO / "PROJECT_STATE.md").read_text(encoding="utf-8")):
        token = m.group(1).strip("*")
        claims.append(token)
    assert claims, "no checklist/section completion claims found in PROJECT_STATE"
    cl_lines = (REPO / "specs/architect_specs/CHECKLIST.md").read_text(
        encoding="utf-8").splitlines()
    header_idx = [i for i, l in enumerate(cl_lines)
                  if l.startswith("# ") and "checklist" in l]
    assert header_idx, "no CHECKLIST section headers found"
    for token in sorted(set(claims)):
        start = next((i for i in header_idx
                      if re.match(rf"^# {re.escape(token)}\b", cl_lines[i])), None)
        assert start is not None, \
            f"PROJECT_STATE claims '{token}' COMPLETE/all-ticked but CHECKLIST " \
            "has no such section"
        end = next((i for i in header_idx if i > start), len(cl_lines))
        boxes = [l for l in cl_lines[start:end] if re.match(r"^\[", l)]
        assert boxes, f"CHECKLIST section '{token}' has no boxes"
        unticked = [l for l in boxes if l.startswith("[ ]")]
        assert not unticked, \
            f"PROJECT_STATE claims '{token}' complete but CHECKLIST has " \
            f"{len(unticked)} unticked boxes"


# ------------------------------------------------------------------ LEDGER

def test_ledger_format():
    labels = []
    for path in LEDGER_FILES:
        lines = [l for l in path.read_text(encoding="utf-8").splitlines()
                 if not l.startswith("#")]
        rows = [r for r in csv.reader(lines) if r and r != [""]]
        assert rows[0] == ["label", "repo", "sha", "committed_at_utc", "summary"], \
            f"{path.name}: ledger header mismatch"
        for row in rows[1:]:
            assert len(row) == 5, \
                f"{path.name} {row[0] if row else '?'}: field count {len(row)} != 5"
            assert re.fullmatch(r"[ds]\d+", row[0]), \
                f"{path.name}: bad label {row[0]!r}"
            assert row[1] in ("Docs", "Stonk"), f"{path.name}: bad repo {row[1]!r}"
            assert re.fullmatch(r"[0-9a-f]{12}", row[2]), \
                f"{path.name} {row[0]}: sha {row[2]!r} not 12-hex"
            labels.append(row[0])
    dupes = {l for l in labels if labels.count(l) > 1}
    assert not dupes, f"duplicate ledger labels across parts: {sorted(dupes)}"


# -------------------------------------------------------------------- LOCK

def test_artefact_lock():
    lock = json.loads(LOCK_PATH.read_text(encoding="utf-8"))
    files = lock["files"]
    # GREEN-SUITE ORDER 3 (architect): the five research surfaces joined the
    # covered set (19 entries) - the lock is now their drift guard too.
    # GATE-001 RIDER (architect): the frozen GATE-000-R3.md joined the
    # covered set (20 entries) - the freeze mechanically enforced.
    # GATE-001-audit ORDER 5 (architect): the gate-001 evidence surface
    # joined the covered set (21 entries) - the merge blocker guarded.
    # RULING-22 ORDER 1 (architect): the RESEARCH_LOCK split - the history
    # file joined the covered set (22 entries) - the append-only
    # session-chain home, the lock growth-disease fix.
    # GATE-001-indexfix ORDER 1 (architect): the assessment-index archive
    # joined the covered set (23 entries) - the split's frozen half,
    # the index emission-cap fix.
    fixed = ["PROJECT_STATE.md", "RESEARCH_LOCK.md", "RESEARCH_LOCK_HISTORY.md",
             "research/conflicts.md", "research/cost_tax_model.md",
             "research/data_source_inventory.md",
             "research/regulatory_timeline.md",
             "research/verified_facts.md",
             "review/gate-000/primary_extracts.md",
             "review/gate-000/register_manifest.md",
             "review/gate-001/skeleton_extracts.md",
             "specs/architect_specs/ASSESSMENT_INDEX.md",
             "specs/architect_specs/ASSESSMENT_INDEX_archive.md",
             "specs/architect_specs/CHECKLIST.md",
             "specs/architect_specs/GATE-000-R3.md"]
    derived = sorted([str(p.relative_to(REPO)) for p in REG_FILES] +
                     [str(p.relative_to(REPO)) for p in LEDGER_FILES] + fixed)
    assert sorted(files) == derived, \
        f"lock key set != derived covered set: " \
        f"missing={set(derived) - set(files)} extra={set(files) - set(derived)}"
    assert re.fullmatch(r"[0-9a-f]{64}", lock["generated_at_commit"]), \
        "generated_at_commit not a 64-hex sha"
    for path, expected in files.items():
        actual = hashlib.sha256((REPO / path).read_bytes()).hexdigest()
        assert actual == expected, \
            f"{path}: lock sha256 != recomputed (file changed without lock " \
            "regeneration, or emission drift in the lock)"


def test_artefact_lock_manifest_agreement():
    """The register entries of the lock must equal the manifest's own sha256
    lines (both measured from the same landed bytes)."""
    sections = _parse_manifest()
    lock = json.loads(LOCK_PATH.read_text(encoding="utf-8"))["files"]
    for name, sec in sections.items():
        assert lock[name] == sec["sha256"], \
            f"{name}: lock sha256 != manifest sha256"


# --------------------------------------------- SKELETON EXTRACTS

def test_skeleton_extracts_count_derived():
    """GATE-001-cas ORDER 1 (architect): the extracts' prose file counts
    must be DERIVED from the section-1 table, never hardcoded — the '22
    files' / '22/22 files verified' literals were hardcoded in the
    builder's header template against the 21-row table (the off-by-one
    disclosed at 7174bc82; corrected at GATE-001-cas ORDER 1 with this
    invariant pinning the derivation)."""
    text = (REPO / "review/gate-001/skeleton_extracts.md").read_text(
        encoding="utf-8")
    section1 = text.split("## 1.")[1].split("\n## 2.")[0]
    rows = [ln for ln in section1.splitlines() if ln.startswith("| `")]
    assert rows, "section-1 table rows not found"
    n = len(rows)
    assert f"({n}/{n} files verified, ALL VERIFIED)" in text, \
        "the preamble verified-count literal != the derived table row count"
    assert re.search(rf"^{n} files\.", text, re.M), \
        "the section-1 file-count lead != the derived table row count"
