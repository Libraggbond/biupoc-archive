---
title: Apache Superset < 2.1.1 后台远程代码执行漏洞
cve: ''
severity: 中危
type: 逻辑漏洞
vendor: apache
product: Apache Superset
published: '2023-09-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6G4FSUpHgftN_uoFCoaElScUsxcUNsVu9N60KAjXziSdeo-7qMEwf8NP2pf-EGt6jQnsLk73_0i6bnUN75x5huAa6DBbLe_GSj7D-8i5MK0Z
references:
- https://avd.aliyun.com/detail?id=AVD-2023-37941
- https://wlaq.dlut.edu.cn/info/1095/4874.htm
- https://zhi.oscs1024.com/5517.html
- https://horizon3.ai/attack-research/disclosures/apache-superset-part-ii-rce-credential-harvesting-and-more/
- https://www.sentinelone.com/vulnerability-database/cve-2023-37941/
- https://superset.apache.org/admin-docs/security/cves/
- https://preset.io/blog/superset-2-1-1-a-more-secure-and-stable-patch-release/
- https://thehackernews.com/2023/09/alert-apache-superset-vulnerabilities.html
- https://nvd.nist.gov/vuln/detail/CVE-2023-37941
- https://github.com/apache/superset/pull/23888
---

# Apache Superset < 2.1.1 后台远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6G4FSUpHgftN_uoFCoaElScUsxcUNsVu9N60KAjXziSdeo-7qMEwf8NP2pf-EGt6jQnsLk73_0i6bnUN75x5huAa6DBbLe_GSj7D-8i5MK0Z) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：逻辑漏洞
- **影响产品**：Apache Superset
- **收录日期**：2023-09-07
- **PoC 状态**：Not yet public

## 描述

Apache Superset 是一个开源的数据可视化工具，metadata 数据库用于存储 Superset 元数据(如配置信息)。Python 的 pickle 包用于序列化和反序列化 Python 对象。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2023-37941
- https://wlaq.dlut.edu.cn/info/1095/4874.htm
- https://zhi.oscs1024.com/5517.html
- https://horizon3.ai/attack-research/disclosures/apache-superset-part-ii-rce-credential-harvesting-and-more/
- https://www.sentinelone.com/vulnerability-database/cve-2023-37941/
- https://superset.apache.org/admin-docs/security/cves/
- https://preset.io/blog/superset-2-1-1-a-more-secure-and-stable-patch-release/
- https://thehackernews.com/2023/09/alert-apache-superset-vulnerabilities.html
- https://nvd.nist.gov/vuln/detail/CVE-2023-37941
- https://github.com/apache/superset/pull/23888
