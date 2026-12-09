# BiuPoC 漏洞情报与 PoC 全量归档

对 [BiuPoC](https://poc.biu.life) 漏洞情报平台的全站镜像归档，抓取时间 **2026-12-09**。
每条记录都保存了漏洞元数据（CVE / 危害等级 / 漏洞类型 / 影响产品 / 收录日期 / 描述 / 参考链接）以及站点公开的原始 PoC 载荷。

> 全部内容版权归 [BiuPoC](https://poc.biu.life) 及原始来源（Nuclei Templates、ddpoc、Chaitin VulDB 等）所有。
> 本项目仅做可检索的离线备份与研究用途整理，**仅供安全研究、漏洞验证与授权测试使用**。

## 数据概览

| 指标 | 数量 |
| --- | --- |
| 漏洞条目 | **31932** |
| 含公开 PoC | **10952** |
| 覆盖 CVE 编号 | **7248** |
| 时间跨度 | 1999 – 2026（另有 477 条源站未标日期） |

### 按年份

| 年份 | 条目数 | 含 PoC |
| --- | --- | --- |
| [2026](vulns/2026/INDEX.md) | 2859 | 1463 |
| [2025](vulns/2025/INDEX.md) | 8615 | 5103 |
| [2024](vulns/2024/INDEX.md) | 7486 | 956 |
| [2023](vulns/2023/INDEX.md) | 3616 | 701 |
| [2022](vulns/2022/INDEX.md) | 2060 | 635 |
| [2021](vulns/2021/INDEX.md) | 3691 | 624 |
| [2020](vulns/2020/INDEX.md) | 652 | 373 |
| [2019](vulns/2019/INDEX.md) | 436 | 244 |
| [2018](vulns/2018/INDEX.md) | 455 | 234 |
| [2017](vulns/2017/INDEX.md) | 322 | 162 |
| [2016](vulns/2016/INDEX.md) | 196 | 73 |
| [2015](vulns/2015/INDEX.md) | 180 | 74 |
| [2014](vulns/2014/INDEX.md) | 136 | 56 |
| [2013](vulns/2013/INDEX.md) | 125 | 17 |
| [2012](vulns/2012/INDEX.md) | 109 | 29 |
| [2011](vulns/2011/INDEX.md) | 115 | 22 |
| [2010](vulns/2010/INDEX.md) | 181 | 119 |
| [2009](vulns/2009/INDEX.md) | 81 | 17 |
| [2008](vulns/2008/INDEX.md) | 43 | 18 |
| [2007](vulns/2007/INDEX.md) | 36 | 7 |
| [2006](vulns/2006/INDEX.md) | 13 | 5 |
| [2005](vulns/2005/INDEX.md) | 18 | 8 |
| [2004](vulns/2004/INDEX.md) | 9 | 7 |
| [2003](vulns/2003/INDEX.md) | 1 | 0 |
| [2002](vulns/2002/INDEX.md) | 8 | 1 |
| [2001](vulns/2001/INDEX.md) | 5 | 2 |
| [2000](vulns/2000/INDEX.md) | 4 | 2 |
| [1999](vulns/1999/INDEX.md) | 2 | 0 |
| [1900](vulns/1900/INDEX.md) | 1 | 0 |
| [unknown](vulns/unknown/INDEX.md) | 477 | 0 |

### 按危害等级

| 等级 | 数量 |
| --- | --- |
| 严重 | 4412 |
| 高危 | 19073 |
| 中危 | 7238 |
| 低危 | 1102 |

### PoC 载荷格式

| 语言/格式 | 数量 |
| --- | --- |
| `yaml` | 10126 |
| `http` | 826 |

### 高频漏洞类型 Top 15

| 类型 | 数量 |
| --- | --- |
| SQL注入 | 3865 |
| 远程命令执行 | 1229 |
| 文件上传 | 790 |
| 信息泄漏 | 765 |
| 弱口令 | 741 |
| 远程代码执行 | 736 |
| 文件读取 | 730 |
| 未授权访问 | 670 |
| 任意文件读取 | 629 |
| XSS | 590 |
| Injection | 558 |
| 认证绕过/未认证 | 547 |
| 任意文件上传 | 525 |
| Code-execution | 472 |
| 其他 | 381 |

### 高频影响产品 Top 15

| 产品 | 数量 |
| --- | --- |
| WordPress | 568 |
| 用友NC | 385 |
| 金和OA | 246 |
| PHP | 229 |
| Windows | 162 |
| 亿赛通电子文档安全管理系统 | 141 |
| 用友U8 Cloud | 141 |
| 通达OA | 140 |
| D-Link | 138 |
| Gin | 120 |
| 万户OA | 100 |
| SHOP++ | 98 |
| 用友U8+ | 96 |
| 泛微OA | 86 |
| Joomla | 85 |

## 目录结构

```
.
├── data/
│   ├── index.csv        # 全量扁平索引（可用 Excel / pandas 直接打开）
│   ├── vendors.csv      # 厂商维度统计
│   ├── products.csv     # 产品维度统计
│   ├── records.jsonl    # 全量结构化记录（一行一个 JSON）
│   ├── missing.txt      # 源站返回 404 的失效链接（未入库）
│   └── stats.json       # 统计信息
├── vulns/
│   ├── <年份>/
│   │   ├── INDEX.md     # 该年份索引表
│   │   └── <漏洞>.md    # 单条漏洞详情（含内嵌 PoC）
├── vendors/
│   ├── README.md        # 厂商总览（条目数 ≥ 3 的厂商）
│   └── <厂商>.md         # 该厂商全部漏洞
├── pocs/
│   └── <年份>/
│       └── <漏洞>.yaml|.http|...   # 可直接使用的独立 PoC 载荷
├── CHANGELOG.md        # 归档变动记录
├── local/
│   └── records.jsonl   # 本地手工补录（重跑 parse.py 不会被覆盖）
├── urls.txt             # 抓取清单（源站 sitemap 全量 URL）
└── scripts/
    ├── crawl.py         # 站点抓取（可断点续爬）
    └── parse.py         # HTML → Markdown / YAML / JSONL
```

同一条漏洞在 `vulns/` 与 `pocs/` 下使用同名文件，两者一一对应。

## 快速使用

按 CVE 查找：

```bash
grep -ri "CVE-2024-3400" data/index.csv
ls vulns/2024/ | grep CVE-2024-3400
```

按产品 / 关键词检索：

```bash
rg -i "weblogic" data/index.csv
rg -l "未授权访问" vulns/
```

只取带 PoC 的条目：

```bash
awk -F',' 'NR>1 && $8=="Public"' data/index.csv | head
```

Nuclei 模板直接跑（模板中的 `{Hostname}` 为 nuclei 变量）：

```bash
nuclei -t pocs/2024/ -u https://target.example.com -stats
```

Python 载入全量结构化数据：

```python
import json
recs = [json.loads(l) for l in open("data/records.jsonl", encoding="utf-8")]
high = [r for r in recs if r["severity"] in ("高危", "严重") and r["poc_code"]]
```

## 按厂商检索

同一厂商的记录可能分散在 `用友NC`、`用友U8 Cloud`、`用友GRP-U8` 等不同产品名下，归档时统一归一化到 `vendor` 字段（当前 **18461** 条记录可归到 **2466** 个厂商）。

**方式一：命令行（推荐）**

```bash
python3 scripts/search.py --vendor 用友                    # 厂商子串匹配
python3 scripts/search.py --vendor apache --poc-only       # 只看带 PoC 的
python3 scripts/search.py --vendor microsoft --year 2025 --severity 高危
python3 scripts/search.py --product weblogic               # 按产品
python3 scripts/search.py --list-vendors --limit 30        # 厂商排行
python3 scripts/search.py --cve CVE-2021-44228 --json      # 机器可读
```

**方式二：直接浏览**

- [`vendors/README.md`](vendors/README.md)：厂商总览表（条目数 ≥ 3 的 696 个厂商，按数量排序）
- `vendors/<厂商>.md`：该厂商全部漏洞的表格，直接链到详情与 PoC

**方式三：表格过滤**

`data/vendors.csv`（厂商 → 条目数 / PoC 数 / CVE 数）与 `data/index.csv` 的 `vendor` 列，可用 Excel 透视表或 pandas 过滤。

```python
import pandas as pd
df = pd.read_csv("data/index.csv")
df[df.vendor == "用友"].sort_values("published", ascending=False).head()
```

### vendor 字段的来源

| `vendor_source` | 含义 | 数量 |
| --- | --- | --- |
| `inferred.alias` | 别名表推断 | 9183 |
| `poc.metadata.vendor` | PoC metadata.vendor（直接读取） | 5178 |
| `inferred.product-map` | 产品 → 厂商映射推断 | 4032 |
| `poc.cpe` | PoC CPE（直接读取） | 67 |
| `local` | local | 1 |

- `poc.metadata.vendor` / `poc.cpe`：PoC 载荷自带，最可信。
- `inferred.product-map`：由「产品 → 厂商」一对一映射推断，映射表仅由前两类记录构成。
- `inferred.alias`：来自可编辑的别名表 [`scripts/vendor_aliases.json`](scripts/vendor_aliases.json)，覆盖常见厂商（用友/泛微/致远/金和/蓝凌/海康/大华…）。
- 源站对大多数中文产品不提供厂商字段，别名表是主要来源；别名表可自行扩充后重跑 `parse.py`。
- 仍识别不到的记录（约 13471 条）请用 `--product` 或 `--keyword` 检索。

## 单条记录格式

`vulns/<年份>/<文件名>.md` 的 front matter 字段：

| 字段 | 说明 |
| --- | --- |
| `title` | 漏洞标题 |
| `cve` | CVE 编号（无则为空） |
| `severity` | 危害等级：严重 / 高危 / 中危 / 低危 |
| `type` | 漏洞类型，如 任意文件上传、SQL 注入、未授权访问 |
| `vendor` | 归一化厂商名（见「按厂商检索」） |
| `product` | 影响产品 |
| `published` | 站点收录日期 |
| `poc` | PoC 状态：`Public` / `Not yet public` |
| `language` | PoC 载荷语言：`yaml`(nuclei) / `http` 等 |
| `source` | PoC 原始出处 URL |
| `biupoc_url` | BiuPoC 原始页面 |
| `references` | 参考链接列表 |

## 数据完整性说明

- 抓取范围：站点 `sitemap-vulns.xml` 全部分页 + 各年度 RSS，合计 31932 条唯一记录。
- 原始页面已缓存为 HTML 后离线解析，解析器对 `PoC` 占位页（`None yet. Search at …`）做了剔除，`poc` 状态与是否存在载荷文件严格一致。
- 标记为 `Not yet public` 的条目在源站同样没有公开载荷，本项目不补写、不臆造 PoC。
- 少数条目在源站没有发布日期，归档到 `vulns/unknown/`。
- 源站 sitemap 中已失效（HTTP 404）的页面记录在 `data/missing.txt`，本归档不含这些条目。

## 更新

```bash
python3 scripts/crawl.py   # 断点续爬，已缓存的页面自动跳过
python3 scripts/parse.py   # 重新生成 vulns/、pocs/、data/
```

## 免责声明

本项目内容均来自公开互联网，仅用于**安全研究、漏洞报告核验与已授权的渗透测试**。
禁止将其中任何技术用于未授权访问、破坏计算机信息系统或任何违法用途。
使用者应自行遵守当地法律法规及目标系统授权范围，因使用本项目内容产生的一切后果由使用者自行承担。
