---
title: NodeBB socket.io eventName 拒绝服务漏洞
cve: ''
severity: 高危
type: Dos
vendor: nodebb
product: NodeBB
published: '2024-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Di1TOl2-YR3w_dWhCtZIjyKoPdw_DQqNzTQlTacRJt_p_yXXMa-VWHJ5UNmIWMxhPS7UaHmOjGQjbojsSj9OX5Pqe_ToWg
references: []
---

# NodeBB socket.io eventName 拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Di1TOl2-YR3w_dWhCtZIjyKoPdw_DQqNzTQlTacRJt_p_yXXMa-VWHJ5UNmIWMxhPS7UaHmOjGQjbojsSj9OX5Pqe_ToWg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Dos
- **影响产品**：NodeBB
- **收录日期**：2024-03-21
- **PoC 状态**：Not yet public

## 描述

NodeBB中存在拒绝服务漏洞。此漏洞是由于未充分验证Socket.IO packet事件名称所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
