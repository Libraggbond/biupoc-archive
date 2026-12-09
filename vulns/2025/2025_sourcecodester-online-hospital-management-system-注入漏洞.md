---
title: SourceCodester Online Hospital Management System 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: SourceCodester Online Hospital Management System
published: '2025-05-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TReQlLtRJwlETX185iD4QwNSs2FpaLGWSJM2zRH-DEkhTt0OfdqYP7pLAzrIjBiXirNrJeISa8gxDlI4Lcg57ecSZPAOfrjpjjhA-1PxlR11v65gXg
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-5376
- https://github.com/CveSecLook/cve/issues/41
- https://www.cve.org/CVERecord?id=CVE-2025-5208
- https://www.sentinelone.com/vulnerability-database/cve-2025-5208/
- https://www.exploit-db.com/exploits/50630
- https://www.sentinelone.com/vulnerability-database/cve-2024-5362/
- https://nvd.nist.gov/vuln/detail/CVE-2025-5208
- https://vuldb.com/?id.310305
- https://www.knowsafe.com/ti/info/0/990591
- https://avd.aliyun.com/detail?id=AVD-2023-4185
- https://www.knowsafe.com/ti/info/0/984947
- https://vuldb.com/?id.242186
- https://github.com/CveSecLook/cve/issues/40
- https://nvd.nist.gov/vuln/detail/CVE-2024-5362
- https://vulnerability.circl.lu/search?vendor=SourceCodester&product=Online+Hospital+Management+System
- https://cxsecurity.com/cveshow/CVE-2023-4185/
---

# SourceCodester Online Hospital Management System 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TReQlLtRJwlETX185iD4QwNSs2FpaLGWSJM2zRH-DEkhTt0OfdqYP7pLAzrIjBiXirNrJeISa8gxDlI4Lcg57ecSZPAOfrjpjjhA-1PxlR11v65gXg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：SourceCodester Online Hospital Management System
- **收录日期**：2025-05-30
- **PoC 状态**：Not yet public

## 描述

SourceCodester Online Hospital Management System是SourceCodester开源的一个在线医院管理系统。 SourceCodester Online Hospital Management System 1.0版本存在注入漏洞，该漏洞源于文件/admin/check_availability.php中参数emailid的错误操作导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-5376
- https://github.com/CveSecLook/cve/issues/41
- https://www.cve.org/CVERecord?id=CVE-2025-5208
- https://www.sentinelone.com/vulnerability-database/cve-2025-5208/
- https://www.exploit-db.com/exploits/50630
- https://www.sentinelone.com/vulnerability-database/cve-2024-5362/
- https://nvd.nist.gov/vuln/detail/CVE-2025-5208
- https://vuldb.com/?id.310305
- https://www.knowsafe.com/ti/info/0/990591
- https://avd.aliyun.com/detail?id=AVD-2023-4185
- https://www.knowsafe.com/ti/info/0/984947
- https://vuldb.com/?id.242186
- https://github.com/CveSecLook/cve/issues/40
- https://nvd.nist.gov/vuln/detail/CVE-2024-5362
- https://vulnerability.circl.lu/search?vendor=SourceCodester&product=Online+Hospital+Management+System
- https://cxsecurity.com/cveshow/CVE-2023-4185/
