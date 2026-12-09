---
title: Django SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: djangoproject
product: Django
published: '2022-07-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UdiOb-mczFrh5BxcTi9s4Z8Nuqac6CDjnWHNSSGnZPtfNW7e7Gn78OPq_mU3FDE
references:
- https://stack.chaitin.com/vuldb/detail/9b12b8d9-8b04-4b49-8e72-3ea8c0c38a91
---

# Django SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UdiOb-mczFrh5BxcTi9s4Z8Nuqac6CDjnWHNSSGnZPtfNW7e7Gn78OPq_mU3FDE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：Django
- **收录日期**：2022-07-06
- **PoC 状态**：Not yet public

## 描述

Django是Django基金会的一套基于Python语言的开源Web应用框架。该框架包括面向对象的映射器、视图系统、模板系统等。 Django 3.2.14 版本之前 3.2 版本和 4.0.6 版本之前的 4.0 版本存在SQL注入漏洞，该漏洞源于如果将不受信任的数据用作 kind/lookup_name 值，则 Trunc() 和 Extract() 数据库函数会受到 SQL 注入的影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/9b12b8d9-8b04-4b49-8e72-3ea8c0c38a91
