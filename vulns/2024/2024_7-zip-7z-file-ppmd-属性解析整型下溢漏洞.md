---
title: 7-Zip 7Z File PPMd 属性解析整型下溢漏洞
cve: ''
severity: 高危
type: Overflow
vendor: ''
product: 7-Zip
published: '2024-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Wo4m8W8F26pvYNO79mv7GlvlBzXIFp-YYOxsz_1knTWqFWHVhlxOeesAs6zfnkoYELZWIJ2YA8EeeE8PELIRbvMkPj_WmtmMpdDAfg
references:
- https://avd.aliyun.com/detail?id=AVD-2023-31102
- https://www.sentinelone.com/vulnerability-database/cve-2023-31102/
- https://ds-security.com/post/integer-overflow-in-7-zip-cve-2023-31102/
- https://www.twingate.com/blog/tips/cve-2023-31102
- https://rules.evebox.org/rule/et/open/2065690
- https://vulnerability.circl.lu/search?vendor=7-Zip
- https://en.wikipedia.org/wiki/7-Zip
- https://securitylab.github.com/advisories/GHSL-2026-115_GHSL-2026-122_7-zip/
- https://www.tenable.com/plugins/nessus/209231
- https://landave.io/2018/01/7-zip-multiple-memory-corruptions-via-rar-and-zip/
---

# 7-Zip 7Z File PPMd 属性解析整型下溢漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Wo4m8W8F26pvYNO79mv7GlvlBzXIFp-YYOxsz_1knTWqFWHVhlxOeesAs6zfnkoYELZWIJ2YA8EeeE8PELIRbvMkPj_WmtmMpdDAfg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Overflow
- **影响产品**：7-Zip
- **收录日期**：2024-03-21
- **PoC 状态**：Not yet public

## 描述

7-zip存在整型下溢漏洞，该漏洞是由于解析7Z文件时缺少正确的输入验证造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2023-31102
- https://www.sentinelone.com/vulnerability-database/cve-2023-31102/
- https://ds-security.com/post/integer-overflow-in-7-zip-cve-2023-31102/
- https://www.twingate.com/blog/tips/cve-2023-31102
- https://rules.evebox.org/rule/et/open/2065690
- https://vulnerability.circl.lu/search?vendor=7-Zip
- https://en.wikipedia.org/wiki/7-Zip
- https://securitylab.github.com/advisories/GHSL-2026-115_GHSL-2026-122_7-zip/
- https://www.tenable.com/plugins/nessus/209231
- https://landave.io/2018/01/7-zip-multiple-memory-corruptions-via-rar-and-zip/
