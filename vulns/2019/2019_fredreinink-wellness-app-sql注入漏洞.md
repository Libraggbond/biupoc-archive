---
title: FredReinink Wellness-app SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: FredReinink Wellnessapp
published: '2019-08-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/e-jk5_UM2fW_xmtMgcFY_2owunyMScKTwDf6OL4xkY5ZMkprPl8hqB3rPQkQbIsZF4tZVBrADorEBaLfWtPnJeQ
references:
- https://stack.chaitin.com/vuldb/detail/e0a9b127-8fda-4288-be5f-8418fe2d23e5
---

# FredReinink Wellness-app SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e-jk5_UM2fW_xmtMgcFY_2owunyMScKTwDf6OL4xkY5ZMkprPl8hqB3rPQkQbIsZF4tZVBrADorEBaLfWtPnJeQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：FredReinink Wellnessapp
- **收录日期**：2019-08-27
- **PoC 状态**：Not yet public

## 描述

FredReinink Wellness-app是一款基于Web的健身跟踪应用程序。 FredReinink Wellness-app 2019-06-19之前版本中存在SQL注入漏洞。该漏洞源于基于数据库的应用缺少对外部输入SQL语句的验证。攻击者可利用该漏洞执行非法SQL命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/e0a9b127-8fda-4288-be5f-8418fe2d23e5
