---
title: PHP sqlite_single_query和sqlite_array_query函数SQL注入漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: php
product: PHP
published: '2010-05-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TP7llmjX6YvMZb3U826LUERhdyCyKrmABmUCL2zmDjaX-P0lAf1KcA1uJBxBwWXIV5RXLdk45RolFLPVFbVnrb9bgOlXrTe0CBqWNWWrWbI
references:
- https://stack.chaitin.com/vuldb/detail/5bf3fde2-5795-4999-8f7f-0dc1347d4411
---

# PHP sqlite_single_query和sqlite_array_query函数SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TP7llmjX6YvMZb3U826LUERhdyCyKrmABmUCL2zmDjaX-P0lAf1KcA1uJBxBwWXIV5RXLdk45RolFLPVFbVnrb9bgOlXrTe0CBqWNWWrWbI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：PHP
- **收录日期**：2010-05-08
- **PoC 状态**：Not yet public

## 描述

PHP（PHP：Hypertext Preprocessor，PHP：超文本预处理器）是PHP Group和开放源代码社区共同维护的一种开源的通用计算机脚本语言。该语言主要用于Web开发，支持多种数据库及操作系统。 PHP的程序ext/sqlite/sqlite.c中(1) sqlite_single_query 和 (2) sqlite_array_query函数存在SQL注入漏洞，上下文攻击者可通过调用这些带空SQL查询的函数，执行任意代码，该漏洞可触发访问未初始化的内存。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/5bf3fde2-5795-4999-8f7f-0dc1347d4411
