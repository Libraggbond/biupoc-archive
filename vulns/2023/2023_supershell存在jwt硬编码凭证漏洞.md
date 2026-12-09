---
title: SuperShell存在JWT硬编码凭证漏洞
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: Supershell
published: '2023-08-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/k1-Mqzx99XmXqwM2nIAy_0igDnZegpWz-OdZSMjV3USCJfspMe9PlTnHsLcGJni2gWFzHleuLYiiMeE-_uXKnfE8tw
references:
- https://www.ddpoc.com/DVB-2023-4880.html
---

# SuperShell存在JWT硬编码凭证漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k1-Mqzx99XmXqwM2nIAy_0igDnZegpWz-OdZSMjV3USCJfspMe9PlTnHsLcGJni2gWFzHleuLYiiMeE-_uXKnfE8tw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Supershell
- **收录日期**：2023-08-10
- **PoC 状态**：Not yet public

## 描述

Supershell是一个通过WEB服务访问的C2远控平台，通过建立反向SSH隧道，获取完全交互式Shell，支持多平台架构Payload。该平台存在JWT硬编码凭证漏洞，攻击者可以获得后台权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4880.html
