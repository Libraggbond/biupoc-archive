---
title: Apache Spark shell doAs 命令注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: apache
product: Apache Spark
published: '2024-05-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YHl7oGe_FDBdtekJQ7WmD72geo1g25-nWDdGsGaPzjF__lJ9yF4F0oXgJ7JvB3Wh4u80irYJsEbYu2LiMbK4dRrkq9hh
references: []
---

# Apache Spark shell doAs 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YHl7oGe_FDBdtekJQ7WmD72geo1g25-nWDdGsGaPzjF__lJ9yF4F0oXgJ7JvB3Wh4u80irYJsEbYu2LiMbK4dRrkq9hh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：Apache Spark
- **收录日期**：2024-05-31
- **PoC 状态**：Not yet public

## 描述

Apache Spark shell存在命令注入漏洞。该漏洞是由于启用ACL时，应用程序对请求数据验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
