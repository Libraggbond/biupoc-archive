#!/usr/bin/env python3
"""Parse the raw BiuPoC HTML cache into structured records + repo files.

Produces:
  data/records.jsonl   one JSON object per vulnerability
  data/index.csv       flat index for quick filtering
  vulns/<year>/*.md    human-readable record with embedded PoC
  pocs/<year>/*.<ext>  runnable PoC payload when the site published one
"""
import csv
import glob
import html
import json
import os
import re
import sys
import unicodedata
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, os.environ.get("CACHE_DIR", "cache"))
TAG_RE = re.compile(r"(?s)<[^>]+>")
WS_RE = re.compile(r"[ \t]+")
TITLE_PREFIX_RE = re.compile(r"^CVE-\d{4}-\d{4,7}\s*[:：-]\s*", re.I)
CVE_RE = re.compile(r"CVE-\d{4}-\d{4,7}", re.I)
TRAP_FOOTER_RE = re.compile(r"(?m)^\s*#\s*Visit https://trap\.biu\.life/.*$")
PLACEHOLDER_RE = re.compile(r"^None yet\. Search at", re.I)
SEVERITY_MAP = {
    "critical": "严重",
    "high": "高危",
    "medium": "中危",
    "low": "低危",
    "info": "信息",
}
LANG_EXT = {
    "yaml": "yaml",
    "yml": "yaml",
    "http": "http",
    "python": "py",
    "py": "py",
    "bash": "sh",
    "sh": "sh",
    "shell": "sh",
    "sql": "sql",
    "php": "php",
    "java": "java",
    "javascript": "js",
    "js": "js",
    "go": "go",
    "ruby": "rb",
    "c": "c",
    "xml": "xml",
    "json": "json",
    "text": "txt",
    "txt": "txt",
}
SEVERITY_ORDER = ["严重", "高危", "中危", "低危", "信息", "critical", "high", "medium", "low", "info"]


def text_of(fragment: str) -> str:
    fragment = re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>", "", fragment)
    fragment = re.sub(r"(?i)<br\s*/?>", "\n", fragment)
    fragment = TAG_RE.sub("", fragment)
    fragment = html.unescape(fragment)
    lines = [WS_RE.sub(" ", ln).strip() for ln in fragment.split("\n")]
    out, blank = [], False
    for ln in lines:
        if ln:
            out.append(ln)
            blank = False
        elif not blank:
            out.append("")
            blank = True
    return "\n".join(out).strip()


def cpe_vendor(classification) -> str:
    """Vendor component of a CPE 2.3 string, e.g. cpe:2.3:a:f5:nginx:* -> f5."""
    if not isinstance(classification, dict):
        return ""
    cpes = classification.get("cpe")
    if isinstance(cpes, str):
        cpes = [cpes]
    if not isinstance(cpes, list):
        return ""
    for cpe in cpes:
        if not isinstance(cpe, str):
            continue
        parts = cpe.split(":")
        if len(parts) > 3 and parts[3] and parts[3] not in ("*", "-"):
            return parts[3].replace("\\", "")
    return ""


def clean_url(u: str) -> str:
    u = (u or "").strip()
    if " " in u:
        u = u.split(" ", 1)[0]
    return u


def slugify(s: str) -> str:
    s = unicodedata.normalize("NFC", s or "")
    s = s.lower()
    s = re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "-", s)
    s = re.sub(r"-{2,}", "-", s).strip("-")
    return s[:90].strip("-")


