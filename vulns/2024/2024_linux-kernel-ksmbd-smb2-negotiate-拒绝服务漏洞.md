---
title: Linux Kernel ksmbd SMB2_NEGOTIATE 拒绝服务漏洞
cve: ''
severity: 高危
type: Dos
vendor: ''
product: Linux Kernel ksmbd
published: '2024-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UOi2jyqffGn9MqyDGt-3uGCZd0WbshI2lhofNAbUCFVgbYfvg_b1aGx1_IRSsWKPrkG6zNlFT5EFrbLZex5EcqpKsmoK72sqdV6vYD4
references: []
---

# Linux Kernel ksmbd SMB2_NEGOTIATE 拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UOi2jyqffGn9MqyDGt-3uGCZd0WbshI2lhofNAbUCFVgbYfvg_b1aGx1_IRSsWKPrkG6zNlFT5EFrbLZex5EcqpKsmoK72sqdV6vYD4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Dos
- **影响产品**：Linux Kernel ksmbd
- **收录日期**：2024-03-21
- **PoC 状态**：Not yet public

## 描述

Linux内核的一部分ksmbd中存在拒绝服务漏洞。该漏洞是由于处理SMB2_NEGOTIATE请求时未能释放内核内存导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
