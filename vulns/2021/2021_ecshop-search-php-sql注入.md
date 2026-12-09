---
title: ECShop search.php-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: SHOP++
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MyPFkXxszTmsu-ZfguVjanpQFd71AszSqPXTvvkYBqsVLpNAuxQv1QfZ9PbyZfAYYVya
references:
- https://www.ddpoc.com/DVB-2021-945.html
---

# ECShop search.php-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MyPFkXxszTmsu-ZfguVjanpQFd71AszSqPXTvvkYBqsVLpNAuxQv1QfZ9PbyZfAYYVya) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：SHOP++
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】EPShop 【漏洞描述】该系统'Search.php'脚本对用户提交给encode参数的数据在用于SQL查询前缺少过滤，导致的sql注入漏洞，获得敏感信息或操作数据库。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-945.html
