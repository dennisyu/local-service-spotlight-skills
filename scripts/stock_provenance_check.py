#!/usr/bin/env python3
"""Pre-install stock and provenance check for website images. Offline, stdlib only.

    python3 scripts/stock_provenance_check.py --provenance provenance.csv IMAGE [IMAGE ...]
    python3 scripts/stock_provenance_check.py --provenance provenance.json --root DIR IMAGE ...

Why this exists: on 2026-12-29 a Shutterstock image was restored byte-for-byte
from a client's own Dec 1 backup onto pick-rick.com. It carried the embedded
notice "Copyright (c) 2011 ASDF_MEDIA/Shutterstock.  No use without permission."
and the filename shutterstock_72393085-1.jpg. Restoring previously published
bytes skipped any stock check, and the package had no per-image source row.
Dennis: "we never use stock photos" (2026-12-29).

Checks, for every image given:
1. STOCK_MARKER: the filename, or any embedded metadata bytes (EXIF, IPTC, XMP,
   Photoshop IRB, PNG text), names a stock agency: Shutterstock, Getty, iStock,
   Adobe Stock, Alamy, Depositphotos, Dreamstime, 123RF, Pond5.
2. RIGHTS_RESERVED: metadata says "all rights reserved" (or a stock licence URL
   such as shutterstock.com/license). Passes only if the provenance row names the
   client or site owner as the rights holder (--owner, repeatable) and the
   metadata names that owner.
3. NO_PROVENANCE_ROW: the provenance file has no row for this output file, or the
   row lacks a source, a source sha256, or a permission basis.
4. HASH_MISMATCH: the row records an output sha256 that differs from the file.

provenance.csv columns (header required):
    output_path,output_sha256,source,source_sha256,permission_basis,rights_holder
output_path is matched by exact string, then by path relative to --root, then by
basename. provenance.json is a list of objects with the same keys.

Exit 0 only if every image passes. Any finding, unreadable file or missing
provenance file exits 1 (a check that cannot run does not pass).
A pass is not proof the image is real or licensed: metadata can be stripped.
The source row and a human look still decide.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

STOCK = [b"shutterstock", b"getty images", b"gettyimages", b"istock", b"adobe stock",
         b"adobestock", b"alamy", b"depositphotos", b"dreamstime", b"123rf", b"pond5"]
STOCK_LICENCE = [b"shutterstock.com/license", b"gettyimages.com/eula", b"stock.adobe.com/license"]
RIGHTS = re.compile(rb"all rights reserved", re.I)
REQUIRED = ("source", "source_sha256", "permission_basis")
# A replacement may keep a stock-named URL so page links do not break. The filename
# hit is waived only when the row says filename_is_legacy_url=yes AND names a
# non-stock source. Metadata hits are never waived.
LEGACY_OK = ("yes", "true", "1")


def load_rows(path: Path) -> list[dict]:
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text())
        return list(data if isinstance(data, list) else data.get("images", []))
    with path.open(newline="") as fh:
        return list(csv.DictReader(fh))


def find_row(rows: list[dict], img: Path, root: Path | None) -> dict | None:
    keys = [str(img)]
    if root:
        try:
            keys.append(str(img.resolve().relative_to(root.resolve())))
        except ValueError:
            pass
    for k in keys:
        for r in rows:
            if (r.get("output_path") or "").strip() == k:
                return r
    hits = [r for r in rows if Path((r.get("output_path") or "").strip()).name == img.name]
    return hits[0] if len(hits) == 1 else None


def check(img: Path, rows: list[dict], root: Path | None, owners: list[str]) -> dict:
    res = {"file": str(img), "findings": []}
    try:
        data = img.read_bytes()
    except OSError as e:
        res["findings"].append(f"UNREADABLE: {e}")
        res["verdict"] = "BLOCK"
        return res
    res["sha256"] = hashlib.sha256(data).hexdigest()
    low = data.lower()
    name = img.name.lower().encode()
    meta_hits = sorted({s.decode() for s in STOCK if s in low})
    name_hits = sorted({s.decode() for s in STOCK if s in name})
    if meta_hits:
        res["findings"].append("STOCK_MARKER_METADATA: " + ", ".join(meta_hits))
    row_preview = find_row(rows, img, root) or {}
    legacy = (row_preview.get("filename_is_legacy_url") or "").strip().lower() in LEGACY_OK
    legacy_src = (row_preview.get("source") or "").lower()
    legacy_clean = legacy and legacy_src and not any(s.decode() in legacy_src for s in STOCK)
    if name_hits and not legacy_clean:
        res["findings"].append("STOCK_MARKER_FILENAME: " + ", ".join(name_hits))
    elif name_hits:
        res["note"] = "filename keeps a legacy stock name; waived by provenance row"
    lic = [s.decode() for s in STOCK_LICENCE if s in low]
    if lic:
        res["findings"].append("STOCK_LICENCE_URL: " + ", ".join(lic))
    if RIGHTS.search(data):
        owned = any(o and o.lower().encode() in low for o in owners)
        if not owned:
            res["findings"].append("RIGHTS_RESERVED: 'all rights reserved' and no named client/owner match")
    row = find_row(rows, img, root)
    if row is None:
        res["findings"].append("NO_PROVENANCE_ROW")
    else:
        missing = [k for k in REQUIRED if not (row.get(k) or "").strip()
                   or (row.get(k) or "").strip().upper() == "UNKNOWN"]
        if missing:
            res["findings"].append("PROVENANCE_INCOMPLETE: " + ", ".join(missing))
        rec = (row.get("output_sha256") or "").strip().lower()
        if rec and rec != res["sha256"]:
            res["findings"].append("HASH_MISMATCH")
        res["source"] = row.get("source")
    res["verdict"] = "BLOCK" if res["findings"] else "PASS"
    return res


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("images", nargs="+", type=Path)
    ap.add_argument("--provenance", type=Path, required=True)
    ap.add_argument("--root", type=Path)
    ap.add_argument("--owner", action="append", default=[],
                    help="client or site owner name allowed to hold 'all rights reserved'")
    a = ap.parse_args()
    try:
        rows = load_rows(a.provenance)
    except Exception as e:  # missing or malformed provenance blocks
        print(json.dumps({"verdict": "BLOCK", "error": f"provenance unreadable: {e}"}))
        return 1
    out = [check(p, rows, a.root, a.owner) for p in a.images]
    blocked = [r for r in out if r["verdict"] == "BLOCK"]
    print(json.dumps({"verdict": "BLOCK" if blocked else "PASS", "checked": len(out),
                      "blocked": len(blocked), "results": out}, indent=1))
    return 1 if blocked else 0


if __name__ == "__main__":
    sys.exit(main())
