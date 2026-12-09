---
title: Grafana SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: grafana
product: Grafana
published: '2020-08-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9VQ0EtziNWrPf60egtZi2DolJh6aystJaUXB8QZ5BYrkFPYw9UnEsyYkJxbwKYK5
references:
- https://stack.chaitin.com/vuldb/detail/34a63a40-e040-4f4f-909d-008ba4324f32
---

# Grafana SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9VQ0EtziNWrPf60egtZi2DolJh6aystJaUXB8QZ5BYrkFPYw9UnEsyYkJxbwKYK5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：Grafana
- **收录日期**：2020-08-28
- **PoC 状态**：Not yet public

## 描述

Grafana是Grafana实验室的一套提供可视化监控界面的开源监控工具。该工具主要用于监控和分析Graphite、InfluxDB和Prometheus等。 Grafana 6.4.3 版本及之前版本存在SQL注入漏洞，该漏洞允许攻击者在经过身份认证的条件下，通过修改数据源配置文件利用该漏洞进行攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/34a63a40-e040-4f4f-909d-008ba4324f32
