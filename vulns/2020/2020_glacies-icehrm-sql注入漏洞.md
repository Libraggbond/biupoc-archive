---
title: Glacies IceHRM SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Glacies IceHRM
published: '2020-07-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/31Wb3OQ1bzz10fUTl37Eku1dQWbbet7BRkH7-UaZg9DWZNHvw51qT1oSLm2KDGQTuXkvfCRPcA
references: []
---

# Glacies IceHRM SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/31Wb3OQ1bzz10fUTl37Eku1dQWbbet7BRkH7-UaZg9DWZNHvw51qT1oSLm2KDGQTuXkvfCRPcA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Glacies IceHRM
- **收录日期**：2020-07-11
- **PoC 状态**：Not yet public

## 描述

Glacies IceHRM是德国Glacies团队的一套人力资源管理系统。该系统包括费用管理、招聘管理、工资管理和休假管理等功能。 Glacies IceHRM 26.6.0.OS版本中的Admin Reports功能存在SQL注入漏洞。该漏洞源于基于数据库的应用缺少对外部输入SQL语句的验证。攻击者可利用该漏洞执行非法SQL命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
