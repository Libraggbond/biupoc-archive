---
title: Ticket Reservation System SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: Ticket Reservation System
published: '2024-08-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YI5xS9SWAzuQpFjDw1MGwORFdqbZPnb7XHXle0sG-78js9KI2foQglUYcNyNH5mE_EBJXBdyXs5fiOkFj-bRP3UR
references: []
---

# Ticket Reservation System SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YI5xS9SWAzuQpFjDw1MGwORFdqbZPnb7XHXle0sG-78js9KI2foQglUYcNyNH5mE_EBJXBdyXs5fiOkFj-bRP3UR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：Ticket Reservation System
- **收录日期**：2024-08-05
- **PoC 状态**：Not yet public

## 描述

Ticket Reservation System是itsourcecode开源的一个票务预定系统。 Ticket Reservation System 1.0 版本存在SQL注入漏洞，该漏洞源于 list_tickets.php 文件的 prefSeat_id 参数包含一个 SQL 注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
