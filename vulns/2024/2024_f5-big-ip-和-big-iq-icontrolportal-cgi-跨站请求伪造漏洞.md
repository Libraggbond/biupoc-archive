---
title: F5 BIG-IP 和 BIG-IQ iControlPortal.cgi 跨站请求伪造漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: f5
product: F5 BIG-IP和BIG-IQ
published: '2024-03-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jg7PA4Vem9t5WUqhcrtAcOvczQl7O9sQMfVvSBoWZSV_9DNKqCy8A-YqTtePo7XzTzpjwpCst1Opu0U-WCnhJwViNA7NItq5U35ZUgDVckPLyLwEpdQ
references: []
---

# F5 BIG-IP 和 BIG-IQ iControlPortal.cgi 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jg7PA4Vem9t5WUqhcrtAcOvczQl7O9sQMfVvSBoWZSV_9DNKqCy8A-YqTtePo7XzTzpjwpCst1Opu0U-WCnhJwViNA7NItq5U35ZUgDVckPLyLwEpdQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：F5 BIG-IP和BIG-IQ
- **收录日期**：2024-03-07
- **PoC 状态**：Not yet public

## 描述

F5 BIG-IP 和 BIG-IQ 存在跨站请求伪造漏洞，此漏洞是由于终端iControlPortal.cgi未受到CSRF保护，不要求请求包含正确的Content-Type，或者其他类型的传统SOAP API保护方式所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
