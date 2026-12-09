---
title: 用友NC /runStateServlet/doPost SQL 注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2024-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6eiuOZ3G_pDPIylmD7ciIVzB5ys6I4LDo6ZcahRnB2CUDMmBwhpid6yjeD5aQZFCGdVSWad6dMKKCOVVBUDqaoiWTzV-BII1iak
references: []
---

# 用友NC /runStateServlet/doPost SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6eiuOZ3G_pDPIylmD7ciIVzB5ys6I4LDo6ZcahRnB2CUDMmBwhpid6yjeD5aQZFCGdVSWad6dMKKCOVVBUDqaoiWTzV-BII1iak) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2024-11-15
- **PoC 状态**：Not yet public

## 描述

用友NC是一款企业级ERP软件。作为一种信息化管理工具，用友NC提供了一系列业务管理模块，包括财务会计、采购管理、销售管理、物料管理、生产计划和人力资源管理等，帮助企业实现数字化转型和高效管理。&nbsp;用友NC /portal/pt/servlet/runStateServlet接口存在SQL注入漏洞，攻击者通过利用SQL注入漏洞配合数据库xp_cmdshell可以执行任意命令，从而控制服务器。经过分析与研判，该漏洞利用难度低，建议尽快修复。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
