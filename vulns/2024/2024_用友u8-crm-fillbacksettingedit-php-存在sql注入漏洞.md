---
title: 用友U8+ CRM fillbacksettingedit.php 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8+
published: '2024-09-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sMq_C3OPaE9QcoaN2b4YcDFiBHjqyxhZAFKuEzYLr0WkvIovAEKKIJFvwUns8GVqJvlRzxCdV8CKRrPaVyhIFrLvqE6seR7a7pMa2QTmXg-M8q_9ZS8
references: []
---

# 用友U8+ CRM fillbacksettingedit.php 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sMq_C3OPaE9QcoaN2b4YcDFiBHjqyxhZAFKuEzYLr0WkvIovAEKKIJFvwUns8GVqJvlRzxCdV8CKRrPaVyhIFrLvqE6seR7a7pMa2QTmXg-M8q_9ZS8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8+
- **收录日期**：2024-09-26
- **PoC 状态**：Not yet public

## 描述

用友 U8 CRM客户关系管理系统 fillbacksettingedit.php文件存在SQL注入漏洞，未经身份验证的攻击者通过漏洞执行任意SQL语句，调用xp_cmdshell写入后门文件，执行任意代码，从而获取到服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
