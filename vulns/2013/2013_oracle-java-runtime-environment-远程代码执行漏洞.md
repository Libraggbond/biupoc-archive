---
title: Oracle Java Runtime Environment 远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: oracle
product: Java
published: '2013-01-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Lhj5fOmSp7ou4g5twRMgVB0MvKOw7L-WF5gjYClCBWoEkZlplnXwl71HzUTjWh2_gfmgJZM_NI-7BMTkTGsuaRFL1nQ2PTsr1YZEZdekEnZ_1us
references:
- https://blog.csdn.net/HackGJN/article/details/133192177
- https://xxb.fudan.edu.cn/43/05/c33375a410373/page.htm
- https://bbs.kanxue.com/thread-199674.htm
- https://www.sentinelone.com/vulnerability-database/cve-2025-30761/
- https://lcx.cc/post/3405/
- https://qkl.seebug.org/vuldb/ssvid-60482
- https://www.cnblogs.com/security4399/archive/2013/01/14/2860357.html
- https://avd.aliyun.com/detail?id=AVD-2013-5787
- https://www.sentinelone.com/vulnerability-database/cve-2020-14593/
- https://download.oracle.com/sunalerts/1020224.1.html
- https://cert.europa.eu/publications/security-advisories/2012-0110/
- https://www.oracle.com/security-alerts/alert-cve-2013-1493.html
- https://www.tenable.com/plugins/nessus/65051
- https://www.zerodayinitiative.com/advisories/ZDI-13-148/
- https://nvd.nist.gov/vuln/detail/cve-2010-0840
- https://www.sentinelone.com/vulnerability-database/cve-2021-2161/
---

# Oracle Java Runtime Environment 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Lhj5fOmSp7ou4g5twRMgVB0MvKOw7L-WF5gjYClCBWoEkZlplnXwl71HzUTjWh2_gfmgJZM_NI-7BMTkTGsuaRFL1nQ2PTsr1YZEZdekEnZ_1us) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Java
- **收录日期**：2013-01-11
- **PoC 状态**：Not yet public

## 描述

Oracle Java Runtime Environment（JRE）是美国甲骨文（Oracle）公司的一个Java运行时环境，是运行Java程序所必须的环境的集合。 Oracle Java 7 Update 10及之前的版本中存在提权漏洞，该漏洞源于Oracle Java允许使用内容结合JMX (Java Management Extensions) MBean组件和sun.org.mozilla.javascript.internal对象调用‘setSecurityManager()’函数。攻击者通过使用com.sun.jmx.mbeanserver.MBeanInstantiator.findClass方法利用该漏洞检索任意数据包的Class引用。也可通过使用递归的Reflection API利用该漏洞绕过安全检查，进而执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/HackGJN/article/details/133192177
- https://xxb.fudan.edu.cn/43/05/c33375a410373/page.htm
- https://bbs.kanxue.com/thread-199674.htm
- https://www.sentinelone.com/vulnerability-database/cve-2025-30761/
- https://lcx.cc/post/3405/
- https://qkl.seebug.org/vuldb/ssvid-60482
- https://www.cnblogs.com/security4399/archive/2013/01/14/2860357.html
- https://avd.aliyun.com/detail?id=AVD-2013-5787
- https://www.sentinelone.com/vulnerability-database/cve-2020-14593/
- https://download.oracle.com/sunalerts/1020224.1.html
- https://cert.europa.eu/publications/security-advisories/2012-0110/
- https://www.oracle.com/security-alerts/alert-cve-2013-1493.html
- https://www.tenable.com/plugins/nessus/65051
- https://www.zerodayinitiative.com/advisories/ZDI-13-148/
- https://nvd.nist.gov/vuln/detail/cve-2010-0840
- https://www.sentinelone.com/vulnerability-database/cve-2021-2161/
