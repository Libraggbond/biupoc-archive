---
title: Apache Tomcat ChunkedInputFilter畸形Chunk Size拒绝服务漏洞
cve: ''
severity: 中危
type: Dos
vendor: apache
product: Apache Tomcat
published: '2024-06-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/icr44td4VCrPLd6aovyXZEfB0SsUdzM_REYGDFh2ahyP83_AnacC9zOj9zF_WFPh63j3XPgfeC2d8qn9BXn8o-QYY0u0cus3hL-d9pDyjBG8_AbKk4wkmHs
references: []
---

# Apache Tomcat ChunkedInputFilter畸形Chunk Size拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/icr44td4VCrPLd6aovyXZEfB0SsUdzM_REYGDFh2ahyP83_AnacC9zOj9zF_WFPh63j3XPgfeC2d8qn9BXn8o-QYY0u0cus3hL-d9pDyjBG8_AbKk4wkmHs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dos
- **影响产品**：Apache Tomcat
- **收录日期**：2024-06-21
- **PoC 状态**：Not yet public

## 描述

Apache Tomcat应用服务器存在拒绝服务漏洞，此漏洞是由于未正确限制HTTP请求中的Chunk Size导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
