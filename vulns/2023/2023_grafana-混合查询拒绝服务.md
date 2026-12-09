---
title: Grafana 混合查询拒绝服务
cve: ''
severity: 中危
type: 拒绝服务
vendor: grafana
product: Grafana
published: '2023-06-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RwmTLnxpV3e4Vc0PQhlDhUZceGTERmrRQ6jPIz0n27V33VRqdI8PlyXQS0n6A6ZQJKT984k038wQoQk
references:
- https://stack.chaitin.com/vuldb/detail/ed2022ad-eab6-46b6-87c8-5c43ddf6328d
---

# Grafana 混合查询拒绝服务

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RwmTLnxpV3e4Vc0PQhlDhUZceGTERmrRQ6jPIz0n27V33VRqdI8PlyXQS0n6A6ZQJKT984k038wQoQk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：拒绝服务
- **影响产品**：Grafana
- **收录日期**：2023-06-07
- **PoC 状态**：Not yet public

## 描述

Grafana是Grafana开源的一套提供可视化监控界面的开源监控工具。该工具主要用于监控和分析Graphite、InfluxDB和Prometheus等。 Grafana 9.4.12之前版本、 9.5.3之前版本存在安全漏洞，该漏洞源于使用公共仪表板，用户可以使用混合查询来查询多个不同的数据源问，然而这样的查询有可能使 Grafana 实例崩溃。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/ed2022ad-eab6-46b6-87c8-5c43ddf6328d
