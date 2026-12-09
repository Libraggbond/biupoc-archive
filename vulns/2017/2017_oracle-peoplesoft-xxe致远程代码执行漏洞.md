---
title: Oracle PeopleSoft XXE致远程代码执行漏洞
cve: ''
severity: 严重
type: XXE
vendor: oracle
product: Oracle
published: '2017-04-25 03:59:00'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Gw-Qt9LmnI_EkicTJYmKqgrlJbVZHDe0t7m9PZrDyYZfHhYzGlbs1lewWsC1Qw5LhAxEPl6tbeG9lmSD9f6xAgn44LcpdqwtTZ0Q
references:
- https://blog.lexfo.fr/oracle-peoplesoft-xxe-to-rce.html
- https://www.anquanke.com/post/id/106834
- https://www.anquanke.com/post/id/86120
- https://cloud.tencent.com/developer/article/1044760
- https://www.4hou.com/posts/58gq
- https://hackerone.com/reports/710654
- https://qkl.seebug.org/vuldb/ssvid-93095
- https://www.exploit-db.com/exploits/42026
- https://nvd.nist.gov/vuln/detail/cve-2017-3548
- https://erpscan.com/advisories/erpscan-17-020-xxe-via-doctype-peoplesoft/
- https://www.reddit.com/r/netsec/comments/6bpjan/oracle_peoplesoft_remote_code_execution_blind_xxe/
- https://www.exploit-db.com/exploits/43594
---

# Oracle PeopleSoft XXE致远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Gw-Qt9LmnI_EkicTJYmKqgrlJbVZHDe0t7m9PZrDyYZfHhYzGlbs1lewWsC1Qw5LhAxEPl6tbeG9lmSD9f6xAgn44LcpdqwtTZ0Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：XXE
- **影响产品**：Oracle
- **收录日期**：2017-04-25 03:59:00
- **PoC 状态**：Not yet public

## 描述

Oracle PeopleSoft Products是美国甲骨文（Oracle）公司的一套企业人力资本管理解决方案，它提供了人力资本管理、财务管理、供应商关系管理等功能。PeopleSoft Enterprise PeopleTools是其中的一个能够转变企业管理、PeopleSoft软件的使用以及维护方式的工具和技术平台组件。 Oracle PeopleSoft Products中的PeopleSoft Enterprise PeopleTools组件的Integration Broker子组件存在安全漏洞。攻击者可利用该漏洞未授权读取数据，造成拒绝服务，影响数据的可用性。以下版本受到影响：Oracle PeopleSoft Enterprise PeopleTools 12.1.1版本，12.1.2版本，12.1.3版本，12.2.3版本，12.2.4版本，12.2.5版本，12.2.6版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.lexfo.fr/oracle-peoplesoft-xxe-to-rce.html
- https://www.anquanke.com/post/id/106834
- https://www.anquanke.com/post/id/86120
- https://cloud.tencent.com/developer/article/1044760
- https://www.4hou.com/posts/58gq
- https://hackerone.com/reports/710654
- https://qkl.seebug.org/vuldb/ssvid-93095
- https://www.exploit-db.com/exploits/42026
- https://nvd.nist.gov/vuln/detail/cve-2017-3548
- https://erpscan.com/advisories/erpscan-17-020-xxe-via-doctype-peoplesoft/
- https://www.reddit.com/r/netsec/comments/6bpjan/oracle_peoplesoft_remote_code_execution_blind_xxe/
- https://www.exploit-db.com/exploits/43594
