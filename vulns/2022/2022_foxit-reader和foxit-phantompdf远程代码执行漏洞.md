---
title: Foxit Reader和Foxit PhantomPDF远程代码执行漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: Reader
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z3GlFh0M9W48CVi0fAkTUgTdMo9vOTq76OU92XVp1IpK0FLZUKy6GNvHaL8qAjr3YJxHmqU_aOVZJo8VGcz1-93alP4sFGKQ3_lFq2Zk
references:
- https://www.foxit.com/support/security-bulletins.html
- https://zeropath.com/blog/cve-2025-9328-foxit-pdf-reader-prc-oob-read
- https://www.sentinelone.com/vulnerability-database/cve-2022-28672/
- https://nvd.nist.gov/vuln/detail/cve-2024-30337
- https://sec-consult.com/vulnerability-lab/advisory/outdated-javascript-engine-leads-to-rce-in-foxit-pdf-reader/
- https://www.sentinelone.com/vulnerability-database/cve-2023-27363/
- https://nvd.nist.gov/vuln/detail/CVE-2025-32451
- https://research.checkpoint.com/2024/foxit-pdf-flawed-design-exploitation/
- https://jyjs.jlenu.edu.cn/info/1561/1321.htm
- https://www.tarlogic.com/blog/cve-2023-27363-foxit-reader/
- https://www.secrss.com/articles/50310
- https://github.com/advisories/GHSA-jc7q-6mv9-5q77
---

# Foxit Reader和Foxit PhantomPDF远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z3GlFh0M9W48CVi0fAkTUgTdMo9vOTq76OU92XVp1IpK0FLZUKy6GNvHaL8qAjr3YJxHmqU_aOVZJo8VGcz1-93alP4sFGKQ3_lFq2Zk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Reader
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Foxit Reader一款PDF文档阅读器。Foxit PhantomPDF是一个商业版。当使用Foxit Reader或者Foxit PhantomPDF打开精心构造的PDF文件时存在安全漏洞，攻击者可以利用该漏洞远程执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.foxit.com/support/security-bulletins.html
- https://zeropath.com/blog/cve-2025-9328-foxit-pdf-reader-prc-oob-read
- https://www.sentinelone.com/vulnerability-database/cve-2022-28672/
- https://nvd.nist.gov/vuln/detail/cve-2024-30337
- https://sec-consult.com/vulnerability-lab/advisory/outdated-javascript-engine-leads-to-rce-in-foxit-pdf-reader/
- https://www.sentinelone.com/vulnerability-database/cve-2023-27363/
- https://nvd.nist.gov/vuln/detail/CVE-2025-32451
- https://research.checkpoint.com/2024/foxit-pdf-flawed-design-exploitation/
- https://jyjs.jlenu.edu.cn/info/1561/1321.htm
- https://www.tarlogic.com/blog/cve-2023-27363-foxit-reader/
- https://www.secrss.com/articles/50310
- https://github.com/advisories/GHSA-jc7q-6mv9-5q77
