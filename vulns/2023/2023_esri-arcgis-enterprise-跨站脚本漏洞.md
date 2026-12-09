---
title: Esri ArcGIS Enterprise 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: Esri ArcGIS
published: '2023-07-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0Qc-P-iwg9Eb4Cgpa7DX5VROGy-l8Nqs_zh4MXei0twkpkuLMminQmkElaguBwY3W8O83dyAYe1kcV38vGMXfaUDxms
references:
- https://stack.chaitin.com/vuldb/detail/93891ee5-97e4-4d65-bb38-902976cb8333
---

# Esri ArcGIS Enterprise 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0Qc-P-iwg9Eb4Cgpa7DX5VROGy-l8Nqs_zh4MXei0twkpkuLMminQmkElaguBwY3W8O83dyAYe1kcV38vGMXfaUDxms) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Esri ArcGIS
- **收录日期**：2023-07-22
- **PoC 状态**：Not yet public

## 描述

Esri ArcGIS Enterprise是美国环境系统研究所（Esri）公司的一套GIS（地理信息系统）的基础软件系统。该系统支持制图和可视化、分析以及数据管理等。 Esri ArcGIS Enterprise 10.8.1至10.9版本存在跨站脚本漏洞，该漏洞源于于存在跨站脚本（XSS）漏洞。攻击可利用该漏洞诱导用户点击恶意链接，并在受害者浏览器中执行任意JavaScript代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/93891ee5-97e4-4d65-bb38-902976cb8333
