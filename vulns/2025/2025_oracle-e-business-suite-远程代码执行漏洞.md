---
title: Oracle E-Business Suite 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: oracle
product: Oracle E-Business Suite
published: '2025-04-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pUzMnl251MJzBHTxHgDeiQyE-ymvW9WpmkCuqBH4e3ZO3J30rb0er14cvMjbKzwYJzDVyaJkt7dx1A4QXDuwy7cXKExLf41HEr_z
references:
- https://www.oracle.com/security-alerts/alert-cve-2025-61882.html
- https://blog.nsfocus.net/oracle-e-business-suite/
- https://www.secrss.com/articles/83778
- https://labs.watchtowr.com/well-well-well-its-another-day-oracle-e-business-suite-pre-auth-rce-chain-cve-2025-61882well-well-well-its-another-day-oracle-e-business-suite-pre-auth-rce-chain-cve-2025-61882/
- https://github.com/AdityaBhatt3010/CVE-2025-61882-Oracle-E-Business-Suite-Pre-Auth-RCE-Exploit
- https://nvd.nist.gov/vuln/detail/CVE-2025-61882
- https://cloud.google.com/blog/topics/threat-intelligence/oracle-ebusiness-suite-zero-day-exploitation
- https://www.crowdstrike.com/en-us/blog/crowdstrike-identifies-campaign-targeting-oracle-e-business-suite-zero-day-CVE-2025-61882/
---

# Oracle E-Business Suite 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pUzMnl251MJzBHTxHgDeiQyE-ymvW9WpmkCuqBH4e3ZO3J30rb0er14cvMjbKzwYJzDVyaJkt7dx1A4QXDuwy7cXKExLf41HEr_z) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Oracle E-Business Suite
- **收录日期**：2025-04-16
- **PoC 状态**：Not yet public

## 描述

Oracle E-Business Suite存在远程代码执行漏洞的漏洞，未经过身份认证的远程攻击者可通过该漏洞执行任意代码，最终可导致攻击者获取远程服务器上系统权限。影响版本：12.2.3<=Oracle E-Business Suite<=12.2.14

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.oracle.com/security-alerts/alert-cve-2025-61882.html
- https://blog.nsfocus.net/oracle-e-business-suite/
- https://www.secrss.com/articles/83778
- https://labs.watchtowr.com/well-well-well-its-another-day-oracle-e-business-suite-pre-auth-rce-chain-cve-2025-61882well-well-well-its-another-day-oracle-e-business-suite-pre-auth-rce-chain-cve-2025-61882/
- https://github.com/AdityaBhatt3010/CVE-2025-61882-Oracle-E-Business-Suite-Pre-Auth-RCE-Exploit
- https://nvd.nist.gov/vuln/detail/CVE-2025-61882
- https://cloud.google.com/blog/topics/threat-intelligence/oracle-ebusiness-suite-zero-day-exploitation
- https://www.crowdstrike.com/en-us/blog/crowdstrike-identifies-campaign-targeting-oracle-e-business-suite-zero-day-CVE-2025-61882/
