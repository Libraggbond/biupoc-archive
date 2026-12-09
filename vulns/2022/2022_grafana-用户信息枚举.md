---
title: Grafana 用户信息枚举
cve: ''
severity: 低危
type: 敏感信息泄露
vendor: grafana
product: Grafana
published: '2022-11-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Om0o3IdAu3Wjy4w2eeKz79G5z-54mLc0CXG7B2SCGSoi0a0PtacYl-yp7BvFQ_4MOQFWNwg
references:
- https://stack.chaitin.com/vuldb/detail/7c2148a9-76bf-48e6-bce6-916f282ace2c
---

# Grafana 用户信息枚举

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Om0o3IdAu3Wjy4w2eeKz79G5z-54mLc0CXG7B2SCGSoi0a0PtacYl-yp7BvFQ_4MOQFWNwg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Grafana
- **收录日期**：2022-11-10
- **PoC 状态**：Not yet public

## 描述

Grafana是Grafana开源的一套提供可视化监控界面的开源监控工具。该工具主要用于监控和分析Graphite、InfluxDB和Prometheus等。 Grafana 9.2.4之前的9.x版本和8.5.15之前的8.x版本存在安全漏洞，该漏洞源于攻击者可以通过忘记密码用户枚举绕过对Grafana数据的访问限制，以读取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/7c2148a9-76bf-48e6-bce6-916f282ace2c
