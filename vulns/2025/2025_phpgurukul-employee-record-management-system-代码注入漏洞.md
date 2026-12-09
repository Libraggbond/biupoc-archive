---
title: PHPGurukul Employee Record Management System 代码注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: PHPGurukul Employee Record Management System
published: '2025-10-02 00:25:58'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eUt_rpe-KXFQXqM2RyjMRdf_x938cD_HLFL4Xur-EqA-akXGFs2dQu5J79dIaK0EMg87ZZphfGDcGwC8X1tCd8Fh64k-NtL-0n67wdJI5W6SKhlgGx9dpliy
references:
- https://cvepremium.circl.lu/vuln/cve-2025-6300
- https://cvepremium.circl.lu/vuln/cve-2025-5837
- https://cert.kenet.or.ke/cve-2025-4191-phpgurukul-employee-record-management-system-sql-injection
- https://cvepremium.circl.lu/vuln/cve-2025-4164
- https://vuldb.com/?id.306696
- https://intel.enki-guard.com/vulnerability/CVE-2025-5783-phpgurukul-employee-record-management-system-sql-injection
- https://stack.watch/vuln/CVE-2025-5837/
- https://cvepremium.circl.lu/vuln/cve-2025-5211
- https://www.sentinelone.com/vulnerability-database/cve-2025-5211/
- https://nvd.nist.gov/vuln/detail/cve-2025-5210
- https://www.cve.org/CVERecord?id=CVE-2025-5784
- https://medium.com/@shrutukapoor25/cve-2025-45065-b58a33e65860
- https://www.sentinelone.com/vulnerability-database/cve-2025-5210/
- https://nvd.nist.gov/vuln/detail/cve-2025-5837
- https://vuldb.com/submit/591365
- https://github.com/advisories/GHSA-cr47-c829-p3g2
- https://www.cvedetails.com/product/98486/Phpgurukul-Employee-Record-Management-System.html?vendor_id=22753
- https://cve.imfht.com/ti_screenshot/2025-06-05/webpage-2025-06-05T16-32-16.606Z-e4df446fa2632fff33df.pdf
---

# PHPGurukul Employee Record Management System 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eUt_rpe-KXFQXqM2RyjMRdf_x938cD_HLFL4Xur-EqA-akXGFs2dQu5J79dIaK0EMg87ZZphfGDcGwC8X1tCd8Fh64k-NtL-0n67wdJI5W6SKhlgGx9dpliy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：PHPGurukul Employee Record Management System
- **收录日期**：2025-10-02 00:25:58
- **PoC 状态**：Not yet public

## 描述

PHPGurukul Employee Record Management System是PHPGurukul公司的一个员工记录管理系统。 PHPGurukul Employee Record Management System 1.3版本存在代码注入漏洞，该漏洞源于对文件/myprofile.php中参数First name的错误操作，可能导致跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cvepremium.circl.lu/vuln/cve-2025-6300
- https://cvepremium.circl.lu/vuln/cve-2025-5837
- https://cert.kenet.or.ke/cve-2025-4191-phpgurukul-employee-record-management-system-sql-injection
- https://cvepremium.circl.lu/vuln/cve-2025-4164
- https://vuldb.com/?id.306696
- https://intel.enki-guard.com/vulnerability/CVE-2025-5783-phpgurukul-employee-record-management-system-sql-injection
- https://stack.watch/vuln/CVE-2025-5837/
- https://cvepremium.circl.lu/vuln/cve-2025-5211
- https://www.sentinelone.com/vulnerability-database/cve-2025-5211/
- https://nvd.nist.gov/vuln/detail/cve-2025-5210
- https://www.cve.org/CVERecord?id=CVE-2025-5784
- https://medium.com/@shrutukapoor25/cve-2025-45065-b58a33e65860
- https://www.sentinelone.com/vulnerability-database/cve-2025-5210/
- https://nvd.nist.gov/vuln/detail/cve-2025-5837
- https://vuldb.com/submit/591365
- https://github.com/advisories/GHSA-cr47-c829-p3g2
- https://www.cvedetails.com/product/98486/Phpgurukul-Employee-Record-Management-System.html?vendor_id=22753
- https://cve.imfht.com/ti_screenshot/2025-06-05/webpage-2025-06-05T16-32-16.606Z-e4df446fa2632fff33df.pdf
