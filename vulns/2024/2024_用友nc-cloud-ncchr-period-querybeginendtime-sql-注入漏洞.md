---
title: 用友NC Cloud /ncchr/period/queryBeginEndTime SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,两高一弱
vendor: 用友
product: 用友NC Cloud
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HT739a65zS4ccWMQnyZVR64JBvDE0S2qgBXWC4ghnoNdOdjfU3sr-ovgvo1VfZgsPdJFKstlTcWxvmyZ4rKbFfUGTigLn0gQrGLC_tPcJosP7fUqp5qMiQ
references:
- https://download.csdn.net/blog/column/12564481/135848097
- https://cn-sec.com/archives/2275682.html
---

# 用友NC Cloud /ncchr/period/queryBeginEndTime SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HT739a65zS4ccWMQnyZVR64JBvDE0S2qgBXWC4ghnoNdOdjfU3sr-ovgvo1VfZgsPdJFKstlTcWxvmyZ4rKbFfUGTigLn0gQrGLC_tPcJosP7fUqp5qMiQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,两高一弱
- **影响产品**：用友NC Cloud
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

用友NC是一款企业级ERP软件。作为一种信息化管理工具，用友NC提供了一系列业务管理模块，包括财务会计、采购管理、销售管理、物料管理、生产计划和人力资源管理等，帮助企业实现数字化转型和高效管理。&nbsp;用友NC /ncchr/period/queryBeginEndTime接口存在SQL注入漏洞，攻击者可以通过该漏洞执行任意SQL语句，获取数据库中的敏感信息，甚至可能导致数据库被篡改或破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://download.csdn.net/blog/column/12564481/135848097
- https://cn-sec.com/archives/2275682.html
