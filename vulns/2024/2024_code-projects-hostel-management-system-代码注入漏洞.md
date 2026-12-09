---
title: Code-Projects Hostel Management System 代码注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: Code-Projects Hostel Management System
published: '2024-12-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IsIpcKH0euwo7WUIM03NEfml2qiL1bRtz5fxurR2Z2qohUkKUpRCyLDbhpcGvy8vSS9ga9-JRpMlB1ghel3c5-zJ4eBp2LUpZFnsY0mBsfWg
references:
- https://www.knowsafe.com/ti/info/0/991967
- https://cve.circl.lu/vuln/cnvd-2025-24109
- https://github.com/advisories/GHSA-FP5J-X9W8-9942
- https://www.redpacketsecurity.com/cve-alert-cve-2025-10799-code-projects-hostel-management-system/
- https://nvd.nist.gov/vuln/detail/CVE-2025-10796
- https://www.sentinelone.com/vulnerability-database/cve-2025-10813/
- https://www.cve.org/CVERecord?id=CVE-2025-6294
- https://www.cvedetails.com/cve/CVE-2025-10812/
- https://nvd.nist.gov/vuln/detail/CVE-2025-11040
- https://vuldb.com/?submit.469228
---

# Code-Projects Hostel Management System 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IsIpcKH0euwo7WUIM03NEfml2qiL1bRtz5fxurR2Z2qohUkKUpRCyLDbhpcGvy8vSS9ga9-JRpMlB1ghel3c5-zJ4eBp2LUpZFnsY0mBsfWg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Code-Projects Hostel Management System
- **收录日期**：2024-12-31
- **PoC 状态**：Not yet public

## 描述

Code-Projects Hostel Management System是Code-Projects开源的一个宿舍管理系统。 Code-Projects Hostel Management System 1.0版本存在代码注入漏洞，该漏洞源于/admin/registration.php文件的fname/mname/lname参数包含一个跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/991967
- https://cve.circl.lu/vuln/cnvd-2025-24109
- https://github.com/advisories/GHSA-FP5J-X9W8-9942
- https://www.redpacketsecurity.com/cve-alert-cve-2025-10799-code-projects-hostel-management-system/
- https://nvd.nist.gov/vuln/detail/CVE-2025-10796
- https://www.sentinelone.com/vulnerability-database/cve-2025-10813/
- https://www.cve.org/CVERecord?id=CVE-2025-6294
- https://www.cvedetails.com/cve/CVE-2025-10812/
- https://nvd.nist.gov/vuln/detail/CVE-2025-11040
- https://vuldb.com/?submit.469228
