---
title: 1Panel 前台面板SQL注入导致RCE漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: Panel
published: '2024-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GEGJ-N-2BpO3ewiQ9kh9brlP7g_h1ucoAQQJYMfyl98RCw5UffpMtQRO-3ndIYlhvoAhIX548hYu4EwcPvLrnRmUVXhpDg
references:
- https://stack.chaitin.com/vuldb/detail/b7c60531-28a9-46c9-97c0-0f6f27d4c786
---

# 1Panel 前台面板SQL注入导致RCE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GEGJ-N-2BpO3ewiQ9kh9brlP7g_h1ucoAQQJYMfyl98RCw5UffpMtQRO-3ndIYlhvoAhIX548hYu4EwcPvLrnRmUVXhpDg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Panel
- **收录日期**：2024-07-19
- **PoC 状态**：Not yet public

## 描述

1Panel 的前台面板存在一个严重的SQL注入漏洞，攻击者可以通过构造特定的SQL语句，在未经授权的情况下访问并修改数据库。该漏洞存在于用户代理（User-Agent）头的处理上，攻击者可以通过注入恶意SQL语句绕过认证，获取管理员权限，并进一步利用这些权限执行任意代码，最终实现远程代码执行（RCE）。此漏洞严重威胁系统的安全性和数据完整性，可能导致敏感数据泄露、篡改或删除，影响系统的正常运行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/b7c60531-28a9-46c9-97c0-0f6f27d4c786
