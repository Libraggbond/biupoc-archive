---
title: Oracle Java SE 2D组件远程代码执行漏洞
cve: ''
severity: 严重
type: 缓冲区溢出
vendor: oracle
product: Java
published: '2013-03-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6t_TqpaMdsPiOPOMQ0Kk7b_a3vJAgIejqBo1Gj9armSqSQEisV_Zi4akuBL4V3rheUIMHmMGVj9bDRlzWfwdU8U5h9h9kQvUJ-A
references:
- https://avd.aliyun.com/detail?id=AVD-2013-0809
- https://www.oracle.com/security-alerts/alert-cve-2013-1493.html
- https://www.sentinelone.com/vulnerability-database/cve-2020-14593/
- https://www.ibm.com/support/pages/security-bulletin-oracle-java-se-and-graalvm-2d-component-remote-code-execution-vulnerability-affects-watsonxdata
- https://www.sentinelone.com/vulnerability-database/cve-2025-30749/
- https://www.oracle.com/security-alerts/cpujul2025.html
- https://avd.aliyun.com/detail?id=AVD-2011-3551
- https://www.tenable.com/plugins/nessus/242293
- https://vuldb.com/vuln/271737
- https://www.cybersecurity-help.cz/vdb/SB2013030101
---

# Oracle Java SE 2D组件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6t_TqpaMdsPiOPOMQ0Kk7b_a3vJAgIejqBo1Gj9armSqSQEisV_Zi4akuBL4V3rheUIMHmMGVj9bDRlzWfwdU8U5h9h9kQvUJ-A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：缓冲区溢出
- **影响产品**：Java
- **收录日期**：2013-03-06
- **PoC 状态**：Not yet public

## 描述

Oracle Java SE是美国甲骨文（Oracle）公司的一套标准版Java平台，用于开发和部署桌面、服务器以及嵌入设备和实时环境中的Java应用程序。 Oracle Java SE 7 Update 15和较早版本，6 Update 41和较早版本，5.0 Update 40和较早版本中的2D组件中存在漏洞。通过触发在JVM中读取或写入任意内存的向量，远程攻击者利用该漏洞执行任意代码或导致拒绝服务（崩溃）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2013-0809
- https://www.oracle.com/security-alerts/alert-cve-2013-1493.html
- https://www.sentinelone.com/vulnerability-database/cve-2020-14593/
- https://www.ibm.com/support/pages/security-bulletin-oracle-java-se-and-graalvm-2d-component-remote-code-execution-vulnerability-affects-watsonxdata
- https://www.sentinelone.com/vulnerability-database/cve-2025-30749/
- https://www.oracle.com/security-alerts/cpujul2025.html
- https://avd.aliyun.com/detail?id=AVD-2011-3551
- https://www.tenable.com/plugins/nessus/242293
- https://vuldb.com/vuln/271737
- https://www.cybersecurity-help.cz/vdb/SB2013030101
