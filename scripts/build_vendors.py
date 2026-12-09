#!/usr/bin/env python3
"""Build vendor and product indexes from data/records.jsonl."""
import collections
import csv
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def slug(s: str) -> str:
    s = s.lower().strip()
    s = re.sub(r"[^0-9a-z\u4e00-\u9fff._-]+", "-", s)
    s = re.sub(r"-{2,}", "-", s).strip("-.")
    return s or "unknown"


def md(s: str) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def main():
    recs = [json.loads(l) for l in open(os.path.join(ROOT, "data", "records.jsonl"), encoding="utf-8")]
    vendor_dir = os.path.join(ROOT, "vendors")
    os.makedirs(vendor_dir, exist_ok=True)

    by_vendor = collections.defaultdict(list)
    for r in recs:
        if r["vendor"]:
            by_vendor[r["vendor"]].append(r)

    by_product = collections.defaultdict(list)
    for r in recs:
        if r["product"]:
            by_product[r["product"].lower()].append(r)

    # vendor pages
    used, name_of = {}, {}
    for vendor, rows in sorted(by_vendor.items()):
        name = slug(vendor)
        if name in used and used[name] != vendor:
            name = f"{name}-{len(used):x}"  # deterministic collision suffix
        used[name] = vendor
        name_of[vendor] = name
        rows.sort(key=lambda r: (r["published"] or "0000", r["title"]))
        cves = {r["cve"] for r in rows if r["cve"]}
        cvss = sorted({r["year"] for r in rows if r["year"].isdigit()})
        lines = [
            f"# 厂商：{vendor}",
            "",
            f"共 **{len(rows)}** 条漏洞，其中 **{sum(1 for r in rows if r.get('has_poc'))}** 条含公开 PoC，"
            f"覆盖 **{len(cves)}** 个 CVE，年份 {cvss[0]}–{cvss[-1]}。"
            if cvss else
            f"共 **{len(rows)}** 条漏洞，其中 **{sum(1 for r in rows if r.get('has_poc'))}** 条含公开 PoC。",
            "",
            "[← 返回厂商总览](README.md)",
            "",
            "| 收录日期 | CVE | 标题 | 等级 | 产品 | PoC |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
        for r in rows:
            link = f"[{md(r['title'])}](../{r['file']})"
            lines.append(
                f"| {r['published'] or '-'} | {r['cve'] or '-'} | {link} | {r['severity'] or '-'} | "
                f"{md(r['product']) or '-'} | {'✅' if r.get('has_poc') else '—'} |"
            )
        lines.append("")
        with open(os.path.join(vendor_dir, f"{name}.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))

    # vendors.csv
    with open(os.path.join(ROOT, "data", "vendors.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["vendor", "entries", "with_poc", "cve_count", "years", "index"])
        for vendor, rows in sorted(by_vendor.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            years = sorted({r["year"] for r in rows if r["year"].isdigit()})
            w.writerow([
                vendor, len(rows), sum(1 for r in rows if r.get("has_poc")),
                len({r["cve"] for r in rows if r["cve"]}),
                f"{years[0]}-{years[-1]}" if years else "",
                f"vendors/{name_of[vendor]}.md",
            ])

    # products.csv
    with open(os.path.join(ROOT, "data", "products.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["product", "entries", "with_poc", "vendors"])
        for product, rows in sorted(by_product.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            vendors = sorted({r["vendor"] for r in rows if r["vendor"]})
            w.writerow([product, len(rows), sum(1 for r in rows if r.get("has_poc")), "|".join(vendors)])

    # vendor overview page
    order = sorted(by_vendor.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    multi = [kv for kv in order if len(kv[1]) >= 3]
    lines = [
        "# 厂商索引",
        "",
        f"按 PoC 元数据（`metadata.vendor` / CVE CPE）标准化后的厂商维度检索，共 **{len(order)}** 个厂商、"
        f"**{sum(len(v) for v in by_vendor.values())}** 条漏洞。",
        "",
        "厂商信息来自两条渠道：一是 PoC 载荷自带的 `metadata.vendor` 或 CPE，二是由「产品 → 厂商」无歧义映射推断"
        "（记录里的 `vendor_source` 字段标明来源）。没有厂商信息的条目仍可按 `product` 字段检索。",
        "",
        f"下表列出条目数 ≥ 3 的 {len(multi)} 个厂商，完整清单见 "
        "[`data/vendors.csv`](../data/vendors.csv)。",
        "",
        "| 厂商 | 条目 | 含 PoC | CVE 数 |",
        "| --- | --- | --- | --- |",
    ]
    for vendor, rows in multi:
        lines.append(
            f"| [{vendor}]({slug(vendor)}.md) | {len(rows)} | {sum(1 for r in rows if r.get('has_poc'))} | "
            f"{len({r['cve'] for r in rows if r['cve']})} |"
        )
    lines.append("")
    with open(os.path.join(vendor_dir, "README.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

    print(f"vendors: {len(by_vendor)}({len(multi)} with >=3) products: {len(by_product)}")


if __name__ == "__main__":
    main()
