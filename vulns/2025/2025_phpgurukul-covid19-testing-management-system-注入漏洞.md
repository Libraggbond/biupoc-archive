---
title: PHPGurukul COVID19 Testing Management System 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: php
product: PHP
published: '2025-05-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tfIE0J4rqMWum-VB6B9cAHbxd4QylLISvCIOHWeexQ-vM7psh4gTuY60AmTP0011K2YtdzeyuRl-c-RZTtqCB6Mti2e_nkFE7JsDnrj5A-25xg
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-4028
- https://www.sentinelone.com/vulnerability-database/CVE-2025-4028/
- https://nvd.nist.gov/vuln/detail/CVE-2025-3976
- https://www.exploit-db.com/exploits/50190
- https://github.com/advisories/GHSA-c97r-q93g-fc5c
- https://nvd.nist.gov/vuln/detail/CVE-2025-4005
- https://www.sentinelone.com/vulnerability-database/CVE-2025-4030/
- https://vuldb.com/?submit.558126
- https://www.cve.org/CVERecord?id=CVE-2025-3976
- https://phpgurukul.com/covid19-testing-management-system-using-php-and-mysql/
---

# PHPGurukul COVID19 Testing Management System 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tfIE0J4rqMWum-VB6B9cAHbxd4QylLISvCIOHWeexQ-vM7psh4gTuY60AmTP0011K2YtdzeyuRl-c-RZTtqCB6Mti2e_nkFE7JsDnrj5A-25xg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：PHP
- **收录日期**：2025-05-01
- **PoC 状态**：Not yet public

## 描述

PHPGurukul COVID19 Testing Management System是PHPGurukul公司的一个新冠肺炎检测管理系统。 PHPGurukul COVID19 Testing Management System 1.0版本存在注入漏洞，该漏洞源于对文件/profile.php中参数mobilenumber的错误操作导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-4028
- https://www.sentinelone.com/vulnerability-database/CVE-2025-4028/
- https://nvd.nist.gov/vuln/detail/CVE-2025-3976
- https://www.exploit-db.com/exploits/50190
- https://github.com/advisories/GHSA-c97r-q93g-fc5c
- https://nvd.nist.gov/vuln/detail/CVE-2025-4005
- https://www.sentinelone.com/vulnerability-database/CVE-2025-4030/
- https://vuldb.com/?submit.558126
- https://www.cve.org/CVERecord?id=CVE-2025-3976
- https://phpgurukul.com/covid19-testing-management-system-using-php-and-mysql/
