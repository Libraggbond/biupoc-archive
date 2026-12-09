---
title: Atlassian Bamboo 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: atlassian
product: Atlassian Bamboo
published: '2016-08-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/V3UovG4K9f7SSrT84BX7eoZP8orQYwDVAS7usINZju-I0MkiwiZhss4pOMuMXtLC43HvpUghLLZ6Mo5ZphytJr8skSc
references:
- https://avd.aliyun.com/detail?id=AVD-2024-21689
- https://jira.atlassian.com/browse/BAM-26342
- https://www.tenable.com/plugins/nessus/191551
- https://nvd.nist.gov/vuln/detail/CVE-2024-21689
- https://op-c.net/blog/rce-vulnerability-in-atlassian-bamboo-data-center-and-server-cve-2024-21689/
- https://avd.aliyun.com/detail?id=AVD-2023-22506
- https://nvd.nist.gov/vuln/detail/CVE-2023-22506
- https://jira.atlassian.com/browse/BAM-22400
- https://confluence.atlassian.com/security/cve-2023-46604-apache-activemq-rce-vulnerability-impacts-bamboo-data-center-and-server-1319242919.html
- https://www.sentinelone.com/vulnerability-database/cve-2026-21571/
---

# Atlassian Bamboo 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V3UovG4K9f7SSrT84BX7eoZP8orQYwDVAS7usINZju-I0MkiwiZhss4pOMuMXtLC43HvpUghLLZ6Mo5ZphytJr8skSc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Atlassian Bamboo
- **收录日期**：2016-08-03
- **PoC 状态**：Not yet public

## 描述

Atlassian Bamboo是澳大利亚Atlassian公司的一套持续集成构建工具。该工具可帮助开发团队使用持续交付功能构建、测试、发布和部署项目。 Atlassian Bamboo 5.11.4.1之前的2.3.1版本和5.12.3之前的5.12.0版本中存在安全漏洞，该漏洞源于程序没有正确限制反序列化类。远程攻击者可利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-21689
- https://jira.atlassian.com/browse/BAM-26342
- https://www.tenable.com/plugins/nessus/191551
- https://nvd.nist.gov/vuln/detail/CVE-2024-21689
- https://op-c.net/blog/rce-vulnerability-in-atlassian-bamboo-data-center-and-server-cve-2024-21689/
- https://avd.aliyun.com/detail?id=AVD-2023-22506
- https://nvd.nist.gov/vuln/detail/CVE-2023-22506
- https://jira.atlassian.com/browse/BAM-22400
- https://confluence.atlassian.com/security/cve-2023-46604-apache-activemq-rce-vulnerability-impacts-bamboo-data-center-and-server-1319242919.html
- https://www.sentinelone.com/vulnerability-database/cve-2026-21571/
