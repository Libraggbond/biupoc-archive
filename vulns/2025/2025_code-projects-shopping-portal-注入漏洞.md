---
title: Code-Projects Shopping Portal 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: SHOP++
published: '2025-03-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/a5khks32GPjh8ZHy08fIXorlov4uYiCDLYI0vs2Tn9RqEoHPlq-Ih5PDt2126a_XVDDm1nElxzOTG717afckBWP48w
references:
- https://cvefeed.io/vuln/detail/CVE-2025-1956
- https://nvd.nist.gov/vuln/detail/CVE-2025-1956
- https://cve.imfht.com/detail/CVE-2025-1956?lang=en
- https://vuldb.com/submit/510696
- https://www.exploit-db.com/exploits/48647
- https://nvd.nist.gov/vuln/detail/CVE-2023-38890
- https://github.com/advisories/GHSA-h36q-c3vg-pc59
- https://app.opencve.io/cve/?vendor=campcodes&product=online_shopping_portal
---

# Code-Projects Shopping Portal 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a5khks32GPjh8ZHy08fIXorlov4uYiCDLYI0vs2Tn9RqEoHPlq-Ih5PDt2126a_XVDDm1nElxzOTG717afckBWP48w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：SHOP++
- **收录日期**：2025-03-07
- **PoC 状态**：Not yet public

## 描述

Code-Projects Shopping Portal是Code-Projects开源的一个购物网站。 Code-Projects Shopping Portal 1.0版本存在注入漏洞，该漏洞源于对参数 password 的错误操作会导致 sql 注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cvefeed.io/vuln/detail/CVE-2025-1956
- https://nvd.nist.gov/vuln/detail/CVE-2025-1956
- https://cve.imfht.com/detail/CVE-2025-1956?lang=en
- https://vuldb.com/submit/510696
- https://www.exploit-db.com/exploits/48647
- https://nvd.nist.gov/vuln/detail/CVE-2023-38890
- https://github.com/advisories/GHSA-h36q-c3vg-pc59
- https://app.opencve.io/cve/?vendor=campcodes&product=online_shopping_portal
