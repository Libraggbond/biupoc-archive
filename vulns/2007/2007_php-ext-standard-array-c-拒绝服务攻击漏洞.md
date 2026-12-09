---
title: PHP ext/standard/array.c 拒绝服务攻击漏洞
cve: ''
severity: 低危
type: 未授权访问
vendor: php
product: PHP
published: '2007-05-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KtKwe0CahScB0JsS6B6SWQrQU4Z9BOutFKGnI3i2KjBuS4xZdSruKhZNmdcv1ftG1hp2RS6PtUdhqbfqhuUeWxqE64wbcS2NuN_LvQ
references:
- https://stack.chaitin.com/vuldb/detail/5f087057-847b-44dc-8a97-e9cd0be4b579
---

# PHP ext/standard/array.c 拒绝服务攻击漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KtKwe0CahScB0JsS6B6SWQrQU4Z9BOutFKGnI3i2KjBuS4xZdSruKhZNmdcv1ftG1hp2RS6PtUdhqbfqhuUeWxqE64wbcS2NuN_LvQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2007-05-24
- **PoC 状态**：Not yet public

## 描述

PHP 的ext/standard/array.c中的array_fill函数允许视情况而定的攻击者借助一个大num值，引起拒绝服务攻击(内存消耗)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/5f087057-847b-44dc-8a97-e9cd0be4b579
