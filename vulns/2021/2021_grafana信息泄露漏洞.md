---
title: Grafana信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: grafana
product: Grafana
published: '2021-12-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JoJiHZlMZDK3KTa_ep_cppC4wnJHLjUtwzE7_sWZ6iD-s-oJC8GUdGtfG-7_S7ReRs5HYg
references:
- https://stack.chaitin.com/vuldb/detail/b2f9a8f6-76ed-474c-9fc7-ae78a42e5876
---

# Grafana信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JoJiHZlMZDK3KTa_ep_cppC4wnJHLjUtwzE7_sWZ6iD-s-oJC8GUdGtfG-7_S7ReRs5HYg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Grafana
- **收录日期**：2021-12-09
- **PoC 状态**：Not yet public

## 描述

Grafana是Grafana实验室的一套提供可视化监控界面的开源监控工具。该工具主要用于监控和分析Graphite、InfluxDB和Prometheus等。 Grafana Agent 0.20.1及之前版本和0.21.2及之前版本存在信息泄露漏洞，该漏洞源于程序在度量实例配置中定义的内联秘密通过两个端点以明文形式公开，未经身份验证的用户可以访问这些端点。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/b2f9a8f6-76ed-474c-9fc7-ae78a42e5876
