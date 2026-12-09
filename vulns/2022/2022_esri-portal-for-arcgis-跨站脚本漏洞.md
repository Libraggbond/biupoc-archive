---
title: Esri Portal For ArcGis 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: Esri Portal For ArcGis
published: '2022-08-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oxVxyApKwJP1R1vEjbYXuPVxAJ6OTXkB8FZrj4KEwL87K76BpHW74f2qmeVavn_vTiZE6gmDWoy4DfzI9Aa1MLAdYpo
references:
- https://stack.chaitin.com/vuldb/detail/1d42cc08-acf3-4867-a645-335616b2f1e7
---

# Esri Portal For ArcGis 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oxVxyApKwJP1R1vEjbYXuPVxAJ6OTXkB8FZrj4KEwL87K76BpHW74f2qmeVavn_vTiZE6gmDWoy4DfzI9Aa1MLAdYpo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Esri Portal For ArcGis
- **收录日期**：2022-08-16
- **PoC 状态**：Not yet public

## 描述

Esri Portal For ArcGis是美国Esri公司的一种允许在组织内与其他人共享地图、场景、应用程序和其他地理信息的组件。 Esri Portal For ArcGis 10.8.1及之前版本存在安全漏洞，该漏洞源于存在一个反射型XSS，远程攻击者可能会诱使用户点击精心制作的链接，从而有可能在受害者的浏览器中执行任意JavaScript代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/1d42cc08-acf3-4867-a645-335616b2f1e7
