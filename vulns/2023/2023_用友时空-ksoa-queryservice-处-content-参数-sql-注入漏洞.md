---
title: 用友时空 KSOA QueryService 处 content 参数 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友时空KSOA
published: '2023-07-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZmNcR7HTyLYeAoGAPsREZ01NluKTUxgUfLVvIcZTiT-KankBwffkxS2u8ivROBolOQBhIW2JIP4g3-dRgJCI6holls67Jjl6BlBio4QO_qsQUO8q-fJL_FQr1DX6
references:
- https://gobysec.net/updates#Yonyou
---

# 用友时空 KSOA QueryService 处 content 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZmNcR7HTyLYeAoGAPsREZ01NluKTUxgUfLVvIcZTiT-KankBwffkxS2u8ivROBolOQBhIW2JIP4g3-dRgJCI6holls67Jjl6BlBio4QO_qsQUO8q-fJL_FQr1DX6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友时空KSOA
- **收录日期**：2023-07-13
- **PoC 状态**：Not yet public

## 描述

用友时空KSOA是建立在SOA理念指导下研发的新一代产品，是根据流通企业前沿的IT需求推出的统一的IT基础架构，它可以让流通企业各个时期建立的IT系统之间彼此轻松对话，帮助流通企业保护原有的IT投资，简化IT管理，提升竞争能力，确保企业整体的战略目标以及创新活动的实现。用友时空KSOA系统中QueryService处存在sql注入漏洞，攻击者利用漏洞可以获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Yonyou
