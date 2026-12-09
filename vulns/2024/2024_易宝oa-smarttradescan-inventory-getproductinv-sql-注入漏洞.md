---
title: 易宝OA /SmartTradeScan/Inventory/GetProductInv SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 易宝
product: 易宝OA
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yFv_1D8n-qf7bBj9983nbsylM1Fn_OM2rbA_GBtAdEdDaQti2D_1iFkkqUxYRB1c9xj1cfqJ3b5u53cBISe8usFsnOLfxEosKRDFAeqc04E2W8LTMUFfeURU
references: []
---

# 易宝OA /SmartTradeScan/Inventory/GetProductInv SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yFv_1D8n-qf7bBj9983nbsylM1Fn_OM2rbA_GBtAdEdDaQti2D_1iFkkqUxYRB1c9xj1cfqJ3b5u53cBISe8usFsnOLfxEosKRDFAeqc04E2W8LTMUFfeURU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：易宝OA
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

易宝OA系统是一种专门为企业和机构的日常办公工作提供服务的综合性软件平台，具有信息管理、 流程管理 、知识管理(档案和业务管理)、协同办公等多种功能。易宝OA &nbsp;/SmartTradeScan/Inventory/GetProductInv接口处存在SQL注入漏洞，未经身份认证的攻击者可以通过此漏洞获取数据库敏感信息，用户名密码等凭据，进一步利用可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
