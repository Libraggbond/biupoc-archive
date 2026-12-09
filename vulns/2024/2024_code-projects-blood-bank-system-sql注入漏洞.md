---
title: Code-Projects Blood Bank System SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: Code-Projects Blood Bank System
published: '2024-11-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2nCpeRPmJYZAuKjV1w4zCERMEE9XJUd_Nv8y6kw3R9oOAQxKtmKH2uDbyB71ByJpz9RX6dSH3P9c7eVwnSIdWMtq72FEfEdq
references:
- https://www.sentinelone.com/vulnerability-database/cve-2024-9094/
- https://vuldb.com/submit/550194
- https://app.opencve.io/cve/?vendor=code-projects&product=blood_bank
- https://www.cve.org/CVERecord?id=CVE-2025-2390
- https://cert.kenet.or.ke/cve-2025-2389-code-projects-blood-bank-management-system-sql-injection-vulnerability
- https://vulnerability.circl.lu/search?vendor=code-projects&product=Blood+Bank+Management+System
- https://www.sentinelone.com/vulnerability-database/cve-2024-9327/
- https://github.com/HermesCui/CVE/issues/1
- https://nvd.nist.gov/vuln/detail/cve-2025-2054
- https://vuldb.com/submit/417586
- https://github.com/advisories/GHSA-rvp4-469p-9v4c
- https://www.cve.org/CVERecord?id=CVE-2024-9797
---

# Code-Projects Blood Bank System SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2nCpeRPmJYZAuKjV1w4zCERMEE9XJUd_Nv8y6kw3R9oOAQxKtmKH2uDbyB71ByJpz9RX6dSH3P9c7eVwnSIdWMtq72FEfEdq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：Code-Projects Blood Bank System
- **收录日期**：2024-11-01
- **PoC 状态**：Not yet public

## 描述

Code-Projects Blood Bank System是Code-Projects开源的一个血库管理系统。 Code-Projects Blood Bank System 1.0版本存在SQL注入漏洞，该漏洞源于对Bloodname参数的错误操作会导致 SQL 注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2024-9094/
- https://vuldb.com/submit/550194
- https://app.opencve.io/cve/?vendor=code-projects&product=blood_bank
- https://www.cve.org/CVERecord?id=CVE-2025-2390
- https://cert.kenet.or.ke/cve-2025-2389-code-projects-blood-bank-management-system-sql-injection-vulnerability
- https://vulnerability.circl.lu/search?vendor=code-projects&product=Blood+Bank+Management+System
- https://www.sentinelone.com/vulnerability-database/cve-2024-9327/
- https://github.com/HermesCui/CVE/issues/1
- https://nvd.nist.gov/vuln/detail/cve-2025-2054
- https://vuldb.com/submit/417586
- https://github.com/advisories/GHSA-rvp4-469p-9v4c
- https://www.cve.org/CVERecord?id=CVE-2024-9797
