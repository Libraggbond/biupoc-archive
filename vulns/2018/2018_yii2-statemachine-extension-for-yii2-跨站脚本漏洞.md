---
title: Yii2-StateMachine extension for Yii2 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: Yii
published: '2018-06-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pYwZAomuD1Qvp6J-89abOPHNJFMXNyqLGcDngK-7jdEy0bBYIPdvB-MTv0lcQH1vKJg6qLR_IPLQQFgkc7fGhpQpH79g-Snnvi2wJulUkJA
references: []
---

# Yii2-StateMachine extension for Yii2 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pYwZAomuD1Qvp6J-89abOPHNJFMXNyqLGcDngK-7jdEy0bBYIPdvB-MTv0lcQH1vKJg6qLR_IPLQQFgkc7fGhpQpH79g-Snnvi2wJulUkJA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Yii
- **收录日期**：2018-06-13
- **PoC 状态**：Not yet public

## 描述

Yii2-StateMachine extension for Yii2是一套用于演示Yii2框架的演示网站系统。 Yii2-StateMachine extension for Yii2 2.x.x版本中存在跨站脚本漏洞，该漏洞源于程序没有严格的过滤‘role’参数。远程攻击者可‘role’参数利用该漏洞注入JavaScript代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
