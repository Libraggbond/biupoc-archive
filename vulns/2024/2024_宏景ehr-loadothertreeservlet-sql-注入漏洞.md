---
title: 宏景eHR /LoadOtherTreeServlet SQL 注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: 宏景
product: 宏景eHR
published: '2024-11-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XkTL1pK1uWG1zAZJrB_ajqL8k9wcLMQXJw6apJHZ3wocT4xKgfCc48_5Z6YZPUIy7s8FB9lPlUdkQCbp_cqX03FNObwH2vQJyqXs
references: []
---

# 宏景eHR /LoadOtherTreeServlet SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XkTL1pK1uWG1zAZJrB_ajqL8k9wcLMQXJw6apJHZ3wocT4xKgfCc48_5Z6YZPUIy7s8FB9lPlUdkQCbp_cqX03FNObwH2vQJyqXs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：宏景eHR
- **收录日期**：2024-11-01
- **PoC 状态**：Not yet public

## 描述

宏景eHR人力资源管理软件是一款人力资源管理与数字化应用相融合，满足动态化、协同化、流程化、战略化需求的软件。宏景eHR LoadOtherTreeServlet 接口处存在SQL注入漏洞，未经身份验证的远程攻击者通过利用SQL注入漏洞配合数据库xp_cmdshell可以执行任意命令，从而控制服务器。经过分析与研判，该漏洞利用难度低，建议尽快修复。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
