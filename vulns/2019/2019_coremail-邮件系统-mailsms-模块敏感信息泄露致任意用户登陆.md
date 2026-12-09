---
title: Coremail 邮件系统 mailsms 模块敏感信息泄露致任意用户登陆
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: ''
product: Coremail
published: '2019-06-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mkbUAiLjofWgSyZ37qMdqW47v0IanGu8JWVIoWVnMsmxWVIzBcxPjTJBIEiWK0khrpdDXX8v1lhIThVch62k9LhEeLDxk1TwJd3vtsG10LEHMLhnd83d6o2r-q9hXP5CWc0PusmD
references:
- https://stack.chaitin.com/vuldb/detail/54d4b421-c6d8-47cc-b4e0-bcb7d67c8173
---

# Coremail 邮件系统 mailsms 模块敏感信息泄露致任意用户登陆

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mkbUAiLjofWgSyZ37qMdqW47v0IanGu8JWVIoWVnMsmxWVIzBcxPjTJBIEiWK0khrpdDXX8v1lhIThVch62k9LhEeLDxk1TwJd3vtsG10LEHMLhnd83d6o2r-q9hXP5CWc0PusmD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Coremail
- **收录日期**：2019-06-15
- **PoC 状态**：Not yet public

## 描述

Coremail中的mailsms模块存在信息泄露漏洞。攻击者可通过远程访问URL地址利用该漏洞获知Coremail服务器的系统配置文件，造成数据库连接参数等系统敏感配置信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/54d4b421-c6d8-47cc-b4e0-bcb7d67c8173
