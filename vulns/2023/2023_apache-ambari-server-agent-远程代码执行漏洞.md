---
title: Apache Ambari Server Agent 远程代码执行漏洞
cve: ''
severity: 高危
type: 其他
vendor: apache
product: Apache Ambari
published: '2023-07-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RN7TYBh-jXhSTx5-XTcH7TXu5mAoVDVxVOjQAOTY8tNRPnCItufsQJnTEAY_uvXbaGC5BiKVWPP7fw2m63gnJR__N8DdHuZ3X1x9ANB6
references:
- https://avd.aliyun.com/detail?id=AVD-2024-51941
- https://avd.aliyun.com/detail?id=AVD-2022-45855
- https://securityonline.info/cve-2022-42009-cve-2022-45855-rce-bugs-in-apache-ambari/
- https://cve.imfht.com/detail/CVE-2022-42009
- https://lists.apache.org/thread/xq50nlff7o7z1kq3y637clzzl6mjhl8j
- https://nvd.nist.gov/vuln/detail/CVE-2025-23196
- https://securityonline.info/critical-apache-ambari-security-vulnerabilities-discovered-what-you-need-to-know/
- https://cwiki.apache.org/confluence/display/AMBARI/Ambari+Vulnerabilities
- https://github.com/advisories/GHSA-m384-pj54-5vr2
- https://stack.watch/vuln/CVE-2022-42009/
---

# Apache Ambari Server Agent 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RN7TYBh-jXhSTx5-XTcH7TXu5mAoVDVxVOjQAOTY8tNRPnCItufsQJnTEAY_uvXbaGC5BiKVWPP7fw2m63gnJR__N8DdHuZ3X1x9ANB6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Apache Ambari
- **收录日期**：2023-07-12
- **PoC 状态**：Not yet public

## 描述

该缺陷源自 Apache Ambari 中的Server Agent，使一系列 Hadoop 管理操作面临风险。 攻击者可以利用此漏洞，损害 Hadoop 集群的完整性，并可能获得对敏感数据的未经授权的访问。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-51941
- https://avd.aliyun.com/detail?id=AVD-2022-45855
- https://securityonline.info/cve-2022-42009-cve-2022-45855-rce-bugs-in-apache-ambari/
- https://cve.imfht.com/detail/CVE-2022-42009
- https://lists.apache.org/thread/xq50nlff7o7z1kq3y637clzzl6mjhl8j
- https://nvd.nist.gov/vuln/detail/CVE-2025-23196
- https://securityonline.info/critical-apache-ambari-security-vulnerabilities-discovered-what-you-need-to-know/
- https://cwiki.apache.org/confluence/display/AMBARI/Ambari+Vulnerabilities
- https://github.com/advisories/GHSA-m384-pj54-5vr2
- https://stack.watch/vuln/CVE-2022-42009/
