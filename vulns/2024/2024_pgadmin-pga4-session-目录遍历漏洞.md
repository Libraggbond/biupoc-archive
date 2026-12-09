---
title: PgAdmin pga4_session 目录遍历漏洞
cve: ''
severity: 高危
type: Dir-traversal
vendor: ''
product: pgAdmin
published: '2024-08-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IaPfJSjgbPrdAEgizTUEeuRY4jqXXl-v27O9c68dEtjI6Bzr6J-P65aqSbabv06aADa3zUELtCWzrVmRSpIN-g
references: []
---

# PgAdmin pga4_session 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IaPfJSjgbPrdAEgizTUEeuRY4jqXXl-v27O9c68dEtjI6Bzr6J-P65aqSbabv06aADa3zUELtCWzrVmRSpIN-g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Dir-traversal
- **影响产品**：pgAdmin
- **收录日期**：2024-08-14
- **PoC 状态**：Not yet public

## 描述

PgAdmin 8.3以及之前的版本中存在目录遍历漏洞。该漏洞是由于对cookie参数数据校验不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
