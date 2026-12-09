---
title: ESRI ArcGIS Earth 路径遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: ''
product: Esri ArcGIS
published: '2021-05-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/i6aHGyWyVqULGvk10MOU7-ih_mNOzmRICk0supCzLlD5zo9Hmjj3i4RMSXqifg20WjOjgbFXXkQHyYeLvg
references:
- https://stack.chaitin.com/vuldb/detail/a9fed1b8-7c57-4ff9-a59b-83f3ef857b8a
---

# ESRI ArcGIS Earth 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/i6aHGyWyVqULGvk10MOU7-ih_mNOzmRICk0supCzLlD5zo9Hmjj3i4RMSXqifg20WjOjgbFXXkQHyYeLvg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Esri ArcGIS
- **收录日期**：2021-05-06
- **PoC 状态**：Not yet public

## 描述

ESRI ArcGIS Earth是美国ESRI公司的一个应用软件。提供可视化，编辑KML并在3D Globe上共享功能。 ArcGIS Earth: 1.11.0 存在安全漏洞，该漏洞源于KMZ文件解析过程中的输入验证错误。远程攻击者可利用该漏洞可以发送专门设计的HTTP请求，并在系统上创建任意文件。远程攻击者可利用该漏洞执行目录遍历攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a9fed1b8-7c57-4ff9-a59b-83f3ef857b8a
