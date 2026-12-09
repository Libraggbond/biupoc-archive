---
title: Jboss-反序列化漏洞
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: ''
product: Jboss
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gp36gZmhnWsNULcST5EU0VQz8rrQgwhQMSjyRJcvILJXMc8ctMa82unb547dPtylrg
references:
- https://www.ddpoc.com/DVB-2021-1145.html
---

# Jboss-反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gp36gZmhnWsNULcST5EU0VQz8rrQgwhQMSjyRJcvILJXMc8ctMa82unb547dPtylrg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：Jboss
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Jboss 【漏洞描述】反序列号漏洞。该漏洞的出现的根源在CommonsCollections组件中对于集合的操作存在可以进行反射调用的方法,并且该方法在相关对象反序列化时并未进行任何校验，导致远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1145.html
