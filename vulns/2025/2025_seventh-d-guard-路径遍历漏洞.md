---
title: Seventh D-Guard 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: Seventh D-Guard
published: '2025-02-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/upBGRw6sV54LCcOkduaCJAu601s4Q_YHOeRUdqg9p36C8fh9rFkhUc5G6_6io28M8tqGJUi_d6_gHfo
references:
- https://vuldb.com/vuln/295965
- https://nvd.nist.gov/vuln/detail/CVE-2025-1357
- https://access.redhat.com/security/cve/cve-2025-1357
- https://www.cve.org/CVERecord?id=CVE-2025-1357
- https://cve.imfht.com/detail/CVE-2025-1357?lang=en
- https://github.com/advisories/GHSA-g249-p996-qcgj
- https://vuldb.com/?submit.496137
- https://x.com/VulmonFeeds/status/1891209328540991637
---

# Seventh D-Guard 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/upBGRw6sV54LCcOkduaCJAu601s4Q_YHOeRUdqg9p36C8fh9rFkhUc5G6_6io28M8tqGJUi_d6_gHfo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Seventh D-Guard
- **收录日期**：2025-02-18
- **PoC 状态**：Not yet public

## 描述

Seventh D-Guard是Seventh公司的一款多品牌视频监控管理系统。 Seventh D-Guard 20250206版本之前存在路径遍历漏洞，该漏洞源于HTTP GET Request Handler模块包含一个路径遍历问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://vuldb.com/vuln/295965
- https://nvd.nist.gov/vuln/detail/CVE-2025-1357
- https://access.redhat.com/security/cve/cve-2025-1357
- https://www.cve.org/CVERecord?id=CVE-2025-1357
- https://cve.imfht.com/detail/CVE-2025-1357?lang=en
- https://github.com/advisories/GHSA-g249-p996-qcgj
- https://vuldb.com/?submit.496137
- https://x.com/VulmonFeeds/status/1891209328540991637
