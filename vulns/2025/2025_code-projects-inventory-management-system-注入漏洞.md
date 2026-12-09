---
title: Code-Projects Inventory Management System 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: Code-Projects Inventory Management System
published: '2025-06-29 00:28:06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AMuTd-8O3oh80Klkb48NOnTyoYZ_Jqx-ey33wxe_fJIc_pVUpbxwngM3-9ZZdY_tZM_E_FSB9Q-0-oAgwgNCmUToPmPcRAJ_m6kG4o1J
references:
- https://avd.aliyun.com/detail?id=AVD-2023-46582
- https://github.com/ersinerenler/Code-Projects-Inventory-Management-1.0/blob/main/CVE-2023-46582-Code-Projects-Inventory-Management-1.0-SQL-Injection-Vulnerability.md
- https://www.redpacketsecurity.com/code-projects-inventory-management-sql-injection-cve-2023-46581/
- https://github.com/advisories/GHSA-q3qg-8wgr-x6cr
- https://nvd.nist.gov/vuln/detail/CVE-2025-6500
- https://www.sentinelone.com/vulnerability-database/cve-2025-6611/
- https://vuldb.com/submit/604508
- https://mondoo.com/vulnerability-intelligence/vulnerability/CVE-2026-7070
- https://www.cve.org/CVERecord?id=CVE-2025-6612
- https://radar.offseq.com/threat/cve-2026-7070-sql-injection-in-code-projects-inven-f9f55dfc
---

# Code-Projects Inventory Management System 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AMuTd-8O3oh80Klkb48NOnTyoYZ_Jqx-ey33wxe_fJIc_pVUpbxwngM3-9ZZdY_tZM_E_FSB9Q-0-oAgwgNCmUToPmPcRAJ_m6kG4o1J) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Code-Projects Inventory Management System
- **收录日期**：2025-06-29 00:28:06
- **PoC 状态**：Not yet public

## 描述

Code-Projects Inventory Management System是Code-Projects开源的一个库存管理系统。 Code-Projects Inventory Management System 1.0版本存在注入漏洞，该漏洞源于对文件/php_action/fetchSelectedBrand.php中参数brandId的错误操作导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2023-46582
- https://github.com/ersinerenler/Code-Projects-Inventory-Management-1.0/blob/main/CVE-2023-46582-Code-Projects-Inventory-Management-1.0-SQL-Injection-Vulnerability.md
- https://www.redpacketsecurity.com/code-projects-inventory-management-sql-injection-cve-2023-46581/
- https://github.com/advisories/GHSA-q3qg-8wgr-x6cr
- https://nvd.nist.gov/vuln/detail/CVE-2025-6500
- https://www.sentinelone.com/vulnerability-database/cve-2025-6611/
- https://vuldb.com/submit/604508
- https://mondoo.com/vulnerability-intelligence/vulnerability/CVE-2026-7070
- https://www.cve.org/CVERecord?id=CVE-2025-6612
- https://radar.offseq.com/threat/cve-2026-7070-sql-injection-in-code-projects-inven-f9f55dfc
