---
title: Hive Metastore 弱口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: ''
product: Hive Metastore
published: '2024-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VlcFnVD4J9XfayxuRJYjbJftj6wLIibEyXnAIrWBoNedJmGwbxwM-6_eOTPWbDwkKJbL5S6uDg
references:
- https://stack.chaitin.com/vuldb/detail/862dffea-679f-4cf0-a5bd-db4e48f47687
---

# Hive Metastore 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VlcFnVD4J9XfayxuRJYjbJftj6wLIibEyXnAIrWBoNedJmGwbxwM-6_eOTPWbDwkKJbL5S6uDg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Hive Metastore
- **收录日期**：2024-04-30
- **PoC 状态**：Not yet public

## 描述

Hive Metastore (HMS)提供了一个单一的元数据存储库，您可以快速分析以做出有根据的、数据驱动的决策。它是许多数据湖系统的重要组成部分。当密码认证配置不当时，攻击者可以通过弱口令登录该系统，从而获取大量敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/862dffea-679f-4cf0-a5bd-db4e48f47687