def parse_page(path: str) -> dict | None:
    raw = open(path, encoding="utf-8", errors="replace").read()
    body = re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>", "", raw)
    token = os.path.basename(path)[:-5]

    m = re.search(r"(?s)<h1>(.*?)</h1>", body)
    if not m:
        return None
    title = text_of(m.group(1))

    rec = {
        "token": token,
        "url": f"https://poc.biu.life/ti/{token}",
        "title": title,
        "cve": "",
        "severity": "",
        "type": "",
        "vendor": "",
        "vendor_source": "",
        "product": "",
        "product_url": "",
        "published": "",
        "poc_state": "",
        "description": "",
        "poc_language": "",
        "poc_code": "",
        "source": "",
        "references": [],
    }

    # header meta: product link + date
    for a in re.finditer(r'<a href="(/ti/product/[^"]+)"[^>]*>(.*?)</a>', body, re.S):
        if not rec["product"]:
            rec["product"] = text_of(a.group(2))
            rec["product_url"] = "https://poc.biu.life" + a.group(1)

    # Details table
    dl = re.search(r'(?s)<dl class="vuln-facts">(.*?)</dl>', body)
    if dl:
        for div in re.finditer(r"(?s)<div>(.*?)</div>", dl.group(1)):
            dt = re.search(r"(?s)<dt>(.*?)</dt>", div.group(1))
            dd = re.search(r"(?s)<dd>(.*?)</dd>", div.group(1))
            if not (dt and dd):
                continue
            key = text_of(dt.group(1)).lower()
            val = text_of(dd.group(1))
            if key == "cve":
                rec["cve"] = CVE_RE.search(val).group(0).upper() if CVE_RE.search(val) else val
            elif key == "severity":
                rec["severity"] = val
            elif key in ("type", "类型"):
                rec["type"] = val
            elif key in ("affected", "影响"):
                if not rec["product"]:
                    rec["product"] = val
            elif key == "published":
                rec["published"] = val
            elif key == "poc":
                rec["poc_state"] = val
            elif key:  # keep unknown facts visible
                rec.setdefault("extra_facts", {})[text_of(dt.group(1))] = val

    if not rec["cve"]:
        m = CVE_RE.search(title)
        if m:
            rec["cve"] = m.group(0).upper()

    m = re.search(r'(?s)<div class="summary">(.*?)</div>\s*</article>', body)
    if m:
        rec["description"] = text_of(m.group(1))

    m = re.search(r'(?s)<code class="poc-code language-([a-z0-9]+)">(.*?)</code>', body)
    if m:
        lang = m.group(1)
        code = html.unescape(TAG_RE.sub("", m.group(2))).strip("\n")
        if PLACEHOLDER_RE.match(code.strip()):
            rec["poc_code"] = ""
        else:
            rec["poc_language"] = lang
            # The site appends a marketing footer comment to every payload.
            rec["poc_code"] = TRAP_FOOTER_RE.sub("", code).strip("\n").rstrip()

    m = re.search(r'(?s)<div class="tip">\s*Source:\s*<a href="([^"]+)"', body)
    if m:
        rec["source"] = clean_url(html.unescape(m.group(1)))

    refs = []
    ul = re.search(r'(?s)<ul class="vuln-refs">(.*?)</ul>', body)
    if ul:
        for a in re.finditer(r'<a href="([^"]+)"', ul.group(1)):
            u = clean_url(html.unescape(a.group(1)))
            if u not in refs:
                refs.append(u)
    rec["references"] = refs

    # The site occasionally leaks anchor text into href, e.g.
    # "https://gobysec.net/updates# Some Title (CVE-...)".
    if rec["poc_code"] and rec["poc_language"] == "yaml":
        try:
            data = yaml.safe_load(rec["poc_code"]) or {}
        except Exception:  # noqa: BLE001
            data = {}
        info = data.get("info") or {}
        desc = info.get("description")
        if isinstance(desc, str) and desc.strip() and (
            not rec["description"] or rec["description"].lower() in ("no description available.", "无描述")
        ):
            rec["description"] = desc.strip()
        if not rec["severity"]:
            rec["severity"] = SEVERITY_MAP.get(str(info.get("severity", "")).lower(), "")

        meta = info.get("metadata") if isinstance(info.get("metadata"), dict) else {}
        vendor = str(meta.get("vendor") or "").strip()
        source = "poc.metadata.vendor" if vendor else ""
        if not vendor:
            vendor = cpe_vendor(info.get("classification"))
            source = "poc.cpe" if vendor else ""
        if vendor:
            rec["vendor"] = vendor.lower()
            rec["vendor_source"] = source
        if not rec["product"]:
            product = str(meta.get("product") or "").strip()
            if product:
                rec["product"] = product

    return rec


def merge_local_records(records: list) -> list:
    """Append hand-authored records from local/records.jsonl.

    Local records are never regenerated from the cache, so a re-parse keeps
    hand-written analysis intact.
    """
    path = os.path.join(ROOT, "local", "records.jsonl")
    if not os.path.exists(path):
        return records
    seen = {r["token"] for r in records}
    seen_ids = {r["id"] for r in records}
    added = 0
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            rec = json.loads(line)
            if rec["token"] in seen or rec["id"] in seen_ids:
                continue
            rec["source_local"] = True
            rec.setdefault("year", year_of(rec))
            rec.setdefault("file", f"vulns/{rec['year']}/{rec['id']}.md")
            records.append(rec)
            seen.add(rec["token"])
            seen_ids.add(rec["id"])
            added += 1
    print(f"local records merged: {added}")
    return records


