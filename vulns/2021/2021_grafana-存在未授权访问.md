---
title: Grafana 存在未授权访问
cve: ''
severity: 高危
type: 未授权访问
vendor: grafana
product: Grafana
published: '2021-10-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1jxGLtXjSLq4W4Sz2xt7TjH973SkZtdIok3al72D7rE4FGXl5gZ7nDUTUR3cBsn630l3JEYHlrk
references:
- https://stack.chaitin.com/vuldb/detail/b6ac5e57-38fe-4671-9710-9696c2f80448
---

# Grafana 存在未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1jxGLtXjSLq4W4Sz2xt7TjH973SkZtdIok3al72D7rE4FGXl5gZ7nDUTUR3cBsn630l3JEYHlrk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Grafana
- **收录日期**：2021-10-06
- **PoC 状态**：Not yet public

## 描述

Grafana是Grafana实验室的一套提供可视化监控界面的开源监控工具。该工具主要用于监控和分析Graphite、InfluxDB和Prometheus等。 Grafana 存在授权问题漏洞，该漏洞源于在受影响的版本中，未经身份验证和身份验证的用户都可以通过访问路径:/dashboard/snapshot/:key或/api/snapshot/:key来查看具有最低数据库键的快照。如果快照"公共模式"配置设置为true(而默认为false)，未经身份验证的用户可以通过访问路径:/api/snapshot-delete:/deleteKey来删除快照，并使用最低的数据库键。无论快照的“公共模式”设置如何，通过身份验证的用户都可以删除快照.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/b6ac5e57-38fe-4671-9710-9696c2f80448
