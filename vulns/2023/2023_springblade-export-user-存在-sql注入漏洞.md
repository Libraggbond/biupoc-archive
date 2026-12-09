---
title: SpringBlade export-user 存在 SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: spring
product: SpringBlade
published: '2023-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ap5RxtDwAgqKpAo9qSccY0dBp_l2Iep7t5tvTZ_06AuqdVvyyPaJ4YdeCrQDKfzAPmjFzUTyo0P9xmUhiZVbsp152T9dEY_V3A
references:
- https://www.ddpoc.com/DVB-2023-5780.html
---

# SpringBlade export-user 存在 SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ap5RxtDwAgqKpAo9qSccY0dBp_l2Iep7t5tvTZ_06AuqdVvyyPaJ4YdeCrQDKfzAPmjFzUTyo0P9xmUhiZVbsp152T9dEY_V3A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：SpringBlade
- **收录日期**：2023-12-19
- **PoC 状态**：Not yet public

## 描述

SpringBlade v3.2.0 及之前版本框架后台 export-user 路径存在安全漏洞，攻击者利用该漏洞可通过组件customSqlSegment进行SQL注 入攻击，攻击者可将用户名、密码等敏感信息通过 excel 导出。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5780.html
