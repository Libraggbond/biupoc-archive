---
title: Redis-Commander弱口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: redis
product: Redis
published: '2024-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qRuYaaWoVPgncMSiObUN3SN2FhGW8m8_a8CmtI7eTsJ-YdRMrYGoKRej3vMpzSL5pYpmakZBrA
references:
- https://stack.chaitin.com/vuldb/detail/8325e471-c7eb-4d80-a4d6-c662e535d012
---

# Redis-Commander弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qRuYaaWoVPgncMSiObUN3SN2FhGW8m8_a8CmtI7eTsJ-YdRMrYGoKRej3vMpzSL5pYpmakZBrA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Redis
- **收录日期**：2024-04-30
- **PoC 状态**：Not yet public

## 描述

Redis web管理工具，使用node js编写，当攻击者使用爆破出的账号密码后，攻击者可控制redis，以及获取其中敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/8325e471-c7eb-4d80-a4d6-c662e535d012
