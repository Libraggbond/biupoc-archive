---
title: Rebuild /filex/read-raw SSRF漏洞
cve: ''
severity: 中危
type: 其他
vendor: apache
product: Apache Struts
published: '2024-01-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/D4ylRO8zJRdWTGk9APdTzOtkucF2UFM3BeL9wrfOTFYS16VhGwQwa8p0zLIGa4fzPWYivwrdfvvIEQ
references:
- https://stack.chaitin.com/vuldb/detail/c77280a2-f005-4eec-931e-5a5a5bde82f9
---

# Rebuild /filex/read-raw SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/D4ylRO8zJRdWTGk9APdTzOtkucF2UFM3BeL9wrfOTFYS16VhGwQwa8p0zLIGa4fzPWYivwrdfvvIEQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Apache Struts
- **收录日期**：2024-01-30
- **PoC 状态**：Not yet public

## 描述

Rebuild是一个高度可定制化的企业管理系统。 Rebuild 3.5.5 版本存在安全漏洞，该漏洞源于组件 HTTP Request Handler 的 readRawText 函数的 url 参数存在服务器端请求伪造漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/c77280a2-f005-4eec-931e-5a5a5bde82f9
