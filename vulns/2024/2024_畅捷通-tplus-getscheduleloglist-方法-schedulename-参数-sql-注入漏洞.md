---
title: 畅捷通-TPlus GetScheduleLogList 方法 scheduleName 参数 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 畅捷通TPlus
published: '2024-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aO7X_VY-NwuxNE6m_UllOGwsDS5cDtwa2PCbqHjw2u-plu82sgbe-QgTGgf_DT1TNGo1QUcGufWK0C3_QBQRxsB12D828dJ0ZFaHrwt_R-SKa9-bPIIsEPIY8QPu8nO-vtS7sA
references:
- https://gobysec.net/updates#chanjet-TPlus
---

# 畅捷通-TPlus GetScheduleLogList 方法 scheduleName 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aO7X_VY-NwuxNE6m_UllOGwsDS5cDtwa2PCbqHjw2u-plu82sgbe-QgTGgf_DT1TNGo1QUcGufWK0C3_QBQRxsB12D828dJ0ZFaHrwt_R-SKa9-bPIIsEPIY8QPu8nO-vtS7sA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：畅捷通TPlus
- **收录日期**：2024-03-14
- **PoC 状态**：Not yet public

## 描述

畅捷通T+是由用友软件开发的一款新型互联网企业管理软件，全面满足成长型小微企业对其灵活业务流程的管控需求，重点解决往来业务管理、订单跟踪、资金、库存等管理难题。T+结合畅捷通100多万中小企业的管理经验，采用完全B/S结构及.NET先进开发技术，通过解决中小企业管理现状的重点问题，以及对业务过程主要环节的控制与管理，提升管理水平，为企业带来更多管理价值。畅捷通-TPlus 存在SQL注入漏洞，攻击者可通过该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#chanjet-TPlus
