---
title: dillinger /factory/fetch_pdf 命令执行漏洞
cve: ''
severity: 严重
type: AI,命令执行
vendor: ''
product: dillinger
published: '2025-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hukPQKw3kER9a7_fz-gtvfYR-pDGHT_1x9dEotM3y80B33fZfTnoKhRnh8U6rdx_4RD7tqLpCyNFXWlhDjk1XyuLz_8sBb6CJZs
references:
- https://github.com/joemccann/dillinger/issues/885
- https://github.com/joemccann/dillinger/issues/897
- https://github.com/linuxserver-archive/docker-dillinger/issues/2
- https://github.com/joemccann/dillinger
- https://github.com/joemccann/dillinger/issues/915
---

# dillinger /factory/fetch_pdf 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hukPQKw3kER9a7_fz-gtvfYR-pDGHT_1x9dEotM3y80B33fZfTnoKhRnh8U6rdx_4RD7tqLpCyNFXWlhDjk1XyuLz_8sBb6CJZs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：AI,命令执行
- **影响产品**：dillinger
- **收录日期**：2025-12-12
- **PoC 状态**：Not yet public

## 描述

dillinger的/factory/fetch_pdf接口存在命令执行漏洞。攻击者可以通过构造恶意请求，在受影响的服务器上执行任意命令，可能导致服务器被完全控制、数据泄露或系统崩溃等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/joemccann/dillinger/issues/885
- https://github.com/joemccann/dillinger/issues/897
- https://github.com/linuxserver-archive/docker-dillinger/issues/2
- https://github.com/joemccann/dillinger
- https://github.com/joemccann/dillinger/issues/915
