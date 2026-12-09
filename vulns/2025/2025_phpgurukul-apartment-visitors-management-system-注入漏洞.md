---
title: PHPGurukul Apartment Visitors Management System 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: php
product: PHP
published: '2025-05-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SD25P1ww5Fdn8jFBjalxJFdo8hetDyT6fHy25m9GBInHt5pAJN09TlWlBkbtMBPRMJ7S3nrh05gQdEZ2zGPtYVqqVsamLoGd_DuiL3355CNTCQ
references:
- https://www.sentinelone.com/vulnerability-database/cve-2025-2379/
- https://nvd.nist.gov/vuln/detail/CVE-2025-2051
- https://github.com/l8BL/vul_report/issues/1
- https://www.cve.org/CVERecord?id=CVE-2025-4699
- https://www.sentinelone.com/vulnerability-database/cve-2025-4554/
- https://vuldb.com/?submit.567166
- https://cvefeed.io/vuln/detail/CVE-2025-2051
- https://nvd.nist.gov/vuln/detail/cve-2025-2051
- https://www.tenable.com/cve/CVE-2025-2051
- https://github.com/advisories/GHSA-977w-pp48-pf8q
- https://www.exploit-db.com/exploits/50288
- https://nvd.nist.gov/vuln/detail/CVE-2025-2379
---

# PHPGurukul Apartment Visitors Management System 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SD25P1ww5Fdn8jFBjalxJFdo8hetDyT6fHy25m9GBInHt5pAJN09TlWlBkbtMBPRMJ7S3nrh05gQdEZ2zGPtYVqqVsamLoGd_DuiL3355CNTCQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：PHP
- **收录日期**：2025-05-15
- **PoC 状态**：Not yet public

## 描述

PHPGurukul Apartment Visitors Management System是PHPGurukul公司的一个公寓访客管理系统。 PHPGurukul Apartment Visitors Management System 1.0版本存在注入漏洞，该漏洞源于对文件/admin/pass-details.php中参数pid的错误操作导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2025-2379/
- https://nvd.nist.gov/vuln/detail/CVE-2025-2051
- https://github.com/l8BL/vul_report/issues/1
- https://www.cve.org/CVERecord?id=CVE-2025-4699
- https://www.sentinelone.com/vulnerability-database/cve-2025-4554/
- https://vuldb.com/?submit.567166
- https://cvefeed.io/vuln/detail/CVE-2025-2051
- https://nvd.nist.gov/vuln/detail/cve-2025-2051
- https://www.tenable.com/cve/CVE-2025-2051
- https://github.com/advisories/GHSA-977w-pp48-pf8q
- https://www.exploit-db.com/exploits/50288
- https://nvd.nist.gov/vuln/detail/CVE-2025-2379
