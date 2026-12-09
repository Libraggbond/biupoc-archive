---
title: PHPGurukul Complaint Management System 注入漏洞
cve: ''
severity: 中危
type: 其他
vendor: php
product: PHP
published: '2024-12-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LZy_3Hmk04krb90iQ750fHcX4TIH9r2SIZYfDM8PtiVAwW05_EZxe60VgXbObFVLdAxXG3bHkGbDj_2eH857lO8HxVhcujBpbTUX
references:
- https://www.knowsafe.com/ti/info/0/991199
- https://vulnerability.circl.lu/vuln/cve-2024-44657
- https://db.gcve.eu/vuln/CVE-2024-44654
- https://avd.aliyun.com/product?prod=complaint_management_system
- https://vuldb.com/?id.286974
- https://vuldb.com/?id.286350
- https://github.com/advisories/GHSA-mrmv-vpjm-35w3
- https://nvd.nist.gov/vuln/detail/CVE-2024-12977
- https://www.sentinelone.com/vulnerability-database/cve-2025-4761/
- https://github.com/AngrySheep2003/cve/blob/main/Complaint_Management_System_SQL_Injection.md
- https://vuldb.com/?submit.571314
- https://www.exploit-db.com/exploits/47847
---

# PHPGurukul Complaint Management System 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LZy_3Hmk04krb90iQ750fHcX4TIH9r2SIZYfDM8PtiVAwW05_EZxe60VgXbObFVLdAxXG3bHkGbDj_2eH857lO8HxVhcujBpbTUX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：PHP
- **收录日期**：2024-12-31
- **PoC 状态**：Not yet public

## 描述

PHPGurukul Complaint Management System是PHPGurukul公司的一个投诉管理系统。 PHPGurukul Complaint Management System 1.0版本存在注入漏洞，该漏洞源于对参数state的错误操作会导致 SQL 注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/991199
- https://vulnerability.circl.lu/vuln/cve-2024-44657
- https://db.gcve.eu/vuln/CVE-2024-44654
- https://avd.aliyun.com/product?prod=complaint_management_system
- https://vuldb.com/?id.286974
- https://vuldb.com/?id.286350
- https://github.com/advisories/GHSA-mrmv-vpjm-35w3
- https://nvd.nist.gov/vuln/detail/CVE-2024-12977
- https://www.sentinelone.com/vulnerability-database/cve-2025-4761/
- https://github.com/AngrySheep2003/cve/blob/main/Complaint_Management_System_SQL_Injection.md
- https://vuldb.com/?submit.571314
- https://www.exploit-db.com/exploits/47847
