---
title: 大华智慧园区综合管理平台 getNewStaypointDetailQuery SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 大华
product: 大华智慧园区综合管理平台
published: '2024-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ThGZVUC8Kb7hPzgiTaX0wY24D6958dQ-QI7zZVhR2KAOUfkjNaPcAg3nU2Y3sJbpRaWbbVfVQgKQCCC-b6-NVAAXO_X4-JS5gVfhmG952nqsceXSOhf_kFs-rScrYt4X47rucnAQO-cgtQ
references:
- https://www.ddpoc.com/DVB-2024-6405.html
---

# 大华智慧园区综合管理平台 getNewStaypointDetailQuery SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ThGZVUC8Kb7hPzgiTaX0wY24D6958dQ-QI7zZVhR2KAOUfkjNaPcAg3nU2Y3sJbpRaWbbVfVQgKQCCC-b6-NVAAXO_X4-JS5gVfhmG952nqsceXSOhf_kFs-rScrYt4X47rucnAQO-cgtQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：大华智慧园区综合管理平台
- **收录日期**：2024-03-13
- **PoC 状态**：Not yet public

## 描述

大华智慧园区综合管理平台 getNewStaypointDetailQuery接口存在SQL注入漏洞，未经过身份认证的远程攻击者可利用此漏洞执行任意SQL指令，从而窃取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6405.html
