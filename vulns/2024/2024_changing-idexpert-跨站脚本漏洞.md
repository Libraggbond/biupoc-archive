---
title: CHANGING IDExpert 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: Gin
published: '2024-11-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XkBxMe_KCyX7JsGwDCTd2nutb63gbDlsXaFSIylIeLvkUTVOF_vD1VS7inORTtV3eoQWTVMFJ3oPw-DQ4csW
references: []
---

# CHANGING IDExpert 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XkBxMe_KCyX7JsGwDCTd2nutb63gbDlsXaFSIylIeLvkUTVOF_vD1VS7inORTtV3eoQWTVMFJ3oPw-DQ4csW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Gin
- **收录日期**：2024-11-03
- **PoC 状态**：Not yet public

## 描述

CHANGING IDExpert是中国CHANGING公司的一个基于零信任，集成 FIDO、生物识别、MFA 等各种机制的身份验证系统。 CHANGING IDExpert 2.5至2.8版本存在跨站脚本漏洞，该漏洞源于不正确地验证特定功能的参数，允许远程攻击者注入JavaScript代码，并执行反射型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
