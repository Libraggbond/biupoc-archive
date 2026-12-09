---
title: 泛微e-cology BrowserAction 前台SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 泛微
product: 泛微e-cology BrowserAction
published: '2024-09-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pNHcGSx5604aGrG1c66vgPQUTK-gw-mk7pelm-_JkLoaLTJ__czANPyEjdrdkvVk-g7ZHU-z3FkDGZ_xb8dEvxvosmJHIrg-d0zmwDY
references: []
---

# 泛微e-cology BrowserAction 前台SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pNHcGSx5604aGrG1c66vgPQUTK-gw-mk7pelm-_JkLoaLTJ__czANPyEjdrdkvVk-g7ZHU-z3FkDGZ_xb8dEvxvosmJHIrg-d0zmwDY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：泛微e-cology BrowserAction
- **收录日期**：2024-09-25
- **PoC 状态**：Not yet public

## 描述

该漏洞存在于泛微e-cology的/weaver/weaver.formmode.servelt.BrowserAction接口。其处理函数接受URI参数中的formId参数值，直接拼接进行SQL语句执行，导致漏洞的产生。攻击者可利用该漏洞获取数据库敏感信息以及服务器控制权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
