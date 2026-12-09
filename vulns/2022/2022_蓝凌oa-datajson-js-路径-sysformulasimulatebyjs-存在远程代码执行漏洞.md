---
title: 蓝凌OA /datajson.js 路径 sysFormulaSimulateByJS 存在远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: landray
product: 蓝凌EKP
published: '2022-09-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qN-dyavPRRSSRNqETKc8Y8p1ERWrcxeyC-mqD-bXvvBP9oY9uaGWZiJFmEqOekn44JD6K7WJVQToTm3mwQh9gzihjJduCLfeAjUV5v3DdJVwa5NCnyMq6_Jl2nc3OfXNeG-aS7xDfcYnXFZWsw
references:
- https://stack.chaitin.com/vuldb/detail/51d8519c-5c36-4d66-90df-5cdf3362715f
---

# 蓝凌OA /datajson.js 路径 sysFormulaSimulateByJS 存在远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qN-dyavPRRSSRNqETKc8Y8p1ERWrcxeyC-mqD-bXvvBP9oY9uaGWZiJFmEqOekn44JD6K7WJVQToTm3mwQh9gzihjJduCLfeAjUV5v3DdJVwa5NCnyMq6_Jl2nc3OfXNeG-aS7xDfcYnXFZWsw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：蓝凌EKP
- **收录日期**：2022-09-09
- **PoC 状态**：Not yet public

## 描述

蓝凌OA某些版本 datajson.js 存在未授权访问漏洞， 攻击者可利用 script参数执行Java脚本，从而执行任意代码，控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/51d8519c-5c36-4d66-90df-5cdf3362715f
