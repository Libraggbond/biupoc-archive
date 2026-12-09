---
title: F5 Nginx HTTP2 Rapid Reset 拒绝服务漏洞
cve: ''
severity: 高危
type: Dos
vendor: nginx
product: Gin
published: '2024-04-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MoFuDhtv62d7N5hT4S63FHwrZUkSmegviV0_7hDenZDN61cSrVzbWjVr_csMR2xtYvEVg6nGK1C7KDk8to8GC-Xti50z3A
references: []
---

# F5 Nginx HTTP2 Rapid Reset 拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MoFuDhtv62d7N5hT4S63FHwrZUkSmegviV0_7hDenZDN61cSrVzbWjVr_csMR2xtYvEVg6nGK1C7KDk8to8GC-Xti50z3A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Dos
- **影响产品**：Gin
- **收录日期**：2024-04-18
- **PoC 状态**：Not yet public

## 描述

Nginx中存在拒绝服务漏洞. 此漏洞是由于HTTP/2 Rapid Reset攻击导致的资源耗尽导致的。该漏洞的根本原因在于HTTP/2规范，但Nginx没有实施足够的缓解措施来防止此类攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
