---
title: Casdoor get-users 账号密码泄漏漏洞
cve: ''
severity: 中危
type: 信息泄漏
vendor: ''
product: Casdoor
published: '2023-10-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tNqIbgUZMEJzaCR613BXaUAPK94AS9w1aEpOMOQMhj0FjfBW3rd43dPL9YH3n4dK7KkVndl2RS-uxrV9eFY44vg
references:
- https://www.ddpoc.com/DVB-2023-5199.html
---

# Casdoor get-users 账号密码泄漏漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tNqIbgUZMEJzaCR613BXaUAPK94AS9w1aEpOMOQMhj0FjfBW3rd43dPL9YH3n4dK7KkVndl2RS-uxrV9eFY44vg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：Casdoor
- **收录日期**：2023-10-05
- **PoC 状态**：Not yet public

## 描述

Casdoor 是一个基于 OAuth 2.0 / OIDC 的 UI 优先集中认证 / 单点登录 (SSO) 平台。Casdoor get-usersapi接口存在账号密码泄漏漏洞，攻击者通过漏洞可以获取用户敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5199.html
