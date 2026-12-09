---
title: Go http pprof 存在信息泄漏漏洞
cve: ''
severity: 中危
type: 信息泄漏
vendor: ''
product: pprof
published: '2024-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9vHGi62MFS9tzbPJTaulJpeHqE0vv1z5KH-p3_5354H3hUnT3XylmLK3RFcLjNQz2tjCR9KsjpFtUvElzw
references: []
---

# Go http pprof 存在信息泄漏漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9vHGi62MFS9tzbPJTaulJpeHqE0vv1z5KH-p3_5354H3hUnT3XylmLK3RFcLjNQz2tjCR9KsjpFtUvElzw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：pprof
- **收录日期**：2024-08-19
- **PoC 状态**：Not yet public

## 描述

golang-pprof 是Go项目中常用的工具，当导入后会自动注册诸如 /debug/pprof/的端点。攻击者可通过未授权访问这些端点获取敏感信息。攻击者可通过未授权访问这些端点获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
