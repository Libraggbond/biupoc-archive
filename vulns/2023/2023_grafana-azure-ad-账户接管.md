---
title: Grafana Azure AD 账户接管
cve: ''
severity: 高危
type: 鉴权绕过
vendor: grafana
product: Grafana
published: '2023-06-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bxYFK-BAJg6nhOsKmE4DjGX3owEseboBZriH7H7c_JKmFLiNqHJYowhinZjf4j1tv-wXUvqJ
references:
- https://stack.chaitin.com/vuldb/detail/99129921-c55b-410d-b7b1-529cf3eab5fa
---

# Grafana Azure AD 账户接管

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bxYFK-BAJg6nhOsKmE4DjGX3owEseboBZriH7H7c_JKmFLiNqHJYowhinZjf4j1tv-wXUvqJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：Grafana
- **收录日期**：2023-06-23
- **PoC 状态**：Not yet public

## 描述

Grafana是Grafana开源的一套提供可视化监控界面的开源监控工具。该工具主要用于监控和分析Graphite、InfluxDB和Prometheus等。 Grafana存在安全漏洞，该漏洞源于当使用多租户应用程序配置Azure AD OAuth时，会导致帐户接管和身份验证绕过。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/99129921-c55b-410d-b7b1-529cf3eab5fa
