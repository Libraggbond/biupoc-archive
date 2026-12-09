---
title: Oracle MySQL Server 远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: oracle
product: Oracle
published: '2014-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SHFDnSZEWOWRXl4HBhq_JRPHbCz2H4q8qB0oiI3rU0XpdvNUTgqCBIrlb02MlWsmtvnE9NUuINZSpHiLYuILjzGS0qBr2SQ
references:
- https://www.cnblogs.com/mrhonest/p/10892343.html
- https://avd.aliyun.com/detail?id=AVD-2016-6662
- https://www.sentinelone.com/vulnerability-database/cve-2021-2144/
- https://legalhackers.com/advisories/MySQL-Exploit-Remote-Root-Code-Execution-Privesc-CVE-2016-6662.html
- https://blog.nsfocus.net/mysql-remote-code-executionprivilege-escalation-vulnerability-technical-analysis-solution/
- https://seclists.org/fulldisclosure/2016/Sep/67
- https://nvd.nist.gov/vuln/detail/CVE-2016-6662
- https://www.exploit-db.com/exploits/34796
- https://www.tenable.com/plugins/nessus/309899
- https://www.code-intelligence.com/blog/cve-jdbc-mysql-driver-rce-unauthorized-read-write-access
---

# Oracle MySQL Server 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SHFDnSZEWOWRXl4HBhq_JRPHbCz2H4q8qB0oiI3rU0XpdvNUTgqCBIrlb02MlWsmtvnE9NUuINZSpHiLYuILjzGS0qBr2SQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Oracle
- **收录日期**：2014-07-17
- **PoC 状态**：Not yet public

## 描述

Oracle MySQL Server是美国甲骨文（Oracle）公司的一套开源的关系数据库管理系统。该数据库系统具有性能高、成本低、可靠性好等特点。 Oracle MySQL 5.6.17及之前版本的MySQL Server组件中的SRFTS子组件存在安全漏洞。远程攻击者可利用该漏洞执行任意代码，影响数据的保密性，完整性及可用性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/mrhonest/p/10892343.html
- https://avd.aliyun.com/detail?id=AVD-2016-6662
- https://www.sentinelone.com/vulnerability-database/cve-2021-2144/
- https://legalhackers.com/advisories/MySQL-Exploit-Remote-Root-Code-Execution-Privesc-CVE-2016-6662.html
- https://blog.nsfocus.net/mysql-remote-code-executionprivilege-escalation-vulnerability-technical-analysis-solution/
- https://seclists.org/fulldisclosure/2016/Sep/67
- https://nvd.nist.gov/vuln/detail/CVE-2016-6662
- https://www.exploit-db.com/exploits/34796
- https://www.tenable.com/plugins/nessus/309899
- https://www.code-intelligence.com/blog/cve-jdbc-mysql-driver-rce-unauthorized-read-write-access
