---
title: Oracle MySQL 远程代码执行漏洞
cve: ''
severity: 高危
type: 条件竞争
vendor: oracle
product: Oracle
published: '2016-12-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WdK2WBQER5u8x6OdJxQnSNHjVYPN9c7JOsOd4vnp2hhjDDtLuHW7qAimHlZPY_r_W4ZwhgJxG2WAuhHaguj8og
references:
- https://avd.aliyun.com/detail?id=AVD-2016-6662
- https://www.cnblogs.com/mrhonest/p/10892343.html
- https://legalhackers.com/advisories/MySQL-Exploit-Remote-Root-Code-Execution-Privesc-CVE-2016-6662.html
- https://www.sentinelone.com/vulnerability-database/cve-2021-2144/
- https://nvd.nist.gov/vuln/detail/cve-2016-6662
- https://www.linuxidc.com/Linux/2016-09/135189.htm
- https://blog.nsfocus.net/mysql-remote-code-executionprivilege-escalation-vulnerability-technical-analysis-solution/
- https://www.tenablecloud.cn/plugins/nessus/151968
- https://www.hkcert.org/security-bulletin/mysql-remote-code-execution-vulnerability
- https://www.code-intelligence.com/blog/cve-jdbc-mysql-driver-rce-unauthorized-read-write-access
---

# Oracle MySQL 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WdK2WBQER5u8x6OdJxQnSNHjVYPN9c7JOsOd4vnp2hhjDDtLuHW7qAimHlZPY_r_W4ZwhgJxG2WAuhHaguj8og) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：条件竞争
- **影响产品**：Oracle
- **收录日期**：2016-12-14
- **PoC 状态**：Not yet public

## 描述

Oracle MySQL是美国甲骨文（Oracle）公司的一套开源的关系数据库管理系统。该数据库系统具有性能高、成本低、可靠性好等特点。 Oracle MySQL中存在远程代码执行漏洞。攻击者可利用该漏洞以root权限执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2016-6662
- https://www.cnblogs.com/mrhonest/p/10892343.html
- https://legalhackers.com/advisories/MySQL-Exploit-Remote-Root-Code-Execution-Privesc-CVE-2016-6662.html
- https://www.sentinelone.com/vulnerability-database/cve-2021-2144/
- https://nvd.nist.gov/vuln/detail/cve-2016-6662
- https://www.linuxidc.com/Linux/2016-09/135189.htm
- https://blog.nsfocus.net/mysql-remote-code-executionprivilege-escalation-vulnerability-technical-analysis-solution/
- https://www.tenablecloud.cn/plugins/nessus/151968
- https://www.hkcert.org/security-bulletin/mysql-remote-code-execution-vulnerability
- https://www.code-intelligence.com/blog/cve-jdbc-mysql-driver-rce-unauthorized-read-write-access
