#!/usr/bin/env python3
"""Consistency checks for the generated archive."""
import collections
import glob
import json
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAD_CHARS = re.compile(r'[<>:"|?*\x00-\x1f]')
WIN_RESERVED = {
    "con", "prn", "aux", "nul",
    *(f"com{i}" for i in range(1, 10)),
    *(f"lpt{i}" for i in range(1, 10)),
}


def main():
    problems = collections.Counter()
    details = []
    recs = [json.loads(l) for l in open(os.path.join(ROOT, "data", "records.jsonl"), encoding="utf-8")]

    ids = collections.Counter(r["id"] for r in recs)
    for k, v in ids.items():
        if v > 1:
            problems["duplicate-id"] += 1
            details.append(f"dup id: {k}")

    for r in recs:
        name = os.path.basename(r["file"])
        if BAD_CHARS.search(name):
            problems["bad-filename-char"] += 1
        if len(name.encode()) > 240:
            problems["filename-too-long"] += 1
            details.append(f"long: {name[:60]}… ({len(name.encode())}B)")
        stem = os.path.splitext(name)[0].lower()
        if stem in WIN_RESERVED:
            problems["windows-reserved"] += 1
        md_path = os.path.join(ROOT, r["file"])
        if not os.path.exists(md_path):
            problems["missing-md"] += 1
            continue
        text = open(md_path, encoding="utf-8").read()
        if not text.startswith("---\n"):
            problems["bad-frontmatter"] += 1
            continue
        fm = text.split("---\n", 2)[1]
        try:
            meta = yaml.safe_load(fm)
        except Exception as exc:  # noqa: BLE001
            problems["frontmatter-unparsable"] += 1
            details.append(f"yaml: {r['file']}: {str(exc)[:60]}")
            continue
        if not isinstance(meta, dict) or not meta.get("title"):
            problems["frontmatter-empty"] += 1
        if r.get("has_poc"):
            poc_path = os.path.join(ROOT, r["poc_file"])
            if not os.path.exists(poc_path):
                problems["missing-poc-file"] += 1
            else:
                body = open(poc_path, encoding="utf-8").read()
                if "# Visit https://trap.biu.life/" in body:
                    problems["poc-trap-footer"] += 1
                if not body.strip():
                    problems["poc-empty"] += 1

    vcsv = os.path.join(ROOT, "data", "vendors.csv")
    if os.path.exists(vcsv):
        import csv as _csv
        with open(vcsv, encoding="utf-8") as fh:
            for row in _csv.DictReader(fh):
                if not os.path.exists(os.path.join(ROOT, row["index"])):
                    problems["missing-vendor-page"] += 1
        if not os.path.exists(os.path.join(ROOT, "vendors", "README.md")):
            problems["missing-vendor-overview"] += 1

    md_files = glob.glob(os.path.join(ROOT, "vulns", "*", "*.md"))
    md_files = [f for f in md_files if not f.endswith("INDEX.md")]
    if len(md_files) != len(recs):
        problems["md-count-mismatch"] += abs(len(md_files) - len(recs))
        details.append(f"md files={len(md_files)} records={len(recs)}")

    print(f"records: {len(recs)}  md: {len(md_files)}  poc files: {len(glob.glob(os.path.join(ROOT, 'pocs', '*', '*')))}")
    if problems:
        print("PROBLEMS:", dict(problems))
        for d in details[:20]:
            print("  -", d)
        return 1
    print("OK: no problems found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
