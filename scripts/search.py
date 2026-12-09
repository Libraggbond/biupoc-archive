#!/usr/bin/env python3
"""Command line search over the archive (data/records.jsonl).

Examples:
  python3 scripts/search.py --vendor apache
  python3 scripts/search.py --vendor 用友 --year 2025
  python3 scripts/search.py --product weblogic --poc-only
  python3 scripts/search.py --keyword 未授权访问 --severity 高危
  python3 scripts/search.py --cve CVE-2021-44228
  python3 scripts/search.py --list-vendors --limit 30
"""
import argparse
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RECORDS = os.path.join(ROOT, "data", "records.jsonl")


def load():
    with open(RECORDS, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


def short(s: str, n: int) -> str:
    s = (s or "").replace("\n", " ")
    return s if len(s) <= n else s[: n - 1] + "…"


def main():
    ap = argparse.ArgumentParser(description="按厂商 / 产品 / CVE / 关键词检索 BiuPoC 归档")
    ap.add_argument("--vendor", help="厂商（子串匹配，如 apache / 用友）")
    ap.add_argument("--product", help="产品（子串匹配，如 weblogic / nginx）")
    ap.add_argument("--cve", help="CVE 编号（精确或前缀）")
    ap.add_argument("--year", help="归档年份，如 2025；也可用 unknown")
    ap.add_argument("--severity", help="危害等级：严重/高危/中危/低危")
    ap.add_argument("--keyword", help="在标题、类型、描述中做子串匹配")
    ap.add_argument("--poc-only", action="store_true", help="只看含公开 PoC 的条目")
    ap.add_argument("--limit", type=int, default=30, help="最多显示条数，默认 30；0 表示全部")
    ap.add_argument("--json", action="store_true", help="输出 JSON 行，便于管道处理")
    ap.add_argument("--list-vendors", action="store_true", help="列出厂商及条目数")
    ap.add_argument("--list-products", action="store_true", help="列出产品及条目数")
    args = ap.parse_args()

    recs = load()

    if args.list_vendors or args.list_products:
        from collections import Counter
        field = "vendor" if args.list_vendors else "product"
        counter = Counter(r[field] for r in recs if r.get(field))
        rows = counter.most_common(args.limit if args.limit else None)
        for name, n in rows:
            print(f"{n:>5}  {name}")
        print(f"\n共 {len(counter)} 个{'厂商' if args.list_vendors else '产品'}", file=sys.stderr)
        return 0

    hits = recs
    if args.vendor:
        q = args.vendor.lower()
        hits = [r for r in hits if q in (r.get("vendor") or "").lower()]
    if args.product:
        q = args.product.lower()
        hits = [r for r in hits if q in (r.get("product") or "").lower()]
    if args.cve:
        q = args.cve.upper()
        hits = [r for r in hits if q in (r.get("cve") or "").upper()]
    if args.year:
        hits = [r for r in hits if r.get("year") == args.year]
    if args.severity:
        hits = [r for r in hits if r.get("severity") == args.severity]
    if args.keyword:
        q = args.keyword.lower()

        def match(r):
            return q in " ".join(str(r.get(k) or "") for k in ("title", "type", "description", "product")).lower()

        hits = [r for r in hits if match(r)]
    if args.poc_only:
        hits = [r for r in hits if r.get("has_poc")]

    hits.sort(key=lambda r: (r.get("published") or "0000", r.get("id") or ""), reverse=True)

    if args.json:
        for r in hits[: args.limit or None]:
            print(json.dumps(r, ensure_ascii=False))
        return 0

    if not hits:
        print("没有匹配的条目。", file=sys.stderr)
        return 1

    print(f"命中 {len(hits)} 条" + (f"（显示前 {args.limit} 条）" if args.limit and len(hits) > args.limit else ""))
    print()
    print(f"{'日期':<11} {'等级':<5} {'CVE':<16} {'厂商':<12} {'产品':<16} PoC  文件")
    print("-" * 118)
    for r in hits[: args.limit or None]:
        print(
            f"{r.get('published') or '-':<11} {r.get('severity') or '-':<5} "
            f"{(r.get('cve') or '-'):<16} {short(r.get('vendor'), 12):<12} {short(r.get('product'), 16):<16} "
            f"{'✅' if r.get('has_poc') else '—':<4}{short(r.get('title'), 34)}"
        )
        print(f"{'':<11} └─ {r.get('file')}" + (f"  |  {r.get('poc_file')}" if r.get("has_poc") else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
