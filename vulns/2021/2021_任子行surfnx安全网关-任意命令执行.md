---
title: 任子行SURFNX安全网关-任意命令执行
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: 任子行SURFNX安全网关
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/d8TwxDq_1Kuz-JMc4s-wX0JJf4igY_OWOb10_hDm6y_O6CKAC3eQNNIs-2WgxayWBEIob5cThYBV0z3ZcbHeLhF-gYdKFKZiVw
references:
- https://www.ddpoc.com/DVB-2021-1406.html
---

# 任子行SURFNX安全网关-任意命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/d8TwxDq_1Kuz-JMc4s-wX0JJf4igY_OWOb10_hDm6y_O6CKAC3eQNNIs-2WgxayWBEIob5cThYBV0z3ZcbHeLhF-gYdKFKZiVw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：任子行SURFNX安全网关
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】任子行SURFNX安全网关 【漏洞描述】由于开发人员编写源码，没有针对代码中可执行的特殊函数入口做过滤，导致客户端可以提交恶意构造语句提交，并交由服务器端执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1406.html
