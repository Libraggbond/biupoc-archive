---
title: Apache CRLF拒绝服务漏洞
cve: ''
severity: 中危
type: Dos
vendor: apache
product: Apache
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AOfuVb0RChO8UFyPitb1Ourb6Siq5-spGdoMuG024kJzghx-hecA2fi-gMm5uh9HtNiEcSkL
references:
- https://isecurity.huawei.com/security/wiki/ips/detail?threatId=53510
---

# Apache CRLF拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AOfuVb0RChO8UFyPitb1Ourb6Siq5-spGdoMuG024kJzghx-hecA2fi-gMm5uh9HtNiEcSkL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dos
- **影响产品**：Apache
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

Apache2.0版本中存在拒绝服务漏洞，该漏洞是由于Apache在处理大块换行字符是存在错误到值得。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://isecurity.huawei.com/security/wiki/ips/detail?threatId=53510
