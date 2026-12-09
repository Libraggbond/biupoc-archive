---
title: CHANGING IDExpert 操作系统命令注入漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: IDExpert
published: '2024-11-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8RoQrrPlGLiq5s_8z_FJFQ82_Lgrx1FRSIR-1dmHqf_M9ONs1bkYA4ypIU7i3iVLuLI0RjqLksGYsxfsjIW1aBt5ofYQ2cw7DtzM
references: []
---

# CHANGING IDExpert 操作系统命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8RoQrrPlGLiq5s_8z_FJFQ82_Lgrx1FRSIR-1dmHqf_M9ONs1bkYA4ypIU7i3iVLuLI0RjqLksGYsxfsjIW1aBt5ofYQ2cw7DtzM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：IDExpert
- **收录日期**：2024-11-03
- **PoC 状态**：Not yet public

## 描述

CHANGING IDExpert是中国CHANGING公司的一个基于零信任，集成 FIDO、生物识别、MFA 等各种机制的身份验证系统。 CHANGING IDExpert 2.6.1至2.8.1.240620版本存在操作系统命令注入漏洞，该漏洞源于不正确地验证管理员界面中的特定参数，允许具有管理员权限的远程攻击者在服务器上注入和执行操作系统命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