def infer_vendors(records: list) -> None:
    """Fill missing vendors from an unambiguous product->vendor map.

    The map is derived only from records whose PoC metadata states both fields,
    and only products that map to exactly one vendor are used.
    """
    pairs = {}
    for r in records:
        if r["vendor"] and r["product"]:
            pairs.setdefault(r["product"].lower(), set()).add(r["vendor"])
    uniq = {p: next(iter(v)) for p, v in pairs.items() if len(v) == 1}
    filled = 0
    for r in records:
        if not r["vendor"] and r["product"]:
            v = uniq.get(r["product"].lower())
            if v:
                r["vendor"] = v
                r["vendor_source"] = "inferred.product-map"
                filled += 1
    print(f"vendor inferred from product map: {filled}")

    # 2) curated alias table for vendors whose PoCs carry no metadata at all
    alias_path = os.path.join(ROOT, "scripts", "vendor_aliases.json")
    alias_filled = 0
    if os.path.exists(alias_path):
        with open(alias_path, encoding="utf-8") as fh:
            table = json.load(fh)
        rules = []
        for vendor, aliases in table.items():
            if vendor.startswith("_"):
                continue
            for alias in aliases:
                alias = alias.lower()
                if re.fullmatch(r"[\x20-\x7e]+", alias):
                    pat = re.compile(r"(?<![a-z0-9])" + re.escape(alias) + r"(?![a-z0-9])")
                    rules.append((len(alias), lambda hay, p=pat: p.search(hay) is not None, vendor))
                else:
                    rules.append((len(alias), lambda hay, a=alias: a in hay, vendor))
        rules.sort(key=lambda r: -r[0])
        for r in records:
            if r["vendor"]:
                continue
            hay = f"{r['title']} {r['product']}".lower()
            for _, match, vendor in rules:
                if match(hay):
                    r["vendor"] = vendor.lower()
                    r["vendor_source"] = "inferred.alias"
                    alias_filled += 1
                    break
        print(f"vendor inferred from alias table: {alias_filled}")

        # 3) collapse English / pinyin vendor names onto their canonical form
        canon = {k.lower(): v for k, v in (table.get("_canonical") or {}).items()}
        merged = 0
        for r in records:
            target = canon.get((r["vendor"] or "").lower())
            if target and r["vendor"] != target:
                r["vendor"] = target
                merged += 1
        print(f"vendor names canonicalised: {merged}")


def year_of(rec: dict) -> str:
    if rec["cve"]:
        return rec["cve"].split("-")[1]
    if re.match(r"^\d{4}", rec["published"]):
        return rec["published"][:4]
    return "unknown"


def base_name(rec: dict) -> str:
    t = TITLE_PREFIX_RE.sub("", rec["title"])
    slug = slugify(t)
    if rec["cve"]:
        return f"{rec['cve']}_{slug}" if slug else rec["cve"]
    if len(slug) < 4:
        slug = f"poc-{rec['token'][:10].lower()}"
    return f"{year_of(rec)}_{slug}" if not slug.startswith(year_of(rec)) else slug


MD_TMPL = """{frontmatter}# {title}

> 数据来源：[BiuPoC]({url}) ｜ 归档时间：{archived}
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

{facts}

## 描述

{description}

{poc_section}
## 参考链接

{ref_links}
"""


