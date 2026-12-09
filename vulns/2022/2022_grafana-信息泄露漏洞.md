---
title: Grafana 信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: grafana
product: Grafana
published: '2022-10-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mqEi5nnuysD0m0qHEh4n-lEH99ztGCdmH3KVD-_Pfvuf6beLD_xLhMNMSxvmivY9h0BshOk
references:
- https://stack.chaitin.com/vuldb/detail/09ca82ad-9e80-4dbc-9979-d33fad817b47
---

# Grafana 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mqEi5nnuysD0m0qHEh4n-lEH99ztGCdmH3KVD-_Pfvuf6beLD_xLhMNMSxvmivY9h0BshOk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Grafana
- **收录日期**：2022-10-14
- **PoC 状态**：Not yet public

## 描述

Grafana是Grafana Labs开源的一套提供可视化监控界面的开源监控工具。该工具主要用于监控和分析Graphite、InfluxDB和Prometheus等。 Grafana存在信息泄露漏洞。攻击者利用该漏洞可以通过代理端点HTTP header绕过对Grafana数据的访问限制，以读取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/09ca82ad-9e80-4dbc-9979-d33fad817b47
