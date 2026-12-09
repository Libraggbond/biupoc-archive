---
title: Rocket Servergraph管理中心userRequest和tsmRequest参数命令执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: ''
product: Rocket Servergraph
published: '2024-06-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/X1qsPM-nOE_GD32T06yxOyhN5y8ljVPWjqLTKQrELR1CV7Ih9Zoi1Ul45IgjbdeRRnyej_QCvDtVqnQKIBseZhVkRF5v-IhcQRvIqN4-NQ3Ig9Ood0EU9wEwLm03hK0fJvYE
references: []
---

# Rocket Servergraph管理中心userRequest和tsmRequest参数命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X1qsPM-nOE_GD32T06yxOyhN5y8ljVPWjqLTKQrELR1CV7Ih9Zoi1Ul45IgjbdeRRnyej_QCvDtVqnQKIBseZhVkRF5v-IhcQRvIqN4-NQ3Ig9Ood0EU9wEwLm03hK0fJvYE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Rocket Servergraph
- **收录日期**：2024-06-21
- **PoC 状态**：Not yet public

## 描述

Rocket Servergraph中存在多个命令执行漏洞。这些漏洞是由于应用程序在处理userRequest和tsmRequest的请求时，对请求中的的参数验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
