---
title: Grafana 跨站请求伪造漏洞
cve: ''
severity: 高危
type: CSRF
vendor: grafana
product: Grafana
published: '2022-02-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/n2rAaH2AVJcXX2UwQ9feOW8R7eulbgzY6WCSl2xK17DKM3VOwrM1BtKvpFiAbNG0ciWBhxuPTTXuA7I
references:
- https://stack.chaitin.com/vuldb/detail/bbd38d84-2349-45ba-adcf-e177e2335b24
---

# Grafana 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/n2rAaH2AVJcXX2UwQ9feOW8R7eulbgzY6WCSl2xK17DKM3VOwrM1BtKvpFiAbNG0ciWBhxuPTTXuA7I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：CSRF
- **影响产品**：Grafana
- **收录日期**：2022-02-09
- **PoC 状态**：Not yet public

## 描述

Grafana是Grafana实验室的一套提供可视化监控界面的开源监控工具。该工具主要用于监控和分析Graphite、InfluxDB和Prometheus等。 Grafana 中存在跨站请求伪造漏洞，该漏洞源于产品未能充分验证请求是否来自可信用户。攻击者可利用该漏洞进行特权升级。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/bbd38d84-2349-45ba-adcf-e177e2335b24
