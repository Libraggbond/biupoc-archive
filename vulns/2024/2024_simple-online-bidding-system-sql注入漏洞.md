---
title: Simple Online Bidding System SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Simple Online Bidding System
published: '2024-08-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/a0_vLq-WRSXE70RrP2YXkQL00GNbaV_e4BaL-xPS9z7wIwljLHpRsNV8w9ww2t91pamLBtam7AGUF0A7R1N2qewaYykF
references:
- https://www.sentinelone.com/vulnerability-database/cve-2024-4932/
- https://github.com/rockersiyuan/CVE/blob/main/SourceCodester%20Simple%20Online%20Bidding%20System%20Sql%20Inject-1.md
- https://github.com/rockersiyuan/CVE/blob/main/SourceCodester%20Simple%20Online%20Bidding%20System%20Sql%20Inject-3.md
- https://github.com/Wsstiger/cve/blob/main/Sourcecoster_sql3.md
- https://github.com/Wsstiger/cve/blob/main/Sourcecoster_sql.md
- https://github.com/xyj123a/cve/blob/main/sql.md
- https://github.com/Hefei-Coffee/cve/blob/main/sql8.md
- https://github.com/yethu123/vulns-finding/blob/main/Simple%20Online%20Bidding%20System.md
- https://medium.com/@cvehub/cve-2025-10802-sql-injection-vulnerability-plagues-online-bidding-system-99d1f3863887
- https://vuldb.com/?id=264468
---

# Simple Online Bidding System SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a0_vLq-WRSXE70RrP2YXkQL00GNbaV_e4BaL-xPS9z7wIwljLHpRsNV8w9ww2t91pamLBtam7AGUF0A7R1N2qewaYykF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Simple Online Bidding System
- **收录日期**：2024-08-17
- **PoC 状态**：Not yet public

## 描述

Simple Online Bidding System是oretnom23个人开发者的一个在线投标系统。 Simple Online Bidding System 1.0版本存在SQL注入漏洞，该漏洞源于对参数username的错误操作会导致sql注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2024-4932/
- https://github.com/rockersiyuan/CVE/blob/main/SourceCodester%20Simple%20Online%20Bidding%20System%20Sql%20Inject-1.md
- https://github.com/rockersiyuan/CVE/blob/main/SourceCodester%20Simple%20Online%20Bidding%20System%20Sql%20Inject-3.md
- https://github.com/Wsstiger/cve/blob/main/Sourcecoster_sql3.md
- https://github.com/Wsstiger/cve/blob/main/Sourcecoster_sql.md
- https://github.com/xyj123a/cve/blob/main/sql.md
- https://github.com/Hefei-Coffee/cve/blob/main/sql8.md
- https://github.com/yethu123/vulns-finding/blob/main/Simple%20Online%20Bidding%20System.md
- https://medium.com/@cvehub/cve-2025-10802-sql-injection-vulnerability-plagues-online-bidding-system-99d1f3863887
- https://vuldb.com/?id=264468
