---
title: Seata /api/v1/auth/login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: apache
product: Seata
published: '2024-07-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oHLXXaWINl5oXGOmZuuDxGCD2b4sHa1INh91xiOAIfwjtghGPQN1eatIJdSG4B206GCpplg3AGaMivhbrHN0G2ADWucihw
references:
- https://gobysec.net/updates#Seata
---

# Seata /api/v1/auth/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oHLXXaWINl5oXGOmZuuDxGCD2b4sHa1INh91xiOAIfwjtghGPQN1eatIJdSG4B206GCpplg3AGaMivhbrHN0G2ADWucihw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：Seata
- **收录日期**：2024-07-12
- **PoC 状态**：Not yet public

## 描述

Seata 是一款开源的分布式事务解决方案，致力于在微服务架构下提供高性能和简单易用的分布式事务服务。Seata 存在默认口令漏洞。攻击者可通过该漏洞控制整个应用平台。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Seata
