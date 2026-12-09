---
title: Linux Kernel ksmbd Compounded Request Handling 空指针引用漏洞
cve: ''
severity: 高危
type: Dos
vendor: ''
product: Linux Kernel
published: '2024-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gBxsxIpkZVlYRsBT6n-m8bhA1jw1nykVGtEOoyvz9XUr8hMthPfCmskXwH0GtpoRRHkWyni38wbEE66mnCFPLZDLwYjrEBr0jZS1exDZUjYcmoOECDKyXs-OdoZ69aY
references: []
---

# Linux Kernel ksmbd Compounded Request Handling 空指针引用漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gBxsxIpkZVlYRsBT6n-m8bhA1jw1nykVGtEOoyvz9XUr8hMthPfCmskXwH0GtpoRRHkWyni38wbEE66mnCFPLZDLwYjrEBr0jZS1exDZUjYcmoOECDKyXs-OdoZ69aY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Dos
- **影响产品**：Linux Kernel
- **收录日期**：2024-03-14
- **PoC 状态**：Not yet public

## 描述

Linux Kernel ksmbd中存在空指针引用漏洞。此漏洞是由于处理复合请求时对用户输入的数据验证失败所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
