#!/usr/bin/env python3
"""STONK Docs - source-register manifest generator (AUDIT TOOLING).

Regenerates review/gate-000/register_manifest.md mechanically from every
source_register*.csv files. Standard library only; no network; no market
logic; no Stonk src/ code.

Every measurement is DERIVED from the CSV bytes - nothing is hardcoded:
  - bytes and sha256 of each register file (raw bytes);
  - the preamble line count (the leading '#' lines before the header row);
  - the header column count (the first non-'#' line, CSV-parsed);
  - the malformed-row count (data rows whose field count differs from the
    header's) - derived since the GATE-002c-regen round: a hardcoded 0 once
    stood ready to publish over a 12-field row;
  - the preamble's DECLARED row count and ID ranges (parsed from line 1);
  - the MATCH / MISMATCH verdict: declared == measured on BOTH the row count
    and the ordered ID list, with an 11-column header and zero malformed rows.
Only the provenance line (generation time, round label, base commit) is
INPUT: it names the register touch this regeneration belongs to and cannot be
read from the CSVs.

usage:
  manifest_gen.py --round "<round label>" [--at <UTC time>] [--base <sha>]
                  [--repo <root>] [--write | --check]

  --round  the register-touch label, e.g. "GATE-002c register touch (RELAY-2027-01-01)"
  --at     generation time as YYYY-MM-DDTHH:MM:SSZ (default: now, UTC)
  --base   the Docs commit the CSVs are read at, 64 hex (this repository uses
           the SHA-256 object format; default: `git rev-parse HEAD` when the
           checkout is a git repository; otherwise REQUIRED)
  --repo   the repository root (default: the parent of this script's directory)
  --write  write the manifest to <repo>/review/gate-000/register_manifest.md
  --check  compare the generated manifest with the landed file instead of
           printing it; exit 1 with a unified diff on any difference

With neither --write nor --check the manifest is written to stdout.

The reproducibility proof of the sole authority: at the landed head, with the
landed provenance (read from the landed manifest's own Generated line),
    python3 scripts/manifest_gen.py --round "<landed label>" --at <landed time> \
        --base <landed base> --check
must report the manifest byte-identical.
"""
import argparse
import csv
import hashlib
import io
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

def _natural(name: str):
    """Sort key: source_register.csv first, then part<N> in numeric order."""
    m = re.search(r"part(\d+)", name)
    return (1, int(m.group(1))) if m else (0, 0)


def reg_order(repo: Path) -> list[str]:
    """The register files DERIVED from the repository root, never a fixed list: every
    source_register*.csv, source_register.csv first, then part<N> in numeric order."""
    return [p.name for p in sorted(repo.glob("source_register*.csv"), key=lambda p: _natural(p.name))]
MANIFEST = Path("review/gate-000/register_manifest.md")
HEADER_COLUMNS = 11
# the fixed tail of the Generated line (the provenance head of that line is input)
HEADER_TAIL = (" Per architect RULING 12 (relayed 2026-12-12) and RULING 24 (relayed 2026-12-22): "
               "generated MECHANICALLY from the CSVs at EVERY register touch; small, ASCII, no hand-editing "
               "- this file is the SOLE AUTHORITY for register totals. Strict parse: skip the #-preamble "
               "lines, one 11-column header, every data row exactly 11 fields.")


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def ranges(ids):
    """compress an ordered id list into 'A01-A37, B01-B23' style ranges"""
    out, i = [], 0
    while i < len(ids):
        j = i
        while (j + 1 < len(ids) and re.sub(r"\d", "", ids[j + 1]) == re.sub(r"\d", "", ids[i])
               and int(re.sub(r"\D", "", ids[j + 1])) == int(re.sub(r"\D", "", ids[j])) + 1):
            j += 1
        out.append(ids[i] if j == i else f"{ids[i]}-{ids[j]}")
        i = j + 1
    return ", ".join(out)


def wrap_ids(ids, per_line=19):
    """19 ids per line, comma-separated with no spaces, a trailing comma on every line but the last"""
    lines = []
    for k in range(0, len(ids), per_line):
        chunk = ids[k:k + per_line]
        lines.append("  " + ",".join(chunk) + ("," if k + per_line < len(ids) else ""))
    return "\n".join(lines)


def expand(rng):
    """'A89-A125' -> the ordered id list; a single id stays a one-element list"""
    m = re.fullmatch(r"([A-Z]+)(\d+)-([A-Z]+)(\d+)", rng.replace(" ", ""))
    if not m or m.group(1) != m.group(3):
        return [rng]
    return [f"{m.group(1)}{i:02d}" for i in range(int(m.group(2)), int(m.group(4)) + 1)]


