---
title: 索贝 /sobey-mchEditor/mch/statistics/countWxarticleByChannel SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 索贝
product: 索贝
published: '2025-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5C0nhehCV8zdeIqdRB3O0cabZfPIpIpRW32SS_T8l3CX7WAIUrqvEM_zWy42jI1s_MYI0LC2ekylJ6uwsP25wR_g3StXsB6VoMUS5rjzOQUNUyeiDskbQM8qZkrpNBRkfsvmP1gM
references:
- https://mrxn.net/jswz/sobey-statistics-wxarticleList-sqli.html
- https://ddpoc.com/DVB-2025-9937.html
- https://mrxn.net/jswz/sobey-Jzt-statistics-countJztArticleGroupByChannel2-sqli.html
- https://www.ddpoc.com/DVB-2025-10213.html
- https://mrxn.net/jswz/sobey-statistics-countJztMonthsDetailArticle-sqli.html
---

# 索贝 /sobey-mchEditor/mch/statistics/countWxarticleByChannel SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5C0nhehCV8zdeIqdRB3O0cabZfPIpIpRW32SS_T8l3CX7WAIUrqvEM_zWy42jI1s_MYI0LC2ekylJ6uwsP25wR_g3StXsB6VoMUS5rjzOQUNUyeiDskbQM8qZkrpNBRkfsvmP1gM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：索贝
- **收录日期**：2025-08-22
- **PoC 状态**：Not yet public

## 描述

索贝是一款广泛应用于媒体行业的内容管理系统。该漏洞存在于{{{backquote}}}/sobey-mchEditor/mch/statistics/countWxarticleByChannel{{{backquote}}}接口中，攻击者可以通过构造恶意的SQL语句，利用该漏洞获取数据库中的敏感信息，可能导致数据泄露、篡改或破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/sobey-statistics-wxarticleList-sqli.html
- https://ddpoc.com/DVB-2025-9937.html
- https://mrxn.net/jswz/sobey-Jzt-statistics-countJztArticleGroupByChannel2-sqli.html
- https://www.ddpoc.com/DVB-2025-10213.html
- https://mrxn.net/jswz/sobey-statistics-countJztMonthsDetailArticle-sqli.html
