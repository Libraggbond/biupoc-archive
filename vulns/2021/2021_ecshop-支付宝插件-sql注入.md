---
title: ECShop 支付宝插件-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: SHOP++
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eTKw8ZTgw1Z-nN59myoemmKi-iIqBRbgmboyO834_AGG7OZ4Z-z4UyYqaw7_g0I4PxEk1ox6OdzBG-o
references:
- https://www.ddpoc.com/DVB-2021-942.html
---

# ECShop 支付宝插件-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eTKw8ZTgw1Z-nN59myoemmKi-iIqBRbgmboyO834_AGG7OZ4Z-z4UyYqaw7_g0I4PxEk1ox6OdzBG-o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：SHOP++
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】ECShop 【漏洞描述】 由于使用了str_replace函数做字符串替换,导致能绕过单引号的限制构造出sql注入语句。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-942.html
