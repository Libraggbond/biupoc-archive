---
title: grafana 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: grafana
product: Grafana
published: '2021-11-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Xid8tVfjD1pTije74vCQUZS2m4BsWnVYZJfnnnngiqLa7Z5U4t10wmuxXfYn60iLly6tN_8
references:
- https://stack.chaitin.com/vuldb/detail/a7abaf8f-6b74-4f22-ba1d-61a0cdd273fc
---

# grafana 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Xid8tVfjD1pTije74vCQUZS2m4BsWnVYZJfnnnngiqLa7Z5U4t10wmuxXfYn60iLly6tN_8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Grafana
- **收录日期**：2021-11-04
- **PoC 状态**：Not yet public

## 描述

Grafana是Grafana实验室的一套提供可视化监控界面的开源监控工具。该工具主要用于监控和分析Graphite、InfluxDB和Prometheus等。 Grafana 存在跨站脚本漏洞，该漏洞源于没有对 URL 进行验证，导致 AngularJS 渲染引擎执行 URL 中包含的 JavaScript 表达式。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a7abaf8f-6b74-4f22-ba1d-61a0cdd273fc