def measure(path):
    """derive every per-file measurement from the file's own bytes"""
    raw = path.read_bytes()
    lines = raw.decode("utf-8").split("\n")
    pre = 0
    while pre < len(lines) and lines[pre].startswith("#"):
        pre += 1
    preamble = lines[:pre]
    rows = [r for r in csv.reader([l for l in lines[pre:] if l]) if r]
    if not rows:
        raise SystemExit(f"{path.name}: no header row")
    header, data = rows[0], rows[1:]
    m = re.search(r"\(this file\):.*?(\d+) rows \(([^)]+)\)", lines[0])
    if not m:
        raise SystemExit(f"{path.name}: line 1 does not declare '<N> rows (<ranges>)'")
    declared = int(m.group(1))
    declared_ids = [i for rng in m.group(2).split(",") for i in expand(rng.strip())]
    ids = [r[0] for r in data]
    ncols = len(header)
    malformed = sum(1 for r in data if len(r) != ncols)
    verdict = "MATCH" if (declared == len(data) and declared_ids == ids
                          and ncols == HEADER_COLUMNS and malformed == 0) else "MISMATCH"
    return {
        "name": path.name, "raw": raw, "preamble": preamble, "header": header, "data": data,
        "ids": ids, "ncols": ncols, "malformed": malformed, "declared": declared,
        "declared_ranges": m.group(2), "verdict": verdict,
    }


def gen_manifest(repo, generated_line):
    secs, allids, stot = [], [], Counter()
    files = reg_order(repo)
    for name in files:
        p = measure(repo / name)
        stc = Counter(r[7] for r in p["data"] if len(r) == p["ncols"] and p["ncols"] > 7)
        stot.update(stc)
        allids += p["ids"]
        head = (f"header {p['ncols']}-column: "
                f"{'OK' if p['ncols'] == HEADER_COLUMNS else 'MISMATCH'}")
        secs.append(
            f"### {name} ({len(p['data'])} data rows measured; preamble declares {p['declared']}; "
            f"{ranges(p['ids'])}) - {p['verdict']}\n"
            f"- bytes: {len(p['raw'])}; sha256: {sha256(p['raw'])}\n"
            f"- preamble lines: {len(p['preamble'])}; {head}; malformed rows: {p['malformed']}\n"
            f"- measured rows: {len(p['data'])} ({ranges(p['ids'])})\n"
            f"- ordered source_id list ({len(p['data'])}):\n{wrap_ids(p['ids'])}\n"
            f"- statuses: " + ", ".join(f"{k} {v}" for k, v in sorted(stc.items(), key=lambda kv: (-kv[1], kv[0]))) + "\n\n")
    body = ("# Gate 000 - source-register manifest (mechanical completeness surface)\n\n"
            f"{generated_line}\n\n## Per-file measurement\n\n" + "".join(secs) +
            "## Cross-file checks and totals\n\n"
            f"- files: {len(files)}; total measured data rows: {len(allids)}\n"
            f"- unique source_ids: {len(set(allids))}; cross-file duplicate IDs: "
            f"{'NONE' if len(set(allids)) == len(allids) else 'PRESENT'}\n"
            "- status totals (all files): " + ", ".join(f"{k} {v}" for k, v in sorted(stot.items(), key=lambda kv: (-kv[1], kv[0]))) + "\n\n"
            "End of manifest (mechanical output; regenerate at every register touch).\n")
    return body.encode("utf-8")


def git_head(repo):
    try:
        r = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True)
    except OSError:
        return None
    return r.stdout.strip() if r.returncode == 0 else None


def main(argv=None):
    ap = argparse.ArgumentParser(description="regenerate the source-register manifest (audit tooling)")
    ap.add_argument("--round", required=True, help='the register-touch label, e.g. "GATE-002c register touch (RELAY-2027-01-01)"')
    ap.add_argument("--at", help="generation time, YYYY-MM-DDTHH:MM:SSZ (default: now, UTC)")
    ap.add_argument("--base", help="the Docs commit the CSVs are read at (default: git rev-parse HEAD)")
    ap.add_argument("--repo", help="the repository root (default: the parent of this script's directory)")
    ap.add_argument("--write", action="store_true", help="write review/gate-000/register_manifest.md")
    ap.add_argument("--check", action="store_true", help="compare with the landed manifest; exit 1 on any difference")
    a = ap.parse_args(argv)
    repo = Path(a.repo).resolve() if a.repo else Path(__file__).resolve().parent.parent
    at = a.at or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", at):
        ap.error("--at must be YYYY-MM-DDTHH:MM:SSZ")
    base = a.base or git_head(repo)
    if not base or not re.fullmatch(r"[0-9a-f]{64}", base):     # this repository uses the SHA-256 object format
        ap.error("--base must be a 64-hex commit sha (required when the checkout is not a git repository)")
    if a.write and a.check:
        ap.error("--write and --check are mutually exclusive")
    generated = (f"Generated: {at} by scripts/manifest_gen.py at the {a.round} from the register CSVs "
                 f"at the Docs commit {base} (the landed head this commit is built on).{HEADER_TAIL}")
    out = gen_manifest(repo, generated)
    target = repo / MANIFEST
    if a.check:
        landed = target.read_bytes()
        if landed == out:
            print(f"IDENTICAL: {MANIFEST} ({len(out)} B) reproduced from the register CSVs")
            return 0
        print(f"MISMATCH: generated {len(out)} B vs landed {len(landed)} B - unified diff (landed -> generated):")
        import difflib
        for line in difflib.unified_diff(landed.decode("utf-8").split("\n"), out.decode("utf-8").split("\n"),
                                         "landed", "generated", lineterm="", n=0):
            print(line)
        return 1
    if a.write:
        target.write_bytes(out)
        print(f"WROTE {MANIFEST}: {len(out)} B sha256 {sha256(out)}")
        return 0
    sys.stdout.buffer.write(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
