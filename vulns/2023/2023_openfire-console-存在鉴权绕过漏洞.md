---
title: Openfire Console 存在鉴权绕过漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: igniterealtime
product: Openfire
published: '2023-07-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qkVWSTmJWgG6SKm_doeSZROlgnkXt_nHkYhiGvtXBNnO30ZV4hUSbBKekf9nJ9uPan838HeQD2BSTh9lqunuZVPxkng
references: []
---

# Openfire Console 存在鉴权绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qkVWSTmJWgG6SKm_doeSZROlgnkXt_nHkYhiGvtXBNnO30ZV4hUSbBKekf9nJ9uPan838HeQD2BSTh9lqunuZVPxkng) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：Openfire
- **收录日期**：2023-07-11
- **PoC 状态**：Not yet public

## 描述

Openfire 的管理控制台（Admin Console）是一个基于 Web 的应用程序，被发现容易受到通过设置环境进行的路径遍历攻击。 这允许未经身份验证的用户在已配置的 Openfire 环境中使用未经身份验证的 Openfire 设置环境，以访问为管理用户保留的 Openfire 管理控制台中的受限页面。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
