---
title: Yii Framework ‘Search’ Form Field SQL注入漏洞
cve: ''
severity: 低危
type: SQL注入
vendor: ''
product: Yii
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Y00rAh4q0qp5-I51CunlBLbzFPEQOrmnbO28ahkaNNw7_V7f3njQBIoHGJyvsUD8S2PnkPtgQZA8WVWBjxz0FDznklN0oIs_u74A8RVd
references: []
---

# Yii Framework ‘Search’ Form Field SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Y00rAh4q0qp5-I51CunlBLbzFPEQOrmnbO28ahkaNNw7_V7f3njQBIoHGJyvsUD8S2PnkPtgQZA8WVWBjxz0FDznklN0oIs_u74A8RVd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：SQL注入
- **影响产品**：Yii
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Yii Framework是Yii团队开发的一套基于组件、用于开发大型Web应用的高性能PHP框架。 Yii Framework中存在SQL注入漏洞，该漏洞源于对用户提供的数据使用SQL查询之前没有充分的验证。攻击者利用该漏洞控制应用程序，访问或修改数据，或利用底层数据库中潜在的漏洞。Yii Framework 1.1.8版本中存在漏洞，其他版本也可能受到影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
