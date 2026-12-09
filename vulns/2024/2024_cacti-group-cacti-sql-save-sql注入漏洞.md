---
title: Cacti Group Cacti sql_save SQL注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: cacti
product: Cacti
published: '2024-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/G54_UV4ghFLtdFliEmAERZnZmuAyDsLR7FR37TVhd_2cByTcTdmEQK5IMX6awGaZVWe-t--0j7DCOsWml2BwGw
references: []
---

# Cacti Group Cacti sql_save SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/G54_UV4ghFLtdFliEmAERZnZmuAyDsLR7FR37TVhd_2cByTcTdmEQK5IMX6awGaZVWe-t--0j7DCOsWml2BwGw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：Cacti
- **收录日期**：2024-03-14
- **PoC 状态**：Not yet public

## 描述

Cacti是一套开源的网络流量监测和分析工具，工具中存在sql注入漏洞。此漏洞是由于调用sql_save函数时未充分验证用户提供的输入所导致的

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
