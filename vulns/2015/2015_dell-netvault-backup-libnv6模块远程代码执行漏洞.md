---
title: Dell NetVault Backup libnv6模块远程代码执行漏洞
cve: ''
severity: 严重
type: 整数溢出
vendor: ''
product: Dell NetVault Backup
published: '2015-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CHHIXrpW54j35jZAzaKsQ0dPNHZxnvISdGyKBpBu6qTi-A719l4OAe3Vtlxg4JGt4iwZR-g2yDavCl3u6GEMEJZSQFy9zvSqEuW_JmU0aUzQcIKy
references:
- https://www.tenable.com/plugins/nessus/84006
- https://www.cve.org/CVERecord?id=CVE-2015-4067
- https://www.zerodayinitiative.com/advisories/ZDI-15-240/
- https://cxsecurity.com/cveproduct/2104/27677/netvault_backup/
- https://support.quest.com/ja-jp/netvault/kb/4040142/netvault-backup-libnv6-vulnerability-for-cve-2015-4067
- https://pentest-tools.com/vulnerabilities-exploits/dell-netvault-backup-integer-overflow-vulnerability_12119
- https://www.cisa.gov/news-events/bulletins/sb15-159
- https://nvd.nist.gov/vuln/detail/CVE-2015-4067
---

# Dell NetVault Backup libnv6模块远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CHHIXrpW54j35jZAzaKsQ0dPNHZxnvISdGyKBpBu6qTi-A719l4OAe3Vtlxg4JGt4iwZR-g2yDavCl3u6GEMEJZSQFy9zvSqEuW_JmU0aUzQcIKy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：整数溢出
- **影响产品**：Dell NetVault Backup
- **收录日期**：2015-05-29
- **PoC 状态**：Not yet public

## 描述

Dell NetVault Backup是美国戴尔（Dell）公司的一套跨平台备份和恢复软件解决方案。该方案可保护物理和虚拟环境中的数据和应用程序。 Dell NetVault Backup 10.0.5之前版本的libnv6模块中存在远程代码执行漏洞。攻击者可借助序列化对象中的模版字符串说明符利用该漏洞在系统上下文中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenable.com/plugins/nessus/84006
- https://www.cve.org/CVERecord?id=CVE-2015-4067
- https://www.zerodayinitiative.com/advisories/ZDI-15-240/
- https://cxsecurity.com/cveproduct/2104/27677/netvault_backup/
- https://support.quest.com/ja-jp/netvault/kb/4040142/netvault-backup-libnv6-vulnerability-for-cve-2015-4067
- https://pentest-tools.com/vulnerabilities-exploits/dell-netvault-backup-integer-overflow-vulnerability_12119
- https://www.cisa.gov/news-events/bulletins/sb15-159
- https://nvd.nist.gov/vuln/detail/CVE-2015-4067