def build_md(rec: dict, archived: str) -> str:
    facts = []
    if rec["cve"]:
        facts.append(f"- **CVE**：[{rec['cve']}](https://nvd.nist.gov/vuln/detail/{rec['cve']})")
    if rec["severity"]:
        facts.append(f"- **危害等级**：{rec['severity']}")
    if rec["type"]:
        facts.append(f"- **漏洞类型**：{rec['type']}")
    if rec["product"]:
        facts.append(f"- **影响产品**：{rec['product']}")
    if rec["published"]:
        facts.append(f"- **收录日期**：{rec['published']}")
    facts.append(f"- **PoC 状态**：{rec['poc_state'] or '未知'}")
    if rec.get("extra_facts"):
        for k, v in rec["extra_facts"].items():
            facts.append(f"- **{k}**：{v}")

    if rec["poc_code"]:
        lang = rec["poc_language"] or ""
        poc_section = (
            f"## PoC\n\n```{lang}\n{rec['poc_code']}\n```\n\n"
            f"独立文件：[`pocs/{year_of(rec)}/{base_name(rec)}.{LANG_EXT.get(rec['poc_language'], 'txt')}`]"
            f"(../../pocs/{year_of(rec)}/{base_name(rec)}.{LANG_EXT.get(rec['poc_language'], 'txt')})\n\n"
        )
    else:
        poc_section = "## PoC\n\n> 该条目在 BiuPoC 上暂无公开 PoC。\n\n"

    refs = rec["references"]
    ref_links = "\n".join(f"- {u}" for u in refs) if refs else "- 无"
    if rec["source"] and rec["source"] not in refs:
        ref_links = f"- 来源：{rec['source']}\n" + ref_links

    front = {
        "title": rec["title"],
        "cve": rec["cve"],
        "severity": rec["severity"],
        "type": rec["type"],
        "vendor": rec["vendor"],
        "product": rec["product"],
        "published": rec["published"],
        "poc": rec["poc_state"],
        "language": rec["poc_language"],
        "source": rec["source"],
        "biupoc_url": rec["url"],
        "references": refs,
    }
    for k, v in list(front.items()):
        if v in ("", [], None):
            front[k] = "" if k != "references" else []
    frontmatter = "---\n" + yaml.safe_dump(
        front, allow_unicode=True, sort_keys=False, default_flow_style=False, width=1000
    ) + "---\n\n"

    return MD_TMPL.format(
        frontmatter=frontmatter,
        title=rec["title"],
        url=rec["url"],
        archived=archived,
        facts="\n".join(facts),
        description=rec["description"] or "（无描述）",
        poc_section=poc_section,
        ref_links=ref_links,
    )


def main():
    archived = os.environ.get("ARCHIVE_DATE", "2026-12-09")
    files = sorted(glob.glob(os.path.join(CACHE, "*.html")))
    print(f"parsing {len(files)} cached pages")
    records, seen, dup = [], {}, 0
    for path in files:
        try:
            rec = parse_page(path)
        except Exception as exc:  # noqa: BLE001
            print("PARSE-FAIL", path, exc, file=sys.stderr)
            continue
        if not rec or not rec["title"]:
            continue
        name = base_name(rec)
        if name in seen:
            dup += 1
            name = f"{name}-{rec['token'][:6].lower()}"
        seen[name] = True
        rec["id"] = name
        rec["year"] = year_of(rec)
        rec["file"] = f"vulns/{rec['year']}/{name}.md"
        records.append(rec)

    records = merge_local_records(records)
    infer_vendors(records)
    records.sort(key=lambda r: (r["year"], r["id"]))
    print(f"parsed {len(records)} records ({dup} name collisions)")

    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    with open(os.path.join(ROOT, "data", "records.jsonl"), "w", encoding="utf-8") as fh:
        for r in records:
            # Payload bytes live in pocs/; the index keeps a path instead of a copy.
            lean = {k: v for k, v in r.items() if k != "poc_code"}
            lean["has_poc"] = bool(r.get("poc_code") or r.get("has_poc"))
            lean["poc_file"] = (
                r.get("poc_file")
                or f"pocs/{r['year']}/{r['id']}.{LANG_EXT.get(r['poc_language'], 'txt')}"
                if lean["has_poc"] else ""
            )
            fh.write(json.dumps(lean, ensure_ascii=False) + "\n")

    cols = ["id", "year", "cve", "severity", "type", "vendor", "product", "published", "poc_state",
            "poc_language", "title", "source", "url", "file"]
    with open(os.path.join(ROOT, "data", "index.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for r in records:
            w.writerow([r.get(c, "") for c in cols])

    made_poc = 0
    for r in records:
        if r.get("source_local"):
            continue  # hand-authored record: keep its markdown and payload as-is
        d = os.path.join(ROOT, "vulns", r["year"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(ROOT, r["file"]), "w", encoding="utf-8") as fh:
            fh.write(build_md(r, archived))
        if r["poc_code"]:
            ext = LANG_EXT.get(r["poc_language"], "txt")
            pd = os.path.join(ROOT, "pocs", r["year"])
            os.makedirs(pd, exist_ok=True)
            with open(os.path.join(pd, f"{r['id']}.{ext}"), "w", encoding="utf-8") as fh:
                fh.write(r["poc_code"] + "\n")
            made_poc += 1
    print(f"wrote {len(records)} markdown records and {made_poc} standalone PoC files")


if __name__ == "__main__":
    main()
