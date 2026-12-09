---
title: Spring Framework spring-messaging 模块代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: vmware
product: Spring Framework
published: '2024-05-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/K0y5_T80Xvic18tBhu81TGBthyk5VcKnlV8A0rB2gXG6zVQTma9BYPujupNaEUfuEfxHgk8t1tzrA8xBqdnI9YLDqmNyckUSVM9vp7Xrng
references: []
---

# Spring Framework spring-messaging 模块代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/K0y5_T80Xvic18tBhu81TGBthyk5VcKnlV8A0rB2gXG6zVQTma9BYPujupNaEUfuEfxHgk8t1tzrA8xBqdnI9YLDqmNyckUSVM9vp7Xrng) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Spring Framework
- **收录日期**：2024-05-17
- **PoC 状态**：Not yet public

## 描述

Spring Framework中存在远程代码执行漏洞。该漏洞是由于spring-messaging模块对STOMP broker的输入验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
