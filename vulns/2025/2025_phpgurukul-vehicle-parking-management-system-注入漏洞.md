---
title: PHPGurukul Vehicle Parking Management System 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: php
product: PHP
published: '2025-05-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IjWOIPpq4uN5853OgZici2odkMReE6tNCEgxPKaWDLMmv-CTnIRCMj5nTYVdzyQ2efVeTLFMVizKqMZT7OVN7IO6rs3DvI9DZtQh2_qejcfDbA
references:
- https://www.knowsafe.com/ti/info/0/991123
- https://vulners.com/cve/CVE-2025-7522
- https://github.com/advisories/GHSA-cfhv-gvm8-4fxv
- https://www.knowsafe.com/ti/info/0/991330
- https://www.sentinelone.com/vulnerability-database/cve-2025-7521/
- https://vuldb.com/submit/610574
- https://cvefeed.io/vuln/detail/CVE-2025-7522
- https://github.com/advisories/GHSA-qq74-3r8j-w4c9
- https://cert.kenet.or.ke/cve-2024-53364-phpgurukul-vehicle-parking-management-system-sql-injection
- https://www.sentinelone.com/vulnerability-database/cve-2025-4704/
- https://github.com/advisories/GHSA-gr9w-vqch-r7c6
- https://intel.enki-guard.com/vulnerability/CVE-2025-7484-phpgurukul-vehicle-parking-management-system-sql-injection
- https://nvd.nist.gov/vuln/detail/cve-2025-45885
- https://www.sentinelone.com/vulnerability-database/cve-2025-7483/
- https://nvd.nist.gov/vuln/detail/CVE-2025-7484
- https://www.ameeba.com/blog/cve-2025-45885-critical-sql-injection-vulnerability-in-phpgurukul-vehicle-parking-management-system/
---

# PHPGurukul Vehicle Parking Management System 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IjWOIPpq4uN5853OgZici2odkMReE6tNCEgxPKaWDLMmv-CTnIRCMj5nTYVdzyQ2efVeTLFMVizKqMZT7OVN7IO6rs3DvI9DZtQh2_qejcfDbA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：PHP
- **收录日期**：2025-05-19
- **PoC 状态**：Not yet public

## 描述

PHPGurukul Vehicle Parking Management System是PHPGurukul公司的一个停车管理系统。 PHPGurukul Vehicle Parking Management System 1.13版本存在注入漏洞，该漏洞源于对文件/admin/admin-profile.php中参数contactnumber的错误操作导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/991123
- https://vulners.com/cve/CVE-2025-7522
- https://github.com/advisories/GHSA-cfhv-gvm8-4fxv
- https://www.knowsafe.com/ti/info/0/991330
- https://www.sentinelone.com/vulnerability-database/cve-2025-7521/
- https://vuldb.com/submit/610574
- https://cvefeed.io/vuln/detail/CVE-2025-7522
- https://github.com/advisories/GHSA-qq74-3r8j-w4c9
- https://cert.kenet.or.ke/cve-2024-53364-phpgurukul-vehicle-parking-management-system-sql-injection
- https://www.sentinelone.com/vulnerability-database/cve-2025-4704/
- https://github.com/advisories/GHSA-gr9w-vqch-r7c6
- https://intel.enki-guard.com/vulnerability/CVE-2025-7484-phpgurukul-vehicle-parking-management-system-sql-injection
- https://nvd.nist.gov/vuln/detail/cve-2025-45885
- https://www.sentinelone.com/vulnerability-database/cve-2025-7483/
- https://nvd.nist.gov/vuln/detail/CVE-2025-7484
- https://www.ameeba.com/blog/cve-2025-45885-critical-sql-injection-vulnerability-in-phpgurukul-vehicle-parking-management-system/
