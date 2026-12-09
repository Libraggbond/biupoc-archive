---
title: Grafana 竞争条件未授权访问
cve: ''
severity: 中危
type: 条件竞争
vendor: grafana
product: Grafana
published: '2022-11-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/puqMRksjV2zgiuGBpWUoGgc8WVgao2bZYZINf0d1f4SxX_Sd3JwK2pHg3hzzTex_M3S53GLFIheCfU8rJSY
references:
- https://stack.chaitin.com/vuldb/detail/ac57ffa6-bb62-4e2f-a173-976082128f50
---

# Grafana 竞争条件未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/puqMRksjV2zgiuGBpWUoGgc8WVgao2bZYZINf0d1f4SxX_Sd3JwK2pHg3hzzTex_M3S53GLFIheCfU8rJSY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：条件竞争
- **影响产品**：Grafana
- **收录日期**：2022-11-09
- **PoC 状态**：Not yet public

## 描述

Grafana是Grafana开源的一套提供可视化监控界面的开源监控工具。该工具主要用于监控和分析Graphite、InfluxDB和Prometheus等。 Grafana 9.2.4之前的9.2.x版本存在安全漏洞，该漏洞源于在身份验证中间件逻辑中包含竞争条件，这可能允许未经身份验证的用户在重负载下查询管理端点。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/ac57ffa6-bb62-4e2f-a173-976082128f50
