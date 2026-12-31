"""Docs research-artefact invariants — the RULING-24 suite.

AUTHORSHIP (architect RULING 28, binding): this suite is AUTHORED from the
RULING-24 invariant, NOT transcribed from the pre-refactor suite. The invariant
(verbatim in specs/architect_specs/assessments/RULING-24.md):
1. Each register preamble declares ONLY its own row count and ID range. NO
   global total, NO six-file arithmetic.
2. review/gate-000/register_manifest.md is the SOLE authority for register
   totals.
3. The prose surfaces (verified_facts / RESEARCH_LOCK / PROJECT_STATE /
   data_source_inventory / the primary_extracts preamble) POINT to the
   manifest, never restate a register total.
4. Tests: (a) each register's own preamble count == its measured rows;
   (b) manifest totals == measured across all files; (c) a guard that NO
   prose surface states a global register total — the restatement drift
   class becomes structurally impossible, not merely detectable.

Gate legality: these tests are AUDIT TOOLING over the Docs repo's CSV/markdown
research artefacts. No Stonk src/ code, no market logic, no data pipeline, no
network access (stdlib + pytest only; every read is local to the checkout).

HONEST CAVEAT (binding, per the architect's design rule): the register CSVs and
register_manifest.md are produced by the same generator, so manifest-agreement
alone is partly tautological — a generator bug would corrupt both sides
identically. The LOCK HASH (review/gate-000/artefact_lock.json) is the
independent guard: it pins the landed bytes of every covered artefact and is
re-verified here on every run.

GUARD SCOPING (disclosed): the global-total guard runs WHOLE-FILE for the
arithmetic class (the six-file count arithmetic in any spacing, any
'total N = ...' declaration, 'register landed as N', the '<N> unique IDs'
form) and REGION-SCOPED for the bare-total forms ('<N> data rows', '<N> rows')
to each surface's OPERATIVE declaration region — the register line, the
status-counts line, the Last-updated line, the Register section, the extracts
operative header. review/gate-000/primary_extracts.md additionally carries
DATED HISTORICAL preamble notes (R3.5e 2026-12-12, R4 2026-12-13, GREEN-SUITE
2026-12-17) whose narrative leads still mention past register totals — landed
append-only evidence OUTSIDE the operative header, pinned as history by this
scoping, never trimmed by a test.

EXTRACTS-SET DERIVATION (authorship basis, disclosed): the regulatory /
data-source partition of PRIMARY_CONFIRMED rows is DERIVED from the register's
own ID series — A/B-series rows are the regulatory rows, D/L-series rows are
the data-source rows. The retired verified_facts enumeration line ('Of the N
PRIMARY_CONFIRMED rows, 15 are regulatory ...') was itself a restatement of
this same series partition; the suite reads the partition from the register,
not from any prose restatement.

Every count is DERIVED from the artefacts on each run; nothing is hardcoded
(no 198, no 18) — a future register addition reflows every assertion
automatically.

Incident classes locked here (mapped to their origin in tests/README.md): the
va/ba Devanagari drift, dropped/duplicated rows, dropped or unterminated
quotes, truncated summaries, the 100-char ledger cap, the NPT timezone repair
regression (R3.4b3: 76 generator-origin rows), the fabricated-SHA-tail class,
the stale-surface class, and the RULING-24 class itself (a prose restatement
of the global total forcing a 364KB atomic re-emission group).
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
MANIFEST_PATH = REPO / "review" / "gate-000" / "register_manifest.md"
MANIFEST_POINTER = "review/gate-000/register_manifest.md"

HEADER = ["source_id", "claim", "source_url", "source_type", "accessed_at_utc",
          "accessed_at_npt", "exact_quote", "status", "affects_module",
          "confidence", "notes"]
REQUIRED = [c for c in HEADER if c != "notes"]  # notes is the only optional field

# RULING 24 (3): the five prose surfaces that must POINT to the manifest,
# never restate a register total.
PROSE_SURFACES = {
    "RESEARCH_LOCK.md": "register line",
    "research/verified_facts.md": "Last-updated line + status-counts line",
    "research/data_source_inventory.md": "Last-updated line",
    "PROJECT_STATE.md": "Register section",
    "review/gate-000/primary_extracts.md": "operative header",
    "review/gate-000/primary_extracts_part2.md": "operative header",
}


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


def register_preamble(path: Path) -> str:
    lines = path.read_text(encoding="utf-8").split("\n")
    hdr = next(i for i, l in enumerate(lines) if l.startswith("source_id,"))
    return "\n".join(lines[:hdr])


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


# ------------------------------------- the RULING-24 global-total guard forms

def _measured_counts():
    return [len(load_register(p)[1]) for p in REG_FILES]


def _global_total_patterns():
    """Every form a global-register-total statement takes. ALL derived from
    the measured artefacts — nothing hardcoded."""
    counts = _measured_counts()
    total = sum(counts)
    arith = r"\s*\+\s*".join(str(c) for c in counts)
    return {
        # the six-file arithmetic, any spacing (the 364KB-atomic-group class)
        "six-file arithmetic": rf"\b{arith}\b",
        # any 'total N = ...' / 'total register rows: N = ...' declaration
        "total-arithmetic declaration":
            r"\btotal\s+(?:register\s+rows?:\s*)?\d+\s*=",
        # the data_source_inventory historical form
        "register landed as N": r"\bregister\s+landed\s+as\s+\d+\b",
        # the RESEARCH_LOCK historical form
        "N unique IDs": rf"\b{total}\s+unique\s+IDs\b",
    }


def _bare_total_patterns():
    """The bare-total forms, region-scoped to operative declarations."""
    total = sum(_measured_counts())
    pats = dict(_global_total_patterns())
    pats.update({
        "N data rows": rf"\b{total}\s+data\s+rows\b",
        "total N": rf"\btotal\s+{total}\b",
        "N rows": rf"\b{total}\s+rows\b",
    })
    return pats


def _operative_region(rel: str) -> str:
    """The surface's operative declaration region — the place that carries its
    CURRENT register declaration (RULING 24 (3)); dated historical notes are
    outside it by design (see module docstring)."""
    text = (REPO / rel).read_text(encoding="utf-8")
    if rel == "RESEARCH_LOCK.md":
        m = [l for l in text.split("\n") if l.startswith("- **Register:**")]
        assert len(m) == 1, f"expected one Register line, found {len(m)}"
        return m[0]
    if rel == "research/verified_facts.md":
        lu = [l for l in text.split("\n") if l.startswith("Last updated:")]
        rsc = [l for l in text.split("\n")
               if l.startswith("Register status counts")]
        assert len(lu) == 1 and len(rsc) == 1, (len(lu), len(rsc))
        return lu[0] + "\n" + rsc[0]
    if rel == "research/data_source_inventory.md":
        lu = [l for l in text.split("\n") if l.startswith("Last updated:")]
        assert len(lu) == 1, f"expected one Last-updated line, found {len(lu)}"
        return lu[0]
    if rel == "PROJECT_STATE.md":
        i = text.index("## Register")
        j = text.index("\n## ", i + 1)
        return text[i:j]
    if rel in ("review/gate-000/primary_extracts.md",
               "review/gate-000/primary_extracts_part2.md"):
        return text.split("Register state at generation:")[0]
    raise AssertionError(f"unknown surface {rel}")


# ------------------------------------------------- PER REGISTER FILE (x N)

@pytest.mark.parametrize("path", REG_FILES, ids=lambda p: p.name)
def test_register_strict_parse(path):
    header, data = load_register(path)
    assert header == HEADER, f"{path.name}: header mismatch"
    bad = [i for i, row in enumerate(data) if len(row) != 11]
    assert not bad, f"{path.name}: rows with field count != 11: {bad}"
    assert data, f"{path.name}: no data rows"


@pytest.mark.parametrize("path", REG_FILES, ids=lambda p: p.name)
def test_register_preamble_own_count_series_pointer(path):
    """RULING 24 (1)+(4a): the preamble declares ONLY its own row count and ID
    range, carries the manifest pointer, and states no global register total
    in any form (the six-file arithmetic / total declarations)."""
    _, data = load_register(path)
    declared, ranges = declared_count_and_ranges(path)
    assert declared == len(data), \
        f"{path.name}: preamble declares {declared}, measured {len(data)}"
    expected_ids: list[str] = []
    for rng in ranges:
        expected_ids += expand_range(rng)
    ids = [row[0] for row in data]
    assert ids == expected_ids, f"{path.name}: measured IDs != preamble ranges"
    preamble = register_preamble(path)
    assert MANIFEST_POINTER in preamble, \
        f"{path.name}: preamble does not carry the manifest pointer"
    for name, pat in _bare_total_patterns().items():
        hits = re.findall(pat, preamble)
        assert not hits, \
            f"{path.name}: preamble states a global register total " \
            f"({name}: {hits[:3]}) — RULING 24: the manifest is the sole authority"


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
    text = MANIFEST_PATH.read_text(encoding="utf-8")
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
    """RULING 24 (4b): manifest totals == measured across all files."""
    text = MANIFEST_PATH.read_text(encoding="utf-8")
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


# --------------------------------------- RULING 24 (3)+(4c): the strict guard

@pytest.mark.parametrize("rel", sorted(PROSE_SURFACES), ids=lambda r: r)
def test_prose_surface_manifest_pointer(rel):
    """Each prose surface carries the manifest pointer (whole file)."""
    text = (REPO / rel).read_text(encoding="utf-8")
    assert MANIFEST_POINTER in text, \
        f"{rel}: the manifest pointer not present (RULING 24 (3))"


@pytest.mark.parametrize("rel", sorted(PROSE_SURFACES), ids=lambda r: r)
def test_no_global_register_arithmetic(rel):
    """The arithmetic class of global-total restatement is forbidden EVERYWHERE
    on the prose surfaces (whole file) — the form that made every row addition
    a 364KB atomic re-emission group (RULING 24)."""
    text = (REPO / rel).read_text(encoding="utf-8")
    for name, pat in _global_total_patterns().items():
        hits = re.findall(pat, text)
        assert not hits, \
            f"{rel}: global register total restated ({name}: {hits[:3]}) — " \
            "the manifest is the sole authority (RULING 24)"


@pytest.mark.parametrize("rel", sorted(PROSE_SURFACES), ids=lambda r: r)
def test_current_declaration_no_total(rel):
    """The OPERATIVE declaration region of each prose surface carries the
    manifest pointer and states no register total in ANY form — including the
    bare forms that dated historical notes legitimately carry outside the
    operative region (see module docstring for the scoping disclosure)."""
    region = _operative_region(rel)
    assert MANIFEST_POINTER in region, \
        f"{rel}: the operative declaration does not carry the manifest pointer"
    for name, pat in _bare_total_patterns().items():
        hits = re.findall(pat, region)
        assert not hits, \
            f"{rel}: operative declaration states a register total " \
            f"({name}: {hits[:3]}) — point at the manifest, never restate"


# ------------------------------------------------------- PRIMARY_EXTRACTS

def _regulatory_pc_ids(registers):
    """Derive the regulatory/data-source PC partition from the register's own
    ID series (A/B regulatory, D/L data-source) — never from a prose
    restatement (the retired verified_facts enumeration line)."""
    pc = {row[0]: row for _, data in registers.values() for row in data
          if row[7] == "PRIMARY_CONFIRMED"}
    reg = {sid for sid in pc if sid[0] in "AB"}
    ds = {sid for sid in pc if sid[0] in "DL"}
    assert reg | ds == set(pc), "series rule must cover the whole PC set"
    assert not (reg & ds), "series rule must partition the PC set disjointly"
    return pc, reg, ds


def _extract_sections():
    """RELAY-2026-12-31 (architect extracts-split order): the sections live
    in the DECLARED PAIR - the lead monolith plus the part-2 continuation -
    and are read from BOTH files; a section id duplicated across the pair
    is an error."""
    out = {}
    for rel in ("review/gate-000/primary_extracts.md",
                "review/gate-000/primary_extracts_part2.md"):
        text = (REPO / rel).read_text(encoding="utf-8")
        for m in re.finditer(r"^## ([A-Z]+\d+) — PRIMARY_CONFIRMED\n(.*?)(?=^## |\Z)",
                             text, re.M | re.S):
            sid, body = m.group(1), m.group(2)
            assert sid not in out, \
                f"{sid}: section duplicated across the extracts pair"
            fields = dict(re.findall(
                r"^(source_id|source_url|source_type|status|affects_module|"
                r"confidence|exact_quote|notes): (.*)$", body, re.M))
            am = re.search(r"^accessed_at_utc: (\S+)  accessed_at_npt: (\S+)$",
                           body, re.M)
            out[sid] = {"fields": fields,
                        "utc": am.group(1) if am else None,
                        "npt": am.group(2) if am else None}
    return out


def test_extracts_sole_authority():
    """RULING 31, reworked at the RELAY-2026-12-31 extracts split (architect
    order): the primary-extracts authority is the DECLARED PAIR — the lead
    monolith primary_extracts.md plus the continuation
    primary_extracts_part2.md (publish-new-first). No OTHER primary_extracts*
    file may exist; the abandoned s1-s4 split names must not recur (the
    covered-set sync: deleted files stay deleted)."""
    siblings = sorted(p.name for p in
                      (REPO / "review/gate-000").glob("primary_extracts*"))
    assert siblings == ["primary_extracts.md", "primary_extracts_part2.md"], \
        f"primary-extracts siblings != the declared pair: {siblings} (RULING 31)"
    part2 = (REPO / "review/gate-000/primary_extracts_part2.md").read_text(
        encoding="utf-8")
    header2 = part2.split("Register state at generation:")[0]
    assert "DECLARED PAIR" in header2 and "primary_extracts.md" in header2, \
        "the continuation does not declare the extracts pair in its header"
    assert MANIFEST_POINTER in header2
    lead = (REPO / "review/gate-000/primary_extracts.md").read_text(
        encoding="utf-8")
    assert MANIFEST_POINTER in lead.split("Register state at generation:")[0]


def test_extracts_set_and_quotes(registers):
    """The extract section set == the PRIMARY_CONFIRMED REGULATORY row set,
    derived from the register's own ID series (see module docstring); each
    quote/status byte-identical to its register row."""
    pc, reg, ds = _regulatory_pc_ids(registers)
    extracts = _extract_sections()
    assert set(extracts) == reg, \
        f"extract sections != regulatory PC set: missing={reg - set(extracts)} " \
        f"extra={set(extracts) - reg}"
    assert not (set(extracts) & ds), \
        "data-source PC rows must carry no extract section"
    for sid, sec in extracts.items():
        assert sec["fields"]["exact_quote"] == pc[sid][6], \
            f"{sid}: extract quote != register exact_quote (Devanagari drift?)"
        assert sec["fields"]["status"] == pc[sid][7], \
            f"{sid}: extract status != register status"


def test_extracts_field_identity(registers):
    """Every machine-copied extract field must stay byte-identical to its
    register row (the R3.5b sync rule)."""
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
    # GATE-002b ORDER 0 (architect): the FORCED split - the second
    # assessment-index archive joined the covered set (24 entries),
    # publish-new-first at 65 B of headroom to the emission cap.
    # RELAY-2026-12-31 (architect extracts-split order): the extracts pair -
    # primary_extracts_part2.md joined the covered set (25 entries).
    fixed = ["PROJECT_STATE.md", "RESEARCH_LOCK.md", "RESEARCH_LOCK_HISTORY.md",
             "research/conflicts.md", "research/cost_tax_model.md",
             "research/data_source_inventory.md",
             "research/regulatory_timeline.md",
             "research/verified_facts.md",
             "review/gate-000/primary_extracts.md",
             "review/gate-000/primary_extracts_part2.md",
             "review/gate-000/register_manifest.md",
             "review/gate-001/skeleton_extracts.md",
             "specs/architect_specs/ASSESSMENT_INDEX.md",
             "specs/architect_specs/ASSESSMENT_INDEX_archive.md",
             "specs/architect_specs/ASSESSMENT_INDEX_archive2.md",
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
