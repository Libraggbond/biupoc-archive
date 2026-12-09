---
title: Grafana JWT 敏感信息泄露
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: grafana
product: Grafana
published: '2023-04-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SOay_vd2ArWqPz8aWG8xkfJwI_-EijmL6uaf0QHwgpJaxxVYnYdVQzUI2rwtw-dF5ILT_aiikQ
references:
- https://stack.chaitin.com/vuldb/detail/059ea874-7b03-45c5-98aa-c00ffd096872
---

# Grafana JWT 敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SOay_vd2ArWqPz8aWG8xkfJwI_-EijmL6uaf0QHwgpJaxxVYnYdVQzUI2rwtw-dF5ILT_aiikQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Grafana
- **收录日期**：2023-04-26
- **PoC 状态**：Not yet public

## 描述

Grafana是Grafana开源的一套提供可视化监控界面的开源监控工具。该工具主要用于监控和分析Graphite、InfluxDB和Prometheus等。 Grafana存在安全漏洞，该漏洞源于通过启用url_login配置选项，可以将JWT发送到数据源。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/059ea874-7b03-45c5-98aa-c00ffd096872
