---
title: Grafana 路径遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: grafana
product: Grafana
published: '2022-06-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DBh-wZE-AY1EL3iD4lSHI97zsQg9oahNZraGD6Ye5W6m2RJQJvLHs2JBab-proUSOM_Z
references:
- https://stack.chaitin.com/vuldb/detail/b2438027-cd71-4b44-bc6e-dee673a203e4
---

# Grafana 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DBh-wZE-AY1EL3iD4lSHI97zsQg9oahNZraGD6Ye5W6m2RJQJvLHs2JBab-proUSOM_Z) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Grafana
- **收录日期**：2022-06-07
- **PoC 状态**：Not yet public

## 描述

Grafana是Grafana开源的一套提供可视化监控界面的开源监控工具。该工具主要用于监控和分析Graphite、InfluxDB和Prometheus等。 Grafana 8.4.3 版本存在路径遍历漏洞，该漏洞源于存在目录遍历问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/b2438027-cd71-4b44-bc6e-dee673a203e4
