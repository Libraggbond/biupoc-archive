---
title: Oracle Java SE 远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: oracle
product: Java
published: '2014-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Beumzdycg2E33kQHcF3oodBQOlL8EUUj9QLQGKTP83su1a_FTn0NeMriEQdk1dWpNjppjtQONe2FULo5zH_3PVEb
references:
- https://www.sentinelone.com/vulnerability-database/cve-2025-30761/
- https://www.hkcert.org/security-bulletin/java-se-remote-code-execution-vulnerability_20211210
- https://www.cnblogs.com/security4399/archive/2013/01/14/2860357.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-21587
- https://www.sentinelone.com/vulnerability-database/cve-2026-21932/
- https://cert.europa.eu/publications/security-advisories/2022-029/
- https://www.tenable.com/plugins/nessus/242293
- https://www.oracle.com/security-alerts/cpuapr2025.html
- https://www.hkcert.org/security-bulletin/oracle-java-se-remote-code-execution-vulnerability
- https://qkl.seebug.org/vuldb/ssvid-61347
---

# Oracle Java SE 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Beumzdycg2E33kQHcF3oodBQOlL8EUUj9QLQGKTP83su1a_FTn0NeMriEQdk1dWpNjppjtQONe2FULo5zH_3PVEb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Java
- **收录日期**：2014-07-17
- **PoC 状态**：Not yet public

## 描述

Oracle Java SE是美国甲骨文（Oracle）公司的一套标准版Java平台，用于开发和部署桌面、服务器以及嵌入设备和实时环境中的Java应用程序。 Oracle Java SE 7u60和SE 8u5版本的Java SE组件中的Hotspot子组件存在安全漏洞。远程攻击者可利用该漏洞执行任意代码，影响数据的保密性、完整性及可用性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2025-30761/
- https://www.hkcert.org/security-bulletin/java-se-remote-code-execution-vulnerability_20211210
- https://www.cnblogs.com/security4399/archive/2013/01/14/2860357.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-21587
- https://www.sentinelone.com/vulnerability-database/cve-2026-21932/
- https://cert.europa.eu/publications/security-advisories/2022-029/
- https://www.tenable.com/plugins/nessus/242293
- https://www.oracle.com/security-alerts/cpuapr2025.html
- https://www.hkcert.org/security-bulletin/oracle-java-se-remote-code-execution-vulnerability
- https://qkl.seebug.org/vuldb/ssvid-61347
