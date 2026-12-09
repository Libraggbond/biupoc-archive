---
title: Code-Projects Online Appointment Booking System 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: Code-Projects Online Appointment Booking System
published: '2025-07-16 00:07:14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c4fgTGfNlvm6Aa2w0MdLdyp1TVh1M7bX0YzdAKozXCgPqjZDQbLRGavCYkLy_541SDbbkMNPeEFS26s_I29eAuSgE6nlxVFiMTXiH6uz5KcrcMXapA
references:
- https://github.com/BalanceLee/CVE/issues/1
- https://vuldb.com/submit/613691
- https://nvd.nist.gov/vuln/detail/CVE-2025-7541
- https://cve.imfht.com/detail/CVE-2025-7750?lang=en
- https://radar.offseq.com/threat/cve-2025-14939-sql-injection-in-code-projects-onli-7bf2961b
- https://www.cve.org/CVERecord?id=CVE-2025-7587
- https://www.sentinelone.com/vulnerability-database/cve-2025-7587/
- https://github.com/advisories/GHSA-7vh4-842v-rgxg
- https://www.cvedetails.com/cve/CVE-2025-7753/
- https://cve.circl.lu/vuln/cve-2025-14833
- https://cve.imfht.com/detail/CVE-2025-7540?lang=en
- https://vuldb.com/?submit.612927
- https://nvd.nist.gov/vuln/detail/CVE-2025-7751
- https://cve.imfht.com/ti_screenshot/2025-07-15/webpage-2025-07-15T05-07-38.042Z-662bf45b7ccde13b2d4e.pdf
---

# Code-Projects Online Appointment Booking System 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c4fgTGfNlvm6Aa2w0MdLdyp1TVh1M7bX0YzdAKozXCgPqjZDQbLRGavCYkLy_541SDbbkMNPeEFS26s_I29eAuSgE6nlxVFiMTXiH6uz5KcrcMXapA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Code-Projects Online Appointment Booking System
- **收录日期**：2025-07-16 00:07:14
- **PoC 状态**：Not yet public

## 描述

Code-Projects Online Appointment Booking System是Code-Projects开源的一个网上预约系统。 Code-Projects Online Appointment Booking System 1.0版本存在注入漏洞，该漏洞源于对文件/get_town.php中参数countryid的错误操作导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/BalanceLee/CVE/issues/1
- https://vuldb.com/submit/613691
- https://nvd.nist.gov/vuln/detail/CVE-2025-7541
- https://cve.imfht.com/detail/CVE-2025-7750?lang=en
- https://radar.offseq.com/threat/cve-2025-14939-sql-injection-in-code-projects-onli-7bf2961b
- https://www.cve.org/CVERecord?id=CVE-2025-7587
- https://www.sentinelone.com/vulnerability-database/cve-2025-7587/
- https://github.com/advisories/GHSA-7vh4-842v-rgxg
- https://www.cvedetails.com/cve/CVE-2025-7753/
- https://cve.circl.lu/vuln/cve-2025-14833
- https://cve.imfht.com/detail/CVE-2025-7540?lang=en
- https://vuldb.com/?submit.612927
- https://nvd.nist.gov/vuln/detail/CVE-2025-7751
- https://cve.imfht.com/ti_screenshot/2025-07-15/webpage-2025-07-15T05-07-38.042Z-662bf45b7ccde13b2d4e.pdf
