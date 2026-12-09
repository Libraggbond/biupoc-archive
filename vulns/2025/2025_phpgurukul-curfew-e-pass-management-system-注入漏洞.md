---
title: PHPGurukul Curfew e-Pass Management System 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: php
product: PHP
published: '2025-05-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r7jRxvULt4_epVeAYQ5zTw960iqDRKwJGKm01JKrm_Otq80XcWCF3q2zhV7GAQQDtcafDZr2ijZTM6NYImjoB71vDaYZxsSq-RKFm14XUxw
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-2381
- https://www.exploit-db.com/exploits/51778
- https://vuldb.com/?submit.559983
- https://cvepremium.circl.lu/vuln/cnvd-2025-22695
- https://github.com/advisories/GHSA-hmgc-p4w6-cvr8
- https://vuldb.com/?id.299880
- https://cve.imfht.com/detail/CVE-2025-4113?lang=en
- https://www.sentinelone.com/vulnerability-database/cve-2025-4151/
- https://vuldb.com/?submit.560738
- https://nvd.nist.gov/vuln/detail/CVE-2025-4151
- https://github.com/advisories/GHSA-f8q2-qp97-hhj2
- https://stack.watch/product/phpgurukul/curfew-e-pass-management-system/
- https://www.cvelogic.com/cve/CVE-2025-5561
- https://osv.dev/vulnerability/CVE-2025-5560
---

# PHPGurukul Curfew e-Pass Management System 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r7jRxvULt4_epVeAYQ5zTw960iqDRKwJGKm01JKrm_Otq80XcWCF3q2zhV7GAQQDtcafDZr2ijZTM6NYImjoB71vDaYZxsSq-RKFm14XUxw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：PHP
- **收录日期**：2025-05-02
- **PoC 状态**：Not yet public

## 描述

PHPGurukul Curfew e-Pass Management System是PHPGurukul公司的一个电子通行证管理系统。 PHPGurukul Curfew e-Pass Management System 1.0版本存在注入漏洞，该漏洞源于文件/admin/pass-bwdates-report.php中参数fromdate/todate处理不当，可能导致SQL注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-2381
- https://www.exploit-db.com/exploits/51778
- https://vuldb.com/?submit.559983
- https://cvepremium.circl.lu/vuln/cnvd-2025-22695
- https://github.com/advisories/GHSA-hmgc-p4w6-cvr8
- https://vuldb.com/?id.299880
- https://cve.imfht.com/detail/CVE-2025-4113?lang=en
- https://www.sentinelone.com/vulnerability-database/cve-2025-4151/
- https://vuldb.com/?submit.560738
- https://nvd.nist.gov/vuln/detail/CVE-2025-4151
- https://github.com/advisories/GHSA-f8q2-qp97-hhj2
- https://stack.watch/product/phpgurukul/curfew-e-pass-management-system/
- https://www.cvelogic.com/cve/CVE-2025-5561
- https://osv.dev/vulnerability/CVE-2025-5560
