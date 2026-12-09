---
title: Esri Arcgis Server SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: Esri ArcGIS
published: '2021-12-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Mj9EQ4ek2cNRUWUz-htal-BXhZ5LIrIpGwpDbuSUGO09aL3hoqUaWj6u5gmoDkm6KHSeSGeEWzeUDcw
references:
- https://stack.chaitin.com/vuldb/detail/a974d21b-0fe5-4b53-91b5-e97f64b3a177
---

# Esri Arcgis Server SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Mj9EQ4ek2cNRUWUz-htal-BXhZ5LIrIpGwpDbuSUGO09aL3hoqUaWj6u5gmoDkm6KHSeSGeEWzeUDcw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：Esri ArcGIS
- **收录日期**：2021-12-07
- **PoC 状态**：Not yet public

## 描述

Esri Arcgis Server是美国Esri公司的一个面向Web的可用于提供地理位置服务的企业级软件平台。 Esri ArcGIS Server存在SQL注入漏洞，该漏洞源于基于数据库的应用缺少对外部输入SQL语句的验证。攻击者可利用该漏洞执行非法SQL命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a974d21b-0fe5-4b53-91b5-e97f64b3a177
