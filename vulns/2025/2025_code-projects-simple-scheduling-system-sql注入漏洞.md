---
title: Code-Projects Simple Scheduling System SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Simple Scheduling System
published: '2025-10-02 00:25:57'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/56KlRY0WcGpGwlBQeI7cEvdmEHKjrydNwuOHaMsNOzYrEbkTt5kvhEDfU88gHoCp98Rb8EkdPih8XC_5zWmjHuW7gbz1Sa5pjmOYwGNsBA
references:
- https://github.com/yihaofuweng/cve/issues/42
- https://github.com/yihaofuweng/cve/issues/41
- https://nvd.nist.gov/vuln/detail/CVE-2025-11108
- https://www.cvedetails.com/cve/CVE-2025-11115/
- https://www.sentinelone.com/vulnerability-database/cve-2025-11108/
- https://www.cve.org/CVERecord?id=CVE-2025-11116
- https://cve.circl.lu/vuln/cve-2025-11115
---

# Code-Projects Simple Scheduling System SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/56KlRY0WcGpGwlBQeI7cEvdmEHKjrydNwuOHaMsNOzYrEbkTt5kvhEDfU88gHoCp98Rb8EkdPih8XC_5zWmjHuW7gbz1Sa5pjmOYwGNsBA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Simple Scheduling System
- **收录日期**：2025-10-02 00:25:57
- **PoC 状态**：Not yet public

## 描述

Code-Projects Simple Scheduling System是Code-Projects开源的一个简易调度系统。 Code-Projects Simple Scheduling System 1.0版本存在SQL注入漏洞，该漏洞源于对文件/add.home.php中参数faculty的错误操作，可能导致SQL注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/yihaofuweng/cve/issues/42
- https://github.com/yihaofuweng/cve/issues/41
- https://nvd.nist.gov/vuln/detail/CVE-2025-11108
- https://www.cvedetails.com/cve/CVE-2025-11115/
- https://www.sentinelone.com/vulnerability-database/cve-2025-11108/
- https://www.cve.org/CVERecord?id=CVE-2025-11116
- https://cve.circl.lu/vuln/cve-2025-11115
