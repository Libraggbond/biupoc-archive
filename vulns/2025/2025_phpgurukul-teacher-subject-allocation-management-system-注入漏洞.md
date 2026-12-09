---
title: PHPGurukul Teacher Subject Allocation Management System 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: php
product: PHP
published: '2025-05-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/44GRebzMZbyPkYRiu1XhcDK0RAFquoI9GGU5ajWn6XyKWOVYuksNoqrH3wxNHsN0LLYtyQSat99Ps7EAlLkSlvmnHFH0VApfuFnR8_pUMxZi1nawM84sXhxPW7fo
references:
- https://avd.aliyun.com/detail?id=AVD-2023-46025
- https://github.com/ersinerenler/phpgurukul-Teacher-Subject-Allocation-Management-System-1.0/blob/main/CVE-2023-46025-phpgurukul-Teacher-Subject-Allocation-Management-System-1.0-SQL-Injection-Vulnerability.md
- https://zone.ci/aliyun/ali_nvd/14767.html
- https://vuldb.com/?id.247342
- https://vuldb.com/?submit.562452
- https://www.exploit-db.com/exploits/51914
- https://nvd.nist.gov/vuln/detail/CVE-2025-5556
- https://www.cve.org/CVERecord?id=CVE-2025-5556
- https://github.com/ersinerenler/PHPGurukul-Teacher-Subject-Allocation-Management-System-1.0
- https://nvd.nist.gov/vuln/detail/CVE-2025-4241
---

# PHPGurukul Teacher Subject Allocation Management System 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/44GRebzMZbyPkYRiu1XhcDK0RAFquoI9GGU5ajWn6XyKWOVYuksNoqrH3wxNHsN0LLYtyQSat99Ps7EAlLkSlvmnHFH0VApfuFnR8_pUMxZi1nawM84sXhxPW7fo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：PHP
- **收录日期**：2025-05-05
- **PoC 状态**：Not yet public

## 描述

PHPGurukul Teacher Subject Allocation Management System是PHPGurukul公司的一个教师学科分配管理系统。 PHPGurukul Teacher Subject Allocation Management System 1.0版本存在注入漏洞，该漏洞源于对文件/admin/search.php中参数searchdata的错误操作导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2023-46025
- https://github.com/ersinerenler/phpgurukul-Teacher-Subject-Allocation-Management-System-1.0/blob/main/CVE-2023-46025-phpgurukul-Teacher-Subject-Allocation-Management-System-1.0-SQL-Injection-Vulnerability.md
- https://zone.ci/aliyun/ali_nvd/14767.html
- https://vuldb.com/?id.247342
- https://vuldb.com/?submit.562452
- https://www.exploit-db.com/exploits/51914
- https://nvd.nist.gov/vuln/detail/CVE-2025-5556
- https://www.cve.org/CVERecord?id=CVE-2025-5556
- https://github.com/ersinerenler/PHPGurukul-Teacher-Subject-Allocation-Management-System-1.0
- https://nvd.nist.gov/vuln/detail/CVE-2025-4241
