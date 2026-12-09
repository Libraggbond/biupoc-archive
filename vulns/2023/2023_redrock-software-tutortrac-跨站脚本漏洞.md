---
title: Redrock Software TutorTrac 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: Redrock Software TutorTrac
published: '2023-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZeKqkunv0nxDeFQCXtmTKLD9ClfCnRxH2SO6v2lTNXhfHDQKDt8AluRMbv4gxMRPT7rrgO7HyecrX8XXxxVqCkbA4QgOoVp-
references:
- https://stack.chaitin.com/vuldb/detail/5072e612-d880-447a-bed2-d0d957ee4611
---

# Redrock Software TutorTrac 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZeKqkunv0nxDeFQCXtmTKLD9ClfCnRxH2SO6v2lTNXhfHDQKDt8AluRMbv4gxMRPT7rrgO7HyecrX8XXxxVqCkbA4QgOoVp-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Redrock Software TutorTrac
- **收录日期**：2023-02-22
- **PoC 状态**：Not yet public

## 描述

Redrock Software TutorTrac是Redrock Software公司的一个基于 web 的应用程序。 Redrock Software TutorTrac v4.2.170210之前版本存在安全漏洞，攻击者利用该漏洞可以通过精心设计的有效负载注入到访问列表页面的reason 和 location字段,来执行任意 Web 脚本或 HTML。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/5072e612-d880-447a-bed2-d0d957ee4611
