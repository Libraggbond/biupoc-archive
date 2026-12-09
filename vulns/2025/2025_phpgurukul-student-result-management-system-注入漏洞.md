---
title: PHPGurukul Student Result Management System 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: php
product: PHP
published: '2025-07-16 00:07:14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/W5iMOBgqYcWgcKWMizRdN_E0QbKrcd4zBSTw0PoTDt4GUCg4ai0B1NDz0MtLDbPoC4-RPbGf5-Bd4MDLnt5p00sOHpp0leupDuYeU210jw
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-7534
- https://www.cve.org/CVERecord?id=CVE-2025-5599
- https://nvd.nist.gov/vuln/detail/CVE-2025-5599
- https://github.com/advisories/GHSA-hr9f-rjcc-r8rf
- https://www.cvedetails.com/product/166967/Phpgurukul-Student-Result-Management-System.html?vendor_id=22753
- https://github.com/advisories/GHSA-477r-5m44-x37w
- https://vuldb.com/?id.298420
- https://medium.com/@cnetsec/a-sql-injection-vulnerability-exists-in-the-student-record-system-using-php-and-mysql-v3-20-df2c6fe7dc15
---

# PHPGurukul Student Result Management System 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W5iMOBgqYcWgcKWMizRdN_E0QbKrcd4zBSTw0PoTDt4GUCg4ai0B1NDz0MtLDbPoC4-RPbGf5-Bd4MDLnt5p00sOHpp0leupDuYeU210jw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：PHP
- **收录日期**：2025-07-16 00:07:14
- **PoC 状态**：Not yet public

## 描述

PHPGurukul Student Result Management System是PHPGurukul公司的一个学生成绩管理系统。 PHPGurukul Student Result Management System 2.0版本存在注入漏洞，该漏洞源于对文件/notice-details.php中参数nid的错误操作导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-7534
- https://www.cve.org/CVERecord?id=CVE-2025-5599
- https://nvd.nist.gov/vuln/detail/CVE-2025-5599
- https://github.com/advisories/GHSA-hr9f-rjcc-r8rf
- https://www.cvedetails.com/product/166967/Phpgurukul-Student-Result-Management-System.html?vendor_id=22753
- https://github.com/advisories/GHSA-477r-5m44-x37w
- https://vuldb.com/?id.298420
- https://medium.com/@cnetsec/a-sql-injection-vulnerability-exists-in-the-student-record-system-using-php-and-mysql-v3-20-df2c6fe7dc15
