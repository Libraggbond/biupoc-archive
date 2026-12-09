---
title: Grafana Trace View 存在XSS漏洞
cve: ''
severity: 低危
type: XSS
vendor: grafana
product: Grafana
published: '2023-03-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zR90qBmdG7wSfLlTRbQUt7ZxUSp0M1GIal6bSwx84KoDIPf5Lvjva9wns9s9Z_J_WLE9Du3rP9TchqY
references:
- https://stack.chaitin.com/vuldb/detail/428530ff-1e86-483c-aacf-f6487d690e43
---

# Grafana Trace View 存在XSS漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zR90qBmdG7wSfLlTRbQUt7ZxUSp0M1GIal6bSwx84KoDIPf5Lvjva9wns9s9Z_J_WLE9Du3rP9TchqY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：XSS
- **影响产品**：Grafana
- **收录日期**：2023-03-02
- **PoC 状态**：Not yet public

## 描述

Grafana是Grafana开源的一套提供可视化监控界面的开源监控工具。该工具主要用于监控和分析Graphite、InfluxDB和Prometheus等。 Grafana 7.0版本存在安全漏洞，该漏洞源于地图属性未正确清理。攻击者利用该漏洞在Grafana实例当前授权用户环境中执行任意JavaScript。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/428530ff-1e86-483c-aacf-f6487d690e43
