---
title: ASIS login 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: asis
product: ASIS
published: '2025-04-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lEFMnaj4WF3CZhz6JyZWo4zebgPgFF7d3C3sknUc3nJX7fGKxbdOlNKvb2psvV-bF0ld5AF0jbMxAqE
references:
- https://pentest-tools.com/vulnerabilities-exploits/asis-sql-injection-authentication-bypass_23129
- https://github.com/atoz-chevara/cve/blob/main/2024/ASIS_AplikasiSistemSekolah_Using_CodeIgniter3-SQL_Injection_Authentication_Bypass.md
- https://packetstormsecurity.com/files/181355/ASIS-3.2.0-SQL-Injection.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-45622
- https://cyberguardianhub.com/cve-2024-45622-asis-vulnerability-allows-sql-injection/
- https://advisories.checkpoint.com/defense/advisories/public/2025/cpai-2024-1518.html/
- https://download.csdn.net/blog/column/12934458/147260874
---

# ASIS login 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lEFMnaj4WF3CZhz6JyZWo4zebgPgFF7d3C3sknUc3nJX7fGKxbdOlNKvb2psvV-bF0ld5AF0jbMxAqE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：ASIS
- **收录日期**：2025-04-15
- **PoC 状态**：Not yet public

## 描述

ASIS 3.0.0版本至3.2.0版本存在SQL注入漏洞，攻击者可利用该漏洞获取数据库权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/asis-sql-injection-authentication-bypass_23129
- https://github.com/atoz-chevara/cve/blob/main/2024/ASIS_AplikasiSistemSekolah_Using_CodeIgniter3-SQL_Injection_Authentication_Bypass.md
- https://packetstormsecurity.com/files/181355/ASIS-3.2.0-SQL-Injection.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-45622
- https://cyberguardianhub.com/cve-2024-45622-asis-vulnerability-allows-sql-injection/
- https://advisories.checkpoint.com/defense/advisories/public/2025/cpai-2024-1518.html/
- https://download.csdn.net/blog/column/12934458/147260874
