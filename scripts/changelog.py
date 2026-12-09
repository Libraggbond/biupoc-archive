#!/usr/bin/env python3
"""Prepend a dated entry to CHANGELOG.md from /tmp/diff_summary.json."""
import json
import os
import sys
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUMMARY = "/tmp/diff_summary.json"


def main():
    if not os.path.exists(SUMMARY):
        print("no diff summary, skipping changelog", file=sys.stderr)
        return 1
    d = json.load(open(SUMMARY, encoding="utf-8"))
    stats = json.load(open(os.path.join(ROOT, "data", "stats.json"), encoding="utf-8"))
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    entry = [
        f"## {stamp} 增量同步",
        "",
        f"- 条目总数：{d['old']} → **{d['new']}**（新增 {len(d['added'])}，移除 {len(d['removed'])}）",
        f"- 新发布 PoC：**{len(d['gained_poc'])}** 条",
        f"- PoC 下架：{len(d['lost_poc'])} 条",
        f"- 字段变更：{len(d['changed'])} 条",
        "",
        f"当前快照：{stats['total']} 条漏洞，{stats['with_poc']} 条含公开 PoC，"
        f"{stats['unique_cve']} 个 CVE，{stats['vendor_count']} 个厂商。",
        "",
    ]

    path = os.path.join(ROOT, "CHANGELOG.md")
    header = "# 更新日志\n\n本文件记录每次对源站的增量同步结果，由 `scripts/changelog.py` 自动生成。\n\n"
    body = ""
    if os.path.exists(path):
        old = open(path, encoding="utf-8").read()
        body = old.split("\n\n", 2)[2] if old.startswith("# 更新日志") and old.count("\n\n") >= 2 else old
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(header + "\n".join(entry) + "\n" + body)
    print(f"changelog updated: +{len(d['added'])} records, +{len(d['gained_poc'])} PoC")
    return 0


if __name__ == "__main__":
    sys.exit(main())
