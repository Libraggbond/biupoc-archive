---
title: 东胜物流软件 /PriceCarrier/OpSailingDateInfoGridSource.aspx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 东胜
product: 东胜物流软件
published: '2026-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uvvPxJ4tVYqIHL-moCJuCcCiUGB9FgQIRCsXZDBTRaayrWBUdF0VLgRLqP61EVwxu-Wf_xUn2KX2Gmzabdmcg-uz7RRMy_VvmutR160trdyEnvIHlWIfSq6MDf6OhkkbOtS9fYL9iWqQdVf7BQ
references:
- https://mrxn.net/jswz/dongsheng-PriceCarrier-OpSailingDateInfoGridSource-sqli.html
- https://cn-sec.com/archives/5054464.html
- https://mrxn.net/jswz/dongsheng-PriceCarrier-OpSailingDateListHtmlGridSource-sqli.html
- https://bdziyi.com/66915/
- https://www.gm7.org/archives/105068
---

# 东胜物流软件 /PriceCarrier/OpSailingDateInfoGridSource.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uvvPxJ4tVYqIHL-moCJuCcCiUGB9FgQIRCsXZDBTRaayrWBUdF0VLgRLqP61EVwxu-Wf_xUn2KX2Gmzabdmcg-uz7RRMy_VvmutR160trdyEnvIHlWIfSq6MDf6OhkkbOtS9fYL9iWqQdVf7BQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流软件
- **收录日期**：2026-07-20
- **PoC 状态**：Not yet public

## 描述

东胜物流软件是青岛东胜伟业软件有限公司推出的一款集订单管理、仓库管理、运输管理、费用结算等多种功能于一体的综合性物流管理信息系统。该系统采用多层架构设计，支持多仓库、多客户、多承运商的复杂业务场景，广泛应用于第三方物流、公路运输、供应链管理等行业。东胜物流软件 PriceCarrier 模块的 OpSailingDateInfoGridSource.aspx 接口存在 SQL 注入漏洞，攻击者可利用该漏洞获取数据库敏感信息，在高权限情况下甚至可能获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/dongsheng-PriceCarrier-OpSailingDateInfoGridSource-sqli.html
- https://cn-sec.com/archives/5054464.html
- https://mrxn.net/jswz/dongsheng-PriceCarrier-OpSailingDateListHtmlGridSource-sqli.html
- https://bdziyi.com/66915/
- https://www.gm7.org/archives/105068
