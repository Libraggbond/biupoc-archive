---
title: ELOG Project ELOG show_uploader_json 拒绝服务漏洞
cve: ''
severity: 中危
type: Dos
vendor: ''
product: ELOG
published: '2024-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gp9wExMHAESI3nne4Rlaa_MYIl1O-5DDJdo950V0xr07NK3L9QC2mIDa3yAMpJqkyQZeaD7IZlCah6gKIZzeFo0dD8VA1BulUwST9eBs
references: []
---

# ELOG Project ELOG show_uploader_json 拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gp9wExMHAESI3nne4Rlaa_MYIl1O-5DDJdo950V0xr07NK3L9QC2mIDa3yAMpJqkyQZeaD7IZlCah6gKIZzeFo0dD8VA1BulUwST9eBs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dos
- **影响产品**：ELOG
- **收录日期**：2024-04-03
- **PoC 状态**：Not yet public

## 描述

ELOG中存在拒绝服务漏洞。该漏洞是由于应用程序在处理不存在"drop-count"参数的HTTP请求时存在空指针导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
