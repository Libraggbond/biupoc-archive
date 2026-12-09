---
title: Grafana 存在敏感信息泄露
cve: ''
severity: 严重
type: 敏感信息泄露
vendor: grafana
product: Grafana
published: '2022-03-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Rep6stBIR4afW65qHLK5I4sKaBkZeaxXQxzpbBOwrkOVPflW8CCukJLTeVJYbz5K_KovA4tYZ0qdFWo
references:
- https://stack.chaitin.com/vuldb/detail/a827202c-a48f-403c-9900-da33156318b5
---

# Grafana 存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Rep6stBIR4afW65qHLK5I4sKaBkZeaxXQxzpbBOwrkOVPflW8CCukJLTeVJYbz5K_KovA4tYZ0qdFWo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：敏感信息泄露
- **影响产品**：Grafana
- **收录日期**：2022-03-22
- **PoC 状态**：Not yet public

## 描述

Grafana是Grafana实验室的一套提供可视化监控界面的开源监控工具。该工具主要用于监控和分析Graphite、InfluxDB和Prometheus等。 Grafana 7.3.4版本及之前版本存在安全漏洞，该漏洞源于Grafana 7.3.4版本及之前版本与 Zabbix 集成时，Zabbix 密码可以在 api_jsonrpc.php HTML 源代码中找到。当用户登录或注册时，可以右键查看源码，使用Ctrl-F在api_jsonrpc.php中搜索password，可以发现Zabbix的账号密码和URL地址。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a827202c-a48f-403c-9900-da33156318b5
