---
title: IP.Board页面-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: IP.Board
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r9hZOPctrx0Hdbiz91jRixNrwF7wPRt4Dbpqk7rAgq2_2KsVXgc0BrjQVxuoYa24dA
references:
- https://www.ddpoc.com/DVB-2021-295.html
---

# IP.Board页面-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r9hZOPctrx0Hdbiz91jRixNrwF7wPRt4Dbpqk7rAgq2_2KsVXgc0BrjQVxuoYa24dA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：IP.Board
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】IP.Board页面 【涉及版本】IP.Board页面 【漏洞描述】 IPB论坛全称为Invision PowerBoard（缩写为IPB或IP.Board），是世界上最著名的论坛程序之一，由PHP+MySQL架构。interface/ipsconnect/ipsconnect.php页面的没有正确处理id参数。导致网站出现sqlerror，漏洞会把sql error写入/cache/sql_error_latest.cgi。通过不断遍历读取数据，可以获取到相应敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-295.html
