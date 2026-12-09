---
title: 商混ERP系统 DictionaryEdit.aspx 页面存在SQL注入
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 商混ERP系统
published: '2023-05-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/d69wUz_7751aP-VaLyVA_RvTf6Zu0gCEiVuXSx8wJ5fKFb4mHdTaaifGDhPoffqSKp7WsjzH-5-wfJGGMuenhMnUW2jB6sxRRBw4za_NX9gKcBOX
references:
- https://gobysec.net/updates#SQL
---

# 商混ERP系统 DictionaryEdit.aspx 页面存在SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/d69wUz_7751aP-VaLyVA_RvTf6Zu0gCEiVuXSx8wJ5fKFb4mHdTaaifGDhPoffqSKp7WsjzH-5-wfJGGMuenhMnUW2jB6sxRRBw4za_NX9gKcBOX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：商混ERP系统
- **收录日期**：2023-05-11
- **PoC 状态**：Not yet public

## 描述

杭州荷花软件有限公司开发的商混ERP系统。这套系统主要是处理建筑公司或者各项工程的搅拌站管理，内部含有销售模块、生产管理模块、实验室模块、人员管理等，该公司的商品混凝土ERP系统/Sys/DictionaryEdit.aspx处dict_key参数存在SQL报错注入漏洞，攻击者可通过该漏洞获取数据库权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#SQL
