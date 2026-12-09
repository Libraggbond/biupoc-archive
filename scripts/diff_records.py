#!/usr/bin/env python3
"""Compare two records.jsonl snapshots and report what changed upstream.

Usage: diff_records.py OLD.jsonl NEW.jsonl
"""
import collections
import json
import sys

FIELDS = ["title", "cve", "severity", "type", "product", "published", "poc_state", "poc_language", "description"]


def load(path):
    with open(path, encoding="utf-8") as fh:
        return {r["token"]: r for r in (json.loads(l) for l in fh if l.strip())}


def main(old_path, new_path):
    old, new = load(old_path), load(new_path)
    added = [new[t] for t in new.keys() - old.keys()]
    removed = [old[t] for t in old.keys() - new.keys()]
    gained_poc, lost_poc, poc_edited, field_changed = [], [], [], []
    for t in new.keys() & old.keys():
        o, n = old[t], new[t]
        if not o.get("has_poc") and n.get("has_poc"):
            gained_poc.append(n)
        elif o.get("has_poc") and not n.get("has_poc"):
            lost_poc.append(n)
        else:
            diff = [f for f in FIELDS if (o.get(f) or "") != (n.get(f) or "")]
            if diff:
                field_changed.append((n, diff))
    print(f"旧: {len(old)}  新: {len(new)}")
    print(f"新增条目: {len(added)}   消失条目: {len(removed)}")
    print(f"新获得 PoC: {len(gained_poc)}   丢失 PoC: {len(lost_poc)}   字段变化: {len(field_changed)}")

    if added:
        print("\n== 新增条目 ==")
        for r in sorted(added, key=lambda r: r.get("published") or "")[:80]:
            print(f"  {r.get('published') or '-':<11} {r.get('severity') or '-':<4} {r['title'][:70]}")
    if gained_poc:
        print("\n== 新发布 PoC ==")
        for r in sorted(gained_poc, key=lambda r: r.get("published") or "")[:120]:
            print(f"  {r.get('published') or '-':<11} {r.get('poc_language'):<5} {r['title'][:66]}")
    if lost_poc:
        print("\n== PoC 消失 ==")
        for r in lost_poc[:40]:
            print(f"  {r['title'][:70]}")
    if field_changed:
        kinds = collections.Counter(tuple(d) for _, d in field_changed)
        print("\n== 字段变化分布 ==")
        for k, v in kinds.most_common(10):
            print(f"  {'+'.join(k)}: {v}")
        print("\n== 字段变化样例 ==")
        for r, d in field_changed[:15]:
            print(f"  [{','.join(d)}] {r['title'][:64]}")
    out = {
        "old": len(old), "new": len(new),
        "added": [r["token"] for r in added],
        "removed": [r["token"] for r in removed],
        "gained_poc": [r["token"] for r in gained_poc],
        "lost_poc": [r["token"] for r in lost_poc],
        "changed": [r["token"] for r, _ in field_changed],
    }
    with open("/tmp/diff_summary.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
